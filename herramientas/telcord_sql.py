"""Ejecuta T-SQL de SQL Server sobre la copia SQLite de TelcoRD, para verificar salidas.

Se traduce con sqlglot y se ajusta para imitar a SQL Server:
  - colación que no distingue mayúsculas y ordena «Á» junto a «A» (como Latin1_General_CI_AS);
  - YEAR(), MONTH(), DAY() y DATEDIFF(unidad, a, b) con la semántica de SQL Server;
  - CAST(x AS DECIMAL(p, s)) se redondea a s decimales.
Uso:
    from telcord_sql import conectar, tsql
    con = conectar()
    df = tsql(con, "SELECT TOP 5 * FROM Clientes ORDER BY IdCliente")
"""
import pathlib, sqlite3, unicodedata, datetime as dt
import pandas as pd
import sqlglot
from sqlglot import exp

BD = pathlib.Path(__file__).resolve().parents[1] / "programacion-ii" / "semana-08" / "datos" / "TelcoRD.sqlite"


def _clave(s):
    base = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return (base.casefold(), s.casefold())


def _colacion(a, b):
    ka, kb = _clave(a), _clave(b)
    return (ka > kb) - (ka < kb)


def _fecha(x):
    return dt.date.fromisoformat(str(x)[:10]) if x is not None else None


def _datediff(unidad, a, b):
    a, b = _fecha(a), _fecha(b)
    if a is None or b is None:
        return None
    u = unidad.lower()
    if u in ("year", "yy", "yyyy"):
        return b.year - a.year
    if u in ("month", "mm", "m"):
        return (b.year - a.year) * 12 + (b.month - a.month)
    if u in ("day", "dd", "d"):
        return (b - a).days
    raise ValueError(unidad)


def _information_schema(con):
    """Crea INFORMATION_SCHEMA.COLUMNS / TABLES con los tipos de SQL Server del script de creación."""
    import re
    script = (BD.parent / "crear_base_TelcoRD.sql").read_text(encoding="utf-8")
    con.execute("ATTACH DATABASE ':memory:' AS INFORMATION_SCHEMA")
    con.execute("CREATE TABLE INFORMATION_SCHEMA.TABLES (TABLE_CATALOG TEXT, TABLE_SCHEMA TEXT, TABLE_NAME TEXT, TABLE_TYPE TEXT)")
    con.execute("CREATE TABLE INFORMATION_SCHEMA.COLUMNS (TABLE_CATALOG TEXT, TABLE_SCHEMA TEXT, TABLE_NAME TEXT, "
                "COLUMN_NAME TEXT, ORDINAL_POSITION INTEGER, IS_NULLABLE TEXT, DATA_TYPE TEXT, "
                "CHARACTER_MAXIMUM_LENGTH INTEGER, NUMERIC_PRECISION INTEGER, NUMERIC_SCALE INTEGER)")
    for tabla, cuerpo in re.findall(r"CREATE TABLE (\w+) \((.*?)\n\);", script, flags=re.S):
        con.execute("INSERT INTO INFORMATION_SCHEMA.TABLES VALUES ('TelcoRD','dbo',?,'BASE TABLE')", (tabla,))
        pos = 0
        for linea in cuerpo.strip().splitlines():
            m = re.match(r"\s*(\w+)\s+(\w+)(?:\((\d+)(?:,(\d+))?\))?\s*(NOT NULL)?", linea)
            if not m:
                continue
            pos += 1
            col, tipo, p1, p2, nn = m.groups()
            tipo = tipo.lower()
            largo = int(p1) if tipo in ("nvarchar", "varchar", "char", "nchar") and p1 else None
            prec = int(p1) if tipo == "decimal" else (10 if tipo == "int" else None)
            esc = int(p2) if tipo == "decimal" else (0 if tipo == "int" else None)
            con.execute("INSERT INTO INFORMATION_SCHEMA.COLUMNS VALUES ('TelcoRD','dbo',?,?,?,?,?,?,?,?)",
                        (tabla, col, pos, "NO" if nn else "YES", tipo, largo, prec, esc))


def conectar(ruta=BD):
    con = sqlite3.connect(ruta)
    _information_schema(con)
    con.create_collation("NOCASE", _colacion)  # se usa como colación por defecto de las columnas de texto
    con.create_function("YEAR", 1, lambda x: _fecha(x).year if x else None, deterministic=True)
    con.create_function("MONTH", 1, lambda x: _fecha(x).month if x else None, deterministic=True)
    con.create_function("DAY", 1, lambda x: _fecha(x).day if x else None, deterministic=True)
    con.create_function("TSQL_DATEDIFF", 3, _datediff, deterministic=True)
    return con


def traducir(sql):
    """T-SQL -> SQLite, con los ajustes descritos arriba."""
    salida = []
    for arbol in sqlglot.parse(sql, read="tsql"):
        if arbol is None:
            continue

        def ajustar(nodo):
            if isinstance(nodo, exp.Cast) and nodo.to.this == exp.DataType.Type.DECIMAL and len(nodo.to.expressions) == 2:
                escala = int(nodo.to.expressions[1].this.this)
                return exp.func("ROUND", nodo.this, exp.Literal.number(escala))
            if isinstance(nodo, exp.DateDiff):
                unidad = (nodo.args.get("unit").name if nodo.args.get("unit") else "day")
                return exp.func("TSQL_DATEDIFF", exp.Literal.string(unidad), nodo.expression, nodo.this)
            if isinstance(nodo, (exp.Year, exp.Month, exp.Day)):
                return exp.func(type(nodo).__name__.upper(), nodo.this)
            return nodo

        arbol = arbol.transform(ajustar)
        salida.append(arbol.sql(dialect="sqlite"))
    return salida


def tsql(con, sql, params=None):
    """Ejecuta T-SQL y devuelve un DataFrame con el resultado de la última sentencia."""
    resultado = None
    for s in traducir(sql):
        cur = con.execute(s, params or [])
        if cur.description:
            resultado = pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
    return resultado


def tsql_filas(con, sql, params=None):
    """Como tsql(), pero devuelve (columnas, filas) sin pasar por pandas (respeta enteros y NULL)."""
    cols, filas = None, None
    for s in traducir(sql):
        cur = con.execute(s, params or [])
        if cur.description:
            cols, filas = [d[0] for d in cur.description], cur.fetchall()
    return cols, filas


class ConexionTSQL:
    """Conexión al estilo DB-API que acepta T-SQL (para pd.read_sql en las capturas de la semana 10)."""

    def __init__(self, ruta=BD):
        self._con = conectar(ruta)

    def cursor(self):
        return _Cursor(self._con.cursor())

    def commit(self):
        self._con.commit()

    def close(self):
        self._con.close()


class _Cursor:
    def __init__(self, cur):
        self._cur = cur

    def execute(self, sql, params=()):
        for s in traducir(sql):
            self._cur.execute(s, params or ())
        return self

    def __getattr__(self, nombre):
        return getattr(self._cur, nombre)

"""Genera la base de datos de práctica TelcoRD para las semanas 8 a 12.

Salidas:
  programacion-ii/semana-08/datos/crear_base_TelcoRD.sql  -> script T-SQL para SQL Server (SSMS)
  programacion-ii/semana-08/datos/TelcoRD.sqlite         -> la misma base en SQLite (para verificar salidas)

El script T-SQL se traduce sentencia por sentencia con sqlglot y se ejecuta en SQLite,
así se comprueba que corre y que los datos cargan completos.
"""
import random, pathlib, datetime as dt, sqlite3
import sqlglot

random.seed(2026)
RAIZ = pathlib.Path(__file__).resolve().parents[1] / "programacion-ii" / "semana-08" / "datos"
RAIZ.mkdir(parents=True, exist_ok=True)

DDL = """
CREATE TABLE Sucursales (
    IdSucursal   INT           NOT NULL PRIMARY KEY,
    Nombre       NVARCHAR(50)  NOT NULL,
    Provincia    NVARCHAR(50)  NOT NULL
);
CREATE TABLE Planes (
    IdPlan        INT            NOT NULL PRIMARY KEY,
    NombrePlan    NVARCHAR(50)   NOT NULL,
    Tipo          NVARCHAR(10)   NOT NULL,
    PrecioMensual DECIMAL(10,2)  NOT NULL,
    GBIncluidos   INT            NOT NULL
);
CREATE TABLE Clientes (
    IdCliente   INT           NOT NULL PRIMARY KEY,
    Nombre      NVARCHAR(80)  NOT NULL,
    Provincia   NVARCHAR(50)  NOT NULL,
    IdPlan      INT           NOT NULL REFERENCES Planes(IdPlan),
    IdSucursal  INT           NOT NULL REFERENCES Sucursales(IdSucursal),
    FechaAlta   DATE          NOT NULL,
    Estado      NVARCHAR(10)  NOT NULL
);
CREATE TABLE Facturas (
    IdFactura  INT            NOT NULL PRIMARY KEY,
    IdCliente  INT            NOT NULL REFERENCES Clientes(IdCliente),
    Periodo    DATE           NOT NULL,
    Monto      DECIMAL(10,2)  NOT NULL,
    Pagada     BIT            NOT NULL
);
"""

sucursales = [(1, "Megacentro", "Santo Domingo"), (2, "Ágora Mall", "Santo Domingo"),
              (3, "Colinas Mall", "Santiago"), (4, "La Vega Centro", "La Vega"),
              (5, "Puerto Plata Malecón", "Puerto Plata"), (6, "San Cristóbal Centro", "San Cristóbal")]
planes = [(1, "Prepago Básico", "Prepago", 350.00, 3), (2, "Prepago Plus", "Prepago", 650.00, 8),
          (3, "Pospago 10 GB", "Pospago", 1200.00, 10), (4, "Pospago 20 GB", "Pospago", 1750.00, 20),
          (5, "Pospago Ilimitado", "Pospago", 2600.00, 50), (6, "Empresarial", "Pospago", 3200.00, 60)]
peso_plan = [18, 22, 25, 18, 10, 7]
nombres = ["Ana", "Luis", "María", "José", "Carmen", "Pedro", "Rosa", "Juan", "Elena", "Miguel", "Laura", "Carlos",
           "Sofía", "Andrés", "Lucía", "Rafael", "Paola", "Héctor", "Julia", "Ramón", "Diana", "Fernando", "Patricia",
           "Víctor", "Gabriela", "Ricardo", "Natalia", "Óscar", "Isabel", "Manuel", "Teresa", "Jorge", "Alba", "Samuel"]
apellidos = ["Pérez", "Gómez", "Rodríguez", "Martínez", "Díaz", "Sánchez", "Jiménez", "Castillo", "Reyes", "Taveras",
             "Peña", "Núñez", "Almonte", "Batista", "Féliz", "Mejía", "Cruz", "Vargas", "Santana", "Tejada", "Polanco",
             "Rosario", "Guzmán", "Cabrera", "Matos", "Herrera", "Ortiz", "Medina", "Fermín", "De León", "Brito", "Ureña"]

clientes, facturas = [], []
id_fact = 1
meses = [dt.date(2026, m, 1) for m in range(1, 7)]
for idc in range(1, 121):
    suc = random.choices(sucursales, weights=[24, 18, 22, 12, 12, 12])[0]
    plan = random.choices(planes, weights=peso_plan)[0]
    alta = dt.date(random.choice([2023, 2024, 2025, 2025, 2026]), random.randint(1, 12), random.randint(1, 28))
    if alta > dt.date(2026, 5, 28):
        alta = dt.date(2026, random.randint(1, 5), random.randint(1, 28))
    # los planes prepago y los clientes nuevos se dan más de baja (para que el EDA tenga algo que encontrar)
    p_baja = 0.12 + (0.18 if plan[2] == "Prepago" else 0) + (0.10 if alta.year == 2026 else 0)
    baja = random.random() < p_baja
    mes_baja = random.choice(meses[1:]) if baja else None
    clientes.append((idc, f"{random.choice(nombres)} {random.choice(apellidos)}", suc[2], plan[0], suc[0],
                     alta.isoformat(), "Baja" if baja else "Activo"))
    for m in meses:
        if m < alta.replace(day=1) or (mes_baja and m >= mes_baja):
            continue
        extra = 0 if random.random() < 0.55 else round(random.uniform(50, 0.6 * plan[3]), 2)
        monto = round((plan[3] + extra) * 1.18, 2)
        pagada = 0 if random.random() < (0.10 + (0.12 if baja else 0)) else 1
        facturas.append((id_fact, idc, m.isoformat(), monto, pagada))
        id_fact += 1


def valores(fila):
    out = []
    for v in fila:
        if isinstance(v, str):
            out.append("N'" + v.replace("'", "''") + "'")
        else:
            out.append(str(v))
    return "(" + ", ".join(out) + ")"


def inserts(tabla, filas, lote=500):
    bloques = []
    for i in range(0, len(filas), lote):
        cuerpo = ",\n    ".join(valores(f) for f in filas[i:i + lote])
        bloques.append(f"INSERT INTO {tabla} VALUES\n    {cuerpo};")
    return bloques


cuerpo = [DDL.strip()] + inserts("Sucursales", sucursales) + inserts("Planes", planes) + \
         inserts("Clientes", clientes) + inserts("Facturas", facturas)

encabezado = """/* =====================================================================
   TelcoRD: base de datos de práctica — Programación II (ITLA)
   Prof. Oliver Díaz Ynoa
   Ejecutar completo en SQL Server Management Studio (F5).
   ===================================================================== */
IF DB_ID(N'TelcoRD') IS NOT NULL
BEGIN
    ALTER DATABASE TelcoRD SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE TelcoRD;
END
GO
CREATE DATABASE TelcoRD;
GO
USE TelcoRD;
GO
"""
(RAIZ / "crear_base_TelcoRD.sql").write_text(encabezado + "\n\n".join(cuerpo) + "\nGO\n", encoding="utf-8")

# --- verificación: traducir a SQLite y cargar ---
db = RAIZ / "TelcoRD.sqlite"
if db.exists():
    db.unlink()
import re
con = sqlite3.connect(db)
for bloque in cuerpo:
    for stmt in sqlglot.transpile(bloque, read="tsql", write="sqlite"):
        stmt = re.sub(r"(?<![\w'])N'", "'", stmt)          # N'texto' -> 'texto'
        stmt = re.sub(r"\bTEXT(\(\d+\))?", r"TEXT\1 COLLATE NOCASE", stmt)  # texto sin distinguir mayúsculas
        con.execute(stmt)
con.commit()
for t in ["Sucursales", "Planes", "Clientes", "Facturas"]:
    print(t, con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
con.close()

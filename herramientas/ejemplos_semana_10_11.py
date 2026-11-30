"""Ejemplos de las semanas 10 (Python + SQL) y 11 (análisis exploratorio). Genera specs_s10.json y specs_s11.json.

La conexión real a SQL Server (pyodbc/SQLAlchemy) se muestra sin ejecutar. Para producir salidas reales,
el código oculto `setup` crea `conexion` con ConexionTSQL, que recibe el mismo T-SQL y lo ejecuta sobre
la copia de TelcoRD (ver telcord_sql.py).
"""
import json, pathlib
H = str(pathlib.Path(__file__).resolve().parent)
BASE = f'''import sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, r"{H}")
from telcord_sql import ConexionTSQL
import pandas as pd
pd.set_option("display.width", 80)
pd.set_option("display.max_columns", 8)
conexion = ConexionTSQL()
'''
EXTRAER = BASE + '''consulta = """
SELECT c.IdCliente, c.Provincia, c.FechaAlta, c.Estado,
       p.NombrePlan, p.Tipo, f.Periodo, f.Monto, f.Pagada
FROM Facturas AS f
JOIN Clientes AS c ON c.IdCliente = f.IdCliente
JOIN Planes   AS p ON p.IdPlan    = c.IdPlan
"""
df = pd.read_sql(consulta, conexion)
'''
CLIENTES = BASE + '''clientes = pd.read_sql("""
SELECT c.IdCliente, c.FechaAlta, c.Estado, p.Tipo, p.NombrePlan
FROM Clientes AS c JOIN Planes AS p ON p.IdPlan = c.IdPlan
""", conexion)
clientes["FechaAlta"] = pd.to_datetime(clientes["FechaAlta"])
clientes["meses"] = (pd.Timestamp("2026-06-30") - clientes["FechaAlta"]).dt.days // 30
'''
EDA = EXTRAER + '''df["Periodo"] = pd.to_datetime(df["Periodo"])
df["FechaAlta"] = pd.to_datetime(df["FechaAlta"])
import matplotlib.pyplot as plt
plt.rcParams.update({"figure.figsize": (8, 3.6), "axes.spines.top": False, "axes.spines.right": False})
'''

s10 = [
 {"id": "s10_conexion", "filename": "conexion.py", "run": False, "font": 18, "width": 1150, "code": '''import pyodbc

conexion = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=TelcoRD;"
    "Trusted_Connection=yes;"          # autenticación de Windows
    "TrustServerCertificate=yes;"
)
print("Conectado a TelcoRD")'''},
 {"id": "s10_sqlalchemy", "filename": "conexion.py", "run": False, "font": 18, "width": 1150, "code": '''from sqlalchemy import create_engine

motor = create_engine(
    "mssql+pyodbc://@localhost/TelcoRD"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&trusted_connection=yes&TrustServerCertificate=yes"
)
# pd.read_sql(consulta, motor) y df.to_sql(..., motor) funcionan igual'''},
 {"id": "s10_read_sql", "filename": "analisis_telcord.ipynb", "setup": BASE, "code": '''import pandas as pd

consulta = """
SELECT c.IdCliente, c.Provincia, c.Estado, p.NombrePlan, p.Tipo
FROM Clientes AS c
JOIN Planes AS p ON p.IdPlan = c.IdPlan
"""
clientes = pd.read_sql(consulta, conexion)
print(clientes.shape)
print(clientes.head())'''},
 {"id": "s10_params", "filename": "analisis_telcord.ipynb", "setup": BASE, "code": '''consulta = """
SELECT Nombre, FechaAlta
FROM Clientes
WHERE Provincia = ? AND Estado = ?
ORDER BY FechaAlta
"""
df = pd.read_sql(consulta, conexion, params=["La Vega", "Baja"])
print(df)'''},
 {"id": "s10_analisis", "filename": "analisis_telcord.ipynb", "setup": CLIENTES, "code": '''clientes["antiguedad"] = pd.cut(clientes["meses"],
                                bins=[-1, 6, 18, 100],
                                labels=["0-6 meses", "7-18 meses", "19+ meses"])
clientes["baja"] = (clientes["Estado"] == "Baja").astype(int)

tasa = (clientes.groupby(["Tipo", "antiguedad"], observed=True)["baja"]
                .mean().mul(100).round(1).unstack())
print(tasa)'''},
 {"id": "s10_grafico", "filename": "analisis_telcord.ipynb", "setup": CLIENTES + '''import matplotlib.pyplot as plt
plt.rcParams.update({"figure.figsize": (8, 3.4), "axes.spines.top": False, "axes.spines.right": False})
clientes["baja"] = (clientes["Estado"] == "Baja").astype(int)
''', "code": '''tasa_plan = (clientes.groupby("NombrePlan")["baja"]
                     .mean().mul(100).sort_values())

ax = tasa_plan.plot.barh(color="#023877")
ax.set_xlabel("% de clientes dados de baja")
ax.set_ylabel("")
ax.set_title("Tasa de baja por plan")
plt.show()'''},
 {"id": "s10_to_sql", "filename": "analisis_telcord.ipynb", "run": False, "font": 18, "width": 1150, "code": '''resumen = (clientes.groupby("NombrePlan")
                   .agg(clientes=("IdCliente", "count"),
                        tasa_baja=("baja", "mean"))
                   .reset_index())

# guarda el resultado como una tabla nueva en SQL Server
resumen.to_sql("ResumenBajasPorPlan", motor,
               if_exists="replace", index=False)'''},
 {"id": "s10_pipeline", "filename": "pipeline_telcord.py", "setup": BASE, "font": 18, "width": 1150, "code": '''def extraer(conexion):
    return pd.read_sql("""
        SELECT s.Nombre AS Sucursal, f.Periodo, f.Monto, f.Pagada
        FROM Facturas AS f
        JOIN Clientes AS c   ON c.IdCliente  = f.IdCliente
        JOIN Sucursales AS s ON s.IdSucursal = c.IdSucursal""", conexion)

def resumir(df):
    df["Pendiente"] = df["Monto"].where(df["Pagada"] == 0, 0)
    r = df.groupby("Sucursal")[["Monto", "Pendiente"]].sum()
    r["% morosidad"] = (100 * r["Pendiente"] / r["Monto"]).round(1)
    return r.sort_values("% morosidad", ascending=False)

print(resumir(extraer(conexion)))'''},
]

s11 = [
 {"id": "s11_extraer", "filename": "eda_telcord.ipynb", "setup": BASE, "font": 18, "width": 1100, "code": '''consulta = """
SELECT c.IdCliente, c.Provincia, c.FechaAlta, c.Estado,
       p.NombrePlan, p.Tipo, f.Periodo, f.Monto, f.Pagada
FROM Facturas AS f
JOIN Clientes AS c ON c.IdCliente = f.IdCliente
JOIN Planes   AS p ON p.IdPlan    = c.IdPlan
"""
df = pd.read_sql(consulta, conexion, parse_dates=["Periodo", "FechaAlta"])
print(df.shape)
print(df.dtypes)'''},
 {"id": "s11_describe", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''print(df["Monto"].describe().round(2))
print()
print("Media:  ", round(df["Monto"].mean(), 2))
print("Mediana:", round(df["Monto"].median(), 2))'''},
 {"id": "s11_hist", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''ax = df["Monto"].plot.hist(bins=25, color="#023877", edgecolor="white")
ax.axvline(df["Monto"].mean(), color="#c8102e", label="Media")
ax.axvline(df["Monto"].median(), color="#f2a900", label="Mediana")
ax.set_xlabel("Monto de la factura (RD$)")
ax.set_ylabel("Facturas")
ax.legend()
plt.show()'''},
 {"id": "s11_boxplot", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''df.boxplot(column="Monto", by="Tipo", grid=False, vert=False)
plt.suptitle("")
plt.title("Monto por tipo de plan")
plt.show()

q1, q3 = df["Monto"].quantile([0.25, 0.75])
limite = q3 + 1.5 * (q3 - q1)
print("Límite:", round(limite, 2), "| atípicas:", (df["Monto"] > limite).sum())'''},
 {"id": "s11_tendencia", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''mensual = df.groupby("Periodo").agg(facturado=("Monto", "sum"),
                                    clientes=("IdCliente", "nunique"))
mensual.index = mensual.index.strftime("%Y-%m")
print(mensual)

ax = mensual["facturado"].plot(marker="o", color="#023877")
ax.set_title("Facturación mensual 2026 (RD$)")
ax.set_xlabel("")
plt.show()'''},
 {"id": "s11_crosstab", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''clientes = df.drop_duplicates("IdCliente").copy()
meses = (pd.Timestamp("2026-06-30") - clientes["FechaAlta"]).dt.days // 30
clientes["antiguedad"] = pd.cut(meses, bins=[-1, 6, 18, 100],
                                labels=["0-6", "7-18", "19+"])

tabla = pd.crosstab(clientes["antiguedad"], clientes["Estado"],
                    normalize="index").mul(100).round(1)
print(tabla)'''},
 {"id": "s11_morosidad", "filename": "eda_telcord.ipynb", "setup": EDA, "code": '''clientes = df.groupby("IdCliente").agg(
    estado=("Estado", "first"),
    facturas=("Monto", "size"),
    impagas=("Pagada", lambda s: (s == 0).sum()))
clientes["% impagas"] = 100 * clientes["impagas"] / clientes["facturas"]

print(clientes.groupby("estado")["% impagas"].mean().round(1))'''},
]
json.dump(s10, open("specs_s10.json", "w"), ensure_ascii=False, indent=1)
json.dump(s11, open("specs_s11.json", "w"), ensure_ascii=False, indent=1)

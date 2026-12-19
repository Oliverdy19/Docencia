"""Genera la base del curso de Power BI: Distribuidora Caribeña (datos ficticios, semilla fija).

Uso: python generar_distribuidora_rd.py ../power-bi/datos

Crea:
  DistribuidoraCaribena.xlsx   modelo limpio (Ventas, Productos, Clientes, Sucursales, Vendedores, Metas)
  ventas_sucias.csv            mismas ventas de 2025 con errores típicos para la semana 3
  ventas_mensuales/            un CSV por mes de 2026 para el conector Carpeta (semanas 2 y 10)
  precios_canasta.csv          precios semanales de productos de la canasta por provincia (proyecto II)
Los datos son inventados. Cualquier parecido con empresas reales es coincidencia.
"""
import sys, pathlib, random
import numpy as np
import pandas as pd

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "datos")
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(2026)
random.seed(2026)

ITBIS = 0.18

provincias = [
    ("DO-01", "Distrito Nacional", "Ozama"), ("DO-32", "Santo Domingo", "Ozama"),
    ("DO-25", "Santiago", "Cibao Norte"), ("DO-18", "Puerto Plata", "Cibao Norte"),
    ("DO-13", "La Vega", "Cibao Sur"), ("DO-06", "Duarte", "Cibao Nordeste"),
    ("DO-21", "San Cristóbal", "Valdesia"), ("DO-12", "La Romana", "Yuma"),
    ("DO-11", "La Altagracia", "Yuma"), ("DO-23", "San Pedro de Macorís", "Higuamo"),
    ("DO-04", "Barahona", "Enriquillo"), ("DO-22", "San Juan", "El Valle"),
]
sucursales = pd.DataFrame({
    "SucursalID": [f"S{i:02d}" for i in range(1, len(provincias) + 1)],
    "Sucursal": [f"Caribeña {p[1]}" for p in provincias],
    "CodigoProvincia": [p[0] for p in provincias],
    "Provincia": [p[1] for p in provincias],
    "Region": [p[2] for p in provincias],
    "Pais": "República Dominicana",
    "Apertura": pd.to_datetime(["2015-03-01", "2016-07-15", "2015-09-01", "2019-02-01", "2018-05-20", "2020-01-10",
                                "2021-06-01", "2022-03-15", "2017-11-01", "2023-08-01", "2024-02-01", "2025-04-01"]),
})
peso_suc = np.array([18, 16, 14, 7, 7, 5, 6, 6, 8, 5, 4, 4], dtype=float); peso_suc /= peso_suc.sum()

catalogo = {
    "Víveres": [("Arroz selecto 10 lb", 420), ("Habichuelas rojas 1 lb", 95), ("Aceite de soya 1 gal", 610),
                ("Azúcar crema 5 lb", 210), ("Pasta spaghetti 1 lb", 45), ("Salami 2 lb", 260),
                ("Café molido 1 lb", 330), ("Leche en polvo 2.2 lb", 690), ("Sardinas en lata", 70), ("Avena 400 g", 85)],
    "Bebidas": [("Agua 1 gal", 60), ("Refresco 2 L", 95), ("Jugo de naranja 1 L", 120), ("Malta 355 ml", 55),
                ("Cerveza 650 ml", 155), ("Ron añejo 700 ml", 690)],
    "Limpieza": [("Detergente 1 kg", 210), ("Cloro 1 gal", 115), ("Jabón de cuaba", 40), ("Suavizante 1 L", 160),
                 ("Desinfectante 1 gal", 260)],
    "Cuidado personal": [("Pasta dental 100 ml", 95), ("Jabón de baño 3 pack", 150), ("Champú 400 ml", 280),
                         ("Desodorante", 210), ("Papel de baño 4 rollos", 135)],
    "Hogar": [("Bombillo LED 9W", 120), ("Fósforos 10 cajitas", 50), ("Funda de basura 10 u", 90), ("Vela 6 u", 75)],
}
filas = []
pid = 1
for cat, items in catalogo.items():
    for nombre, precio in items:
        marca = random.choice(["Del Campo", "Caribe", "Quisqueya", "Bávaro", "La Isla"])
        costo = round(precio * rng.uniform(0.62, 0.78), 2)
        exento = cat == "Víveres" and nombre.split()[0] in {"Arroz", "Habichuelas", "Azúcar", "Pasta", "Café", "Leche", "Avena"}
        filas.append((f"P{pid:03d}", nombre, cat, marca, float(precio), costo, "Sí" if exento else "No"))
        pid += 1
productos = pd.DataFrame(filas, columns=["ProductoID", "Producto", "Categoria", "Marca", "PrecioLista", "Costo", "ExentoITBIS"])
peso_prod = rng.dirichlet(np.ones(len(productos)) * 1.5)

tipos = ["Colmado", "Supermercado", "Cafetería", "Ferretería", "Farmacia", "Hotel"]
nombres = ["Colmado Don Pancho", "Colmado La Esquina", "Súper El Progreso", "Cafetería El Buen Gusto", "Colmado Mi Barrio",
           "Súper La Fuente", "Farmacia Popular", "Colmado El Primo", "Hotel Brisas", "Colmado Los Hermanos",
           "Súper Doña Lucía", "Cafetería La Parada", "Colmado El Sol", "Ferretería El Clavo", "Colmado La Bendición"]
clientes = []
for i in range(1, 241):
    s = rng.choice(sucursales.SucursalID, p=peso_suc)
    base = nombres[i % len(nombres)]
    clientes.append((f"C{i:04d}", f"{base} #{i}", base.split()[0] if base.split()[0] in ("Colmado", "Hotel", "Farmacia", "Ferretería", "Cafetería") else "Supermercado", s,
                     rng.choice(["Contado", "Crédito 15 días", "Crédito 30 días"], p=[.5, .3, .2])))
clientes = pd.DataFrame(clientes, columns=["ClienteID", "Cliente", "TipoNegocio", "SucursalID", "CondicionPago"])
clientes = clientes.merge(sucursales[["SucursalID", "Provincia"]], on="SucursalID")

vend_nombres = ["Ana Peña", "Luis Batista", "Carmen Rosario", "José Almonte", "María Féliz", "Pedro Guzmán", "Yolanda Ureña",
                "Rafael Tavárez", "Indhira Polanco", "Manuel Cabrera", "Rosa Castillo", "Julio Mejía", "Karla Núñez",
                "Ramón Vargas", "Esther Reyes", "Félix Medina", "Sonia Jiménez", "Héctor Matos", "Paola Santos",
                "Wilson Abreu", "Daniela Then", "Andrés Ovalle", "Mercedes Báez", "Francisco Lora"]
vendedores = pd.DataFrame({
    "VendedorID": [f"V{i:02d}" for i in range(1, 25)],
    "Vendedor": vend_nombres,
    "SucursalID": [sucursales.SucursalID[i // 2] for i in range(24)],
})
vendedores["Supervisor"] = vendedores.groupby("SucursalID").Vendedor.transform("first")

# ---- ventas 2024-01-01 a 2026-11-30 ----
fechas = pd.date_range("2024-01-01", "2026-11-30", freq="D")
n = 42000
dias = rng.choice(len(fechas), n)
f = fechas[dias]
# estacionalidad: diciembre y Semana Santa más fuertes, domingos flojos
mes_peso = {12: 1.6, 11: 1.15, 4: 1.1, 7: 1.05}
keep = rng.uniform(0, 1.6, n) < np.array([mes_peso.get(m, 1.0) for m in f.month]) * np.where(f.dayofweek == 6, .45, 1)
f = f[keep]
n = len(f)
cli = clientes.sample(n, replace=True, random_state=7).reset_index(drop=True)
prod = productos.iloc[rng.choice(len(productos), n, p=peso_prod)].reset_index(drop=True)
# sólo sucursales abiertas en la fecha: si no, se reasigna a Santo Domingo
suc = cli.SucursalID.values.copy()
apert = sucursales.set_index("SucursalID").Apertura
suc = np.where(np.array([apert[s] for s in suc]) <= f.values, suc, "S02")
vend = [rng.choice(vendedores.VendedorID[vendedores.SucursalID == s].values) for s in suc]
cant = rng.integers(1, 25, n) * np.where(cli.TipoNegocio.isin(["Supermercado", "Hotel"]), 3, 1)
inflacion = 1 + 0.045 * ((f.year - 2024) + f.month / 12)
precio = np.round(prod.PrecioLista.values * inflacion * rng.uniform(.97, 1.03, n), 2)
desc = np.where(cant > 40, 0.05, np.where(cant > 20, 0.02, 0))
sub = np.round(cant * precio * (1 - desc), 2)
itbis = np.round(np.where(prod.ExentoITBIS.values == "Sí", 0, sub * ITBIS), 2)
ventas = pd.DataFrame({
    "Fecha": f.normalize(), "ClienteID": cli.ClienteID, "ProductoID": prod.ProductoID, "SucursalID": suc,
    "VendedorID": vend, "Cantidad": cant, "PrecioUnitario": precio, "Descuento": desc, "Subtotal": sub,
    "ITBIS": itbis, "Total": np.round(sub + itbis, 2),
    "Canal": rng.choice(["Ruta", "Mostrador", "WhatsApp", "App"], n, p=[.55, .2, .2, .05]),
}).sort_values("Fecha").reset_index(drop=True)
ventas.insert(0, "Factura", [f"B01{idx:08d}" for idx in range(1, len(ventas) + 1)])
# devoluciones (1 %)
dev = rng.uniform(size=len(ventas)) < 0.01
for c in ["Cantidad", "Subtotal", "ITBIS", "Total"]:
    ventas.loc[dev, c] = -ventas.loc[dev, c]

metas = (ventas.assign(Anio=ventas.Fecha.dt.year, Mes=ventas.Fecha.dt.month)
         .groupby(["SucursalID", "Anio", "Mes"], as_index=False).Subtotal.sum())
metas["Meta"] = (metas.Subtotal * rng.uniform(.92, 1.12, len(metas)) / 1000).round() * 1000
metas = metas.drop(columns="Subtotal")
metas.insert(0, "FechaMeta", pd.to_datetime(dict(year=metas.Anio, month=metas.Mes, day=1)))

with pd.ExcelWriter(OUT / "DistribuidoraCaribena.xlsx", engine="openpyxl") as xw:
    ventas.to_excel(xw, sheet_name="Ventas", index=False)
    productos.to_excel(xw, sheet_name="Productos", index=False)
    clientes.to_excel(xw, sheet_name="Clientes", index=False)
    sucursales.to_excel(xw, sheet_name="Sucursales", index=False)
    vendedores.to_excel(xw, sheet_name="Vendedores", index=False)
    metas.to_excel(xw, sheet_name="Metas", index=False)

# ---- ventas sucias (2025) ----
s = ventas[ventas.Fecha.dt.year == 2025].merge(sucursales[["SucursalID", "Provincia"]], on="SucursalID")
s = s.merge(productos[["ProductoID", "Producto", "Categoria"]], on="ProductoID")
s = s[["Factura", "Fecha", "ClienteID", "Producto", "Categoria", "Provincia", "Cantidad", "PrecioUnitario", "Total", "Canal"]].copy()
r = np.random.default_rng(5)
fechas_txt = []
for d in s.Fecha:
    k = r.integers(0, 2)
    fechas_txt.append(d.strftime("%d/%m/%Y") if k == 0 else d.strftime("%Y-%m-%d"))
s["Fecha"] = fechas_txt
variantes = {"Santo Domingo": ["Santo Domingo", "SANTO DOMINGO", " santo domingo", "Sto. Dgo."],
             "Distrito Nacional": ["Distrito Nacional", "D.N.", "distrito nacional "],
             "Santiago": ["Santiago", "SANTIAGO", "Stgo"], "San Pedro de Macorís": ["San Pedro de Macorís", "San Pedro de Macoris", "SPM"]}
s["Provincia"] = [r.choice(variantes[p]) if p in variantes else p for p in s.Provincia]
s["Canal"] = [c.upper() if r.uniform() < .2 else c for c in s.Canal]
s["PrecioUnitario"] = [f"RD${v:,.2f}" if r.uniform() < .3 else f"{v:.2f}" for v in s.PrecioUnitario]
s.loc[r.uniform(size=len(s)) < .02, "Cantidad"] = np.nan
s.loc[r.uniform(size=len(s)) < .01, "Categoria"] = ""
dups = s.sample(frac=.015, random_state=3)
s = pd.concat([s, dups]).sample(frac=1, random_state=4)
with open(OUT / "ventas_sucias.csv", "w", encoding="utf-8-sig", newline="") as fh:
    fh.write("Reporte de ventas 2025 - Distribuidora Caribeña\nGenerado por: sistema facturación v2\n")
    s.to_csv(fh, index=False, sep=";")

# ---- un CSV por mes (2026) ----
carp = OUT / "ventas_mensuales"; carp.mkdir(exist_ok=True)
v26 = ventas[ventas.Fecha.dt.year == 2026]
for m, g in v26.groupby(v26.Fecha.dt.month):
    g.to_csv(carp / f"ventas_2026_{m:02d}.csv", index=False, encoding="utf-8")

# ---- precios de la canasta (proyecto integrador II) ----
canasta = ["Arroz selecto 10 lb", "Habichuelas rojas 1 lb", "Aceite de soya 1 gal", "Azúcar crema 5 lb",
           "Leche en polvo 2.2 lb", "Huevos 30 u", "Pollo entero lb", "Plátano verde u", "Cebolla lb", "Salami 2 lb"]
base = dict(zip(canasta, [400, 90, 590, 200, 670, 280, 95, 22, 55, 250]))
semanas = pd.date_range("2024-01-05", "2026-11-27", freq="W-FRI")
rows = []
for prov in [p[1] for p in provincias]:
    fac = rng.uniform(.96, 1.06)
    for item in canasta:
        nivel = base[item] * fac
        for w in semanas:
            nivel *= 1 + rng.normal(.0009, .012)
            if item in ("Plátano verde u", "Cebolla lb") and w.month in (9, 10):
                nivel *= 1.01  # temporada ciclónica
            rows.append((w.date(), prov, item, round(nivel, 2)))
pc = pd.DataFrame(rows, columns=["Semana", "Provincia", "Producto", "PrecioRD"])
pc.to_csv(OUT / "precios_canasta.csv", index=False, encoding="utf-8")

print("Ventas:", len(ventas), "filas |", ventas.Fecha.min().date(), "a", ventas.Fecha.max().date())
print("Productos:", len(productos), "| Clientes:", len(clientes), "| Sucursales:", len(sucursales), "| Vendedores:", len(vendedores))
print("Ventas sucias:", len(s), "filas (", len(dups), "duplicadas )")
print("CSV mensuales 2026:", len(list(carp.glob("*.csv"))), "| Precios canasta:", len(pc), "filas")
print("Total facturado (RD$):", f"{ventas.Total.sum():,.2f}")

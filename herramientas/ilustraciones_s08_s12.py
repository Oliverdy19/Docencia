"""Ilustraciones de concepto para las semanas 8 a 11 y el proyecto final (colores de la plantilla ITLA).
Uso: python3 ilustraciones_s08_s12.py carpeta_salida
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
AZUL, AZUL2, ROJO, VERDE, ORO = "#023877", "#002664", "#b91c1c", "#15803d", "#f2a900"
BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
body{margin:0;background:transparent;font-family:Inter,'DejaVu Sans',sans-serif;color:#1f2937}
.c{display:inline-block;padding:28px}
.card{background:#fff;border-radius:16px;box-shadow:0 8px 24px rgba(2,38,100,.12);border:1px solid #dbe4f0}
.t{font-weight:800;color:#023877}
.mono{font-family:'DejaVu Sans Mono',monospace}
</style></head><body><div class="c" id="c">%s</div></body></html>"""
ARROW = f"<svg width='80' height='50' viewBox='0 0 80 50'><path d='M5 25h55' stroke='{AZUL}' stroke-width='7' stroke-linecap='round'/><path d='M45 8l22 17-22 17' fill='none' stroke='{AZUL}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/></svg>"


def step(titulo, sub, num=None, w=230, color=AZUL, h=170):
    n = f"<div style='width:44px;height:44px;border-radius:50%;background:{color};color:#fff;font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center;margin:0 auto 10px'>{num}</div>" if num else ""
    return (f"<div class='card' style='width:{w}px;height:{h}px;box-sizing:border-box;padding:18px 14px;text-align:center'>{n}"
            f"<div class='t' style='font-size:24px;color:{color}'>{titulo}</div>"
            f"<div style='font-size:17px;color:#4b5563;margin-top:6px;line-height:1.35'>{sub}</div></div>")


def tabla_er(nombre, cols, x, y, w=330):
    filas = ""
    for c, tipo, k in cols:
        badge = ""
        if k == "PK":
            badge = f"<span style='background:{ORO};color:#1f2937;font-size:13px;font-weight:800;border-radius:4px;padding:1px 6px;margin-right:8px'>PK</span>"
        elif k == "FK":
            badge = f"<span style='background:#dbeafe;color:{AZUL};font-size:13px;font-weight:800;border-radius:4px;padding:1px 6px;margin-right:8px'>FK</span>"
        filas += (f"<div style='display:flex;justify-content:space-between;padding:7px 14px;border-top:1px solid #e5e7eb;font-size:18px'>"
                  f"<span>{badge}<b>{c}</b></span><span class='mono' style='color:#6b7280;font-size:15px'>{tipo}</span></div>")
    return (f"<div class='card' style='position:absolute;left:{x}px;top:{y}px;width:{w}px;overflow:hidden'>"
            f"<div style='background:{AZUL};color:#fff;font-weight:800;font-size:22px;padding:10px 14px'>{nombre}</div>{filas}</div>")


ILL = {}

# --- Semana 8: modelo relacional de TelcoRD ---
er = "<div style='position:relative;width:1500px;height:560px'>"
er += f"""<svg width='1500' height='560' style='position:absolute;left:0;top:0'>
<g stroke='{AZUL}' stroke-width='3' fill='none'>
<path d='M370 120 H 560'/><path d='M370 440 H 470 V 250 H 560'/><path d='M890 200 H 1080'/></g>
<g font-family='Inter,sans-serif' font-size='20' font-weight='800' fill='{AZUL}'>
<text x='378' y='110'>1</text><text x='535' y='110'>N</text>
<text x='378' y='430'>1</text><text x='535' y='240'>N</text>
<text x='898' y='190'>1</text><text x='1055' y='190'>N</text></g></svg>"""
er += tabla_er("Planes", [("IdPlan", "int", "PK"), ("NombrePlan", "nvarchar(50)", ""), ("Tipo", "nvarchar(10)", ""),
                          ("PrecioMensual", "decimal(10,2)", ""), ("GBIncluidos", "int", "")], 40, 40)
er += tabla_er("Sucursales", [("IdSucursal", "int", "PK"), ("Nombre", "nvarchar(50)", ""), ("Provincia", "nvarchar(50)", "")], 40, 350)
er += tabla_er("Clientes", [("IdCliente", "int", "PK"), ("Nombre", "nvarchar(80)", ""), ("Provincia", "nvarchar(50)", ""),
                            ("IdPlan", "int", "FK"), ("IdSucursal", "int", "FK"), ("FechaAlta", "date", ""), ("Estado", "nvarchar(10)", "")], 560, 60)
er += tabla_er("Facturas", [("IdFactura", "int", "PK"), ("IdCliente", "int", "FK"), ("Periodo", "date", ""),
                            ("Monto", "decimal(10,2)", ""), ("Pagada", "bit", "")], 1080, 110)
er += f"<div style='position:absolute;left:560px;top:470px;width:880px;font-size:19px;color:#374151'><b style='color:{AZUL}'>Cómo se lee:</b> un plan tiene muchos clientes (1:N), una sucursal tiene muchos clientes (1:N) y un cliente tiene muchas facturas (1:N). La llave foránea (FK) apunta a la llave primaria (PK) de la otra tabla.</div>"
er += "</div>"
ILL["ill8_modelo"] = er

# --- Semana 8: Excel vs base de datos ---
def lista(items, color):
    return "".join(f"<div style='display:flex;gap:10px;margin:9px 0;font-size:22px'><span style='color:{color};font-weight:800'>•</span><span>{t}</span></div>" for t in items)
ILL["ill8_excel_vs_bd"] = (
    "<div style='display:flex;gap:30px'>"
    f"<div class='card' style='width:560px;padding:26px;border-top:10px solid {ROJO}'><div class='t' style='font-size:30px;color:{ROJO}'>Archivos de Excel sueltos</div>"
    + lista(["El mismo cliente copiado en 5 archivos", "Cada quien escribe «Stgo.» o «Santiago»", "Nada impide un monto con letras", "¿Cuál es la versión buena?"], ROJO) + "</div>"
    f"<div class='card' style='width:560px;padding:26px;border-top:10px solid {VERDE}'><div class='t' style='font-size:30px;color:{VERDE}'>Base de datos (SQL Server)</div>"
    + lista(["Cada cliente existe una sola vez", "Las tablas se relacionan con llaves", "Cada columna tiene un tipo de dato", "Una sola fuente para todos"], VERDE) + "</div></div>")

# --- Semana 9: orden en que se escribe vs. orden en que se ejecuta ---
escrito = ["SELECT", "FROM", "WHERE", "GROUP BY", "HAVING", "ORDER BY"]
ejecuta = [("FROM / JOIN", "toma las tablas"), ("WHERE", "filtra filas"), ("GROUP BY", "arma grupos"),
           ("HAVING", "filtra grupos"), ("SELECT", "calcula columnas"), ("ORDER BY", "ordena el resultado")]
col1 = "".join(f"<div class='card mono' style='padding:12px 18px;margin:8px 0;font-size:24px;font-weight:700;color:{AZUL}'>{e}</div>" for e in escrito)
col2 = "".join(f"<div class='card' style='padding:10px 16px;margin:8px 0;display:flex;align-items:center;gap:14px'>"
               f"<span style='width:36px;height:36px;border-radius:50%;background:{AZUL};color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:18px'>{i}</span>"
               f"<span class='mono' style='font-size:22px;font-weight:700;color:{AZUL};width:190px'>{a}</span><span style='font-size:19px;color:#4b5563'>{b}</span></div>"
               for i, (a, b) in enumerate(ejecuta, 1))
ILL["ill9_orden"] = (f"<div style='display:flex;gap:40px;align-items:flex-start'>"
                     f"<div style='width:300px'><div class='t' style='font-size:26px;margin-bottom:6px'>Así se escribe</div>{col1}</div>"
                     f"<div style='padding-top:200px'>{ARROW}</div>"
                     f"<div style='width:560px'><div class='t' style='font-size:26px;margin-bottom:6px'>Así lo ejecuta SQL Server</div>{col2}</div></div>")

# --- Semana 9: cómo funciona GROUP BY ---
filas = [("Santiago", "Activo"), ("La Vega", "Activo"), ("Santiago", "Activo"), ("La Vega", "Activo"), ("Santiago", "Activo")]
colores = {"Santiago": "#dbeafe", "La Vega": "#fef3c7"}
t1 = "".join(f"<tr style='background:{colores[p]}'><td style='padding:8px 16px'>{p}</td><td style='padding:8px 16px'>{e}</td></tr>" for p, e in filas)
ILL["ill9_groupby"] = (
    "<div style='display:flex;gap:26px;align-items:center'>"
    f"<div class='card' style='padding:16px'><div class='t' style='font-size:22px;margin-bottom:8px'>Filas de Clientes</div>"
    f"<table style='border-collapse:collapse;font-size:21px'><tr style='color:{AZUL};font-weight:800'><td style='padding:6px 16px'>Provincia</td><td style='padding:6px 16px'>Estado</td></tr>{t1}</table></div>"
    + ARROW +
    f"<div class='card mono' style='padding:20px;font-size:21px;color:{AZUL};line-height:1.6'>GROUP BY Provincia<br><span style='color:#4b5563'>junta las filas<br>que comparten valor</span></div>"
    + ARROW +
    f"<div class='card' style='padding:16px'><div class='t' style='font-size:22px;margin-bottom:8px'>Una fila por grupo</div>"
    f"<table style='border-collapse:collapse;font-size:21px'><tr style='color:{AZUL};font-weight:800'><td style='padding:6px 16px'>Provincia</td><td style='padding:6px 16px'>COUNT(*)</td></tr>"
    f"<tr style='background:#dbeafe'><td style='padding:8px 16px'>Santiago</td><td style='padding:8px 16px'><b>3</b></td></tr>"
    f"<tr style='background:#fef3c7'><td style='padding:8px 16px'>La Vega</td><td style='padding:8px 16px'><b>2</b></td></tr></table></div></div>")

# --- Semana 10: flujo SQL Server <-> Python ---
ILL["ill10_flujo"] = ("<div style='display:flex;align-items:center;gap:8px'>" + ARROW.join([
    step("SQL Server", "TelcoRD guarda los datos", "1", 220),
    step("pyodbc / SQLAlchemy", "abren la conexión", "2", 230),
    step("pd.read_sql", "la consulta llega como DataFrame", "3", 230),
    step("pandas", "limpiar, calcular, graficar", "4", 220),
    step("Resultado", "reporte, gráfico o to_sql de vuelta", "5", 230, VERDE)]) + "</div>")

# --- Semana 10: qué hace cada uno ---
ILL["ill10_division"] = (
    "<div style='display:flex;gap:30px'>"
    f"<div class='card' style='width:560px;padding:26px;border-top:10px solid {AZUL}'><div class='t' style='font-size:30px'>Lo pesado, en SQL Server</div>"
    + lista(["Unir tablas (JOIN)", "Filtrar millones de filas (WHERE)", "Sumar y contar por grupos", "Traer solo lo necesario"], AZUL) + "</div>"
    f"<div class='card' style='width:560px;padding:26px;border-top:10px solid {ORO}'><div class='t' style='font-size:30px;color:#92400e'>Lo analítico, en Python</div>"
    + lista(["Variables nuevas y segmentos", "Gráficos", "Automatizar el reporte", "Modelos y estadística"], "#92400e") + "</div></div>")

# --- Semana 11: ciclo del análisis exploratorio ---
ILL["ill11_ciclo"] = ("<div style='display:flex;align-items:center;gap:8px'>" + ARROW.join([
    step("Preguntar", "¿qué queremos saber?", "1", 210),
    step("Resumir", "describe(), media, mediana", "2", 210),
    step("Visualizar", "histogramas, cajas, líneas", "3", 210),
    step("Comparar", "por grupo, por mes, por plan", "4", 210),
    step("Concluir", "con evidencia y sus límites", "5", 210, VERDE)]) + "</div>")

# --- Semana 11: lectura crítica ---
ILL["ill11_lectura"] = (
    "<div style='display:flex;gap:24px'>" + "".join(
        f"<div class='card' style='width:360px;padding:22px;border-top:8px solid {c}'><div class='t' style='font-size:24px;color:{c}'>{t}</div>"
        f"<div style='font-size:19px;color:#374151;margin-top:10px;line-height:1.45'>{d}</div></div>"
        for t, d, c in [
            ("¿El eje empieza en cero?", "Un eje recortado convierte una caída de 4.5 % en un precipicio.", ROJO),
            ("¿Cuántos datos hay?", "Un porcentaje de 7 clientes no pesa lo mismo que uno de 79.", ORO),
            ("¿Causa o coincidencia?", "Que dos cosas suban juntas no prueba que una cause la otra.", AZUL)]) + "</div>")

# --- Proyecto final: fases ---
ILL["proyecto_fases"] = ("<div style='display:flex;align-items:center;gap:6px'>" + ARROW.join([
    step("Problema", "pregunta de negocio y propuesta", "1", 205, h=180),
    step("Extraer", "consultas en SQL Server", "2", 205, h=180),
    step("Preparar", "limpieza y variables en pandas", "3", 205, h=180),
    step("Automatizar", "script que corre solo", "4", 205, h=180),
    step("Analizar", "EDA con gráficos", "5", 205, h=180),
    step("Comunicar", "informe y presentación", "6", 205, VERDE, h=180)]) + "</div>")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(device_scale_factor=2, viewport={"width": 2400, "height": 1300})
    for k, v in ILL.items():
        f = OUT / f"_{k}.html"
        f.write_text(BASE % v, encoding="utf-8")
        pg.goto("file://" + str(f))
        pg.wait_for_timeout(150)
        pg.locator("#c").screenshot(path=str(OUT / f"{k}.png"), omit_background=True)
        f.unlink()
        print("ok", k)
    b.close()

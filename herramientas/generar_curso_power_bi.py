"""Genera el material del curso Power BI desde contenido_power_bi.py.

Uso: python generar_curso_power_bi.py ../power-bi

Crea, por semana (power-bi/semana-XX/):
  presentacion-semana-XX.pptx   presentación con la identidad ITLA (misma línea que la plantilla de Canva)
  README.md                     ficha de la semana
  plan-de-clase-semana-XX.md    plan de clase (fuente) y su .docx
  practica-semana-XX.md         guía de la práctica con rúbrica
  foro.md, preguntas.md
y además los proyectos integradores, las investigaciones y el README del curso.
"""
import sys, re, json, pathlib, subprocess, tempfile
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import contenido_power_bi as C  # noqa: E402

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / "power-bi")
LOGO = HERE / "recursos" / "logo_itla.png"

NAVY = RGBColor(0x00, 0x26, 0x64)
NAVY2 = RGBColor(0x02, 0x38, 0x77)
AZUL = RGBColor(0x2E, 0x6F, 0xBF)
CELESTE = RGBColor(0xD0, 0xDE, 0xEE)
CLARO = RGBColor(0xF1, 0xF5, 0xFB)
GRIS = RGBColor(0x4A, 0x4A, 0x4A)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
AMBAR = RGBColor(0xF2, 0xA9, 0x00)
# Presentaciones en Canva (plantilla ITLA), enlace de solo vista
CANVA = {1: "[Semana 1](https://www.canva.com/d/FeJesP6V9ER4qGG)", 2: "[Semana 2](https://www.canva.com/d/Rfk5vJoYqBgRmaa)"}
FONT = "Segoe UI"
W, H = Inches(13.333), Inches(7.5)


# ------------------------------------------------------------------ utilidades pptx
def box(sl, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None, lw=1):
    s = sl.shapes.add_shape(shape, x, y, w, h)
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = Pt(lw)
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    return s


def text(sl, x, y, w, h, txt, size=16, bold=False, color=GRIS, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         font=FONT, italic=False, shape=None):
    tb = shape if shape is not None else sl.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.clear(); tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.04)
    lines = txt if isinstance(txt, list) else [txt]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        runs = line if isinstance(line, list) else [(line, bold, color)]
        for r in runs:
            t, b, c = (r + (color,))[:3] if len(r) == 2 else r
            run = p.add_run(); run.text = t
            run.font.size = Pt(size); run.font.bold = b; run.font.color.rgb = c; run.font.name = font; run.font.italic = italic
    return tb


def notes(sl, txt):
    sl.notes_slide.notes_text_frame.text = txt


def base(prs, sem, titulo=None):
    """Diapositiva de contenido: título azul, logo arriba a la derecha y barra azul inferior."""
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BLANCO
    box(sl, 0, H - Inches(0.36), W, Inches(0.36), fill=NAVY)
    text(sl, Inches(0.3), H - Inches(0.36), Inches(6), Inches(0.36), f"Power BI · Semana {sem['n']} · {sem['corto']}", 10,
         color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, W - Inches(4.3), H - Inches(0.36), Inches(4), Inches(0.36), "© Oliver Diaz Ynoa", 10, True, BLANCO,
         PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE)
    sl.shapes.add_picture(str(LOGO), W - Inches(1.35), Inches(0.18), height=Inches(0.62))
    if titulo:
        text(sl, Inches(0.6), Inches(0.22), W - Inches(2.4), Inches(0.75), titulo, 28, True, NAVY, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    return sl


def banda(prs, lineas, sem=None):
    """Portada y separadores: logo arriba, banda azul y pie con el autor (igual que la plantilla)."""
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BLANCO
    sl.shapes.add_picture(str(LOGO), int((W - Inches(1.9)) / 2), Inches(0.1), height=Inches(0.95))
    box(sl, 0, Inches(1.13), W, Inches(5.24), fill=NAVY)
    sl.tb = text(sl, Inches(0.8), Inches(1.13), W - Inches(1.6), Inches(5.24), lineas, 20, color=BLANCO, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
    text(sl, 0, Inches(6.95), W, Inches(0.4), "© Oliver Diaz Ynoa", 12, True, NAVY, PP_ALIGN.CENTER)
    return sl


def imagen(sl, x, y, w, h, pista):
    b = box(sl, x, y, w, h, fill=RGBColor(0xEA, 0xF0, 0xF8), line=RGBColor(0x8F, 0xAE, 0xD6), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    text(sl, 0, 0, 0, 0, [[("ESPACIO PARA IMAGEN", True, NAVY)], [(pista, False, NAVY2)]], 13,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=b)


def tarjetas(sl, items, x, y, w, h_total):
    n = len(items); gap = Inches(0.16)
    hh = int((h_total - gap * (n - 1)) / n)
    for i, (lead, body) in enumerate(items):
        yy = y + i * (hh + gap)
        box(sl, x, yy, w, hh, fill=CLARO, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
        box(sl, x, yy, Inches(0.09), hh, fill=NAVY)
        text(sl, x + Inches(0.22), yy, w - Inches(0.3), hh, [[(lead + ": ", True, NAVY), (body, False, GRIS)]], 15,
             anchor=MSO_ANCHOR.MIDDLE)


KW_M = {"let", "in", "each", "if", "then", "else", "as", "type", "true", "false", "null", "and", "or", "not"}


def colorear(code, lang):
    """Divide el código en segmentos coloreados (tema oscuro tipo VS Code)."""
    out = []
    for line in code.split("\n"):
        segs = []
        if line.strip().startswith("//"):
            segs.append((line, RGBColor(0x6A, 0x99, 0x55)))
        else:
            for tok in re.findall(r'"[^"]*"|\b[A-Za-z_][\w\.]*\b(?=\s*\()|\b[A-Za-z_]\w*\b|\[[^\]]*\]|\d+(?:\.\d+)?|\s+|.', line):
                if tok.startswith('"'):
                    c = RGBColor(0xCE, 0x91, 0x78)
                elif tok.startswith("["):
                    c = RGBColor(0x9C, 0xDC, 0xFE)
                elif re.fullmatch(r"\d+(?:\.\d+)?", tok):
                    c = RGBColor(0xB5, 0xCE, 0xA8)
                elif lang in ("dax", "m") and re.fullmatch(r"[A-Za-z_][\w\.]*", tok) and (tok.isupper() and len(tok) > 1 or "." in tok):
                    c = RGBColor(0xDC, 0xDC, 0xAA)
                elif tok in KW_M or tok in ("VAR", "RETURN", "EVALUATE", "ORDER", "BY", "DESC", "ASC", "IN", "TRUE"):
                    c = RGBColor(0x56, 0x9C, 0xD6)
                else:
                    c = RGBColor(0xD4, 0xD4, 0xD4)
                segs.append((tok, c))
        out.append(segs or [(" ", RGBColor(0xD4, 0xD4, 0xD4))])
    return out


# ------------------------------------------------------------------ tipos de diapositiva
def sl_bul(prs, sem, d):
    _, t, items, pista = d
    sl = base(prs, sem, t)
    if pista:
        tarjetas(sl, items, Inches(0.6), Inches(1.25), Inches(7.3), Inches(5.6))
        imagen(sl, Inches(8.2), Inches(1.25), Inches(4.55), Inches(5.6), pista)
    else:
        tarjetas(sl, items, Inches(0.9), Inches(1.25), W - Inches(1.8), Inches(5.6))
    return sl


def sl_code(prs, sem, d):
    _, t, lang, code, nota = d
    sl = base(prs, sem, t)
    nlines = code.count("\n") + 1
    size = 17 if nlines <= 9 else 15 if nlines <= 12 else 13
    x, y, w = Inches(0.9), Inches(1.25), W - Inches(1.8)
    h = Inches(4.65)
    box(sl, x, y, w, Inches(0.42), fill=RGBColor(0x2D, 0x2D, 0x30))
    etiqueta = {"dax": "DAX · Power BI Desktop", "m": "Power Query M · Editor avanzado", "json": "Tema JSON"}.get(lang, lang)
    text(sl, x + Inches(0.15), y, w, Inches(0.42), etiqueta, 12, True, RGBColor(0xCC, 0xCC, 0xCC), anchor=MSO_ANCHOR.MIDDLE)
    cb = box(sl, x, y + Inches(0.42), w, h - Inches(0.42), fill=RGBColor(0x1E, 0x1E, 0x1E))
    tf = cb.text_frame; tf.clear(); tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.18)
    for i, segs in enumerate(colorear(code, lang)):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        for tok, c in segs:
            r = p.add_run(); r.text = tok; r.font.name = "Consolas"; r.font.size = Pt(size); r.font.color.rgb = c
    nb = box(sl, x, Inches(6.08), w, Inches(0.8), fill=RGBColor(0xFF, 0xF6, 0xDD), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    box(sl, x, Inches(6.08), Inches(0.09), Inches(0.8), fill=AMBAR)
    text(sl, 0, 0, 0, 0, [[(nota, False, GRIS)]], 14, anchor=MSO_ANCHOR.MIDDLE, shape=nb)
    nb.text_frame.margin_left = Inches(0.25)
    return sl


def sl_tabla(prs, sem, d):
    _, t, enc, filas, nota = d
    sl = base(prs, sem, t)
    x, y, w = Inches(0.7), Inches(1.25), W - Inches(1.4)
    rows = len(filas) + 1
    alto = min(Inches(0.62) * rows, Inches(4.7))
    gt = sl.shapes.add_table(rows, len(enc), x, y, w, alto).table
    size = 15 if len(enc) <= 3 else 13
    for j, e in enumerate(enc):
        c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = NAVY
        text(sl, 0, 0, 0, 0, e, size, True, BLANCO, shape=c) if False else None
        c.text = ""; p = c.text_frame.paragraphs[0]; r = p.add_run(); r.text = e
        r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = BLANCO; r.font.name = FONT
    for i, fila in enumerate(filas, 1):
        for j, v in enumerate(fila):
            c = gt.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = CLARO if i % 2 else BLANCO
            c.text = ""; p = c.text_frame.paragraphs[0]; r = p.add_run(); r.text = v
            r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = NAVY if j == 0 else GRIS; r.font.bold = j == 0
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
    if nota:
        nb = box(sl, x, Inches(6.15), w, Inches(0.72), fill=RGBColor(0xFF, 0xF6, 0xDD), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        box(sl, x, Inches(6.15), Inches(0.09), Inches(0.72), fill=AMBAR)
        text(sl, 0, 0, 0, 0, nota, 14, anchor=MSO_ANCHOR.MIDDLE, shape=nb)
        nb.text_frame.margin_left = Inches(0.25)
    return sl


def sl_flujo(prs, sem, d):
    _, t, pasos, nota = d
    sl = base(prs, sem, t)
    n = len(pasos); gap = Inches(0.35)
    w = int((W - Inches(1.2) - gap * (n - 1)) / n); y = Inches(2.5); h = Inches(1.9)
    tonos = [NAVY, NAVY2, RGBColor(0x1F, 0x4F, 0x99), AZUL, RGBColor(0x4E, 0x86, 0xCF)]
    for i, paso in enumerate(pasos):
        x = Inches(0.6) + i * (w + gap)
        b = box(sl, x, y, w, h, fill=tonos[i % len(tonos)], shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
        text(sl, 0, 0, 0, 0, [[(f"{i + 1:02d}", True, RGBColor(0xBF, 0xD3, 0xEA))], [(paso, True, BLANCO)]], 17,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=b)
        if i < n - 1:
            a = box(sl, x + w + Inches(0.05), y + h / 2 - Inches(0.16), gap - Inches(0.1), Inches(0.32), fill=AMBAR, shape=MSO_SHAPE.RIGHT_ARROW)
    if nota:
        text(sl, Inches(0.9), Inches(5.1), W - Inches(1.8), Inches(1.2), nota, 17, color=NAVY2, align=PP_ALIGN.CENTER, italic=True)
    return sl


def sl_comp(prs, sem, d):
    _, t, (lt, li), (rt, ri) = d
    sl = base(prs, sem, t)
    for k, (tt, items, col) in enumerate([(lt, li, NAVY), (rt, ri, AZUL)]):
        x = Inches(0.7) + k * Inches(6.1); w = Inches(5.85)
        alto = Inches(1.6) + Inches(0.72) * max(len(li), len(ri))
        box(sl, x, Inches(1.3), w, alto, fill=CLARO, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
        hb = box(sl, x, Inches(1.3), w, Inches(0.8), fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        text(sl, 0, 0, 0, 0, tt, 20, True, BLANCO, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, shape=hb)
        lines = [[(it, False, GRIS)] for it in items]
        text(sl, x + Inches(0.3), Inches(2.35), w - Inches(0.6), Inches(4.3), lines, 19, anchor=MSO_ANCHOR.TOP)
        for p in sl.shapes[-1].text_frame.paragraphs:
            p.space_after = Pt(14)
    return sl


def sl_estrella(prs, sem, d):
    _, t, nota = d
    sl = base(prs, sem, t)
    cx, cy = W / 2, Inches(3.85)
    fw, fh = Inches(2.6), Inches(1.25)
    dims = [("Calendario", "Date · Año · Mes", -4.3, -1.75), ("Productos", "ProductoID · Categoría", 4.3, -1.75),
            ("Clientes", "ClienteID · TipoNegocio", -4.3, 1.75), ("Sucursales", "SucursalID · Provincia", 4.3, 1.75),
            ("Vendedores", "VendedorID · Supervisor", 0, -2.35)]
    for nom, sub, dx, dy in dims:
        x = int(cx + Inches(dx) - Inches(1.2)); y = int(cy + Inches(dy) - Inches(0.5))
        c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, int(cx), int(cy), x + Inches(1.2), y + Inches(0.5))
        c.line.color.rgb = RGBColor(0x8F, 0xAE, 0xD6); c.line.width = Pt(2.5)
    for nom, sub, dx, dy in dims:
        x = int(cx + Inches(dx) - Inches(1.2)); y = int(cy + Inches(dy) - Inches(0.5))
        b = box(sl, x, y, Inches(2.4), Inches(1.0), fill=CLARO, line=AZUL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15, lw=1.5)
        text(sl, 0, 0, 0, 0, [[(nom, True, NAVY)], [(sub, False, GRIS)]], 14, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=b)
        text(sl, int(cx + Inches(dx * .55) - Inches(.2)), int(cy + Inches(dy * .55) - Inches(.45)), Inches(.5), Inches(.35), "1", 14, True, AZUL)
    b = box(sl, int(cx - fw / 2), int(cy - fh / 2), fw, fh, fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
    text(sl, 0, 0, 0, 0, [[("Ventas", True, BLANCO)], [("tabla de hechos · 25,670 filas", False, RGBColor(0xBF, 0xD3, 0xEA))]], 16,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=b)
    text(sl, Inches(0.9), Inches(6.2), W - Inches(1.8), Inches(0.7), nota, 15, color=NAVY2, align=PP_ALIGN.CENTER, italic=True)
    return sl


TIPOS = {"bul": sl_bul, "code": sl_code, "tabla": sl_tabla, "flujo": sl_flujo, "comp": sl_comp, "estrella": sl_estrella}


def indice(prs, sem, nombres):
    sl = base(prs, sem, f"Tabla de contenido: Semana {sem['n']}")
    n = len(nombres); por_col = (n + 1) // 2
    for i, nom in enumerate(nombres):
        col, fila = divmod(i, por_col)
        x = Inches(0.9) + col * Inches(6.15); y = Inches(1.3) + fila * Inches(1.32)
        box(sl, x + Inches(0.35), y, Inches(5.3), Inches(1.05), fill=CELESTE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
        tag = box(sl, x, y + Inches(0.2), Inches(0.85), Inches(0.65), fill=NAVY, shape=MSO_SHAPE.PARALLELOGRAM)
        text(sl, 0, 0, 0, 0, f"{i + 1:02d}", 20, True, BLANCO, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, shape=tag)
        text(sl, x + Inches(1.05), y, Inches(4.5), Inches(1.05), nom, 17, True, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    return sl


def objetivos(prs, sem):
    sl = base(prs, sem, "Objetivos de la semana")
    gb = box(sl, Inches(0.7), Inches(1.15), W - Inches(1.4), Inches(0.95), fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    text(sl, 0, 0, 0, 0, [[("Objetivo general: ", True, AMBAR), (sem["objetivo_general"], False, BLANCO)]], 16, anchor=MSO_ANCHOR.MIDDLE, shape=gb)
    gb.text_frame.margin_left = Inches(0.25)
    n = len(sem["objetivos"]); y0 = Inches(2.3); hh = int((Inches(4.6) - Inches(0.12) * (n - 1)) / n)
    for i, (nivel, txt) in enumerate(sem["objetivos"]):
        y = y0 + i * (hh + Inches(0.12))
        tg = box(sl, Inches(0.7), y, Inches(1.8), hh, fill=CELESTE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        text(sl, 0, 0, 0, 0, nivel, 14, True, NAVY, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, shape=tg)
        text(sl, Inches(2.65), y, W - Inches(3.4), hh, txt, 15, anchor=MSO_ANCHOR.MIDDLE)
    notes(sl, "Niveles de la taxonomía de Bloom. Lee el objetivo general en voz alta y pregunta qué esperan lograr.")
    return sl


def taller_slides(prs, sem):
    nombre, contexto, pasos, esperado = sem["taller"]
    sl = base(prs, sem, f"Taller guiado: {nombre}")
    cb = box(sl, Inches(0.7), Inches(1.15), W - Inches(1.4), Inches(0.7), fill=CELESTE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
    text(sl, 0, 0, 0, 0, [[("Caso: ", True, NAVY), (contexto, False, NAVY2)]], 15, anchor=MSO_ANCHOR.MIDDLE, shape=cb)
    cb.text_frame.margin_left = Inches(0.25)
    n = len(pasos)
    cols = 2 if n > 5 else 1
    por = (n + cols - 1) // cols
    colw = (W - Inches(1.4) - Inches(0.3) * (cols - 1)) / cols
    hh = min(Inches(0.85), int(Inches(3.75) / por))
    for i, p in enumerate(pasos):
        c, f = divmod(i, por)
        x = int(Inches(0.7) + c * (colw + Inches(0.3))); y = int(Inches(2.0) + f * (hh + Inches(0.05)))
        num = box(sl, x, y + int((hh - Inches(0.5)) / 2), Inches(0.5), Inches(0.5), fill=NAVY, shape=MSO_SHAPE.OVAL)
        text(sl, 0, 0, 0, 0, str(i + 1), 14, True, BLANCO, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, shape=num)
        num.text_frame.margin_left = num.text_frame.margin_right = 0
        text(sl, x + Inches(0.6), y, int(colw) - Inches(0.6), hh, p, 13 if cols == 2 else 15, anchor=MSO_ANCHOR.MIDDLE)
    eb = box(sl, Inches(0.7), Inches(6.0), W - Inches(1.4), Inches(0.88), fill=RGBColor(0xE6, 0xF4, 0xEA), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    box(sl, Inches(0.7), Inches(6.0), Inches(0.09), Inches(0.88), fill=RGBColor(0x2E, 0x8B, 0x57))
    text(sl, 0, 0, 0, 0, [[("Resultado esperado: ", True, RGBColor(0x1E, 0x6B, 0x3F)), (esperado, False, GRIS)]], 14, anchor=MSO_ANCHOR.MIDDLE, shape=eb)
    eb.text_frame.margin_left = Inches(0.25)
    notes(sl, "Haz el taller en vivo, paso a paso, y espera a que todos lleguen al resultado esperado antes de avanzar. "
              "Los estudiantes que terminen antes ayudan a un compañero.")


def actividades(prs, sem):
    sl = base(prs, sem, "Actividades de la semana")
    cards = []
    if sem.get("practica"):
        t, pts, ejs = sem["practica"]
        cards.append(("Práctica", f"{t}\n{pts} puntos · {len(ejs)} ejercicios graduados (básico, intermedio y reto)\nEntrega: archivo .pbix + capturas en PDF"))
    pr = sem.get("proyecto")
    if pr in ("pi1", "pi2"):
        P = C.PROYECTOS[pr]
        cards.append(("Proyecto integrador", f"{P['titulo'].split('·')[1].strip()}\n{P['puntos']} puntos · presentación en clase"))
    elif pr == "pi2_asignacion":
        cards.append(("Proyecto Integrador II", "Asignación hoy: Observatorio de precios de la canasta básica.\nEntrega y presentación: semana 14 (20 pts)"))
    if sem["n"] == 3:
        cards.append(("Proyecto Integrador I", "Asignación hoy: tablero comercial de la Distribuidora Caribeña.\nPresentación: semana 7 (10 pts)"))
    f = sem["foro"]
    cards.append(("Foro", f"{f[0]}\nAporte propio + respuesta argumentada a dos compañeros"))
    if sem.get("investigacion"):
        cards.append(("Investigación", f"{sem['investigacion'][0].split('·')[1].strip()}\nPDF con fuentes en APA · 3 puntos"))
    n = len(cards); gap = Inches(0.25); w = int((W - Inches(1.4) - gap * (n - 1)) / n)
    for i, (tt, body) in enumerate(cards):
        x = Inches(0.7) + i * (w + gap)
        box(sl, x, Inches(1.35), w, Inches(4.2), fill=CLARO, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
        hb = box(sl, x, Inches(1.35), w, Inches(0.9), fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        text(sl, 0, 0, 0, 0, tt, 19, True, BLANCO, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, shape=hb)
        lines = body.split("\n")
        text(sl, x + Inches(0.2), Inches(2.45), w - Inches(0.4), Inches(4.2),
             [[(lines[0], True, NAVY)]] + [[(l, False, GRIS)] for l in lines[1:]], 18)
        for p in sl.shapes[-1].text_frame.paragraphs:
            p.space_after = Pt(12)
    notes(sl, "Muestra dónde está cada actividad en el aula virtual y la fecha de entrega.")


def cierre(prs, sem):
    sl = base(prs, sem, "Cierre: comprueba lo aprendido")
    pq = sem["preguntas"]["repaso"][:2] + sem["preguntas"]["analiza"][:1]
    box(sl, Inches(0.7), Inches(1.3), Inches(7.4), Inches(5.5), fill=CLARO, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    text(sl, Inches(0.95), Inches(1.45), Inches(7), Inches(0.6), "Preguntas rápidas", 20, True, NAVY)
    text(sl, Inches(0.95), Inches(2.1), Inches(7), Inches(4.5), [[(f"{i + 1}. ", True, NAVY), (q, False, GRIS)] for i, q in enumerate(pq)], 17)
    for p in sl.shapes[-1].text_frame.paragraphs:
        p.space_after = Pt(16)
    tb = box(sl, Inches(8.35), Inches(1.3), Inches(4.3), Inches(5.5), fill=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    text(sl, 0, 0, 0, 0, [[("Ticket de salida", True, AMBAR)], [("", False, BLANCO)], [(sem["ticket"], False, BLANCO)]], 18,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, shape=tb)
    tb.text_frame.margin_left = tb.text_frame.margin_right = Inches(0.3)
    notes(sl, "Las respuestas de las preguntas no se publican en el repositorio. El ticket se entrega en papel o en un formulario.")


def gracias(prs, sem):
    sl = base(prs, sem)
    frase, autor = sem["frase"]
    text(sl, Inches(0.8), Inches(2.2), W - Inches(1.6), Inches(1.4), "GRACIAS", 66, True, NAVY, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(sl, Inches(1.2), Inches(3.65), W - Inches(2.4), Inches(0.8), frase, 20, True, GRIS, PP_ALIGN.CENTER)
    text(sl, Inches(1.2), Inches(4.4), W - Inches(2.4), Inches(0.5), autor, 14, True, NAVY2, PP_ALIGN.CENTER)


def presentacion(sem, ruta):
    prs = Presentation(); prs.slide_width, prs.slide_height = W, H
    nivel = C.NIVELES[sem["nivel"] - 1]
    s = banda(prs, [[(C.CURSO["institucion"], True, BLANCO)], [(C.CURSO["carrera"], True, BLANCO)],
                    [(f"Power BI · {nivel[0]} {nivel[1]} · Semana {sem['n']}", True, RGBColor(0xBF, 0xD3, 0xEA))],
                    [(sem["titulo"], True, BLANCO)], [("", False, BLANCO)],
                    [(f"Facilitador: {C.CURSO['facilitador']}", False, BLANCO)]])
    ps = s.tb.text_frame.paragraphs
    for i, sz in enumerate([34, 22, 18, 26, 12, 18]):
        ps[i].runs[0].font.size = Pt(sz)
        ps[i].space_after = Pt(6)
    notes(s, "Portada. Da la bienvenida y conecta con la semana anterior.")
    banda(prs, [[(f"Semana {sem['n']} - {sem['titulo']}", True, BLANCO)]]).tb.text_frame.paragraphs[0].runs[0].font.size = Pt(40)
    secciones = ["Objetivos de la semana"] + [b[0] for b in sem["bloques"]]
    if sem.get("taller"):
        secciones.append("Taller guiado")
    secciones += ["Actividades de la semana", "Cierre"]
    indice(prs, sem, secciones)
    k = 1

    def sep(nombre):
        nonlocal k
        s = banda(prs, [[(f"{k:02d} - {nombre}", True, BLANCO)]])
        s.tb.text_frame.paragraphs[0].runs[0].font.size = Pt(44)
        k += 1
        return s

    sep("Objetivos de la semana"); objetivos(prs, sem)
    agenda = {a[1]: a for a in sem["agenda"]}
    for i, (nombre, slides) in enumerate(sem["bloques"]):
        s = sep(nombre)
        ag = next((a for a in sem["agenda"] if a[1].startswith(f"{i + 1:02d} ·")), None)
        if ag:
            notes(s, f"Tiempo: {ag[0]} min · Actividad: {ag[2]} · Técnica: {ag[3]}.")
        for d in slides:
            TIPOS[d[0]](prs, sem, d)
    if sem.get("taller"):
        sep("Taller guiado"); taller_slides(prs, sem)
    sep("Actividades de la semana"); actividades(prs, sem)
    sep("Cierre"); cierre(prs, sem)
    gracias(prs, sem)
    prs.save(ruta)
    return len(prs.slides)


# ------------------------------------------------------------------ markdown
def md_tabla(enc, filas):
    s = "| " + " | ".join(enc) + " |\n|" + "---|" * len(enc) + "\n"
    for f in filas:
        s += "| " + " | ".join(str(x) for x in f) + " |\n"
    return s


def reloj(mins):
    return f"{mins // 60}:{mins % 60:02d}"


def agenda_md(sem):
    t = 0; filas = []
    for m, b, a, tec in sem["agenda"]:
        filas.append([f"{reloj(t)} – {reloj(t + m)}", b, a, tec]); t += m
    return md_tabla(["Tiempo", "Bloque", "Actividad", "Técnica"], filas)


def rubrica_practica(ejs):
    filas = []
    for i, (nivel, txt, pts) in enumerate(ejs, 1):
        filas.append([f"Ejercicio {i} ({nivel.lower()})", f"{pts:g}", f"Completo y correcto ({pts:g})", f"Completo con errores menores ({pts * .75:g})",
                      f"Incompleto ({pts * .5:g})", "No entregado (0)"])
    return md_tabla(["Criterio", "Pts", "Excelente", "Bueno", "En proceso", "No logrado"], filas)


def sem_dir(n):
    return OUT / f"semana-{n:02d}"


def escribir_semana(sem, n_slides):
    d = sem_dir(sem["n"]); d.mkdir(parents=True, exist_ok=True)
    n = sem["n"]; nivel = C.NIVELES[sem["nivel"] - 1]
    # --- práctica
    if sem.get("practica"):
        t, pts, ejs = sem["practica"]
        md = f"# {t}\n\n**Power BI · Semana {n}** · Valor: **{pts} puntos** · Entrega individual\n\n"
        md += "**Datos:** carpeta [`datos/`](../datos/) del curso.\n\n**Entrega:** archivo `S{:02d}_Apellido_Nombre.pbix` y un PDF con hoja de presentación (0.5 pts) y las capturas pedidas.\n\n".format(n)
        md += "## Ejercicios\n\nCada ejercicio indica su nivel: básico, intermedio o reto.\n\n"
        for i, (lv, txt, p) in enumerate(ejs, 1):
            md += f"{i}. **{lv}** ({p:g} pts). {txt}\n"
        md += "\n## Rúbrica\n\n" + rubrica_practica(ejs)
        md += "\n## Integridad académica\n\nEl archivo .pbix debe ser tuyo. Puedes consultar a compañeros y a la IA, pero debes poder explicar cada paso, cada relación y cada medida si el facilitador te lo pide (valores ITLA: integridad y honestidad).\n"
        (d / f"practica-semana-{n:02d}.md").write_text(md, encoding="utf-8")
    # --- foro
    f = sem["foro"]
    (d / "foro.md").write_text(
        f"# Foro de la semana {n}: {f[0]}\n\n## Consigna\n\n{f[1]}\n\n## Réplica\n\n{f[2]}\n\n"
        "## Criterios (foros: 8 pts del curso en total)\n\n"
        + md_tabla(["Criterio", "Peso"], [["Aporte propio con argumentos y un ejemplo concreto (no opinión suelta)", "50 %"],
                                          ["Dos réplicas que agregan una idea nueva o un contraejemplo", "30 %"],
                                          ["Redacción clara, respetuosa y con fuente cuando se cita", "20 %"]])
        + "\nPlazo sugerido: aporte hasta el jueves, réplicas hasta el domingo.\n", encoding="utf-8")
    # --- preguntas
    p = sem["preguntas"]
    md = f"# Preguntas · Semana {n}: {sem['titulo']}\n\n> Solo las preguntas. Las respuestas se guardan fuera del repositorio (REGLAS.md, sección 9).\n\n"
    md += "## Repaso\n\n" + "".join(f"{i}. {q}\n" for i, q in enumerate(p["repaso"], 1))
    md += "\n## Analiza el caso\n\n" + "".join(f"{i}. {q}\n" for i, q in enumerate(p["analiza"], 1))
    md += "\n## Discusión / foro\n\n" + "".join(f"- {q}\n" for q in p["discusion"])
    md += f"\n## Reto para la casa\n\n{p['reto']}\n"
    (d / "preguntas.md").write_text(md, encoding="utf-8")
    # --- plan de clase
    md = f"---\ntitle: \"Semana {n}: {sem['titulo']}\"\nsubtitle: \"Power BI: de cero a analista BI · ITLA · Prof. Oliver Díaz Ynoa\"\nlang: es-DO\n---\n\n"
    eval_sem = f"Práctica semana {n} ({sem['practica'][1]} pts) + foro" if sem.get("practica") else "Foro"
    if sem.get("investigacion"):
        eval_sem += " + investigación"
    if sem.get("proyecto") == "pi1":
        eval_sem = "Proyecto Integrador I (10 pts) + foro"
    if sem.get("proyecto") == "pi2":
        eval_sem = "Proyecto Integrador II (20 pts) + foro"
    if n == 11:
        eval_sem = "2do parcial: examen práctico (10 pts) + foro"
    md += "# Ficha de la sesión\n\n" + md_tabla(["Elemento", "Detalle"], [
        ["Nivel", f"{nivel[0]}: {nivel[1]}"], ["Semana", f"{n} de 14"], ["Duración", "3 horas (180 minutos), incluye receso de 10 minutos"],
        ["Herramientas", C.CURSO["herramienta"]], ["Datos", C.CURSO["base"]],
        ["Ritmo del taller Big Data", C.TALLER.get(n, "No aplica (contenido propio del curso)")],
        ["Metodología", "Demostración guiada + práctica en parejas + taller con un caso que atraviesa la clase"],
        ["Evaluación de la semana", eval_sem]])
    md += f"\n# Objetivo de la semana\n\n**Objetivo general:** {sem['objetivo_general']}\n\n**Objetivos específicos (Bloom):**\n\n"
    md += "".join(f"{i}. *{lv}:* {t}\n" for i, (lv, t) in enumerate(sem["objetivos"], 1))
    md += "\n# Agenda de la clase (3 horas)\n\n" + agenda_md(sem)
    md += "\n# Desarrollo de la clase\n\n"
    for i, (nombre, slides) in enumerate(sem["bloques"], 1):
        ag = next((a for a in sem["agenda"] if a[1].startswith(f"{i:02d} ·")), None)
        md += f"## Bloque {i}: {nombre}" + (f" ({ag[0]} min)" if ag else "") + "\n\n"
        for d_ in slides:
            k = d_[0]
            if k == "bul":
                md += f"**{d_[1]}**\n\n" + "".join(f"- **{a}:** {b}\n" for a, b in d_[2]) + "\n"
            elif k == "code":
                lang = {"dax": "dax", "m": "powerquery", "json": "json"}[d_[2]]
                md += f"**{d_[1]}**\n\n```{lang}\n{d_[3]}\n```\n\n> {d_[4]}\n\n"
            elif k == "tabla":
                md += f"**{d_[1]}**\n\n" + md_tabla(d_[2], d_[3]) + (f"\n> {d_[4]}\n\n" if d_[4] else "\n")
            elif k == "flujo":
                md += f"**{d_[1]}:** " + " → ".join(d_[2]) + (f"\n\n> {d_[3]}\n\n" if d_[3] else "\n\n")
            elif k == "comp":
                (lt, li), (rt, ri) = d_[2], d_[3]
                md += f"**{d_[1]}**\n\n" + md_tabla([lt, rt], [[a, b] for a, b in zip(li + [""] * (len(ri) - len(li)), ri + [""] * (len(li) - len(ri)))]) + "\n"
            elif k == "estrella":
                md += f"**{d_[1]}:** Ventas (hechos) en el centro, relacionada 1:* con Calendario, Productos, Clientes, Sucursales y Vendedores.\n\n> {d_[2]}\n\n"
        md += "**Comprobación:** " + (sem["preguntas"]["repaso"][(i - 1) % len(sem["preguntas"]["repaso"])]) + "\n\n"
        md += "> **Nota para el docente:** haz la demostración en vivo en Power BI Desktop y pide a los estudiantes que repliquen cada paso; reemplaza los recuadros «ESPACIO PARA IMAGEN» de la presentación por capturas de tu propia pantalla.\n\n"
    if sem.get("taller"):
        nombre, ctx, pasos, esp = sem["taller"]
        md += f"# Taller guiado: {nombre}\n\n**Caso:** {ctx}\n\n" + "".join(f"{i}. {p}\n" for i, p in enumerate(pasos, 1)) + f"\n**Resultado esperado:** {esp}\n\n"
    if sem.get("proyecto") in ("pi1", "pi2"):
        P = C.PROYECTOS[sem["proyecto"]]
        md += f"# {P['titulo']}\n\nVer [la guía del proyecto](../proyectos-integradores/proyecto-integrador-{sem['proyecto'][-1]}.md). Orden de presentación por sorteo; cada equipo entrega el .pbix antes de la clase.\n\n"
    md += f"# Cierre\n\n- **Preguntas rápidas:** las de la sección «Repaso» de [preguntas.md](preguntas.md).\n- **Ticket de salida:** {sem['ticket']}\n"
    md += f"- **Frase de cierre:** «{sem['frase'][0]}» ({sem['frase'][1]})\n\n"
    if sem.get("practica"):
        md += f"# Práctica\n\nVer [practica-semana-{n:02d}.md](practica-semana-{n:02d}.md).\n\n"
    md += f"# Foro\n\n**{f[0]}.** {f[1]}\n\n"
    if sem.get("investigacion"):
        md += f"# {sem['investigacion'][0]}\n\n{sem['investigacion'][1]}\n\n"
    md += "# Errores comunes\n\n" + "".join(f"- {q}\n" for q in sem["preguntas"]["analiza"]) + "\n"
    md += "# Recursos\n\n- Documentación oficial de Power BI: <https://learn.microsoft.com/power-bi/>\n- Ruta de aprendizaje PL-300 en Microsoft Learn\n- Datos del curso: carpeta `datos/` del repositorio\n"
    (d / f"plan-de-clase-semana-{n:02d}.md").write_text(md, encoding="utf-8")
    # --- README de la semana
    md = f"# Semana {n} — {sem['titulo']}\n\n**{nivel[0]} · {nivel[1]}** · Power BI · 3 horas · Base de ejemplo: Distribuidora Caribeña\n\n"
    if n in C.TALLER:
        md += f"**Mismo ritmo que el taller:** {C.TALLER[n]}\n\n"
    md += f"**Presentación:** [`presentacion-semana-{n:02d}.pptx`](presentacion-semana-{n:02d}.pptx) ({n_slides} diapositivas, identidad ITLA). Versión en Canva: ver tabla de estado del curso.\n\n"
    md += f"## Objetivo\n\n{sem['objetivo_general']}\n\n" + md_tabla(["Nivel Bloom", "Objetivo específico"], sem["objetivos"])
    md += "\n## Materiales\n\n" + md_tabla(["Pieza", "Archivo"], [
        ["Plan de clase", f"[`plan-de-clase-semana-{n:02d}.docx`](plan-de-clase-semana-{n:02d}.docx) · [md](plan-de-clase-semana-{n:02d}.md)"],
        ["Presentación", f"[`presentacion-semana-{n:02d}.pptx`](presentacion-semana-{n:02d}.pptx)"],
        ["Práctica", f"[`practica-semana-{n:02d}.md`](practica-semana-{n:02d}.md)" if sem.get("practica") else "No hay práctica esta semana (proyecto o parcial)"],
        ["Foro", "[`foro.md`](foro.md)"], ["Preguntas", "[`preguntas.md`](preguntas.md)"]])
    if sem.get("investigacion"):
        md += f"\n**{sem['investigacion'][0]}** — ver [investigaciones](../investigaciones/README.md).\n"
    (d / "README.md").write_text(md, encoding="utf-8")


def plan_docx(sem):
    d = sem_dir(sem["n"]); n = sem["n"]
    with tempfile.TemporaryDirectory() as tmp:
        sp, op = pathlib.Path(tmp) / "s.json", pathlib.Path(tmp) / "o.json"
        sp.write_text("[]"); op.write_text("{}")
        out = d / f"plan-de-clase-semana-{n:02d}.docx"
        subprocess.run([sys.executable, str(HERE / "plan_a_word.py"), str(d / f"plan-de-clase-semana-{n:02d}.md"), str(sp), str(op), str(out)],
                       check=True, capture_output=True)
    from docx import Document
    doc = Document(out)
    for p in doc.sections[0].footer.paragraphs:
        for r in p.runs:
            if "Programación II" in r.text:
                r.text = r.text.replace("Programación II", "Power BI")
    doc.save(out)


def proyectos_e_investigaciones():
    pd_ = OUT / "proyectos-integradores"; pd_.mkdir(parents=True, exist_ok=True)
    for k, P in C.PROYECTOS.items():
        md = f"# {P['titulo']}\n\n**Valor:** {P['puntos']} puntos · **Equipos:** {P['equipos']} · **Se asigna:** semana {P['asigna']} · **Se presenta:** semana {P['entrega']}\n\n"
        md += f"## Contexto\n\n{P['contexto']}\n\n## Datos\n\n" + "".join(f"- {x}\n" for x in P["datos"])
        md += "\n## Requisitos\n\n" + "".join(f"{i}. {x}\n" for i, x in enumerate(P["requisitos"], 1))
        md += "\n## Hitos\n\n" + md_tabla(["Semana", "Hito"], P["hitos"])
        md += "\n## Rúbrica\n\n" + md_tabla(["Criterio", "Pts", "Nivel excelente"], P["rubrica"])
        md += f"\n**Total: {sum(r[1] for r in P['rubrica'])} puntos.** Cada criterio se califica en cuatro niveles: excelente (100 %), bueno (75 %), en proceso (50 %), no logrado (0 %).\n"
        md += "\n## Entregables\n\n- Archivo `.pbix` (o proyecto `.pbip`) con el nombre del equipo.\n- Presentación (Canva o PowerPoint) con la plantilla ITLA.\n- Documento técnico breve: preguntas de negocio, fuentes, pasos de Power Query, modelo, medidas y hallazgos.\n"
        md += "\n## Ética e integridad\n\nLos datos de la Distribuidora Caribeña son ficticios. Si usan datos reales, citen la fuente y no publiquen datos personales (Ley 172-13). Cada integrante debe poder explicar cualquier parte del proyecto.\n"
        (pd_ / f"proyecto-integrador-{k[-1]}.md").write_text(md, encoding="utf-8")
    idir = OUT / "investigaciones"; idir.mkdir(parents=True, exist_ok=True)
    md = "# Investigaciones del curso\n\nCuatro investigaciones de 3 puntos cada una (12 de los 20 puntos de asignaciones). Formato: PDF, hoja de presentación, fuentes en APA 7.\n\n"
    filas = []
    for s in C.SEMANAS:
        if s.get("investigacion"):
            t, txt = s["investigacion"]
            md += f"## {t}\n\n**Se asigna:** semana {s['n']} · **Se entrega:** semana {s['n'] + 1}\n\n{txt}\n\n"
    md += "## Rúbrica (3 pts)\n\n" + md_tabla(["Criterio", "Pts"], [["Contenido correcto y completo según la consigna", "1.2"],
                                                                    ["Aplicación al curso o al contexto dominicano (capturas, ejemplos)", "0.9"],
                                                                    ["Fuentes confiables citadas en APA 7", "0.6"],
                                                                    ["Redacción, ortografía y formato", "0.3"]])
    (idir / "README.md").write_text(md, encoding="utf-8")


def readme_curso(slides):
    md = f"# {C.CURSO['nombre']}\n\n**ITLA** · Facilitador: {C.CURSO['facilitador']} · {C.CURSO['duracion']}\n\n"
    md += f"Herramienta: {C.CURSO['herramienta']}. Base de ejemplo: {C.CURSO['base']}.\n\n"
    md += "Un solo curso de 14 semanas en dos niveles. El contenido sale de los programas de Power BI Básico, Intermedio y Avanzado de la carpeta Docencia y mantiene el mismo ritmo que el Taller de Power BI (Big Data) en las semanas 1 a 5.\n\n"
    md += "## Niveles\n\n" + md_tabla(["Nivel", "Nombre", "Semanas", "Enfoque"], C.NIVELES)
    md += "\n## Cronograma\n\n"
    filas = []
    for s in C.SEMANAS:
        ev = []
        if s.get("practica"): ev.append(f"Práctica ({s['practica'][1]} pts)")
        if s.get("investigacion"): ev.append(s["investigacion"][0].split("·")[0].strip())
        if s["n"] == 3: ev.append("Asigna Proyecto I")
        if s.get("proyecto") == "pi1": ev.append("**Proyecto Integrador I**")
        if s.get("proyecto") == "pi2_asignacion": ev.append("Asigna Proyecto II")
        if s.get("proyecto") == "pi2": ev.append("**Proyecto Integrador II**")
        if s["n"] == 11: ev.append("**2do parcial**")
        ev.append("Foro")
        filas.append([s["n"], C.NIVELES[s["nivel"] - 1][0], f"[{s['titulo']}](semana-{s['n']:02d}/)", C.TALLER.get(s["n"], "").replace("Taller · ", "") or "—", " · ".join(ev)])
    md += md_tabla(["Sem.", "Nivel", "Tema", "Taller Big Data", "Evaluación"], filas)
    md += "\n## Evaluación (distribución ITLA)\n\n" + md_tabla(["Componente", "Puntos", "Detalle"], C.EVALUACION) + f"\n**Total: {sum(e[1] for e in C.EVALUACION)} puntos.**\n"
    md += "\n## Estado del material\n\n" + md_tabla(["Semana", "Plan", "Presentación (.pptx)", "Canva", "Práctica", "Foro", "Preguntas"],
                                                     [[f"[semana-{s['n']:02d}](semana-{s['n']:02d}/)", "Listo", f"Lista ({slides[s['n']]} diap.)", CANVA.get(s['n'], "Pendiente"),
                                                       "Lista" if s.get("practica") else "Proyecto/parcial", "Listo", "Listas"] for s in C.SEMANAS])
    md += "\n## Recursos del curso\n\n"
    md += "- [Guía de instalación de Power BI Desktop](recursos/guia-instalacion-power-bi.md) (también en Word y PDF)\n"
    md += "- [Bienvenida y normas del curso](recursos/bienvenida-y-normas.md)\n"
    md += "- [Proyectos integradores](proyectos-integradores/) · [Investigaciones](investigaciones/README.md)\n"
    md += "- [Datos del curso](datos/README.md) (generados con `herramientas/generar_distribuidora_rd.py`)\n"
    md += "- Tema de colores para Power BI: [`recursos/tema-itla-analitica.json`](recursos/tema-itla-analitica.json)\n"
    md += "\n## Cómo se regenera\n\n```bash\ncd herramientas\npython generar_distribuidora_rd.py ../power-bi/datos\npython generar_curso_power_bi.py ../power-bi\n```\n\nEl contenido de todas las semanas vive en `herramientas/contenido_power_bi.py`: se corrige una vez y se regeneran presentaciones, planes y guías.\n"
    md += "\n## Evaluaciones\n\nEl examen práctico (2do parcial), sus claves y las respuestas de las preguntas no se publican aquí mientras el repositorio sea público (`REGLAS.md`, sección 9).\n"
    (OUT / "README.md").write_text(md, encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    slides = {}
    for sem in C.SEMANAS:
        assert sum(a[0] for a in sem["agenda"]) == 180, sem["n"]
        d = sem_dir(sem["n"]); d.mkdir(parents=True, exist_ok=True)
        slides[sem["n"]] = presentacion(sem, d / f"presentacion-semana-{sem['n']:02d}.pptx")
        escribir_semana(sem, slides[sem["n"]])
        plan_docx(sem)
        print(f"Semana {sem['n']:2d}: {slides[sem['n']]} diapositivas")
    proyectos_e_investigaciones()
    readme_curso(slides)
    print("Listo:", OUT)

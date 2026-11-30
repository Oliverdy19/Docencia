"""Renderiza fragmentos de código como captura de editor (tema oscuro, ventana de Windows) con su salida real.

Uso: python3 captura_codigo.py specs.json carpeta_salida

Cada spec:
  id, filename, code            obligatorios
  kind      "python" (defecto) | "sql" | "text"
  setup     código Python oculto que se ejecuta antes (solo kind=python)
  run       False para mostrar código sin ejecutar (p. ej. la conexión a SQL Server)
  cwd       carpeta donde se ejecuta
  lang      lexer de pygments para kind=text (powershell, batch...)
  max_out   máximo de líneas de salida / filas de la grilla
  width     ancho de la ventana en px (defecto 1000); font: tamaño de letra (defecto 19)

kind="sql": el T-SQL se ejecuta sobre la copia SQLite de TelcoRD (ver telcord_sql.py) y la salida
se dibuja como la grilla de Resultados de SQL Server Management Studio.
kind="python": si el código llama a plt.show(), el gráfico real se guarda y se muestra en la salida.
salidas.json guarda, por id: {"texto": ..., "grafico": ruta_png o null}.
"""
import json, sys, os, io, contextlib, html, pathlib, traceback, base64
from pygments import highlight
from pygments.lexers import PythonLexer, get_lexer_by_name
from pygments.formatters import HtmlFormatter
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
FONT = HERE / "node_modules/@fontsource/jetbrains-mono/files"  # npm i @fontsource/jetbrains-mono@5.0.20 en esta carpeta


def _fmt(v):
    if v is None:
        return "NULL"
    if isinstance(v, float):
        return f"{v:.2f}"
    return str(v)


def run_sql(spec, dest):
    from telcord_sql import conectar, tsql_filas
    con = conectar()
    columnas, crudas = tsql_filas(con, spec["code"])
    con.close()
    if columnas is None:
        return {"texto": "Los comandos se completaron correctamente.", "grid": None}
    filas = [[_fmt(v) for v in fila] for fila in crudas]
    total = len(filas)
    mx = spec.get("max_out", 10)
    visibles = filas[:mx]
    # texto plano para el plan en Word
    anchos = [max(len(str(c)), *(len(f[i]) for f in visibles)) if visibles else len(str(c)) for i, c in enumerate(columnas)]
    lineas = ["  ".join(str(c).ljust(anchos[i]) for i, c in enumerate(columnas))]
    lineas += ["  ".join(f[i].ljust(anchos[i]) for i in range(len(f))) for f in visibles]
    if total > mx:
        lineas.append(f"... ({total - mx} filas más)")
    lineas.append(f"({total} {'fila afectada' if total == 1 else 'filas afectadas'})")
    return {"texto": "\n".join(lineas), "grid": (list(columnas), visibles, total)}


def run_python(spec, dest):
    cwd = spec.get("cwd") or os.getcwd()
    old = os.getcwd()
    os.chdir(cwd)
    buf = io.StringIO()
    grafico = dest / f"{spec['id']}__grafico.png"
    g = {"__name__": "__main__"}
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    hubo_grafico = {"v": False}

    def _show(*a, **k):
        plt.gcf().savefig(grafico, dpi=160, bbox_inches="tight", facecolor="white")
        plt.close("all")
        hubo_grafico["v"] = True

    plt.show = _show
    try:
        with contextlib.redirect_stdout(buf):
            if spec.get("setup"):
                exec(spec["setup"], g)
            exec(spec["code"], g)
    except Exception:
        if not spec.get("expect_error"):
            os.chdir(old)
            raise RuntimeError(f"[{spec['id']}] el código falló:\n" + traceback.format_exc())
        buf.write(traceback.format_exc().strip().splitlines()[-1] + "\n")
    finally:
        os.chdir(old)
    out = buf.getvalue().rstrip("\n")
    mx = spec.get("max_out", 14)
    lines = out.splitlines()
    if len(lines) > mx:
        lines = lines[:mx] + ["..."]
    return {"texto": "\n".join(lines), "grafico": str(grafico) if hubo_grafico["v"] else None}


def page(spec, res):
    kind = spec.get("kind", "python")
    fmt = HtmlFormatter(style="one-dark", nowrap=True)
    if kind == "sql":
        lexer = get_lexer_by_name("tsql")
    elif spec.get("lang"):
        lexer = get_lexer_by_name(spec["lang"])
    else:
        lexer = PythonLexer()
    code_html = highlight(spec["code"].rstrip("\n"), lexer, fmt)
    n = len(spec["code"].rstrip("\n").splitlines())
    nums = "\n".join(str(i) for i in range(1, n + 1))
    css = fmt.get_style_defs(".code")
    font = spec.get("font", 19)
    out_block = ""
    if res is not None and kind == "sql" and res.get("grid"):
        cols, filas, total = res["grid"]
        th = "".join(f"<th>{html.escape(str(c))}</th>" for c in cols)
        trs = "".join("<tr><td class='rn'>" + str(i + 1) + "</td>" + "".join(f"<td>{html.escape(v)}</td>" for v in f) + "</tr>"
                      for i, f in enumerate(filas))
        mas = f"<div class='more'>… {total - len(filas)} filas más</div>" if total > len(filas) else ""
        out_block = f"""<div class="out"><div class="tabs"><span class="tab on">Resultados</span><span class="tab">Mensajes</span></div>
        <table class="grid"><thead><tr><th class='rn'></th>{th}</tr></thead><tbody>{trs}</tbody></table>{mas}
        <div class="status">({total} {'fila afectada' if total == 1 else 'filas afectadas'})</div></div>"""
    elif res is not None and kind == "sql":
        out_block = f"""<div class="out"><div class="tabs"><span class="tab on">Mensajes</span></div><pre>{html.escape(res['texto'])}</pre></div>"""
    elif res is not None:
        img = ""
        if res.get("grafico"):
            b64 = base64.b64encode(open(res["grafico"], "rb").read()).decode()
            img = f"<div class='chart'><img src='data:image/png;base64,{b64}'></div>"
        texto = f"<pre>{html.escape(res['texto'])}</pre>" if res["texto"] else ""
        out_block = f"""<div class="out"><div class="outlbl">▶ Salida</div>{texto}{img}</div>"""
    width = spec.get("width", 1000)
    if kind == "sql":
        titulo = f"{spec['filename']} - localhost.TelcoRD - SQL Server Management Studio"
        icono = "background:linear-gradient(135deg,#c8102e 50%,#f2a900 50%)"
    else:
        titulo = f"{spec['filename']} — Visual Studio Code"
        icono = "background:linear-gradient(135deg,#3776ab 50%,#ffd43b 50%)"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: JB; src: url('file://{FONT}/jetbrains-mono-latin-400-normal.woff2'); font-weight: 400; }}
@font-face {{ font-family: JB; src: url('file://{FONT}/jetbrains-mono-latin-700-normal.woff2'); font-weight: 700; }}
html,body {{ margin:0; background: transparent; }}
#w {{ display:inline-block; padding: 0; }}
.win {{ width:{width}px; background:#282c34; border-radius:8px; overflow:hidden; border:1px solid #3a3f4b;
        box-shadow: 0 10px 30px rgba(0,0,0,.25); font-family: JB, 'DejaVu Sans Mono', monospace; }}
.bar {{ height:40px; background:#21252b; display:flex; align-items:stretch; padding:0 0 0 14px; }}
.ico {{ align-self:center; width:18px; height:18px; border-radius:3px; {icono}; }}
.fname {{ align-self:center; margin-left:12px; color:#abb2bf; font-size:15px; font-family: Inter, sans-serif; }}
.sp {{ flex:1; }}
.ctl {{ width:52px; display:flex; align-items:center; justify-content:center; }}
.ctl svg {{ width:12px; height:12px; stroke:#c8ccd4; stroke-width:1.2; fill:none; }}
.body {{ display:flex; padding:18px 22px 20px 0; }}
.nums {{ color:#4b5263; text-align:right; padding:0 16px 0 18px; user-select:none; }}
pre {{ margin:0; font-size:{font}px; line-height:1.55; white-space:pre; }}
.code pre {{ color:#abb2bf; }}
{css}
.code {{ background: transparent !important; }}
.out {{ background:#1b1f25; border-top:1px solid #3a3f4b; padding:12px 22px 16px 22px; }}
.outlbl {{ color:#98c379; font-size:14px; font-family: Inter, sans-serif; font-weight:600; margin-bottom:6px; letter-spacing:.5px; }}
.out pre {{ color:#e5e5e5; font-size:{font - 1}px; }}
.chart {{ background:#fff; border-radius:6px; padding:8px; margin-top:8px; text-align:center; }}
.chart img {{ max-width:100%; }}
.tabs {{ display:flex; gap:4px; margin-bottom:8px; font-family: Inter, sans-serif; font-size:14px; }}
.tab {{ color:#8b929e; padding:4px 12px; border-radius:4px 4px 0 0; }}
.tab.on {{ color:#e5e5e5; background:#2c313a; border-bottom:2px solid #f2a900; }}
.grid {{ border-collapse:collapse; font-size:{font - 2}px; color:#e5e5e5; }}
.grid th {{ background:#2c313a; color:#c8ccd4; font-weight:700; text-align:left; padding:6px 14px; border:1px solid #3a3f4b; }}
.grid td {{ padding:5px 14px; border:1px solid #3a3f4b; white-space:nowrap; }}
.grid td.rn, .grid th.rn {{ color:#6b7280; text-align:right; padding:5px 8px; background:#21252b; }}
.more {{ color:#8b929e; font-size:14px; font-family: Inter, sans-serif; margin-top:6px; }}
.status {{ color:#98c379; font-size:14px; font-family: Inter, sans-serif; margin-top:8px; }}
</style></head><body><div id="w"><div class="win">
<div class="bar"><span class="ico"></span><span class="fname">{html.escape(titulo)}</span><span class="sp"></span><span class="ctl"><svg viewBox="0 0 12 12"><path d="M1 6.5h10"/></svg></span><span class="ctl"><svg viewBox="0 0 12 12"><rect x="1.5" y="1.5" width="9" height="9"/></svg></span><span class="ctl"><svg viewBox="0 0 12 12"><path d="M1.5 1.5l9 9M10.5 1.5l-9 9"/></svg></span></div>
<div class="body"><pre class="nums">{nums}</pre><div class="code"><pre>{code_html}</pre></div></div>{out_block}
</div></div></body></html>"""


def main():
    specs = json.load(open(sys.argv[1]))
    dest = pathlib.Path(sys.argv[2]).resolve()
    dest.mkdir(parents=True, exist_ok=True)
    results = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=2, viewport={"width": 1600, "height": 1000})
        for s in specs:
            kind = s.get("kind", "python")
            if not s.get("run", True) or kind == "text":
                res = None
            elif kind == "sql":
                res = run_sql(s, dest)
            else:
                res = run_python(s, dest)
            results[s["id"]] = {"texto": res["texto"], "grafico": res.get("grafico")} if res else None
            tmp = dest / f"_{s['id']}.html"
            tmp.write_text(page(s, res), encoding="utf-8")
            pg.goto("file://" + str(tmp))
            pg.wait_for_timeout(200)
            pg.locator(".win").screenshot(path=str(dest / f"{s['id']}.png"), omit_background=True)
            tmp.unlink()
            print("ok", s["id"])
        b.close()
    json.dump(results, open(dest / "salidas.json", "w"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()

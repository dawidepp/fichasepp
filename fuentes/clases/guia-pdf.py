# Guía del profesor en PDF a partir de la pestaña del doc exportada en Markdown (guía única: presencial + notas online)
# Uso: python3 guia-pdf.py <N> "<título>" guia.md  -> guia.html ; luego: node render-pdf.js guia.html "Clase N - Guía del profesor.pdf"
import sys, re, markdown, html
n, titulo, *mds = sys.argv[1:]
css = """
@page{size:A4;margin:14mm 15mm 16mm}
:root{--red:#b04742;--gold:#dea538;--gold-soft:#fcf5e6;--ink:#1f2328;--muted:#5d6470;--line:#e3e0da;--teal:#2f7178;--teal-soft:#e8f3f4}
*{box-sizing:border-box}
body{font-family:"DejaVu Sans",Arial,sans-serif;font-size:10pt;line-height:1.45;color:var(--ink);margin:0}
.hero{background:var(--red);color:#fff;border-radius:14px;padding:16px 20px 14px;position:relative;overflow:hidden;margin-bottom:8px}
.hero:after{content:"";position:absolute;right:-30px;top:-30px;width:150px;height:150px;border-radius:50%;background:var(--gold);opacity:.9}
.kicker{font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase;opacity:.9;position:relative;z-index:1}
.hero h1{font-size:21pt;margin:4px 0 4px;position:relative;z-index:1}
.hero p{margin:0;position:relative;z-index:1;font-size:9.5pt}
.part{break-before:page;page-break-before:always}
.part:first-of-type{break-before:auto;page-break-before:auto}
.part>h1{font-size:15pt;color:var(--red);border-bottom:3px solid var(--gold);padding-bottom:4px;margin:14px 0 8px}
h2{font-size:12.5pt;color:var(--red);margin:16px 0 5px;break-after:avoid;page-break-after:avoid}
p{margin:5px 0}
ul,ol{margin:4px 0 6px;padding-left:20px}
li{margin:3px 0}
a{color:var(--teal);font-weight:bold}
blockquote{margin:6px 0;padding:6px 10px;background:var(--gold-soft);border-left:4px solid var(--gold);border-radius:6px}
table{border-collapse:separate;border-spacing:0;width:100%;margin:8px 0;font-size:9pt;border:1px solid var(--line);border-radius:10px;}
tr{break-inside:avoid;page-break-inside:avoid}
th,td{padding:4px 7px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
tr:last-child td{border-bottom:none}
table.plan td:first-child{white-space:nowrap}
table.plan td:nth-child(2){width:17%;font-weight:bold;color:var(--red)}
table.plan td:nth-child(4){width:22%;background:var(--teal-soft) !important}
th{background:var(--red);color:#fff}
tr:nth-child(even) td{background:#faf8f5}
"""
partes = []
for f in mds:
    t = open(f, encoding='utf-8').read()
    body = markdown.markdown(t, extensions=['tables', 'sane_lists'])
    # la tabla del plan (cabecera «Min.») lleva su estilo propio
    body = re.sub(r'<table>(\s*<thead>\s*<tr>\s*<th>Min\.</th>)', r'<table class="plan">\1', body)
    # «Enlaces de la clase» en recuadro
    body = re.sub(r'(<h2>Enlaces de la clase</h2>\s*<ul>.*?</ul>)', r'<blockquote>\1</blockquote>', body, flags=re.S)
    partes.append(f'<section class="part">{body}</section>')
doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Clase {n} · Guía del profesor</title><style>{css}</style></head><body>
<div class="hero"><div class="kicker">Español para polacos · Clase {n} · Solo para el profesor</div><h1>{html.escape(titulo)}</h1><p>Guía del profesor: clase presencial y online</p></div>
{''.join(partes)}</body></html>"""
open('guia.html', 'w', encoding='utf-8').write(doc)
print('guia.html')

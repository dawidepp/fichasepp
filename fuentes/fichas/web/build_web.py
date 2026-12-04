# Convierte la app de cada alumno (../alumnos/<id>.html) en una app web instalable (PWA)
# Salida: <raíz del repositorio>/<id>/ con index.html, manifest, service worker, iconos y audios.
# Uso (desde la raíz del repo): python3 fuentes/fichas/alumnos/build.py && python3 fuentes/fichas/web/build_web.py, luego commit y push
import json, os, shutil, sys, time
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
fichas = os.path.join(here, '..')
cfg = json.load(open(os.path.join(fichas, 'alumnos', 'alumnos.json'), encoding='utf-8'))
site = os.path.abspath(os.path.join(here, '..', '..', '..'))   # raíz del repo: .../fichasepp/<id>/
ver = time.strftime('%Y%m%d%H%M%S')
BG, RED, SUN = '#fffaf2', '#c8102e', '#f1bf00'

def icon(size, path, maskable=False):
    im = Image.new('RGB', (size, size), RED)
    d = ImageDraw.Draw(im)
    s = size / 512
    pad = 96 * s if maskable else 64 * s          # zona segura para iconos "maskable"
    # ficha blanca con franja rojo-amarillo-rojo, como en la app
    x0, y0, x1, y1 = pad, pad + 30 * s, size - pad, size - pad - 30 * s
    d.rounded_rectangle([x0, y0, x1, y1], radius=40 * s, fill='#ffffff')
    h = 26 * s
    d.rectangle([x0 + 20 * s, y0, x1 - 20 * s, y0 + h], fill=RED)
    d.rectangle([x0 + 20 * s, y0 + h / 3, x1 - 20 * s, y0 + 2 * h / 3], fill=SUN)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int((200 if maskable else 230) * s))
    t = 'ñ'
    bb = d.textbbox((0, 0), t, font=f)
    cx, cy = (x0 + x1) / 2, (y0 + h + y1) / 2
    d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), t, font=f, fill='#1d1512')
    im.save(path)

for sid, c in cfg.items():
    carpeta = c.get('carpeta', sid)   # carpeta (y enlace) en GitHub Pages: .../fichasepp/<carpeta>/
    src = open(os.path.join(fichas, 'alumnos', sid + '.html'), encoding='utf-8').read()
    if carpeta in ('fuentes', '.git') or carpeta.startswith('clase'):
        sys.exit(f'{sid}: carpeta reservada: {carpeta}')
    out = os.path.join(site, carpeta)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    head = ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<link rel="manifest" href="manifest.webmanifest">\n'
            f'<meta name="theme-color" content="{BG}" media="(prefers-color-scheme: light)">\n'
            '<meta name="theme-color" content="#1b1412" media="(prefers-color-scheme: dark)">\n'
            '<link rel="apple-touch-icon" href="icon-180.png">\n'
            '<link rel="icon" href="icon-192.png">\n'
            '<meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<meta name="mobile-web-app-capable" content="yes">\n'
            '<meta name="apple-mobile-web-app-title" content="Fichas">\n'
            '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n')
    body = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    # progreso guardado aparte para cada alumno: todas las apps comparten dirección (dawidepp.github.io)
    assert body.count('const KEY="fichas-es-v1";') == 1
    body = body.replace('const KEY="fichas-es-v1";', f'const KEY="fichas-es-v1-{sid}";')
    a = body.index('<div class="app">')
    page = head + body[:a] + '</head>\n<body>\n' + body[a:]
    page += ('\n<script>if("serviceWorker" in navigator){addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))}\n'
             'try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}</script>\n'
             '</body>\n</html>\n')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    # audios de las clases del alumno
    files = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png']
    for cid in c['clases']:
        d = f'c{cid}'
        srcd = os.path.join(fichas, d)
        if os.path.isdir(srcd):
            os.makedirs(os.path.join(out, d), exist_ok=True)
            for fn in sorted(os.listdir(srcd)):
                if fn[0] in 'pe' and fn[1:3].isdigit() and fn.endswith('.mp3'):
                    shutil.copy(os.path.join(srcd, fn), os.path.join(out, d, fn))
                    files.append(f'{d}/{fn}')
    man = {"name": "Fichas de español para polacos", "short_name": "Fichas", "lang": "es", "start_url": "./", "scope": "./",
           "display": "standalone", "background_color": BG, "theme_color": BG,
           "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    json.dump(man, open(os.path.join(out, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    icon(180, os.path.join(out, 'icon-180.png')); icon(192, os.path.join(out, 'icon-192.png'))
    icon(512, os.path.join(out, 'icon-512.png')); icon(512, os.path.join(out, 'icon-maskable-512.png'), True)
    # service worker: guarda la app y los audios para usarla sin internet; la página se actualiza sola cuando hay versión nueva
    sw = f'''const V="fichas-{sid}-{ver}";
const FILES={json.dumps(files)};
self.addEventListener("install",e=>{{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)))}});
self.addEventListener("activate",e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener("fetch",e=>{{
  const r=e.request;if(r.method!=="GET")return;
  if(r.mode==="navigate"){{e.respondWith(fetch(r).then(res=>{{const cp=res.clone();caches.open(V).then(c=>c.put("index.html",cp));return res}}).catch(()=>caches.match("index.html")));return}}
  e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{{if(res.ok&&(r.url.startsWith(self.location.origin)||r.url.includes("fonts.g"))){{const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}}return res}})))
}});
'''
    open(os.path.join(out, 'sw.js'), 'w', encoding='utf-8').write(sw)
    print(sid, '->', out, len(files), 'archivos en caché')

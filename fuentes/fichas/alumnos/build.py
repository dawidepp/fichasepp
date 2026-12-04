# Genera la app de fichas de cada alumno a partir de la plantilla ../fichas.html
# alumnos.json: {"id": {"nombre": "...", "clases": [1, 2], "objetivo": 1, "lista": "lista" | "listo", "extra": {"1": [["es","pl","wymowa","ejemplo"], ...]}}}
# objetivo = parte de las palabras de la última clase que tiene que reconocer (ES → PL); 1 = todas (kopa, 2026-12-03)
# Enlace general para todos (kopa, 2026-12-03): {"todos": {"general": true, "clases": [1, 2], "claves": {"2": "clave"}, "carpeta": "app"}}
#   sin nombre (la app lo pide la primera vez); la clase 1 abierta y las demás con su clave
# Uso: python3 build.py   -> escribe <id>.html junto a este archivo
import json, re, os, sys
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, '..', 'fichas.html'), encoding='utf-8').read()
cfg = json.load(open(os.path.join(here, 'alumnos.json'), encoding='utf-8'))
a = tpl.index('const CLASES=['); b = tpl.index(']}];', a) + 4
clases_src = tpl[a:b]
# separar cada clase {id:N,...]}
spans = [m for m in re.finditer(r'\{id:(\d+),.*?\]\}', clases_src, re.S)]
for sid, c in cfg.items():
    gen = c.get('general', False)
    name = c.get('nombre', '')
    out = []
    for m in spans:
        cid = int(m.group(1))
        if cid not in c['clases']:
            continue
        blk = m.group(0)
        blk = re.sub(r'audios:\[.*?\],audioPalabras', 'audios:[],audioPalabras', blk, flags=re.S)
        extra = c.get('extra', {}).get(str(cid), [])
        if extra:
            add = ''.join(',\n' + json.dumps(w, ensure_ascii=False) for w in extra)
            blk = blk[:-2] + add + '\n]}'
        out.append(blk)
    if not out:
        sys.exit(f'{sid}: ninguna clase')
    s = tpl[:a] + 'const CLASES=[' + ',\n'.join(out) + '];' + tpl[b:]
    # título general (kopa, 2026-12-03): el nombre del alumno solo va en el resumen de WhatsApp
    s = s.replace('<title>Fichas de español</title>', '<title>Fichas de español para polacos</title>', 1)
    s = s.replace('<h1>Fichas de <span>español</span></h1>', '<h1>Fichas de <span>español</span> para&nbsp;polacos</h1>', 1)
    if gen:
        claves = {str(k): v for k, v in c.get('claves', {}).items()}
        falta = [m.group(1) for m in spans if int(m.group(1)) in c['clases'] and int(m.group(1)) != c['clases'][0] and m.group(1) not in claves]
        if falta:
            sys.exit(f'{sid}: faltan claves para las clases {falta}')
        assert s.count('const GENERAL=false, CLAVES={};') == 1
        s = s.replace('const GENERAL=false, CLAVES={};', 'const GENERAL=true, CLAVES=' + json.dumps(claves, ensure_ascii=False) + ';', 1)
    else:
        s = s.replace('try{store=JSON.parse(localStorage.getItem(KEY)||"{}")||{}}catch(e){store={}}',
                  'try{store=JSON.parse(localStorage.getItem(KEY)||"{}")||{}}catch(e){store={}}\nif(!store.name)store.name=' + json.dumps(name, ensure_ascii=False) + ';', 1)
    # el alumno no escribe su nombre: ya va puesto
    s = s.replace('        <label class="note" for="alumno">Tu nombre</label>\n        <input id="alumno" autocomplete="given-name" placeholder="' + name + '">\n', '', 1)
    assert 'id="alumno"' not in s
    obj, lista = c.get('objetivo', 1), c.get('lista', 'listo')
    assert s.count('const OBJ=1, LISTA="listo";') == 1
    s = s.replace('const OBJ=1, LISTA="listo";', f'const OBJ={obj}, LISTA={json.dumps(lista, ensure_ascii=False)};', 1)
    assert '<title>Fichas de español para polacos</title>' in s and '</span> para&nbsp;polacos</h1>' in s and (gen or 'if(!store.name)' in s)
    open(os.path.join(here, sid + '.html'), 'w', encoding='utf-8').write(s)
    print(sid, '->', [int(m.group(1)) for m in spans if int(m.group(1)) in c['clases']])

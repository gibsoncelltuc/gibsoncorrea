"""PESQUISA HISTORICA OBRIGATORIA (ordem do Gibson 29/11): antes de qualquer cenario, cada video tem pesquisa com FONTES sobre
geografia, cenarios, ambientacao, vestimentas, objetos, veiculos, animais e utensilios da epoca.
uso: python3 pesquisa_historica.py <id>
Le videos/<id>/beats.json -> "pesquisa": {"wiki": ["Pig War (1859)", ...], "imagens": ["San Juan Island 1859 camp", ...]}
Baixa (Wikipedia em ingles + Wikimedia Commons, dominio publico):
  referencias/<id>/fontes/<n>_<artigo>.txt   texto integral de cada artigo com a URL
  referencias/<id>/prints/*.jpg + moodboard.jpg
  referencias/<id>/folha4_pesquisa.md       (cria o modelo se nao existir: 8 secoes que o produtor PREENCHE com fatos + [fonte n])
Depois de preencher a folha 4, `python3 verificar_pesquisa.py <id>` trava o render se faltar algo."""
import json, os, re, sys, subprocess, time, urllib.parse, hashlib, unicodedata
nz_ = lambda t: unicodedata.normalize('NFKD', str(t).lower()).encode('ascii', 'ignore').decode()
from PIL import Image, ImageDraw
ID = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(f'videos/{ID}/beats.json', encoding='utf-8')); PQ = B.get('pesquisa') or {}
D = f'referencias/{ID}'; os.makedirs(f'{D}/fontes', exist_ok=True); os.makedirs(f'{D}/prints', exist_ok=True)
UA = 'ferramenta-shorts/1.0 (educational history research; low volume)'
def get(url, out=None):   # respeita o limite da Wikimedia: espera e tenta de novo quando ela pede calma
    for espera in (3, 15, 40, 90):
        time.sleep(espera); a = ['curl', '-s', '-L', '-m', '30', '-A', UA] + (['-o', out] if out else []) + [url]
        r = subprocess.run(a, capture_output=True)
        if out:
            if os.path.exists(out) and os.path.getsize(out) > 2000 and open(out, 'rb').read(3) in (b'\xff\xd8\xff', b'\x89PN'): return True
            if os.path.exists(out): os.remove(out)
            continue
        if r.stdout and b'too many requests' not in r.stdout[:300].lower(): return r.stdout
    return b'' if not out else False
fontes = []
for i, art in enumerate(PQ.get('wiki', []), 1):
    u = 'https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'prop': 'extracts', 'explaintext': 1, 'redirects': 1, 'titles': art, 'format': 'json'})
    try: pg = list(json.loads(get(u))['query']['pages'].values())[0]; txt = pg.get('extract', '')
    except Exception: txt = ''
    url = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(art.replace(' ', '_'))
    fn = f'{D}/fontes/{i:02d}_' + re.sub(r'[^A-Za-z0-9]+', '_', art)[:40] + '.txt'
    chaves = [nz_(c) for c in PQ.get('chaves', [])] or [nz_(w) for w in re.findall(r'\w{5,}', B.get('title', ''))]
    if len(txt) > 300 and chaves and not any(c in nz_(txt) for c in chaves):   # 29/11: homonimo (o "American Camp" de Bangladesh) nao vira fonte
        print(f'[{i}] {art}: DESCARTADO (nao cita {chaves[:4]})'); continue
    if len(txt) > 300: open(fn, 'w').write(f'FONTE [{i}]: {url}\n\n{txt}'); fontes.append((i, art, url, len(txt))); print(f'[{i}] {art}: {len(txt)} caracteres')
    else: print(f'[{i}] {art}: NAO ENCONTRADO')
def commons(q, n=3):
    u = 'https://commons.wikimedia.org/w/index.php?' + urllib.parse.urlencode({'search': q, 'title': 'Special:MediaSearch', 'type': 'image'})
    h = (get(u) or b'').decode('utf-8', 'ignore'); res = []
    for m in re.finditer(r'"title":"(File:[^"]+?\.(?:jpe?g|png))"', h, re.I):
        nm = m.group(1).replace('File:', '').replace(' ', '_')
        try: nm = json.loads('"' + nm + '"')
        except Exception: pass
        if nm in [r[0] for r in res]: continue
        hx = hashlib.md5(nm.encode()).hexdigest(); q_ = urllib.parse.quote(nm)
        res.append((nm, f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{q_}/500px-{q_}', 'https://commons.wikimedia.org/wiki/File:' + q_))
        if len(res) >= n: break
    return res
imgs = []
for q in PQ.get('imagens', []):
    RUINS = [l.strip().lower() for l in open(f'{D}/prints_ruins.txt')] if os.path.exists(f'{D}/prints_ruins.txt') else []
    for nm, th, pag in commons(q, 5):
        if any(r and r in nm.lower() for r in RUINS): continue
        out = f'{D}/prints/' + re.sub(r'[^A-Za-z0-9._-]+', '_', nm)[:60] + ('.jpg' if not nm.lower().endswith(('.jpg', '.jpeg')) else '')
        if get(th, out):
            try: Image.open(out).verify(); imgs.append((q, nm, out, pag))
            except Exception: os.remove(out)
    print(f'imagens "{q}": {sum(1 for x in imgs if x[0] == q)}')
if imgs:   # moodboard 4 colunas com legenda
    W = 4; cell = 300; rows = (len(imgs) + W - 1) // W; mb = Image.new('RGB', (W * cell, rows * (cell + 40)), 'white'); d = ImageDraw.Draw(mb)
    for k, (q, nm, out, pag) in enumerate(imgs):
        im = Image.open(out).convert('RGB'); im.thumbnail((cell, cell)); x, y = (k % W) * cell, (k // W) * (cell + 40); mb.paste(im, (x, y)); d.text((x + 4, y + cell + 4), q[:44], fill='black'); d.text((x + 4, y + cell + 20), nm[:44], fill='gray')
    mb.save(f'{D}/moodboard.jpg', quality=85)
json.dump({'fontes': [dict(n=n, artigo=a, url=u, caracteres=c) for n, a, u, c in fontes], 'imagens': [dict(busca=q, arquivo=o, pagina=p) for q, n, o, p in imgs]}, open(f'{D}/pesquisa.json', 'w'), ensure_ascii=False, indent=1)
F4 = f'{D}/folha4_pesquisa.md'
if not os.path.exists(F4):
    S = ['Geografia', 'Cenarios', 'Ambientacao', 'Vestimentas', 'Objetos da epoca', 'Veiculos da epoca', 'Animais', 'Utensilios']
    open(F4, 'w').write(f'# Folha 4 - Pesquisa historica: {B.get("title", ID)}\n\nFontes:\n' + ''.join(f'- [{n}] {a}: {u}\n' for n, a, u, c in fontes) + ''.join(f'- [img] {p}\n' for q, n, o, p in imgs[:12]) +
                 '\nCada item: fato + [n] da fonte + como vira cena/modelo. Secao sem item trava o render (verificar_pesquisa.py).\n\n' + ''.join(f'## {s}\n- \n\n' for s in S) + '## Cenarios exclusivos deste video (nenhum reaproveitado)\n- \n')
print(f'{len(fontes)} fontes, {len(imgs)} imagens -> {D}/ (preencha {F4})')

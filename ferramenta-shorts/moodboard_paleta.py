"""moodboard_paleta.py <id> -- (29/11) quando a Wikimedia recusa as imagens (politica de robos), monta referencias/<id>/pesquisa.json com as
fontes de texto ja baixadas e um moodboard.jpg com as fotos que existirem em prints/ + a PALETA hex da secao Ambientacao da folha 4."""
import json, glob, os, re, sys
from PIL import Image, ImageDraw
ID = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__))); D = f'referencias/{ID}'
fontes = []
for f in sorted(glob.glob(f'{D}/fontes/*.txt')):
    t = open(f, encoding='utf-8').read(); n = int(os.path.basename(f)[:2]); url = t.split('\n')[0].split(': ', 1)[-1]
    fontes.append(dict(n=n, artigo=os.path.basename(f)[3:-4].replace('_', ' '), url=url, caracteres=len(t)))
imgs = [dict(busca='(baixada)', arquivo=p, pagina='https://commons.wikimedia.org/wiki/File:' + os.path.basename(p)) for p in sorted(glob.glob(f'{D}/prints/*.jpg'))]
json.dump({'fontes': fontes, 'imagens': imgs, 'obs': 'imagens: politica de robos da Wikimedia recusou o download; paleta tirada das fontes de texto'}, open(f'{D}/pesquisa.json', 'w'), ensure_ascii=False, indent=1)
f4 = open(f'{D}/folha4_pesquisa.md', encoding='utf-8').read(); amb = f4.split('## Ambientacao')[1].split('\n## ')[0] if '## Ambientacao' in f4 else f4
pal = re.findall(r'([^,:;]{0,28}?)\s*(#[0-9a-fA-F]{6})', amb)
W = 1200; mb = Image.new('RGB', (W, 760), 'white'); d = ImageDraw.Draw(mb); x = 20
for p in imgs[:2]: im = Image.open(p['arquivo']).convert('RGB'); im.thumbnail((560, 700)); mb.paste(im, (x - 20, 0)); x += im.width + 10
cols = max(1, (W - x) // 150)
for i, (nome, h) in enumerate(pal[:24]):
    cx, cy = x + (i % cols) * 150, 20 + (i // cols) * 175; d.rectangle([cx, cy, cx + 130, cy + 120], fill=h); d.text((cx, cy + 124), h, fill='black'); d.text((cx, cy + 138), nome.strip()[-24:], fill='gray')
mb.save(f'{D}/moodboard.jpg', quality=88); print(f'{len(fontes)} fontes, {len(imgs)} fotos, {len(pal)} cores -> {D}/moodboard.jpg')

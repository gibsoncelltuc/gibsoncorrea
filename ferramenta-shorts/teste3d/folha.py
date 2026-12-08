"""folha de contato: python3 folha.py <pasta> <saida.jpg> (imagens still_*.jpg, rotulo = cena)"""
import sys, os, re
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
fs = sorted(f for f in os.listdir(d) if f.startswith('still_'))
im0 = Image.open(os.path.join(d, fs[0])); w, h = im0.size; s = 180 / w; W, H = int(w * s), int(h * s)
cols = 11; rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (cols * W, rows * (H + 18)), 'white'); dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(os.path.join(d, f)).resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 18)
    sheet.paste(im, (x, y + 18)); dr.text((x + 4, y + 3), 'b%d  f%s' % (i, re.findall(r'\d+', f)[0]), fill='black')
sheet.save(out, quality=88); print(out, sheet.size)

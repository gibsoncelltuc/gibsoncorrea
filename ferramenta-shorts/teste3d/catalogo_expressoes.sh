#!/bin/bash
# CATALOGO OFICIAL DE EXPRESSOES: folha rotulada (16 emocoes) de cada personagem em catalogo_expressoes/<CH>.jpg
cd "$(dirname "$0")"; mkdir -p catalogo_expressoes
for CH in ${@:-VT AV RF PT}; do
  O=/tmp/claude-0/cat_$CH; rm -rf $O; NOACTS=1 CH=$CH bash face_sheet.sh $O > /dev/null || exit 1
  python3 - "$O" "catalogo_expressoes/$CH.jpg" "$CH" <<'PY'
import sys, glob
from PIL import Image, ImageDraw, ImageFont
o, out, ch = sys.argv[1:]
N = ['neutro', 'feliz', 'riso', 'triste', 'raiva', 'espanto', 'medo', 'preocupado', 'determinado', 'esforco (dentes)', 'convencido', 'dor', 'forca', 'gentil', 'orgulho', 'serio']
K = ['neutral', 'happy', 'laugh', 'sad', 'angry', 'shocked', 'scared', 'worried', 'determined', 'grit', 'smug', 'pain', 'strain', 'kind', 'proud', 'serious']
fs = sorted(glob.glob(o + '/f_*.jpg')); W = 400
try: ft = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception: ft = ImageFont.load_default()
im = Image.new('RGB', (4 * W, 4 * (W + 34)), 'white'); d = ImageDraw.Draw(im)
for i, f in enumerate(fs[:16]):
    x, y = (i % 4) * W, (i // 4) * (W + 34); im.paste(Image.open(f), (x, y + 34))
    d.text((x + 10, y + 5), '%s  [%s]' % (N[i], K[i]), fill='black', font=ft)
im.save(out, quality=90); print(out)
PY
done

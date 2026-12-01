# Artes dos canais (01/12): perfil 800x800 (YouTube, TikTok e Instagram) e banner do YouTube 2560x1440 (area segura 1546x423 no centro).
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
S = sys.argv[1]; O = sys.argv[2]
F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', s)
G = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', s)
def txt(d, xy, t, f, fill, stroke=0, sc=(0, 0, 0), anchor='mm'):
    d.text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)
def perfil(src, box, bg, t, tcol, nome, badge=None):
    im = Image.new('RGB', (800, 800), bg); d = ImageDraw.Draw(im)
    for r in range(400, 0, -8): d.ellipse((400 - r, 330 - r, 400 + r, 330 + r), fill=tuple(min(255, int(c * (1.0 + 0.5 * (1 - r / 400)))) for c in bg))
    face = Image.open(f'{S}/{src}').crop(box).resize((560, 560), Image.LANCZOS)
    m = Image.new('L', (560, 560), 0); ImageDraw.Draw(m).ellipse((0, 0, 560, 560), fill=255); m = m.filter(ImageFilter.GaussianBlur(3))
    ring = Image.new('RGB', (580, 580), tcol); im.paste(ring, (110, 30), Image.new('L', (580, 580), 0).copy() if False else _circ(580))
    im.paste(face, (120, 40), m)
    d = ImageDraw.Draw(im); d.rounded_rectangle((150, 560, 650, 690), 30, fill=(15, 15, 18))
    txt(d, (400, 625), t, F(96 if len(t) <= 8 else 80), tcol)
    if badge: d.ellipse((560, 70, 700, 210), fill=tcol, outline=(15, 15, 18), width=8); txt(d, (630, 142), badge, F(110), (15, 15, 18))
    im.save(f'{O}/perfil_{nome}.png'); im.convert('RGB').save(f'{O}/perfil_{nome}.jpg', quality=95)
def _circ(n):
    m = Image.new('L', (n, n), 0); ImageDraw.Draw(m).ellipse((0, 0, n, n), fill=255); return m
def tile(f, box, n, col):
    a = Image.open(f'{S}/{f}').crop(box).resize((n, n), Image.LANCZOS)
    t = Image.new('RGB', (n + 16, n + 16), col); t.paste(a, (8, 8)); return t
def banner(frames, tiles, bg, t1, t2, tcol, nome):
    W, H = 2560, 1440; im = Image.new('RGB', (W, H), bg); n = len(frames); pw = W // n
    for i, f in enumerate(frames):   # fundo: os cenarios dos episodios, escurecidos (aparece inteiro no computador e na TV)
        a = Image.open(f'{S}/{f}'); s = H / a.height; a = a.resize((int(a.width * s), H), Image.LANCZOS)
        x0 = (a.width - pw) // 2; im.paste(a.crop((x0, 0, x0 + pw, H)), (i * pw, 0))
    im = Image.blend(im, Image.new('RGB', (W, H), bg), 0.55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 500, W, 940), fill=tuple(max(0, c - 10) for c in bg)); d.rectangle((0, 500, W, 508), fill=tcol); d.rectangle((0, 932, W, 940), fill=tcol)
    T = 350   # area segura do celular: 1546 x 423 no centro -> personagens dos dois lados do titulo
    for k, (f, box) in enumerate(tiles):
        x = [508, 1680][k]; im.paste(tile(f, box, T, tcol), (x, 537))
    d = ImageDraw.Draw(im)
    txt(d, (W // 2, 690), t1, F(124), tcol, 5, (0, 0, 0)); txt(d, (W // 2, 820), t2, G(40), (245, 242, 232))
    im.save(f'{O}/banner_{nome}.jpg', quality=95)
perfil('wif_moon_0.jpg', (20, 760, 420, 1160), (28, 36, 92), 'WHAT IF', (255, 206, 46), 'whatif', badge='?')
perfil('ww1en_3.jpg', (560, 560, 1060, 1060), (92, 30, 26), 'WAR MAP', (240, 196, 80), 'warmap')
banner(['wif_titanic_0.jpg', 'wif_moon_0.jpg', 'wif_hole_0.jpg', 'wif_humans_1.jpg'], [('wif_moon_0.jpg', (20, 760, 420, 1160)), ('wif_titanic_0.jpg', (90, 150, 990, 1050))], (20, 24, 60), 'WHAT IF...?', 'Mind-blowing questions in 60 seconds', (255, 206, 46), 'whatif')
banner(['ww1en_3.jpg', 'ww1en_2.jpg', 'ruaen_0.jpg', 'euairan_1.jpg'], [('ww1en_3.jpg', (560, 560, 1060, 1060)), ('ruaen_1.jpg', (190, 650, 890, 1350))], (40, 20, 16), 'WAR MAP', 'Wars in 60 Seconds · History made simple', (240, 196, 80), 'warmap')
print('ok')

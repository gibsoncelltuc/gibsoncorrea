# Artes v2 (01/12, pedido do Gibson: "imagens fortes, que instiguem um sentimento"): estilo thumbnail -- rosto em choque em close,
# fogo/explosao, raios de fundo, cores saturadas, vinheta, texto gigante com contorno e brilho, faixa vermelha de impacto.
import sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
S, O = sys.argv[1], sys.argv[2]
F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', s)
def pop(im, sat=1.45, con=1.18):
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(con)
def rays(W, H, cx, cy, c1, c2, n=28):
    im = Image.new('RGB', (W, H), c2); d = ImageDraw.Draw(im); R = max(W, H) * 1.5
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.5) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c1)
    return im
def vignette(im, k=0.75):
    W, H = im.size; m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((-W * 0.15, -H * 0.15, W * 1.15, H * 1.15), fill=255); m = m.filter(ImageFilter.GaussianBlur(min(W, H) * 0.18))
    return Image.composite(im, Image.blend(im, Image.new('RGB', (W, H), (0, 0, 0)), k), m)
def glowtext(im, xy, t, size, fill, stroke, glow, anchor='mm'):
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, t, font=F(size), fill=glow, anchor=anchor, stroke_width=stroke + 14, stroke_fill=glow)
    g = g.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(g)
    ImageDraw.Draw(im).text(xy, t, font=F(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))
def circ(n):
    m = Image.new('L', (n, n), 0); ImageDraw.Draw(m).ellipse((0, 0, n, n), fill=255); return m
def perfil(src, box, c1, c2, name, label, lcol, badge=None, bcol=(225, 30, 40)):
    im = rays(800, 800, 400, 360, c1, c2).convert('RGBA')
    face = pop(Image.open(f'{S}/{src}').crop(box).resize((600, 600), Image.LANCZOS), 1.5, 1.2)
    ring = Image.new('RGBA', (628, 628), (255, 255, 255, 255)); im.paste(ring, (86, 28), circ(628))
    im.paste(face, (100, 42), circ(600))
    d = ImageDraw.Draw(im)
    if badge: d.ellipse((560, 40, 750, 230), fill=bcol, outline=(255, 255, 255), width=12); d.text((655, 140), badge, font=F(150), fill=(255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0))
    d.rounded_rectangle((110, 590, 690, 730), 26, fill=(0, 0, 0)); d.rounded_rectangle((118, 598, 682, 722), 20, fill=bcol)
    d.text((400, 662), label, font=F(104), fill=lcol, anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0))
    im = vignette(im.convert('RGB'), 0.35); im.save(f'{O}/perfil_{name}.png'); im.save(f'{O}/perfil_{name}.jpg', quality=95)
def tile(src, box, n, rot, border=(255, 255, 255)):
    a = pop(Image.open(f'{S}/{src}').crop(box).resize((n, n), Image.LANCZOS))
    t = Image.new('RGBA', (n + 24, n + 24), border + (255,)); t.paste(a, (12, 12))
    sh = Image.new('RGBA', (n + 80, n + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 50, n + 64, n + 74), fill=(0, 0, 0, 170)); sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(t, (28, 28)); return sh.rotate(rot, resample=Image.BICUBIC, expand=True)
def arrow(d, x0, y0, x1, y1, col, w=26):
    d.line((x0, y0, x1, y1), fill=col, width=w); a = math.atan2(y1 - y0, x1 - x0); L = 70
    d.polygon([(x1 + 20 * math.cos(a), y1 + 20 * math.sin(a)), (x1 - L * math.cos(a - 0.5), y1 - L * math.sin(a - 0.5)), (x1 - L * math.cos(a + 0.5), y1 - L * math.sin(a + 0.5))], fill=col)
def banner(c1, c2, sides, hero, t1, t1col, glow, t2, name):
    W, H = 2560, 1440; im = rays(W, H, 1800, 720, c1, c2, 40)
    for k, (src, box) in enumerate(sides):   # laterais (aparecem no computador/TV): cenas fortes dos episodios
        a = pop(Image.open(f'{S}/{src}').crop(box).resize((560, 1440), Image.LANCZOS), 1.5, 1.2)
        m = Image.new('L', (560, 1440), 255); dm = ImageDraw.Draw(m)
        for x in range(160): dm.line(((560 - 1 - x) if k == 0 else x, 0, (560 - 1 - x) if k == 0 else x, 1440), fill=int(255 * x / 160))
        im.paste(a, (0 if k == 0 else W - 560, 0), m)
    im = vignette(im, 0.45).convert('RGBA')
    glowtext(im, (1020, 640), t1, 188, t1col, 9, glow)   # area segura do celular: x 507-2053, y 508-931
    d = ImageDraw.Draw(im); tw = d.textlength(t2, font=F(62)) + 70
    d.rounded_rectangle((1020 - tw / 2, 772, 1020 + tw / 2, 882), 16, fill=(225, 30, 40), outline=(255, 255, 255), width=6)
    d.text((1020, 827), t2, font=F(62), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
    src, box = hero; t = tile(src, box, 400, -4); im.alpha_composite(t, (1580, 470))
    d = ImageDraw.Draw(im); arrow(d, 1450, 920, 1590, 820, (255, 230, 40))
    im.convert('RGB').save(f'{O}/banner_{name}.jpg', quality=95)
# WHAT IF: susto + misterio (roxo e amarelo, ? vermelho)
perfil('x_m_0.jpg', (150, 760, 610, 1220), (255, 196, 30), (255, 120, 20), 'whatif', 'WHAT IF', (255, 230, 40), badge='?')
banner((90, 30, 140), (40, 10, 80), [('x_t_0.jpg', (100, 600, 640, 1920)), ('wif_hole_0.jpg', (330, 760, 800, 1920))], ('x_m_0.jpg', (150, 760, 610, 1220)),
       'WHAT IF...?', (255, 222, 40), (255, 120, 0, 230), 'THE ANSWER WILL SHOCK YOU', 'whatif')
# WAR MAP: tensao (vermelho e laranja, explosao)
perfil('x_w_1.jpg', (640, 740, 1020, 1120), (230, 60, 20), (120, 10, 10), 'warmap', 'WAR MAP', (255, 220, 60), bcol=(20, 20, 20))
banner((150, 30, 10), (60, 8, 4), [('x_w_1.jpg', (0, 500, 540, 1830)), ('x_r_0.jpg', (330, 760, 800, 1920))], ('x_w_1.jpg', (640, 740, 1020, 1120)),
       'WAR MAP', (255, 215, 50), (255, 60, 0, 230), 'EVERY WAR IN 60 SECONDS', 'warmap')
print('ok')

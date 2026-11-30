"""Banner do canal War Map (2560x1440, area segura 1546x423 no centro) -- SEM bandeiras: mapa militar, setas de ataque, alvos de batalha."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 2560, 1440
MW_ = 4600; LON0, LAT0 = 22, 34   # mapa ampliado e centrado na Europa/Oriente Medio (as batalhas aparecem no celular)
tex = Image.open('web/assets/library/kit/globo_paises_tex.png').convert('RGB').resize((MW_, MW_ // 2), Image.LANCZOS)
import numpy as _np; tex = Image.fromarray(_np.roll(_np.asarray(tex), -int((LON0) / 360 * MW_), axis=1))
a = np.asarray(tex).astype(np.float32) / 255
ocean = (a[..., 2] > 0.75) & (a[..., 0] < 0.35) & (a[..., 1] > 0.45) & (a[..., 1] < 0.7)
lum = a.mean(axis=2); hue = (a[..., 0] * 3 + a[..., 1] * 5 + a[..., 2] * 7) % 1.0
land_pal = np.array([[0.62, 0.55, 0.38], [0.52, 0.50, 0.33], [0.68, 0.60, 0.42], [0.45, 0.45, 0.30], [0.58, 0.52, 0.36]])
idx = (hue * 5).astype(int) % 5
out = land_pal[idx] * (0.9 + 0.1 * lum[..., None])
out[ocean] = np.array([0.06, 0.12, 0.22])
# bordas entre paises (linha fina escura) a partir da diferenca de cor original
gx = np.abs(np.diff(a, axis=1, append=a[:, -1:])).sum(2) > 0.25; gy = np.abs(np.diff(a, axis=0, append=a[-1:])).sum(2) > 0.25
out[(gx | gy) & ~ocean] *= 0.55
img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
cy = (90 - LAT0) / 180 * (MW_ / 2); y0 = int(cy - H / 2); x0c = int(MW_ / 2 - W / 2); img = img.crop((x0c, y0, x0c + W, y0 + H))
d = ImageDraw.Draw(img, 'RGBA')
for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill=(120, 170, 220, 28), width=1)   # grade de coordenadas
for y in range(0, H, 80): d.line([(0, y), (W, y)], fill=(120, 170, 220, 28), width=1)
P = lambda lat, lon: (((lon - LON0 + 540) % 360 - 180) / 360 * MW_ + MW_ / 2 - x0c, (90 - lat) / 180 * (MW_ / 2) - y0)
def seta(p0, p1, curva=0.25, cor=(235, 45, 30, 245), lw=14):   # seta de ataque curva com ponta
    (x0, y0_), (x1, y1) = p0, p1; mx, my = (x0 + x1) / 2 - (y1 - y0_) * curva, (y0_ + y1) / 2 + (x1 - x0) * curva
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) ** 2 * y0_ + 2 * (1 - t) * t * my + t * t * y1) for t in np.linspace(0, 1, 60)]
    d.line(pts, fill=cor, width=lw, joint='curve'); (ax, ay), (bx, by) = pts[-6], pts[-1]; ang = math.atan2(by - ay, bx - ax)
    d.polygon([(bx + math.cos(ang) * 26, by + math.sin(ang) * 26), (bx + math.cos(ang + 2.5) * 26, by + math.sin(ang + 2.5) * 26), (bx + math.cos(ang - 2.5) * 26, by + math.sin(ang - 2.5) * 26)], fill=cor)
seta(P(52.5, 13.4), P(48.9, 43.0), -0.2); seta(P(51.5, -0.5), P(49.5, -0.8), 0.35, (240, 200, 60, 235)); seta(P(55.7, 37.6), P(50.6, 30.9), 0.2); seta(P(31.0, 34.8), P(35.5, 51.0), -0.25, (240, 200, 60, 235))
def alvo(lat, lon, r=26):
    x, y = P(lat, lon)
    for k, al in ((r * 1.9, 70), (r * 1.3, 140), (r * 0.7, 230)): d.ellipse([x - k, y - k, x + k, y + k], outline=(255, 70, 50, al), width=4)
    d.line([(x - r * 2.3, y), (x + r * 2.3, y)], fill=(255, 90, 70, 160), width=3); d.line([(x, y - r * 2.3), (x, y + r * 2.3)], fill=(255, 90, 70, 160), width=3); d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 220, 120, 255))
for la, lo in ((43.86, 18.41), (49.3, -0.6), (48.7, 44.5), (50.0, 2.7), (35.7, 51.4), (50.45, 30.5), (34.88, 50.99), (52.5, 13.4)): alvo(la, lo, 20)
# escurecimento: centro mais escuro (texto legivel) + vinheta
v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v); dv.ellipse([W * 0.2, H * 0.33, W * 0.8, H * 0.67], fill=150); v = v.filter(ImageFilter.GaussianBlur(120))
img = Image.composite(Image.new('RGB', (W, H), (5, 10, 20)), img, v)
vg = Image.new('L', (W, H), 0); ImageDraw.Draw(vg).rectangle([0, 0, W, H], fill=0); vg = Image.radial_gradient('L').resize((W, H)); img = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), img, vg.point(lambda p: int(p * 0.55)))
d = ImageDraw.Draw(img, 'RGBA')
F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', s)
def texto(y, s, fs, cor, sombra=10, esp=0):
    f = F(fs); w = d.textlength(s, font=f) + esp * (len(s) - 1); x = (W - w) / 2
    for dx in range(-sombra, sombra + 1, 2):
        for dy in range(-sombra, sombra + 1, 2):
            if dx * dx + dy * dy <= sombra * sombra: d.text((x + dx, y + dy), s, font=f, fill=(0, 0, 0, 255))
    d.text((x, y), s, font=f, fill=cor)
texto(H / 2 - 175, 'EVERY WAR ON ONE MAP', 118, (255, 255, 255))
texto(H / 2 - 20, 'WW1  •  WW2  •  COLD WAR  •  EMPIRES  •  MODERN WARS', 50, (245, 196, 60), 6)
texto(H / 2 + 66, "HISTORY'S BIGGEST BATTLES, EXPLAINED IN 60 SECONDS", 42, (255, 92, 70), 5)
d.rectangle([(W - 1546) / 2, (H - 423) / 2, (W + 1546) / 2, (H + 423) / 2], outline=(255, 255, 255, 0))
img.save('canal/banner_warmap.png'); img.convert('RGB').save('canal/banner_warmap.jpg', quality=94)
prev = img.copy(); dp = ImageDraw.Draw(prev); dp.rectangle([(W - 1546) / 2, (H - 423) / 2, (W + 1546) / 2, (H + 423) / 2], outline=(0, 255, 0), width=4); prev.thumbnail((1600, 900)); prev.save('/tmp/claude-0/-home-user-gibsoncorrea/11d5d723-51f3-561a-9b36-3a8c2769c3f5/scratchpad/banner_prev.jpg')
print('ok')

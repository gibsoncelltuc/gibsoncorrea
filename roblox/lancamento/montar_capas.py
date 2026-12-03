# Monta, para cada jogo, as capas do Roblox a partir das imagens cruas do Blender (projeto/previas/capas_cruas/<id>.png):
#   icone_PT/EN.png (512x512, com faixa -50%), icone_normal_PT/EN.png (sem faixa), capa1_promo_PT/EN.png (1920x1080 com selo Black Friday de lançamento) e capa2_PT/EN.png (sem selo).
# Uso: python3 montar_capas.py [id ...]
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados_lancamento import JOGOS
AQUI = os.path.dirname(os.path.abspath(__file__))
CRUAS = os.path.join(AQUI, '..', 'projeto', 'previas', 'capas_cruas')
PRETA = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FORTE = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'

def fonte(c, t): return ImageFont.truetype(c, t)

def melhorar(im, pb=False):
    im = im.convert('RGB')
    if pb:
        im = ImageOps.grayscale(im).convert('RGB'); im = ImageEnhance.Contrast(im).enhance(1.35)
    else:
        im = ImageEnhance.Color(im).enhance(1.4); im = ImageEnhance.Contrast(im).enhance(1.15)
    return ImageEnhance.Sharpness(im).enhance(1.4)

def degrade(im, de_baixo=0.62, forca=200):
    w, h = im.size; g = Image.new('L', (1, h))
    for y in range(h):
        v = max(0, (y / h - de_baixo) / (1 - de_baixo)); g.putpixel((0, y), int(forca * v ** 1.3))
    g = g.resize((w, h)); preto = Image.new('RGB', (w, h), (0, 0, 0))
    return Image.composite(preto, im, g)

def vinheta(im, forca=150):
    w, h = im.size; m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    d.ellipse((-w * 0.15, -h * 0.25, w * 1.15, h * 1.25), fill=255); m = m.filter(ImageFilter.GaussianBlur(w // 8))
    escuro = Image.new('RGB', (w, h), (0, 0, 0)); m = m.point(lambda v: 255 - int((255 - v) * forca / 255))
    return Image.composite(im, escuro, m)

def texto(im, xy, s, tam, cor, contorno=14, fnt=PRETA, ancora='mm', sombra=True, largura_max=None):
    d = ImageDraw.Draw(im)
    while largura_max and tam > 20 and d.textlength(s, font=fonte(fnt, tam)) > largura_max: tam -= 4
    f = fonte(fnt, tam)
    if sombra:
        cam = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(cam).text((xy[0] + tam * 0.06, xy[1] + tam * 0.08), s, font=f, anchor=ancora,
                                                                                fill=(0, 0, 0, 170), stroke_width=contorno, stroke_fill=(0, 0, 0, 170))
        im.alpha_composite(cam.filter(ImageFilter.GaussianBlur(tam * 0.04)))
    # preenchimento com degradê (mais claro em cima)
    mascara = Image.new('L', im.size, 0); ImageDraw.Draw(mascara).text(xy, s, font=f, anchor=ancora, fill=255)
    caixa = mascara.getbbox() or (0, 0, 1, 1)
    claro = tuple(min(255, int(c + (255 - c) * 0.55)) for c in cor)
    grad = Image.new('RGBA', im.size, cor + (255,)); gd = ImageDraw.Draw(grad)
    for y in range(caixa[1], caixa[3]):
        u = (y - caixa[1]) / max(1, caixa[3] - caixa[1]); c = tuple(int(claro[k] * (1 - u) + cor[k] * u) for k in range(3))
        gd.line([(caixa[0], y), (caixa[2], y)], fill=c + (255,))
    ImageDraw.Draw(im).text(xy, s, font=f, anchor=ancora, fill=(0, 0, 0, 0), stroke_width=contorno, stroke_fill=(10, 10, 15, 255))
    im.paste(grad, (0, 0), mascara)
    return tam

def selo_promo(im, lingua):
    w, h = im.size
    sel = Image.new('RGBA', (620, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(sel)
    d.rounded_rectangle((10, 10, 610, 320), 34, fill=(8, 8, 10, 245), outline=(255, 210, 40, 255), width=8)
    l1, l2 = ('BLACK FRIDAY', 'DE LANÇAMENTO') if lingua == 'pt' else ('LAUNCH', 'BLACK FRIDAY')
    d.text((310, 80), l1, font=fonte(PRETA, 70 if lingua == 'pt' else 92), anchor='mm', fill=(255, 210, 40))
    d.text((310, 150), l2, font=fonte(PRETA, 52 if lingua == 'pt' else 66), anchor='mm', fill=(255, 255, 255))
    d.rounded_rectangle((120, 190, 500, 300), 26, fill=(230, 30, 45))
    d.text((310, 246), '-50%', font=fonte(PRETA, 96), anchor='mm', fill=(255, 255, 255), stroke_width=4, stroke_fill=(120, 0, 10))
    sel = sel.rotate(7, resample=Image.BICUBIC, expand=True)
    som = Image.new('RGBA', sel.size, (0, 0, 0, 0)); som.paste((0, 0, 0, 140), (0, 0), sel.split()[3])
    im.alpha_composite(som.filter(ImageFilter.GaussianBlur(14)), (w - sel.width - 30, 40))
    im.alpha_composite(sel, (w - sel.width - 40, 24))

def faixa_canto(im, s, cor=(230, 30, 45), tam=None, centro=(0.78, 0.2)):
    w, h = im.size; tam = tam or int(w * 0.11)
    f = Image.new('RGBA', (int(w * 0.9), int(tam * 1.5)), cor + (255,)); d = ImageDraw.Draw(f)
    d.text((f.width // 2, f.height // 2), s, font=fonte(PRETA, tam), anchor='mm', fill=(255, 255, 255))
    f = f.rotate(-45, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(f, (int(w * centro[0] - f.width / 2), int(w * centro[1] - f.height / 2)))

def capa(j, lingua, promo):
    pb = j['id'] == 'borrao'
    im = melhorar(Image.open(os.path.join(CRUAS, j['id'] + '.png')), pb)
    im = vinheta(degrade(im)).convert('RGBA')
    nome = (j['pt'] if lingua == 'pt' else j['en']).upper()
    sub = j['sub'][0 if lingua == 'pt' else 1].upper()
    w, h = im.size
    tam = texto(im, (w // 2, h - 250), nome, 190, j['cor'], 16, largura_max=w - 160)
    texto(im, (w // 2, h - 105), sub, 70, (255, 255, 255), 10, FORTE, largura_max=w - 300)
    if promo: selo_promo(im, lingua)
    else: faixa_canto(im, 'NOVO!' if lingua == 'pt' else 'NEW!', (40, 170, 60), 100, (0.9, 0.1))
    return im.convert('RGB')

def icone(j, lingua, promo=True):
    pb = j['id'] == 'borrao'
    im = melhorar(Image.open(os.path.join(CRUAS, j['id'] + '.png')), pb)
    w, h = im.size; cx = int(j['foco'] * w); x0 = max(0, min(w - h, cx - h // 2))
    im = im.crop((x0, 0, x0 + h, h)).resize((1024, 1024), Image.LANCZOS)
    im = vinheta(degrade(im, 0.55, 220), 170).convert('RGBA')
    texto(im, (512, 880), j['icone'][0 if lingua == 'pt' else 1], 230, j['cor'], 20, largura_max=900)
    if promo: faixa_canto(im, '-50%', tam=110)
    return im.convert('RGB').resize((512, 512), Image.LANCZOS)

def montar(j):
    pasta = os.path.join(AQUI, j['pasta']); os.makedirs(pasta, exist_ok=True)
    for L, sufixo in (('pt', 'PT'), ('en', 'EN')):
        icone(j, L).save(os.path.join(pasta, f'icone_{sufixo}.png'), optimize=True)
        icone(j, L, False).save(os.path.join(pasta, f'icone_normal_{sufixo}.png'), optimize=True)
        capa(j, L, True).save(os.path.join(pasta, f'capa1_promo_{sufixo}.jpg'), quality=92)
        capa(j, L, False).save(os.path.join(pasta, f'capa2_{sufixo}.jpg'), quality=92)
    print('ok', j['pasta'])

if __name__ == '__main__':
    ids = sys.argv[1:]
    for j in JOGOS:
        if (not ids or j['id'] in ids) and os.path.exists(os.path.join(CRUAS, j['id'] + '.png')):
            montar(j)

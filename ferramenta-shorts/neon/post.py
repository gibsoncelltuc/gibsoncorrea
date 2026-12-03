# Pos-producao do short neon: textos (titulos que se estilhacam, falas, rotulo VOCE), flashes e trilha/efeitos sintetizados.
# Uso: python3 post.py <cena.json> <video_bruto.mp4> <saida.mp4>
import json, sys, math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
INFO = json.load(open(sys.argv[1])); BRUTO, SAIDA = sys.argv[2], sys.argv[3]
FPS = INFO['fps']; NF = INFO['nf']; W, H = 1080, 1920; CAB = INFO['cabeca']
FONTE = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
_F = {}
def fonte(px):
    if px not in _F: _F[px] = ImageFont.truetype(FONTE, px)
    return _F[px]
sm = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)

def rotulo(txt, px, cor, contorno=(0, 0, 0), brilho=None, larg_c=None):
    f = fonte(px); l, t, r, b = f.getbbox(txt); w, h = r - l + 60, b - t + 60
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im)
    d.text((30 - l, 30 - t), txt, font=f, fill=cor, stroke_width=larg_c or max(3, px // 14), stroke_fill=contorno)
    if brilho:
        g = Image.new('RGBA', (w, h)); ImageDraw.Draw(g).text((30 - l, 30 - t), txt, font=f, fill=brilho, stroke_width=max(4, px // 10), stroke_fill=brilho)
        g = g.filter(ImageFilter.GaussianBlur(px / 6)); g2 = Image.alpha_composite(g, g); im = Image.alpha_composite(g2, im)
    return im
_R = {}
def rot(*a, **k):
    key = (a, tuple(sorted(k.items())))
    if key not in _R: _R[key] = rotulo(*a, **k)
    return _R[key]
def cola(base, im, cx, cy, esc=1.0, alfa=1.0, ang=0.0):
    if esc <= 0.01 or alfa <= 0.01: return
    if esc != 1.0: im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.LANCZOS)
    if ang: im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    if alfa < 1: a = im.split()[3].point(lambda v: int(v * alfa)); im = im.copy(); im.putalpha(a)
    x = int(cx - im.width / 2); y = int(cy - im.height / 2)
    if im.width < W: x = max(10, min(W - im.width - 10, x))
    box = (max(0, -x), max(0, -y), min(im.width, W - x), min(im.height, H - y))
    if box[2] <= box[0] or box[3] <= box[1]: return
    base.alpha_composite(im.crop(box), (max(0, x), max(0, y)))
def pop(t, t0, dur=0.28):
    u = (t - t0) / dur
    if u < 0: return 0
    if u > 1: return 1
    return 1.12 * math.sin(u * math.pi / 2) - 0.12 * u

# ---------- titulos das etapas (aparecem com pop e se ESTILHACAM no instante da vitoria) ----------
EV = INFO['eventos']
TIT = [('CANSAÇO', EV['bola'] + 0.1, EV['quebra']), ('MEDO', EV['muro'] + 0.3, EV['soco']), ('COMPARAÇÃO', EV['sombras'] + 0.2, EV['sumir']),
       ('FRACASSO', EV['vala'] + 0.25, 29.4), ('O MUNDO', EV['nuvem'] + 0.3, EV['arco'])]
VERM, OURO = (255, 58, 48, 255), (255, 196, 70, 255)
CACOS = {}
def cacos(txt, cor, brilho):
    if (txt, cor) in CACOS: return CACOS[(txt, cor)]
    im = rot(txt, 120 if len(txt) < 9 else 104, cor, brilho=brilho); gx, gy = 9, 3; out = []
    rnd = random.Random(txt)
    for i in range(gx):
        for j in range(gy):
            x0, x1 = im.width * i // gx, im.width * (i + 1) // gx; y0, y1 = im.height * j // gy, im.height * (j + 1) // gy
            out.append((im.crop((x0, y0, x1, y1)), (x0 + x1) / 2 - im.width / 2, (y0 + y1) / 2 - im.height / 2, rnd.uniform(-900, 900), rnd.uniform(-1300, -200), rnd.uniform(-500, 500)))
    CACOS[(txt, cor)] = (im, out); return im, out
def titulo(base, t, txt, t0, t1, cor=VERM, brilho=(255, 30, 20, 160), cy=470):
    if t < t0 or t > t1 + 0.9: return
    im, pcs = cacos(txt, cor, brilho)
    if t < t1:
        tremor = 3 * math.sin(t * 40) if t1 - t < 0.6 else 0
        cola(base, im, W / 2 + tremor, cy, esc=pop(t, t0)); return
    u = t - t1
    for (pc, dx, dy, vx, vy, va) in pcs:
        cola(base, pc, W / 2 + dx + vx * u, cy + dy + vy * u + 2200 * u * u, esc=1.0, alfa=max(0, 1 - u / 0.85), ang=va * u)

# ---------- falas ----------
# (inicio, fim, texto, quem) quem: 'obs' = o obstaculo fala (topo, cinza-vermelho), 'eu' = o heroi responde (perto da cabeca)
FALAS = [(2.3, 3.6, 'PARA UM POUCO...', 'obs'), (3.6, 5.0, 'VOCÊ MERECE DESCANSAR.', 'obs'), (5.0, 6.3, 'DESCANSO DEPOIS.', 'eu'),
         (9.6, 11.0, 'VAI DAR ERRADO.', 'obs'), (11.0, 12.5, 'TODO MUNDO VAI RIR.', 'obs'), (12.6, 14.1, 'E SE DER CERTO?', 'eu'),
         (17.0, 18.4, 'ELE JÁ CHEGOU LÁ.', 'obs'), (18.4, 19.8, 'VOCÊ TÁ ATRASADO.', 'obs'), (19.8, 21.1, 'DESISTE.', 'obs'), (21.2, 22.7, 'MEU TEMPO É MEU.', 'eu'),
         (25.6, 26.9, 'CAIU.', 'obs'), (26.9, 28.4, 'FICA AÍ.', 'obs'), (28.5, 30.2, 'CAÍ. E LEVANTEI.', 'eu'),
         (35.6, 37.6, 'SE NÃO DÁ PRA CORRER...', 'eu'), (37.6, 40.6, '...EU RASTEJO.', 'eu')]
def fala(base, t, f):
    for (a, b, txt, quem) in FALAS:
        if not (a <= t < b + 0.15): continue
        al = min(1, (b + 0.15 - t) / 0.15)
        if quem == 'obs':
            im = rot(txt, 74, (245, 245, 248, 255), contorno=(12, 4, 4), larg_c=8, brilho=(0, 0, 0, 230)); cola(base, im, W / 2, 650, esc=pop(t, a, 0.2), alfa=al)
        else:
            cx, cy, r = CAB[min(f, len(CAB) - 1)]; x = min(max(cx * W, 330), W - 330); y = max(cy * H - r * H * 3.2 - 120, 780)
            im = rot(txt, 70, (255, 255, 255, 255), brilho=(255, 255, 255, 110)); cola(base, im, x, y, esc=pop(t, a, 0.2), alfa=al)

FIXO = rot('ATÉ ONDE VOCÊ VAI?', 82, (255, 255, 255, 255), brilho=(255, 255, 255, 90))
VOCE = rot('VOCÊ', 40, (255, 255, 255, 255), larg_c=4)
FIM = rot('VOCÊ TERIA CONTINUADO?', 64, OURO, brilho=(255, 170, 40, 140))
def flash(t):
    v = 0
    for t0, a, d in ((EV['quebra'], 0.45, 0.25), (EV['soco'], 0.6, 0.3), (EV['vala'] + 0.95, 0.25, 0.2), (EV['raio'], 0.85, 0.35), (EV['raio'] + 0.33, 0.5, 0.2), (EV['passa'], 0.8, 0.7)):
        if 0 <= t - t0 < d: v = max(v, a * (1 - (t - t0) / d))
    return v

def quadro(img, f):
    t = f / FPS; base = img.convert('RGBA')
    fl = flash(t)
    if fl > 0:
        cor = (255, 220, 150) if t > EV['passa'] - 0.1 else (255, 120, 110) if abs(t - EV['raio'] - 0.15) < 0.6 else (255, 255, 255)
        base = Image.blend(base, Image.new('RGBA', (W, H), (*cor, 255)), fl * 0.7)
    cola(base, FIXO, W / 2, 210)
    for (txt, a, b) in TIT: titulo(base, t, txt, a, b)
    titulo(base, t, 'CONQUISTA', EV['arco'] + 0.2, 42.3, cor=OURO, brilho=(255, 170, 40, 150), cy=600)
    fala(base, t, f)
    if t < 41.0 and not (24.6 < t < 28.6):
        cx, cy, r = CAB[min(f, len(CAB) - 1)]; vy = cy * H - r * H * 1.6 - 40
        _eu = any(a_ <= t < b_ + 0.15 for a_, b_, _, q_ in FALAS if q_ == 'eu')
        if not (560 < vy < 760) and not _eu: cola(base, VOCE, cx * W, vy, alfa=0.9)   # nao cobre a linha de fala
    if t >= 42.6: cola(base, FIM, W / 2, 470, esc=pop(t, 42.6, 0.35))
    return base.convert('RGB')

# ---------- trilha e efeitos (sintetizados, sem licenca de terceiros) ----------
SR = 48000; DUR = NF / FPS; N = int(DUR * SR) + SR; tt = np.arange(N) / SR
rng = np.random.default_rng(3)
def env(n, a, d): e = np.ones(n); na = int(a * SR); e[:na] = np.linspace(0, 1, na) if na else 1; e *= np.exp(-np.arange(n) / SR / d); return e
def add(buf, x, t0, g=1.0):
    i = int(t0 * SR); x = x[: max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g
def lpf(x, k):   # passa-baixa simples (media movel exponencial vetorizada por blocos)
    from scipy.signal import lfilter
    return lfilter([1 - k], [1, -k], x)
try:
    import scipy  # noqa
except Exception:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'scipy'])
from scipy.signal import lfilter
def ruido(n): return rng.standard_normal(n)
MUS = np.zeros(N); FX = np.zeros(N)
BPM = 96; BT = 60 / BPM
# acordes (menor, sombrio) e no final maior (vitoria)
NOTA = lambda m: 440 * 2 ** ((m - 69) / 12)
SEQ = [(45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62]), (40, [55, 59, 64])]
SEQ_V = [(36, [60, 64, 67, 72]), (43, [59, 62, 67, 71]), (45, [60, 64, 69, 72]), (41, [60, 65, 69, 72])]
T_V = EV['passa']
def inten(t):   # intensidade da musica por trecho
    return 0.55 + 0.45 * min(1, t / 34)
compasso = 4 * BT
nb = int(DUR / BT) + 2
for k in range(nb):
    t0 = k * BT
    if t0 > DUR: break
    vit = t0 >= T_V; seq = SEQ_V if vit else SEQ; raiz, ac = seq[int(t0 / compasso) % 4]
    # bumbo
    n = int(0.35 * SR); ph = np.cumsum(2 * np.pi * (45 + 110 * np.exp(-np.arange(n) / SR / 0.04)) / SR)
    add(MUS, np.sin(ph) * env(n, 0.002, 0.16), t0, 0.9 * inten(t0))
    # baixo pulsando em colcheias
    for h in (0, 0.5):
        n = int(BT * 0.48 * SR); f0 = NOTA(raiz); x = np.sin(2 * np.pi * f0 * np.arange(n) / SR) + 0.35 * np.sign(np.sin(2 * np.pi * f0 * np.arange(n) / SR))
        add(MUS, lfilter([0.08], [1, -0.92], x) * env(n, 0.005, 0.18), t0 + h * BT, 0.55 * inten(t0))
    # tique (chimbal) em semicolcheias
    for q in range(4):
        n = int(0.05 * SR); x = np.diff(ruido(n + 1)) * env(n, 0.0005, 0.012); add(MUS, x, t0 + q * BT / 4, (0.11 if q % 2 else 0.17) * inten(t0))
    if k % 2 == 1 and t0 > 6: n = int(0.2 * SR); add(MUS, np.diff(ruido(n + 1)) * env(n, 0.001, 0.06), t0, 0.22)   # caixa
for c in range(int(DUR / compasso) + 1):   # pad
    t0 = c * compasso; vit = t0 >= T_V - 0.01; raiz, ac = (SEQ_V if vit else SEQ)[c % 4]
    n = int(compasso * SR) + int(0.4 * SR); x = np.zeros(n); tn = np.arange(n) / SR
    for m in ac:
        for det in (-0.12, 0.12): x += np.sin(2 * np.pi * NOTA(m) * (1 + det / 100) * tn + 0.6 * np.sin(2 * np.pi * NOTA(m) * 2 * tn))
    e = np.minimum(1, tn / 0.4) * np.minimum(1, (n / SR - tn) / 0.4); add(MUS, lfilter([0.15], [1, -0.85], x) * e, t0, 0.05 * (1.7 if vit else 1))
if True:   # vitoria: sinos em arpejo maior
    for i, m in enumerate([72, 76, 79, 84, 88, 91]):
        n = int(1.6 * SR); tn = np.arange(n) / SR; x = np.sin(2 * np.pi * NOTA(m) * tn) + 0.3 * np.sin(2 * np.pi * NOTA(m) * 2.76 * tn)
        add(MUS, x * env(n, 0.002, 0.5), T_V + 0.05 + i * 0.09, 0.16)
def riser(t1, d=1.2, g=0.35):
    n = int(d * SR); tn = np.arange(n) / SR; x = lfilter([0.3], [1, -0.7], ruido(n)) * (tn / d) ** 2; add(FX, x, t1 - d, g)
def carrega(nome):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', nome, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(out, np.float32).astype(float)
SFXD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'geo', 'dados', 'sfx')
sfx = lambda n: carrega(os.path.join(SFXD, n))
def metal(t0, g=0.6):
    n = int(0.9 * SR); tn = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * tn) * np.exp(-tn / d) for f, d in ((310, 0.3), (742, 0.2), (1310, 0.12), (2120, 0.08)))
    add(FX, x * 0.4, t0, g)
def vidro(t0, g=0.7):
    n = int(1.0 * SR); add(FX, lfilter([1, -1], [1, -0.3], ruido(n)) * env(n, 0.001, 0.12), t0, g * 0.5)
    for k in range(14):
        f = rng.uniform(2500, 7000); m = int(0.25 * SR); tn = np.arange(m) / SR; add(FX, np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.05), t0 + rng.uniform(0, 0.4), g * 0.12)
def ronco(t0, d, g=0.5):
    n = int(d * SR); x = lfilter([0.02], [1, -0.98], ruido(n)); x /= np.abs(x).max() + 1e-9; add(FX, x * np.minimum(1, np.arange(n) / SR / 0.2) * np.minimum(1, (n / SR - np.arange(n) / SR) / 0.3), t0, g)
# eventos
metal(EV['bola'] + 0.45, 0.9); add(FX, sfx('pancada1.flac'), EV['bola'] + 0.45, 0.8)
n = int(3.6 * SR); arr = lfilter([0.2], [1, -0.8], ruido(n)) * (0.5 + 0.5 * np.abs(np.sin(np.arange(n) / SR * 2 * np.pi * 0.55))); add(FX, arr, EV['bola'] + 0.6, 0.09)
for k in range(6): metal(EV['bola'] + 0.9 + k * 0.6, 0.18)
riser(EV['quebra']); vidro(EV['quebra']); add(FX, sfx('explosao1.wav'), EV['quebra'], 0.5)
ronco(EV['muro'], 1.4, 0.8); add(FX, sfx('canhao1.wav'), EV['muro'] + 1.0, 0.35)
riser(EV['soco']); add(FX, sfx('pancada3.flac'), EV['soco'], 1.0); add(FX, sfx('explosao2.wav'), EV['soco'], 0.8); vidro(EV['soco'] + 0.05, 0.4)
add(FX, sfx('swish1.wav'), EV['sombras'] + 0.1, 0.5)
for k in range(10): n = int(0.4 * SR); tn = np.arange(n) / SR; add(FX, lfilter([0.1], [1, -0.9], ruido(n)) * np.sin(np.pi * tn / 0.4) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tn)), EV['sombras'] + 0.8 + k * 0.5, 0.25)
riser(EV['sumir']); add(FX, sfx('swish2.wav'), EV['sumir'], 0.7); vidro(EV['sumir'], 0.45)
add(FX, sfx('pancada0.flac'), EV['vala'], 0.6); add(FX, sfx('swish0.wav'), EV['vala'] + 0.1, 0.7); add(FX, sfx('queda1.ogg'), EV['vala'] + 0.95, 0.9)
riser(29.4); vidro(29.4, 0.5)
ronco(EV['nuvem'], 2.0, 0.7); add(FX, sfx('explosao3.wav'), EV['raio'], 1.0); add(FX, sfx('canhao2.wav'), EV['raio'] + 0.05, 0.6); ronco(EV['raio'], 2.5, 0.6)
n = int(5.5 * SR); add(FX, lfilter([0.15], [1, -0.85], ruido(n)) * (0.4 + 0.6 * np.abs(np.sin(np.arange(n) / SR * 2 * np.pi * 0.9))), 35.4, 0.07)
riser(EV['passa'], 1.8, 0.45); add(FX, sfx('swish2.wav'), EV['passa'], 0.6); add(FX, sfx('explosao0.wav'), EV['passa'], 0.35)
for (txt, a, b) in TIT: add(FX, sfx('swish0.wav'), a, 0.35)
add(FX, sfx('pancada2.flac'), 42.6, 0.6)
# mixa: musica abaixa nos impactos
duck = np.ones(N)
for t0 in (EV['quebra'], EV['soco'], EV['sumir'], EV['raio']):
    i = int(t0 * SR); m = int(0.6 * SR); duck[i:i + m] = np.minimum(duck[i:i + m], 0.35 + 0.65 * np.linspace(0, 1, m))
fim = int((DUR - 1.2) * SR); MUS[fim:] *= np.linspace(1, 0, N - fim)
mix = MUS * 0.55 * duck + FX * 0.8
mix = mix[: int(DUR * SR)]; mix /= np.abs(mix).max() + 1e-9; mix *= 0.89
AUD = SAIDA + '.wav'
import wave
with wave.open(AUD, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------- video ----------
so = [float(x) for x in sys.argv[4:]]   # tempos de teste: salva so' esses quadros
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', BRUTO, '-vf', 'scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = None if so else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', AUD,
                        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5,volume=-1.2dB,alimiter=limit=0.84:level=false', '-shortest', SAIDA], stdin=subprocess.PIPE)
alvo = {int(x * FPS) for x in so}
f = 0
while True:
    raw = dec.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    if so and f not in alvo: f += 1; continue
    out = quadro(Image.frombytes('RGB', (W, H), raw), f)
    if so: out.save(f'{SAIDA}_{f:05d}.jpg', quality=85)
    else: enc.stdin.write(out.tobytes())
    f += 1
if enc: enc.stdin.close(); enc.wait()
print('pronto', SAIDA, f, 'quadros')

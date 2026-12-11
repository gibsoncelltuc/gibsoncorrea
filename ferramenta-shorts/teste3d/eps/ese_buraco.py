"""E SE #06 - E Se Voce Cavasse um Buraco Ate o Outro Lado da Terra? (versao longa, ~2:44)   blender -b -P eps/ese_buraco.py -- export
Cenario rico (ordem do Gibson 11/12): praia cheia, poco de Kola com torre/galpao/caminhoes/neve caindo, estudio-sala de ciencia,
espaco com nebulosas, tunel com aneis e luzes, camara do centro com magma, mar com barcos e aves."""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
import decor as D
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
empty = M.empty
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_buraco', 6)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
FAR = -500.0
PI = math.pi

# =============================================================== utilitarios
_SNAP = [set()]
def marca(): _SNAP[0] = set(bpy.data.objects)
def estacao(nome, faixas):
    r = empty(nome, (0, 0, 0))
    for o in list(bpy.data.objects):
        if o not in _SNAP[0] and o.parent is None and o is not r: o.parent = r
    pr = [(0, FAR)]
    for f0, f1 in faixas: pr += [(f0 - 1, FAR), (f0, 0.0), (f1, 0.0), (f1 + 1, FAR)]
    key(r, 'location', 2, pr, 'CONSTANT')
    return r
def escala(o, pr):
    for i in range(3): key(o, 'scale', i, pr)
def so(o, faixas, s=1.0):
    pr = [(0, 0.0)]
    for f0, f1 in faixas: pr += [(f0 - 1, 0.0), (f0, s), (f1, s), (f1 + 1, 0.0)]
    escala(o, pr)
def lab(txt, pos, size, col, f0, f1, rz=0.0):
    return E.label(txt, pos, size, col, f0=f0, f1=f1, rot=(PI / 2, 0, rz))
def haste(a, b, r, mat, segs=8):
    """cilindro de a ate b"""
    a = Vector(a); b = Vector(b); d = b - a; L_ = d.length
    rot = d.to_track_quat('Z', 'Y').to_euler()
    return make('cylinder', tuple((a + b) / 2), (r, r, L_ / 2), rot=tuple(rot), mat=mat, segs=segs, smooth=False)
def seta(p, d, L_=1.0, col='#ffd23a', r=0.06, name=None):
    """seta de p na direcao d"""
    p = Vector(p); d = Vector(d).normalized(); m = toon('seta' + col, col, flat=True)
    rot = d.to_track_quat('Z', 'Y').to_euler(); e = empty(name or 'seta', tuple(p))
    make('cylinder', tuple(p + d * L_ * 0.4), (r, r, L_ * 0.4), rot=tuple(rot), mat=m, segs=10, parent=e)
    make('cone', tuple(p + d * L_ * 0.9), (r * 2.4, r * 2.4, L_ * 0.18), rot=tuple(rot), mat=m, segs=12, parent=e)
    return e

# =============================================================== MODELOS NOVOS
STEEL = toon('aco', '#8f99a6', shade=0.55, spec=True); RUST = toon('ferrugem', '#9a5a32', shade=0.6)
SNOW = toon('neve', '#f2f6fa', shade=0.82); PINE = toon('pinho', '#2f5a3a', shade=0.62); BARK = toon('casca', '#5a3a22', shade=0.6, tex='wood')

def pinheiro(x, y, h=7.0, seed=1):
    r = random.Random(seed)
    make('cylinder', (x, y, h * 0.15), (0.18, 0.18, h * 0.15), mat=BARK, segs=8)
    for k in range(4):
        z = h * (0.22 + k * 0.19); s = h * (0.34 - k * 0.07)
        make('cone', (x, y, z + s * 0.45), (s, s, s * 0.9), rot=(0, 0, r.uniform(0, 3)), mat=PINE, segs=9, smooth=False)
        make('cone', (x, y, z + s * 0.62), (s * 0.82, s * 0.82, s * 0.62), rot=(0, 0, r.uniform(0, 3)), mat=SNOW, segs=9, smooth=False)

def torre(x, y, h=22.0):
    """torre de perfuracao (trelica de aco com faixas vermelhas), plataforma, coroa e polia"""
    RED = toon('torrev', '#c0392b', shade=0.6); b0, b1 = 2.6, 0.55
    cs = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for sx, sy in cs: haste((x + sx * b0, y + sy * b0, 1.0), (x + sx * b1, y + sy * b1, h), 0.12, STEEL)
    n = 8
    for k in range(n + 1):
        t = k / n; bb = lerp(b0, b1, t); z = 1.0 + t * (h - 1.0)
        for i in range(4):
            (ax, ay), (bx, by) = cs[i], cs[(i + 1) % 4]
            haste((x + ax * bb, y + ay * bb, z), (x + bx * bb, y + by * bb, z), 0.07, RED if k % 2 else STEEL, segs=6)
            if k < n:
                t2 = (k + 1) / n; b2 = lerp(b0, b1, t2); z2 = 1.0 + t2 * (h - 1.0)
                haste((x + ax * bb, y + ay * bb, z), (x + bx * b2, y + by * b2, z2), 0.045, STEEL, segs=6)
    make('cube', (x, y, 1.0), (3.6, 3.6, 0.25), mat=toon('plataf', '#5a6470', shade=0.6), smooth=False, bevel=0.05)
    make('cube', (x, y, h + 0.5), (1.0, 1.0, 0.5), mat=RED, smooth=False, bevel=0.05)
    make('cylinder', (x, y, h + 0.2), (0.6, 0.6, 0.12), rot=(PI / 2, 0, 0), mat=STEEL, segs=16)
    for k in range(3):   # guarda-corpo da plataforma
        for sx in (-1, 1): make('cube', (x + sx * 3.5, y, 1.5 + k * 0.3), (0.04, 3.5, 0.03), mat=toon('corrim', '#ffd23a', shade=0.6), smooth=False)
    make('cylinder', (x, y, h * 0.5), (0.05, 0.05, h * 0.5), mat=toon('cabo', '#2a2f3a', shade=0.6), segs=6)   # cabo
    make('cylinder', (x, y, 3.0), (0.25, 0.25, 1.8), mat=STEEL, segs=12)   # haste de perfuracao
    make('cube', (x + 1.8, y - 1.2, 2.0), (0.8, 0.6, 0.75), mat=toon('motor', '#2f6fd6', shade=0.6), smooth=False, bevel=0.05)   # motor

def galpao(x, y, w=12.0, d=7.0, h=5.0, col='#7f97a8'):
    C = toon('galp' + col, col, shade=0.62)
    make('cube', (x, y, h / 2), (w / 2, d / 2, h / 2), mat=C, smooth=False)
    for k in range(int(w / 0.5)): make('cube', (x - w / 2 + 0.25 + k * 0.5, y - d / 2 - 0.02, h / 2), (0.04, 0.03, h / 2), mat=toon('galpc', '#6a8090', shade=0.6), smooth=False)
    make('cube', (x, y, h + 0.35), (w / 2 + 0.3, d / 2 + 0.3, 0.35), rot=(0.0, 0, 0), mat=toon('telhag', '#5a3a3a', shade=0.6), smooth=False, bevel=0.05)
    make('cube', (x, y, h + 0.75), (w / 2 + 0.3, d / 2 + 0.3, 0.1), mat=SNOW, smooth=False, bevel=0.05)
    make('cube', (x - w * 0.25, y - d / 2 - 0.05, 1.5), (1.2, 0.05, 1.5), mat=toon('portao', '#3a4a5a', shade=0.6), smooth=False)
    for k in range(3): make('cube', (x + 0.5 + k * 1.8, y - d / 2 - 0.06, h * 0.62), (0.5, 0.03, 0.4), mat=toon('janac', '#ffe08a', flat=True, emit=1.4), smooth=False)
    make('cylinder', (x + w * 0.3, y + 1.0, h + 2.0), (0.35, 0.35, 2.0), mat=toon('chamine', '#5a5a60', shade=0.6), segs=12)
    make('cube', (x + w * 0.35, y - d / 2 - 0.06, h * 0.82), (1.3, 0.03, 0.35), mat=toon('placag', '#c0392b', flat=True), smooth=False)

def caminhao(x, y, rz=0.0, col='#e8762c'):
    P = D.Pl(x, y, 0, rz); C = toon('cam' + col, col, shade=0.62)
    make('cube', P.p(0, 1.4, 1.3), (1.1, 0.9, 0.9), rot=P.r(), mat=C, smooth=False, bevel=0.08)           # cabine
    make('cube', P.p(0, 0.55, 1.65), (0.95, 0.02, 0.45), rot=P.r(), mat=toon('vidro', '#9fd3ff', flat=True), smooth=False)
    make('cube', P.p(0, -1.8, 1.1), (1.15, 2.3, 0.35), rot=P.r(), mat=toon('carroc', '#5a6470', shade=0.6), smooth=False, bevel=0.04)
    for k in range(3): make('cylinder', P.p(-0.5 + k * 0.5, -1.8, 1.7), (0.25, 0.25, 2.0), rot=P.r(PI / 2, 0, 0), mat=STEEL, segs=12)   # canos
    for sy in (1.4, -1.0, -2.6):
        for sx in (-1, 1): make('cylinder', P.p(sx * 1.05, sy, 0.45), (0.45, 0.45, 0.18), rot=P.r(0, PI / 2, 0), mat=toon('pneu', '#1d1418', shade=0.6), segs=14)
    for sx in (-1, 1): make('sphere', P.p(sx * 0.7, 2.3, 1.0), (0.14, 0.05, 0.14), mat=toon('farol', '#fff3b0', flat=True, emit=1.5), segs=10)
    make('cube', P.p(0, 1.4, 2.25), (1.1, 0.9, 0.06), rot=P.r(), mat=SNOW, smooth=False)

def poste_luz(x, y, h=6.0):
    make('cylinder', (x, y, h / 2), (0.08, 0.08, h / 2), mat=STEEL, segs=8)
    make('cube', (x, y - 0.5, h), (0.06, 0.5, 0.06), mat=STEEL, smooth=False)
    make('sphere', (x, y - 0.95, h - 0.12), (0.22, 0.22, 0.14), mat=toon('lampp', '#fff0b0', flat=True, emit=1.6), segs=10)

def tampa(pos, name='tampa'):
    """tampa de metal soldada sobre o poco (com parafusos, ferrugem e plaquinha)"""
    e = empty(name, pos); x, y, z = pos
    make('cylinder', (x, y, z + 0.1), (0.55, 0.55, 0.1), mat=RUST, ol=0.012, parent=e, segs=24)
    make('cylinder', (x, y, z + 0.22), (0.38, 0.38, 0.03), mat=STEEL, ol=0.008, parent=e, segs=20)
    for k in range(10):
        a = k * 2 * PI / 10
        make('cylinder', (x + 0.47 * math.cos(a), y + 0.47 * math.sin(a), z + 0.22), (0.035, 0.035, 0.03), mat=STEEL, parent=e, segs=6)
    make('torus:0.25', (x, y, z + 0.2), (0.4, 0.4, 0.4), mat=toon('solda', '#5a5048', shade=0.6), parent=e, segs=20)
    return e

def laranja(pos, R=1.2, cortada=False, name='laranja'):
    e = empty(name, pos); x, y, z = pos
    OR = toon('laranja', '#f08a1e', shade=0.62); PITH = toon('pith', '#fff1d6', shade=0.8); PULP = toon('polpa', '#ffb03a', shade=0.7)
    if not cortada:
        make('sphere', pos, (R, R, R * 0.96), mat=OR, ol=0.02, parent=e, segs=28)
        make('cylinder', (x, y, z + R * 0.97), (0.06, 0.06, 0.08), mat=toon('cabinho', '#5a7a2a', shade=0.6), parent=e, segs=8)
        make('sphere', (x + 0.15, y, z + R * 1.0), (0.3, 0.12, 0.04), rot=(0, 0.3, 0.5), mat=toon('folhal', '#3f8a2c', shade=0.65), parent=e, segs=12)
    else:   # meia laranja virada para a camera: casca, branco, gomos
        make('sphere', pos, (R, R, R * 0.96), mat=OR, ol=0.02, parent=e, segs=28, cut=lambda c: c.y < 0.0)
        make('cylinder', (x, y - 0.002, z), (R * 0.985, R * 0.985, 0.01), rot=(PI / 2, 0, 0), mat=toon('casca2', '#f6a23a', flat=True), parent=e, segs=36)
        make('cylinder', (x, y - 0.012, z), (R * 0.93, R * 0.93, 0.01), rot=(PI / 2, 0, 0), mat=PITH, parent=e, segs=36)
        make('cylinder', (x, y - 0.022, z), (R * 0.86, R * 0.86, 0.01), rot=(PI / 2, 0, 0), mat=PULP, parent=e, segs=36)
        for k in range(10):
            a = k * 2 * PI / 10
            make('cube', (x + 0.43 * R * math.cos(a), y - 0.03, z + 0.43 * R * math.sin(a)), (0.43 * R, 0.005, 0.012), rot=(0, -a, 0), mat=PITH, parent=e, smooth=False)
        make('cylinder', (x, y - 0.035, z), (0.08 * R, 0.08 * R, 0.01), rot=(PI / 2, 0, 0), mat=PITH, parent=e, segs=12)
    return e

def terra_cortada(pos, R=2.6, name='corte'):
    """Terra cortada ao meio (face do corte para -y): crosta, manto, nucleo externo, nucleo interno"""
    e = empty(name, pos); x, y, z = pos
    make('sphere', pos, (R, R, R), mat=toon('mar_c', '#2f6fd6', shade=0.6), ol=0.03, parent=e, segs=40, cut=lambda c: c.y < -0.02)
    rr = random.Random(3)
    for k in range(9):
        a = rr.uniform(0.2, PI - 0.2); b = rr.uniform(0.3, 2.8)
        d = Vector((math.cos(b) * math.sin(a), abs(math.sin(b) * math.sin(a)) + 0.1, math.cos(a))).normalized()
        make('sphere', tuple(Vector(pos) + d * R * 0.99), (R * 0.28, R * 0.28, R * 0.07), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=toon('terra_c', '#5aa83c', shade=0.62), parent=e, segs=14)
    camadas = [(1.0, '#8a5a35', 'crosta'), (0.97, '#d9572e', 'manto'), (0.55, '#f08a1e', 'nucext'), (0.19, '#ffd23a', 'nucint')]
    objs = {}
    for i, (f, c, nm) in enumerate(camadas):
        objs[nm] = make('cylinder', (x, y - 0.01 - i * 0.012, z), (R * f, R * f, 0.008), rot=(PI / 2, 0, 0), mat=toon('cam' + nm, c, flat=True, emit=1.0 + 0.3 * i), parent=e, segs=48, name=name + '_' + nm)
    for k in range(7):   # textura do manto (correntes)
        a = k * 2 * PI / 7
        make('torus:0.08', (x + R * 0.76 * math.cos(a), y - 0.06, z + R * 0.76 * math.sin(a)), (R * 0.14, R * 0.14, R * 0.14), rot=(PI / 2, 0, 0), mat=toon('mantoc', '#b8441f', flat=True), parent=e, segs=16)
    return e, objs

def anel_tunel(z, R=3.0, k=0):
    make('torus:0.09', (0, 0, z), (R, R, R), mat=toon('anelt', '#6a5a4a', shade=0.6), segs=28)
    if k % 2 == 0:
        for j in range(4):
            a = j * PI / 2 + 0.4
            make('sphere', (R * 0.92 * math.cos(a), R * 0.92 * math.sin(a), z), (0.12, 0.12, 0.12), mat=toon('lampt', '#ffd46b', flat=True, emit=2.2), segs=8)

# =============================================================== CENARIOS
PD = L.set_mar((0, 0), mood='day', areia=True, seed=21)                     # praia (onde comeca o buraco)
L.vila_praia(PD, seed=4, evita=((0, 0, 7), (-8, 2, 5)))
ES = L.set_espaco((400, 0))                                                 # espaco (globo)
EX = L.set_explica((-400, 0), col='#3a2a1a', line='#6a4a2a')                # estudio (cortes da Terra)
MR = L.set_mar((400, 400), mood='day', areia=False, seed=24)                # mar (saida do tunel)

# ---- praia cheia: guarda-sois, toalhas, castelo de areia, isopor, prancha, gente ao longe
def praia_rica():
    r = random.Random(8)
    for i, (x, y, c) in enumerate(((-6.0, 3.5, '#e2382f'), (6.5, 4.0, '#2f6fd6'), (-11.0, 1.0, '#ffd23a'), (11.5, 0.5, '#3cae5a'), (-15, 4.5, '#e85d9a'))):
        make('cylinder', (x, y, 1.2), (0.04, 0.04, 1.2), mat=toon('gsp', '#f4f4f4', shade=0.7), segs=6)
        for k in range(8):
            make('cone', (x, y, 2.45), (1.4, 1.4, 0.45), rot=(0, 0, k * PI / 4), mat=toon('gs%d' % (k % 2) + c, c if k % 2 else '#ffffff', shade=0.65), segs=8, cut=lambda c_, k=k: not (k * PI / 4 - 0.01 <= (math.atan2(c_.y, c_.x) % (2 * PI)) <= (k + 1) * PI / 4 + 0.01))
        make('cube', (x + 0.6, y - 0.8, 0.02), (0.55, 0.95, 0.01), rot=(0, 0, r.uniform(-0.3, 0.3)), mat=toon('toalha%d' % i, ['#ff7fb0', '#7fd0ff', '#ffd23a', '#9b7cf0', '#3cae5a'][i], shade=0.7, tex='fabric'), smooth=False)
        for k in range(3): make('cube', (x + 0.6, y - 1.4 + k * 0.6, 0.025), (0.55, 0.08, 0.01), mat=toon('toalhaf', '#ffffff', flat=True), smooth=False)
    # castelo de areia
    S2 = toon('areiac', '#e0c48a', shade=0.68, tex='sand')
    cx, cy = 3.2, -1.6
    make('cube', (cx, cy, 0.18), (0.45, 0.45, 0.18), mat=S2, smooth=False, bevel=0.03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            make('cylinder', (cx + sx * 0.45, cy + sy * 0.45, 0.32), (0.16, 0.16, 0.32), mat=S2, segs=10)
            make('cone', (cx + sx * 0.45, cy + sy * 0.45, 0.72), (0.18, 0.18, 0.1), mat=S2, segs=10)
    make('cylinder', (cx, cy, 0.55), (0.22, 0.22, 0.2), mat=S2, segs=10)
    make('cube', (cx, cy, 0.95), (0.25, 0.01, 0.12), mat=toon('bandeirinha', '#e2382f', flat=True), smooth=False)
    make('cylinder', (cx - 0.25, cy, 0.85), (0.01, 0.01, 0.25), mat=toon('palito', '#8a5a35', shade=0.6), segs=6)
    # balde e pazinha, isopor, bola, prancha, chinelos, conchas
    make('cylinder', (2.0, 0.6, 0.18), (0.18, 0.18, 0.18), mat=toon('balde', '#2f6fd6', shade=0.62), segs=14)
    make('torus:0.08', (2.0, 0.6, 0.38), (0.18, 0.18, 0.18), mat=toon('alca', '#ffd23a', shade=0.62), segs=14)
    make('cube', (-4.5, 1.8, 0.25), (0.4, 0.28, 0.25), mat=toon('isopor', '#f4f4f4', shade=0.75), smooth=False, bevel=0.04)
    make('cube', (-4.5, 1.8, 0.52), (0.42, 0.3, 0.04), mat=toon('isopt', '#2f6fd6', shade=0.6), smooth=False, bevel=0.02)
    make('sphere', (5.0, 1.5, 0.3), (0.3, 0.3, 0.3), mat=toon('bolap', '#ffd23a', shade=0.65), segs=16)
    make('sphere', (5.0, 1.5, 0.3), (0.302, 0.08, 0.302), mat=toon('bolap2', '#e2382f', shade=0.65), segs=16)
    make('sphere', (-7.5, 5.0, 0.9), (0.28, 0.06, 1.0), rot=(0.0, 0.25, 0.4), mat=toon('prancha', '#ff7f50', shade=0.65), segs=16)
    for k in range(14):
        make('sphere', (r.uniform(-12, 12), r.uniform(-5, 5), 0.02), (0.08, 0.06, 0.03), rot=(0, 0, r.uniform(0, 3)), mat=toon('concha%d' % (k % 3), ['#fbe3d0', '#f4c2a8', '#ffffff'][k % 3], shade=0.75), segs=8)
with D.Junta('praia_rica'): praia_rica()
GENTE = L.crowd(-25, -18, 5.0, rows=1, ytier=1.2, s=1.9, seed=41, fill=0.6, spacing=1.6)
L.crowd_anim(GENTE, NF, seed=5)

# buraco que cresce (b0-b11), monte de areia, agua e rocha no fundo
HB = PD.p(0.0, 0.8, 0.0)
BUR = make('cylinder', (HB[0], HB[1], 0.012), (1.0, 1.0, 0.012), mat=toon('buraco', '#2a1a10', flat=True), segs=32, name='buraco')
BORDA = make('torus:0.12', (HB[0], HB[1], 0.05), (1.0, 1.0, 0.6), mat=toon('bordab', '#c9a872', shade=0.68, tex='sand'), segs=32, name='borda')
MONTE = make('sphere', PD.p(1.9, 1.6, 0.0), (1.0, 0.8, 0.5), mat=toon('monte', '#d9bd85', shade=0.7, tex='sand'), ol=0.015, segs=18, name='monte')
AGUA = make('cylinder', (HB[0], HB[1], 0.02), (1.0, 1.0, 0.01), mat=toon('aguab', '#3a8fd6', shade=0.8, spec=True), segs=32, name='agua_buraco')
ROCHA = make('cylinder', (HB[0], HB[1], 0.022), (1.0, 1.0, 0.01), mat=toon('rochab', '#6a6a72', shade=0.6), segs=12, name='rocha_buraco')
F0a = F[0][0]; F11b = F[11][1]; F45b = F[45][1]
gr = [(0, 0.15), (F0a + 20, 0.25), (F[0][1], 0.45), (F[7][0], 0.45), (F[7][1], 0.85), (F[9][0], 0.95)]
for o in (BUR, BORDA):
    for i in (0, 1): key(o, 'scale', i, gr)
key(MONTE, 'scale', 0, [(0, 0.2), (F[0][1], 0.5), (F[7][1], 1.1)]); key(MONTE, 'scale', 1, [(0, 0.2), (F[0][1], 0.5), (F[7][1], 1.1)])
key(MONTE, 'scale', 2, [(0, 0.15), (F[0][1], 0.4), (F[7][1], 1.0)])
FAG = WT('água', 9); FRO = WT('rocha', 10)
so(AGUA, [(FAG, F[9][1])], 0.85); so(ROCHA, [(FRO, F11b)], 0.8)
# boca do tunel 'de verdade' (b30): anel de aco na areia
TB = PD.p(-8.0, 2.0, 0.0)
with D.Junta('boca_tunel', ol=0.03):
    make('torus:0.18', (TB[0], TB[1], 0.25), (2.2, 2.2, 2.2), mat=STEEL, segs=40)
    make('cylinder', (TB[0], TB[1], 0.02), (2.05, 2.05, 0.02), mat=toon('bocaesc', '#05030a', flat=True), segs=40)
    for k in range(16):
        a = k * 2 * PI / 16
        make('cylinder', (TB[0] + 2.2 * math.cos(a), TB[1] + 2.2 * math.sin(a), 0.42), (0.07, 0.07, 0.05), mat=toon('parafb', '#ffd23a', shade=0.6), segs=8)
    for sx in (-1, 1):
        make('cylinder', (TB[0] + sx * 3.0, TB[1] - 0.6, 1.0), (0.06, 0.06, 1.0), mat=STEEL, segs=6)
        make('sphere', (TB[0] + sx * 3.0, TB[1] - 0.6, 2.05), (0.12, 0.12, 0.12), mat=toon('alerta', '#ff4a2a', flat=True, emit=2.0), segs=8)
    make('cube', (TB[0], TB[1] - 2.9, 1.6), (0.9, 0.04, 0.35), mat=toon('placavac', '#ffd23a', shade=0.65), smooth=False, bevel=0.02)
    make('cylinder', (TB[0], TB[1] - 2.9, 0.65), (0.04, 0.04, 0.65), mat=STEEL, segs=6)
BOCA = bpy.data.objects['boca_tunel']; so(BOCA, [F[30]])

# ---- KOLA: campo de neve no Artico com torre, galpao, caminhoes, canos, caixas, cerca, pinheiros, neve caindo
KO = L.Set('kola', (0, 400), 'day')
L.plane(-90, 90, 310, 490, 0, SNOW)
KO.sky = M.sky_dome((0, 400, 0), 150, '#8fb0d6', '#eef4fa', 'sky_kola')[0]
with D.Junta('kola_fundo', ol=0.02):
    rk = random.Random(12)
    for i in range(6): make('sphere', (-110 + i * 45 + rk.uniform(-8, 8), 400 + 100 + rk.uniform(-10, 10), -6), (35, 18, 16), mat=toon('morron', '#e6eef6', shade=0.8), segs=20)
    for i in range(46):
        x = rk.uniform(-55, 55); y = 400 + rk.uniform(14, 60)
        if abs(x) < 9 and y < 420: continue
        pinheiro(x, y, rk.uniform(5, 10), seed=i)
    for i in range(10):
        x = rk.choice((-1, 1)) * rk.uniform(14, 40); y = 400 + rk.uniform(-14, 10)
        pinheiro(x, y, rk.uniform(4, 8), seed=60 + i)
    for i in range(30): make('sphere', (rk.uniform(-40, 40), 400 + rk.uniform(-20, 40), 0.0), (rk.uniform(0.6, 2.5), rk.uniform(0.6, 2.5), rk.uniform(0.2, 0.6)), mat=SNOW, segs=10)
with D.Junta('kola_poco', ol=0.02):
    torre(4.0, 410.0, 22.0)
    galpao(-9.0, 414.0)
    caminhao(13.0, 404.0, rz=0.3, col='#e8762c'); caminhao(-15.0, 403.0, rz=-0.5, col='#2f6fd6')
    for k in range(9): make('cylinder', (8.5 + (k % 3) * 0.55, 400.5 + (k // 3) * 0.0, 0.3 + (k // 3) * 0.5), (0.27, 0.27, 2.6), rot=(PI / 2, 0, 0.2), mat=STEEL, segs=12)   # pilha de canos
    for k, (x, y, s) in enumerate(((-4.5, 404.0, 0.5), (-3.6, 404.3, 0.4), (-4.1, 404.2, 0.35), (10.5, 407.0, 0.6))):
        zz = 0.85 if k == 2 else 0
        make('cube', (x, y, zz + s), (s, s, s), rot=(0, 0, 0.2 * k), mat=toon('caixak', '#a8743a', shade=0.6, tex='wood'), smooth=False, bevel=0.03)
        make('cube', (x, y, zz + 2 * s + 0.04), (s, s, 0.05), rot=(0, 0, 0.2 * k), mat=SNOW, smooth=False)
    for k in range(-12, 13): make('cube', (k * 2.0, 425.0, 0.6), (0.06, 0.06, 0.6), mat=toon('cercak', '#6a4a30', shade=0.6, tex='wood'), smooth=False)
    for z in (0.4, 0.9): make('cube', (0, 425.0, z), (24.0, 0.04, 0.05), mat=toon('cercak', '#6a4a30', shade=0.6, tex='wood'), smooth=False)
    poste_luz(-6.0, 402.0); poste_luz(9.0, 401.0); poste_luz(-1.0, 418.0)
    make('cylinder', (-12.0, 408.0, 3.5), (0.05, 0.05, 3.5), mat=STEEL, segs=6)                                       # mastro
    make('cube', (-11.4, 408.0, 6.4), (0.6, 0.02, 0.4), mat=toon('bandk', '#c0392b', shade=0.6), smooth=False)
    make('cube', (-3.0, 400.0, 0.05), (1.4, 1.4, 0.05), mat=toon('concreto', '#a8a49c', shade=0.65, tex='concrete'), smooth=False, bevel=0.03)   # base do poco
    make('cylinder', (-3.0, 400.0, 0.25), (0.25, 0.25, 0.2), mat=STEEL, segs=16)                                       # flange do poco
    make('cylinder', (-3.0, 400.0, 0.452), (0.115, 0.115, 0.003), mat=toon('furo', '#05030a', flat=True), segs=16)       # furo de 23 cm
    for k in range(8):
        a = k * PI / 4; make('cylinder', (-3.0 + 0.2 * math.cos(a), 400.0 + 0.2 * math.sin(a), 0.47), (0.02, 0.02, 0.02), mat=STEEL, segs=6)
RULER = empty('regua', (-3.0, 399.72, 0.48))
make('cube', (-3.0, 399.72, 0.48), (0.115, 0.02, 0.012), mat=toon('regua', '#ffd23a', flat=True), parent=RULER)
for k in range(6): make('cube', (-3.115 + k * 0.046, 399.70, 0.49), (0.003, 0.012, 0.012), mat=toon('reguat', '#1d1418', flat=True), parent=RULER)
TAMPA = tampa((-3.0, 400.0, 0.45), 'tampa_kola')
# neve caindo (2 camadas que descem e voltam)
FLOCOS = []
for c in range(2):
    rr = random.Random(30 + c)
    with D.Junta('flocos%d' % c, ol=0):
        for k in range(160): make('sphere', (rr.uniform(-25, 25), 400 + rr.uniform(-10, 30), rr.uniform(0, 30)), (0.07, 0.07, 0.07), mat=toon('floco', '#ffffff', flat=True), segs=5)
    fl = bpy.data.objects['flocos%d' % c]; FLOCOS.append(fl)
    pr = []; t = 0; per = 300 + 60 * c
    while t < NF:
        pr += [(t, 0.0), (t + per - 1, -15.0)]; t += per
    key(fl, 'location', 2, pr)

# ---- TUNEL (b31-b35): aneis com lampadas e trilhos; o anel inteiro corre (o heroi fica parado)
TN = L.Set('tunel', (0, -400), 'dark')
TN.sky = M.sky_dome((0, -400, 0), 60, '#140a06', '#3a1f10', 'sky_tunel')[0]
with D.Junta('aneis', ol=0.02):
    for k in range(110): anel_tunel(-400 + k * 4.0, 3.0, k)
    for j in range(4):
        a = j * PI / 2 + PI / 4
        make('cylinder', (2.85 * math.cos(a), 2.85 * math.sin(a), -180), (0.06, 0.06, 225), mat=STEEL, segs=6)
    rt = random.Random(4)
    for k in range(60):   # pedras nas paredes (estratos)
        a = rt.uniform(0, 2 * PI); z = rt.uniform(-400, 40)
        make('sphere', (3.9 * math.cos(a), 3.9 * math.sin(a), z), (rt.uniform(0.4, 0.9),) * 2 + (rt.uniform(0.3, 1.2),), mat=toon('pedrat%d' % (k % 3), ['#5a4030', '#6a5040', '#4a3428'][k % 3], shade=0.6), segs=8)
ANEIS = bpy.data.objects['aneis']
AN0 = ANEIS.location.copy()
ANEIS.parent = None
off = (0.0, -400.0)
for i in (0, 1): ANEIS.location[i] = AN0[i] + off[i]
TV = (0.0, -400.0, 0.0)
F31a = F[31][0]; F32b = F[32][1]; F35a, F35b = F[35]
# queda: aneis sobem cada vez mais rapido (b31-b32); subida do outro lado: aneis descem freando (b35)
zz = []; z = 0.0; v = 0.05
for f in range(F31a, F32b + 1, 2):
    v = min(1.8, v * 1.045 + 0.01); z += v * 2; zz.append((f, AN0[2] + z))
zt = zz[-1][1]
z = zt; v = 1.8; zz.append((F35a - 1, zt))
for f in range(F35a, F35b + 1, 2):
    v = max(0.02, v * 0.94); z -= v * 2; zz.append((f, z))
key(ANEIS, 'location', 2, [(0, AN0[2])] + [(F31a - 1, AN0[2])] + zz)

# ---- CENTRO DA TERRA (b33, b34, b41): camara de magma, pedras flutuando, setas para todos os lados
CN = L.Set('centro', (0, -800), 'dark')
CN.sky = M.sky_dome((0, -800, 0), 40, '#ff8a2a', '#5a1a08', 'sky_centro')[0]
with D.Junta('magma', ol=0.02):
    rc = random.Random(9)
    for k in range(40):
        a = rc.uniform(0, 2 * PI); e = rc.uniform(-1.2, 1.2); d = rc.uniform(14, 26)
        make('sphere', (d * math.cos(a) * math.cos(e), -800 + d * math.sin(a) * math.cos(e), d * math.sin(e)), (rc.uniform(1, 3.5),) * 3, mat=toon('magma%d' % (k % 3), ['#ffb03a', '#ff6a1a', '#ffd23a'][k % 3], flat=True, emit=1.6), segs=10)
    for k in range(18):
        a = rc.uniform(0, 2 * PI); e = rc.uniform(-0.8, 0.8); d = rc.uniform(5, 11)
        make('sphere', (d * math.cos(a) * math.cos(e), -800 + d * math.sin(a) * math.cos(e), d * math.sin(e)), (rc.uniform(0.3, 0.9),) * 3, rot=(rc.uniform(0, 3), 0, 0), mat=toon('rochac', '#4a3428', shade=0.6), segs=7, smooth=False)
SETAS = []
for k in range(8):
    a = k * 2 * PI / 8; d = Vector((math.cos(a), 0.0, math.sin(a)))
    s = seta(tuple(Vector((0, -800, 1.2)) + d * 0.9), tuple(d), 1.4, '#ffd23a', 0.05, name='seta_c%d' % k)
    SETAS.append(s)
FTO = WT('todos', 34)

# ---- MAR (b36-b38): saida do tunel no meio do Pacifico
with D.Junta('saida_mar', ol=0.03):
    SB = (400.0, 410.0)
    for k in range(18):
        a = k * 2 * PI / 18
        make('sphere', (SB[0] + 2.6 * math.cos(a), SB[1] + 2.6 * math.sin(a), 0.2), (0.75, 0.75, 0.6), rot=(0, 0, a), mat=toon('pedram', '#7a7a82', shade=0.6), segs=8, smooth=False)
    make('cylinder', (SB[0], SB[1], 0.05), (2.1, 2.1, 0.05), mat=toon('bocam', '#05030a', flat=True), segs=32)
    make('torus:0.12', (SB[0], SB[1], 0.6), (2.2, 2.2, 2.2), mat=STEEL, segs=36)
    for k in range(6):
        a = k * PI / 3
        make('sphere', (SB[0] + 2.5 * math.cos(a), SB[1] + 2.5 * math.sin(a), 0.95), (0.12, 0.12, 0.12), mat=toon('lampm', '#ffd46b', flat=True, emit=2.0), segs=8)
L.birds((400, 420), n=10, R=16, z=10, s=1.4, seed=13)
L.clouds((400, 400), n=7, seed=8)
for i, (bx, by, c) in enumerate(((412, 432, '#e2382f'), (386, 440, '#2f6fd6'), (420, 470, '#f0c75e'))):
    bt = L.fishing_boat((bx, by, -0.25), s=1.2, rz=0.4 * i, col=c); L.boat_bob(bt, 0.1, 0.06 + 0.01 * i, i * 1.3)
for i in range(3): make('sphere', (400 - 70 + i * 60, 400 + 120, -6), (22, 10, 11), mat=toon('ilham%d' % i, '#4f8a3c', shade=0.7, tex='grass'), segs=20)
L.lighthouse(372, 460, 9)

# =============================================================== ESPACO (globo)
GC = ES.p(0, 0, 0.0); RG = 3.0
GLO = L.globe(GC, RG, 'terra_b', seed=6)
key(bpy.data.objects['terra_b_tilt'] if 'terra_b_tilt' in bpy.data.objects else GLO, 'rotation_euler', 2, [(0, 0.0), (NF, 0.6)])
# alfinetes e linhas atravessando a Terra
def alfinete(p, col, name):
    e = empty(name, p)
    make('cylinder', tuple(Vector(p) + Vector((0, 0, 0.35))), (0.03, 0.03, 0.35), mat=STEEL, parent=e, segs=6)
    make('sphere', tuple(Vector(p) + Vector((0, 0, 0.75))), (0.14, 0.14, 0.14), mat=toon('alf' + col, col, flat=True, emit=1.3), ol=0.01, parent=e, segs=12)
    return e
PBR = Vector(GC) + Vector((-0.65, -0.55, -0.52)).normalized() * RG          # Brasil (frente, embaixo a esquerda)
PCH = Vector(GC) + Vector((0.75, 0.35, 0.56)).normalized() * RG             # China (atras, em cima)
PPA = Vector(GC) - (PBR - Vector(GC))                                       # antipoda: Pacifico
ALB = alfinete(tuple(PBR), '#3cae5a', 'alf_br')
LIN_CH = haste(tuple(PBR), tuple(PCH), 0.04, toon('linch', '#ff4a2a', flat=True, emit=1.5)); LIN_CH.name = 'lin_china'
LIN_PA = haste(tuple(PBR + (PBR - Vector(GC)) * 0.15), tuple(PPA + (PPA - Vector(GC)) * 0.15), 0.05, toon('linpa', '#ffd23a', flat=True, emit=1.5)); LIN_PA.name = 'lin_pacif'
FCH = WT('china', 2); FPA = WT('pacífico', 3)
so(LIN_CH, [(FCH, F[2][1])]); so(LIN_PA, [(FPA, F[3][1])])
so(ALB, [(F[2][0], F[3][1])])
# polo a polo (b43) e seta de giro (b42)
POLO = haste(tuple(Vector(GC) + Vector((0, 0, -RG * 1.35))), tuple(Vector(GC) + Vector((0, 0, RG * 1.35))), 0.07, toon('linpolo', '#7fe0ff', flat=True, emit=1.6)); POLO.name = 'lin_polo'
FPO = WT('polo', 43); so(POLO, [(FPO, F[43][1])])
GIRO = make('torus:0.03', tuple(Vector(GC) + Vector((0, 0, RG * 0.2))), (RG * 1.25, RG * 1.25, RG * 0.4), mat=toon('giro', '#ffd23a', flat=True, emit=1.4), segs=40, name='giro',
            cut=lambda c: (math.atan2(c.y, c.x) > 2.4))
FGI = WT('gira', 42); so(GIRO, [(FGI, F[42][1])])
key(GIRO, 'rotation_euler', 2, [(FGI, 0.0), (F[42][1], 2.0)])
LIN_DIAG = haste(tuple(Vector(GC) + Vector((-RG * 1.2, -0.2, RG * 0.6))), tuple(Vector(GC) + Vector((RG * 1.2, 0.2, -RG * 0.6))), 0.05, toon('lindiag', '#ff4a2a', flat=True, emit=1.4)); LIN_DIAG.name = 'lin_diag'
so(LIN_DIAG, [(F[42][0], F[42][1])])

# =============================================================== ESTUDIO (estacoes)
def ex(x, y, z=0.0): return EX.p(x, y, z)
# A: corte do chao (b8): areia, terra com minhocas, agua, rocha, e o buraco descendo
marca()
A0 = ex(0, 0, 0.0)
camA = [(3.2, 3.65, '#e8cf98', 'areia'), (2.3, 3.2, '#8a5a35', 'terra'), (1.9, 2.3, '#4a7ab0', 'agua'), (0.0, 1.9, '#6a6a72', 'rocha')]
for z0_, z1_, c, nm in camA:
    make('cube', (A0[0], A0[1], (z0_ + z1_) / 2), (2.2, 1.0, (z1_ - z0_) / 2), mat=toon('corteA' + nm, c, shade=0.62, tex='sand' if nm == 'areia' else None), ol=0.02, smooth=False, name='corteA_' + nm)
rA = random.Random(2)
for k in range(10):   # pedrinhas
    make('sphere', (A0[0] + rA.uniform(-2, 2), A0[1] - 1.0, rA.uniform(0.2, 1.4)), (rA.uniform(0.1, 0.25),) * 3, mat=toon('pedrA', '#4a4a52', shade=0.6), segs=7, smooth=False)
for k in range(12):   # tufos de grama e conchinhas no topo
    make('cone', (A0[0] + rA.uniform(-2, 2), A0[1] + rA.uniform(-0.8, 0.8), 3.8), (0.08, 0.08, 0.18), mat=toon('tufo', '#5aa83c', shade=0.65), segs=6)
MINH = []
for k in range(5):
    m = empty('minhoca%d' % k, (A0[0] - 1.6 + k * 0.75, A0[1] - 1.02, 2.4 + (k % 2) * 0.35))
    for j in range(5):
        make('sphere', (A0[0] - 1.6 + k * 0.75 + j * 0.09, A0[1] - 1.02, 2.4 + (k % 2) * 0.35 + 0.03 * math.sin(j)), (0.07, 0.04, 0.06), mat=toon('minh', '#e88aa0', shade=0.7), ol=0.006, parent=m, segs=8)
    key(m, 'rotation_euler', 1, [(f, 0.3 * math.sin(f * 0.15 + k)) for f in range(F[8][0], F[8][1] + 1, 4)])
    MINH.append(m)
POCO = make('cube', (A0[0], A0[1] - 1.01, 3.65), (0.22, 0.01, 1.0), mat=toon('pocoA', '#1a0e08', flat=True), name='pocoA')
key(POCO, 'scale', 2, [(0, 0.05), (F[8][0], 0.05), (F[8][1], 1.2)])
key(POCO, 'location', 2, [(0, 3.65), (F[8][0], 3.65), (F[8][1], 3.65 - 1.15)])
estacao('est_A', [F[8]])

# B: comparacao de profundidade (b15-b17): chao, Kola (linha vermelha), fossa do oceano
marca()
B0 = ex(-12, 12, 0.0); KM = 0.32
make('cube', (B0[0] - 1.2, B0[1], 4.6 - 13 * KM / 2), (1.2, 0.5, 13 * KM / 2 + 0.2), mat=toon('chaoB', '#8a5a35', shade=0.62), ol=0.02, smooth=False)
make('cube', (B0[0] - 1.2, B0[1], 4.75), (1.2, 0.5, 0.1), mat=toon('gramaB', '#5aa83c', shade=0.62), ol=0.01, smooth=False)
make('cube', (B0[0] + 1.6, B0[1], 4.6 - 11 * KM / 2), (1.4, 0.5, 11 * KM / 2), mat=toon('marB', '#2f6fd6', shade=0.7, spec=True), ol=0.02, smooth=False)
make('cube', (B0[0] + 1.6, B0[1], 4.6 - 11 * KM - 0.3), (1.4, 0.5, 0.3), mat=toon('fundoB', '#3a3020', shade=0.6), ol=0.01, smooth=False)
FOSSA = make('cube', (B0[0] + 1.6, B0[1] - 0.52, 4.6 - 11 * KM / 2), (0.05, 0.01, 11 * KM / 2), mat=toon('fossa', '#7fe0ff', flat=True), name='fossa')
KOLA = make('cylinder', (B0[0] - 1.2, B0[1] - 0.52, 4.6), (0.06, 0.06, 0.5), mat=toon('kolaL', '#ff4a2a', flat=True, emit=1.4), segs=8, name='kola_linha')
F15d = WT('doze', 15)
key(KOLA, 'scale', 2, [(0, 0.02), (F[15][0], 0.02), (F15d + 30, 12.2 * KM)]); key(KOLA, 'location', 2, [(0, 4.6), (F[15][0], 4.6), (F15d + 30, 4.6 - 12.2 * KM / 2)])
for k in range(14):   # marcas de km
    make('cube', (B0[0] - 2.5, B0[1] - 0.51, 4.6 - k * KM), (0.08 if k % 5 else 0.16, 0.01, 0.012), mat=toon('marcaB', '#ffffff', flat=True), smooth=False)
TROFEU = M.lathe([(0, 0.25), (0.08, 0.25), (0.12, 0.08), (0.4, 0.06), (0.45, 0.3), (0.85, 0.38), (0.88, 0.0)], (B0[0] - 1.2, B0[1] - 0.2, 5.0), toon('trofeu', '#e8b830', shade=0.55, spec=True), segs=18, ol=0.015, name='trofeu')
so(TROFEU, [(WT('fundo', 16), F[16][1])])
for k in range(5):   # peixinhos e bolhas no mar
    make('sphere', (B0[0] + 1.0 + k * 0.3, B0[1] - 0.53, 4.2 - k * 0.5), (0.1, 0.01, 0.06), mat=toon('peixeB', '#ffb03a', flat=True), segs=8)
estacao('est_B', [(F[15][0], F[17][1])])

# C: termometro e pedra mole (b19-b20)
marca()
C0 = ex(12, 12, 0.0)
make('cylinder', (C0[0] - 1.0, C0[1], 2.8), (0.16, 0.16, 1.6), mat=toon('tubo', '#eef6ff', shade=0.85, spec=True), ol=0.015, segs=16)
make('sphere', (C0[0] - 1.0, C0[1], 1.1), (0.32, 0.32, 0.32), mat=toon('bulbo', '#e2382f', shade=0.7), ol=0.015, segs=16)
MERC = make('cylinder', (C0[0] - 1.0, C0[1] - 0.05, 1.3), (0.09, 0.09, 1.0), mat=toon('merc', '#e2382f', shade=0.7, emit=1.2), segs=12, name='mercurio')
FCE = WT('cento', 19)
key(MERC, 'scale', 2, [(0, 0.15), (F[19][0], 0.15), (FCE + 30, 1.5)]); key(MERC, 'location', 2, [(0, 1.45), (F[19][0], 1.45), (FCE + 30, 2.8)])
for k in range(9): make('cube', (C0[0] - 0.78, C0[1], 1.5 + k * 0.35), (0.07, 0.01, 0.012), mat=toon('marcaT', '#1d1418', flat=True), smooth=False)
make('cube', (C0[0] + 1.0, C0[1], 0.7), (1.0, 0.8, 0.7), mat=toon('pedestal', '#3a3f4a', shade=0.6), ol=0.015, smooth=False, bevel=0.05)
BLOB = make('sphere', (C0[0] + 1.0, C0[1], 1.95), (0.65, 0.55, 0.55), mat=toon('blob', '#c9573a', shade=0.62), ol=0.015, segs=20, name='pedra_mole')
FMO = WT('mole', 20)
pr0 = [(f, 1.0 + 0.25 * math.sin((f - FMO) * 0.25) * ss(FMO, FMO + 10, f)) for f in range(F[20][0], F[20][1] + 1, 2)]
key(BLOB, 'scale', 0, [(0, 1.0)] + pr0); key(BLOB, 'scale', 2, [(0, 1.0)] + [(f, 2.0 - v) for f, v in pr0])
for k in range(6): make('sphere', (C0[0] + 1.0 + 0.6 * math.cos(k), C0[1] - 0.3, 1.5 + 0.2 * k), (0.12, 0.05, 0.12), mat=toon('calor', '#ffb03a', flat=True, emit=1.5), segs=8, name='calor%d' % k)
estacao('est_C', [(F[19][0], F[20][1])])

# D: laranja (b23-b24)
marca()
D0 = ex(-12, 0, 2.4)
make('cylinder', (D0[0], D0[1], 0.6), (1.6, 1.6, 0.6), mat=toon('mesaD', '#f4f4f4', shade=0.7), ol=0.015, segs=32)
make('cylinder', (D0[0], D0[1], 1.22), (1.4, 1.4, 0.03), mat=toon('pratoD', '#9fd3ff', shade=0.75), ol=0.01, segs=32)
LAR = laranja((D0[0], D0[1], 2.4), 1.1, False, 'laranja_int'); so(LAR, [F[23]])
LAR2 = laranja((D0[0], D0[1], 2.4), 1.1, True, 'laranja_cort'); so(LAR2, [F[24]])
FURO = make('cube', (D0[0], D0[1] - 0.06, 2.4 + 1.1 * 0.985), (0.03, 0.01, 0.06), mat=toon('furoL', '#1a0e08', flat=True), name='furo_laranja')
so(FURO, [(WT('buraco', 24), F[24][1])])
make('cube', (D0[0] + 1.2, D0[1] + 0.3, 1.27), (0.3, 0.04, 0.02), rot=(0, 0, 0.5), mat=STEEL, smooth=False)   # faca
estacao('est_D', [(F[23][0], F[24][1])])

# E: Terra cortada (b4-b6, b25-b29, b39, b40)
marca()
EC = ex(0, 12, 3.2); RE = 2.6
CORTE, CAM = terra_cortada(EC, RE, 'corte')
CTR = Vector(EC) + Vector((0, -0.08, 0))
L_CENTRO = haste(tuple(CTR + Vector((0, 0, RE))), tuple(CTR), 0.045, toon('lincen', '#ffd23a', flat=True, emit=1.5)); L_CENTRO.name = 'lin_centro'
L_OUTRO = haste(tuple(CTR + Vector((0, 0, RE))), tuple(CTR + Vector((0, 0, -RE))), 0.045, toon('linout', '#ff4a2a', flat=True, emit=1.5)); L_OUTRO.name = 'lin_outro'
TUN = haste(tuple(CTR + Vector((0, -0.01, RE * 1.12))), tuple(CTR + Vector((0, -0.01, -RE * 1.12))), 0.11, toon('tunE', '#1a1a22', flat=True)); TUN.name = 'tunel_E'
BOLA = make('sphere', tuple(CTR + Vector((0, -0.05, RE))), (0.13, 0.13, 0.13), mat=toon('bolaE', '#7fe0ff', flat=True, emit=1.6), ol=0.01, segs=12, name='bola_E')
so(L_CENTRO, [(WT('centro', 5), F[5][1])]); so(L_OUTRO, [(WT('outro', 6), F[6][1])])
so(TUN, [(WT('túnel', 29), F[29][1]), (F[39][0], F[40][1])])
so(BOLA, [(F[39][0], F[40][1])])
pend = []
for f in range(F[39][0], F[40][1] + 1, 2):
    t = (f - F[39][0]) / 60.0; pend.append((f, CTR.z + RE * 0.98 * math.cos(2 * PI * t / 2.2)))
key(BOLA, 'location', 2, pend)
# camadas acendem em ordem (b25 manto, b26 nucleo externo, b27 nucleo interno)
DEST = {}
for nm, bb in (('manto', 25), ('nucext', 26), ('nucint', 27)):
    o = make('torus:0.05', (EC[0], EC[1] - 0.12, EC[2]), (RE * {'manto': 0.97, 'nucext': 0.55, 'nucint': 0.19}[nm],) * 3, rot=(PI / 2, 0, 0), mat=toon('dest', '#ffffff', flat=True, emit=2.0), segs=40, name='dest_' + nm)
    so(o, [F[bb]]); DEST[nm] = o
SOLZ = L.sun((EC[0] + 1.3, EC[1] - 0.6, EC[2] + 2.6), 0.4, 'sol_E'); so(SOLZ, [(WT('sol', 27), F[27][1])])
PRESS = []
for k in range(10):
    a = k * 2 * PI / 10; d = Vector((math.cos(a), 0, math.sin(a)))
    s = seta(tuple(CTR + d * 1.25 + Vector((0, -0.2, 0))), tuple(-d), 0.8, '#ff4a2a', 0.04, name='press%d' % k); PRESS.append(s)
# ar no tunel (b40)
AR = []
for k in range(12):
    o = make('sphere', tuple(CTR + Vector((0.0, -0.2, -RE + k * RE / 6))), (0.05, 0.05, 0.05), mat=toon('ar', '#ffffff', flat=True), segs=6, name='ar%d' % k)
    so(o, [(WT('tivesse', 40), F[40][1])]); AR.append(o)
estacao('est_E', [(F[4][0], F[6][1]), (F[25][0], F[29][1]), (F[39][0], F[40][1])])
FPR = WT('pressão', 28)
for o in PRESS:
    so(o, [(FPR, F[28][1])])
    # cones das setas: escondidos junto (pegam a estacao); aparecem so' com a seta

# =============================================================== ELENCO
VT = E.hero(); AM = E.person('amiga', 'AM'); P1 = E.person('prof', 'P1'); P2 = E.person('povo1', 'P2'); RA = E.person('rafa', 'RA')
PA1 = E.hand_prop(VT, 'shovel', 'R'); PA2 = E.hand_prop(AM, 'shovel', 'R')
so(PA1, [(F[0][0], F[0][1]), (F[7][0], F[11][1])]); so(PA2, [(F[7][0], F[10][1])])
E.hat(P2, 'capacete', '#ffd23a'); E.hat(RA, 'capacete', '#e8762c')
E.hand_prop(P1, 'paper', 'L')

# =============================================================== CENAS
HV = PD.p(-1.0, 0.2, 0.0); HA = PD.p(1.1, 0.4, 0.0)
# b0 "Pega uma pa', cava um buraco reto para baixo e nao para nunca mais."
b = 0; a0, a1 = F[b]; fca = WT('cava', b); fba = WT('baixo', b); fnu = WT('nunca', b)
E.S(VT, b, 'dig', HV, expr=[(0, 'determined'), (fnu - a0, 'grin')], face=HB)
E.cam(b, PD.p(-0.2, -3.0, 1.6), PD.p(0.0, 0.8, 0.6), PD.p(-0.4, -4.8, 3.6), PD.p(0.0, 0.8, 0.2), 26, 26, arc=False)
SETAB = seta(PD.p(0.0, 0.5, 2.4), (0, 0, -1), 1.2, '#ffd23a', 0.07, name='seta_baixo'); so(SETAB, [(fba, a1)])
lab('PARA BAIXO', PD.p(0.0, 0.5, 2.75), 0.24, '#ffd23a', fba, a1)
for k in range(8): fx.puff(fca + k * 9, PD.p(0.1, 0.6, 0.25), n=4, size=0.12, spread=0.4, up=0.8, life=20, seed=k)
E.sfx += [(fca, 'dig'), (fca + 18, 'dig'), (fca + 36, 'dig'), (fnu, 'whoosh_mid')]; E.events.append(fnu)

# b1 "Onde voce ia sair?"
b = 1; a0, a1 = F[b]; fsa = WT('sair', b)
E.S(VT, b, 'think', HV, expr='curioso', face='cam', off=-10)
E.close(b, HV, d=2.4, side=0.4, l=30)
lab('ONDE?', (HV[0], HV[1] + 0.3, 2.35), 0.26, '#ffffff', fsa, a1)
E.sfx += [(fsa, 'pop')]

# b2 "Muita gente acha que na China."
b = 2; a0, a1 = F[b]
E.cam(b, (GC[0] - 2.0, GC[1] - 10.5, GC[2] + 1.0), GC, (GC[0] - 1.0, GC[1] - 9.5, GC[2] + 0.8), GC, 26, 26, arc=False)
lab('BRASIL', tuple(PBR + Vector((-0.6, -1.0, -0.4))), 0.32, '#3cff6a', a0 + 4, F[3][1])
lab('CHINA?', tuple(PCH + Vector((0.3, -3.0, 0.6))), 0.4, '#ff4a2a', FCH, a1)
E.sfx += [(a0 + 4, 'pop'), (FCH, 'whoosh_mid')]

# b3 "Mas, saindo do Brasil, voce ia sair no meio do oceano Pacifico, perto da Asia."
b = 3; a0, a1 = F[b]
E.cam(b, (GC[0] - 1.0, GC[1] - 9.5, GC[2] + 0.8), GC, (GC[0] + 1.0, GC[1] - 9.8, GC[2] + 1.6), GC, 26, 26, arc=False)
lab('PACÍFICO', tuple(Vector(GC) + Vector((1.4, -3.4, 2.4))), 0.4, '#ffd23a', FPA, a1)
lab('PERTO DA ÁSIA', tuple(Vector(GC) + Vector((1.4, -3.4, 1.9))), 0.24, '#ffffff', WT('ásia', b), a1)
E.sfx += [(FPA, 'boom_reveal')]; E.events.append(FPA)

# b4 "So' que antes vem um problema: a distancia."
b = 4; a0, a1 = F[b]; fdi = WT('distância', b)
E.cam(b, (EC[0] + 0.8, EC[1] - 10.5, EC[2] + 0.6), EC, (EC[0] + 0.3, EC[1] - 9.5, EC[2] + 0.5), EC, 26, 26, arc=False)
lab('DISTÂNCIA', (EC[0], EC[1] - 1.0, EC[2] + RE + 0.55), 0.36, '#ffd23a', fdi, a1)
E.sfx += [(fdi, 'whoosh_low')]

# b5 "Ate' o centro da Terra sao mais de seis mil quilometros."
b = 5; a0, a1 = F[b]; fse = WT('seis', b)
E.cam(b, (EC[0] + 0.3, EC[1] - 9.5, EC[2] + 0.5), EC, (EC[0] + 0.2, EC[1] - 9.0, EC[2] + 0.5), EC, 26, 26, arc=False)
lab('+6.000 KM', (EC[0] + 1.25, EC[1] - 0.5, EC[2] + 1.3), 0.3, '#ffd23a', fse, a1)
E.sfx += [(WT('centro', b), 'whoosh_mid'), (fse, 'chaching')]

# b6 "Ate' o outro lado, quase treze mil."
b = 6; a0, a1 = F[b]; ftr = WT('treze', b)
E.cam(b, (EC[0] + 0.2, EC[1] - 10.0, EC[2] + 0.5), EC, (EC[0] + 0.2, EC[1] - 10.6, EC[2] + 0.5), EC, 26, 26, arc=False)
lab('≈13.000 KM', (EC[0] + 1.35, EC[1] - 0.5, EC[2] - 1.3), 0.3, '#ff4a2a', ftr, a1)
E.sfx += [(ftr, 'chaching')]; E.events.append(ftr)

# b7 "Entao voce e a Bia comecam a cavar."
b = 7; a0, a1 = F[b]; fbi = WT('bia', b); fcv = WT('cavar', b)
E.S(VT, b, 'dig', HV, expr='determined', face=HB)
E.S(AM, b, 'dig', HA, expr='happy', face=HB, ph=1.3)
E.cam(b, PD.p(0.6, -5.2, 2.6), PD.p(0.0, 0.6, 0.8), PD.p(-0.3, -4.6, 2.4), PD.p(0.0, 0.6, 0.8), 26, 26, arc=False)
lab('BIA', (HA[0], HA[1] + 0.2, 2.3), 0.2, '#ffffff', fbi, a1)
for k in range(10): fx.puff(fcv + k * 8, PD.p((-1) ** k * 0.4, 0.7, 0.3), n=4, size=0.12, spread=0.5, up=0.9, life=22, seed=10 + k)
E.sfx += [(fcv + k * 14, 'dig') for k in range(4)]

# b8 "Os primeiros metros sao faceis: areia, terra e muita minhoca."  corte do chao
b = 8; a0, a1 = F[b]; far = WT('areia', b); fte = WT('terra', b); fmi = WT('minhoca', b)
E.cam(b, (A0[0] + 0.8, A0[1] - 8.0, 3.0), (A0[0], A0[1], 2.4), (A0[0] + 0.3, A0[1] - 7.2, 2.6), (A0[0], A0[1], 2.2), 26, 26, arc=False)
lab('AREIA', (A0[0] + 1.5, A0[1] - 1.1, 3.4), 0.22, '#ffffff', far, a1)
lab('TERRA', (A0[0] + 1.5, A0[1] - 1.1, 2.55), 0.22, '#ffffff', fte, a1)
lab('MINHOCA', (A0[0] - 1.1, A0[1] - 1.1, 1.95), 0.2, '#ff9fb5', fmi, a1)
E.sfx += [(far, 'pop'), (fte, 'pop'), (fmi, 'pop')]

# b9 "Mais um pouco, e ja' pode aparecer agua no fundo do buraco."
b = 9; a0, a1 = F[b]
E.S(VT, b, 'shocked', HV, expr='shocked', face=HB)
E.S(AM, b, 'point', HA, expr='happy', face=HB)
E.cam(b, PD.p(0.0, -2.6, 3.4), PD.p(0.0, 0.8, 0.0), PD.p(0.0, -2.2, 3.2), PD.p(0.0, 0.8, 0.0), 26, 26, arc=False)
lab('ÁGUA!', PD.p(0.0, 0.6, 1.2), 0.24, '#7fd0ff', FAG, a1)
for k in range(3): fx.splash(FAG + 4 + k * 10, PD.p(0.0, 0.8, 0.05), n=10, speed=1.6, seed=k, size=0.06)
E.sfx += [(FAG, 'splash')]

# b10 "E ai' comeca a rocha dura."
b = 10; a0, a1 = F[b]
E.S(VT, b, 'dig', HV, expr=[(0, 'strain'), (FRO - a0 + 4, 'pain')], face=HB)
E.S(AM, b, 'dig', HA, expr=[(0, 'strain'), (FRO - a0 + 6, 'shocked')], face=HB, ph=1.3)
E.cam(b, PD.p(0.4, -3.6, 2.0), PD.p(0.0, 0.6, 0.9), PD.p(0.2, -3.2, 1.9), PD.p(0.0, 0.6, 0.9), 26, 26, arc=False)
lab('ROCHA DURA', PD.p(0.0, 0.8, 2.6), 0.26, '#b8b2aa', FRO, a1)
for k in range(4): fx.sparks(FRO + 2 + k * 12, PD.p(0.0, 0.8, 0.1), n=10, speed=2.0, seed=k, up=1.0)
E.shake.append((FRO + 2, 8, 0.03))
E.sfx += [(FRO + 2, 'clink'), (FRO + 14, 'clink'), (FRO + 26, 'clink')]

# b11 "Com a pa', voce nunca ia passar disso. Entao vamos chamar as maquinas."
b = 11; a0, a1 = F[b]; fma = WT('máquinas', b)
E.S(VT, b, 'facepalm', HV, expr='worried', face='cam', f1=fma - 8)
E.S(VT, b, 'point_up', HV, expr='determined', face='cam', f0=fma - 8)
E.S(AM, b, 'tired', HA, expr='panting', face=VT)
E.two(b, HV, HA, d=3.3, h=1.4, side=0.2, l=28)
lab('MÁQUINAS!', PD.p(0.0, 0.6, 2.5), 0.26, '#ffd23a', fma, a1)
E.sfx += [(fma, 'whip')]

# b12 "Essa tentativa ja' aconteceu de verdade."  Kola, plano aberto
b = 12; a0, a1 = F[b]; fve = WT('verdade', b)
E.cam(b, (-8.0, 372.0, 5.0), (2.0, 410.0, 8.0), (-5.0, 375.0, 4.4), (2.0, 410.0, 7.5), 22, 22, arc=False)
lab('DE VERDADE', (0.0, 395.0, 9.5), 0.8, '#ffffff', fve, a1)
for k in range(10): fx.puff(a0 + k * 12, (-6.3, 415.0, 9.2), n=2, size=0.5, spread=0.4, up=1.2, life=50, seed=k)
E.sfx += [(a0 + 3, 'whoosh_low'), (fve, 'boom_reveal')]; E.events.append(fve)

# b13 "Em 1970, cientistas da Uniao Sovietica comecaram a furar o chao perto do Artico."
b = 13; a0, a1 = F[b]; fmil = WT('mil', b); fso = WT('soviética', b); fart = WT('ártico', b)
E.S(P1, b, 'present', (-1.2, 403.0, 0.0), expr='proud', face='cam', off=-15)
E.S(P2, b, 'point', (1.0, 402.5, 0.0), expr='determined', face=(4.0, 410.0, 6.0))
E.S(RA, b, 'idle', (2.6, 407.6, 1.25), expr='serious', face=(4.0, 410.0, 3.0))
E.cam(b, (0.2, 394.5, 2.6), (1.0, 404.0, 2.4), (0.6, 395.5, 2.4), (1.2, 404.0, 2.4), 24, 24, arc=False)
lab('1970', (-1.2, 403.2, 2.7), 0.36, '#ffd23a', fmil, a1)
lab('UNIÃO SOVIÉTICA', (0.6, 402.6, 3.15), 0.22, '#ffffff', fso, a1)
lab('ÁRTICO', (0.6, 402.6, 3.55), 0.26, '#7fe0ff', fart, a1)
E.sfx += [(fmil, 'pop'), (fso, 'pop'), (fart, 'whoosh_mid')]

# b14 "Eles passaram quase vinte anos perfurando."
b = 14; a0, a1 = F[b]; fvi = WT('vinte', b)
E.S(P2, b, 'push', (2.4, 408.0, 1.25), expr='strain', face=(4.0, 410.0, 2.0))
E.S(RA, b, 'tired', (5.8, 407.6, 1.25), expr='panting', face='cam')
E.cam(b, (-3.0, 396.0, 3.0), (4.0, 410.0, 6.0), (-2.0, 395.0, 3.4), (4.0, 410.0, 8.0), 24, 24, arc=False)
lab('20 ANOS', (4.0, 404.0, 7.0), 0.6, '#ffd23a', fvi, a1)
E.sfx += [(a0 + 3, 'rumble'), (fvi, 'chaching')]

# b15 "E chegaram a pouco mais de doze quilometros."
b = 15; a0, a1 = F[b]
E.cam(b, (B0[0] + 0.2, B0[1] - 8.6, 3.4), (B0[0] + 0.2, B0[1], 3.0), (B0[0] + 0.2, B0[1] - 8.0, 3.3), (B0[0] + 0.2, B0[1], 3.0), 26, 26, arc=False)
lab('12,2 KM', (B0[0] - 1.2, B0[1] - 0.6, 5.5), 0.32, '#ff4a2a', F15d, a1)
E.sfx += [(F15d, 'whoosh_mid'), (F15d + 30, 'impact_soft')]

# b16 "E' o buraco mais fundo ja' feito pelo ser humano."
b = 16; a0, a1 = F[b]; ffu = WT('fundo', b)
E.cam(b, (B0[0] - 1.0, B0[1] - 6.4, 4.4), (B0[0] - 1.1, B0[1], 4.6), (B0[0] - 1.1, B0[1] - 5.8, 4.5), (B0[0] - 1.1, B0[1], 4.7), 26, 26, arc=False)
lab('RECORDE', (B0[0] - 1.1, B0[1] - 0.6, 6.2), 0.32, '#ffd23a', ffu, a1)
E.sfx += [(ffu, 'chaching')]

# b17 "Mais fundo ate' que o ponto mais fundo do oceano."
b = 17; a0, a1 = F[b]; foc = WT('oceano', b)
E.cam(b, (B0[0] + 0.3, B0[1] - 8.6, 3.2), (B0[0] + 0.2, B0[1], 3.0), (B0[0] + 0.3, B0[1] - 8.2, 3.2), (B0[0] + 0.2, B0[1], 3.0), 26, 26, arc=False)
lab('OCEANO: 11 KM', (B0[0] + 1.6, B0[1] - 0.6, 5.3), 0.24, '#7fe0ff', foc, a1)
lab('12,2 KM', (B0[0] - 1.2, B0[1] - 0.6, 5.3), 0.24, '#ff4a2a', a0, a1)
E.sfx += [(foc, 'pop')]

# b18 "E ele e' fininho: so' uns vinte e tres centimetros de largura."
b = 18; a0, a1 = F[b]; fvt = WT('vinte', b)
so(RULER, [(fvt, a1)])
E.S(P2, b, 'kneel', (-2.2, 399.4, 0.0), expr='curioso', face=(-3.0, 400.0, 0.4))
E.cam(b, (-3.0, 398.0, 1.4), (-3.0, 400.0, 0.4), (-3.0, 398.6, 1.15), (-3.0, 400.0, 0.4), 30, 30, arc=False)
lab('23 CM', (-3.0, 399.6, 0.95), 0.14, '#ffd23a', fvt, a1)
E.sfx += [(fvt, 'ding')]

# b19 "La' embaixo, a rocha estava a 180 graus."
b = 19; a0, a1 = F[b]
E.cam(b, (C0[0] + 0.0, C0[1] - 7.0, 2.6), (C0[0], C0[1], 2.2), (C0[0] - 0.3, C0[1] - 6.4, 2.6), (C0[0] - 0.3, C0[1], 2.3), 26, 26, arc=False)
lab('180 °C', (C0[0] - 1.0, C0[1] - 0.4, 4.85), 0.32, '#ff4a2a', FCE, a1)
E.sfx += [(FCE, 'rumble')]

# b20 "Tao quente que a pedra ficava mole, quase como massinha."
b = 20; a0, a1 = F[b]; fms = WT('massinha', b)
E.cam(b, (C0[0] + 1.2, C0[1] - 4.6, 2.6), (C0[0] + 1.0, C0[1], 1.9), (C0[0] + 1.0, C0[1] - 4.2, 2.5), (C0[0] + 1.0, C0[1], 1.9), 28, 28, arc=False)
lab('MOLE', (C0[0] + 1.0, C0[1] - 0.6, 3.0), 0.3, '#ffb03a', FMO, a1)
lab('MASSINHA', (C0[0] + 1.0, C0[1] - 0.6, 2.65), 0.2, '#ffffff', fms, a1)
E.sfx += [(FMO, 'swish'), (fms, 'pop')]

# b21 "Eles desistiram, e o buraco foi fechado com uma tampa de metal."
b = 21; a0, a1 = F[b]; fta = WT('tampa', b)
key(TAMPA, 'location', 2, [(0, 0.45), (fta - 1, 0.45 + 3.0), (fta + 10, 0.45)])
so(TAMPA, [(fta - 1, NF)])
E.S(P1, b, 'sad', (-1.6, 399.6, 0.0), expr='sad', face=(-3.0, 400.0, 0.3))
E.S(P2, b, 'cross', (-4.3, 399.8, 0.0), expr='sad', face=(-3.0, 400.0, 0.3))
E.cam(b, (-3.0, 395.2, 1.8), (-3.0, 400.0, 0.9), (-3.0, 395.8, 1.6), (-3.0, 400.0, 0.8), 26, 26, arc=False)
lab('TAMPA DE METAL', (-3.0, 399.4, 2.4), 0.2, '#b8b2aa', fta, a1)
E.sfx += [(fta + 10, 'impact'), (fta + 14, 'clink')]

# b22 "Teve ate' lenda de que gravaram gritos la' dentro. Era mentira."
b = 22; a0, a1 = F[b]; fgr = WT('gritos', b); fme = WT('mentira', b)
E.cam(b, (-3.0, 396.6, 1.4), (-3.0, 400.0, 0.7), (-3.0, 397.0, 1.3), (-3.0, 400.0, 0.7), 28, 28, arc=False)
for k in range(3):
    o = make('torus:0.06', (-3.0, 400.0, 0.9 + k * 0.35), (0.6 + k * 0.3,) * 2 + (0.2,), mat=toon('onda', '#c8b4ff', flat=True, emit=1.4), segs=24, name='onda%d' % k)
    so(o, [(fgr + k * 4, fme)])
lab('AAAAH!', (-3.0, 399.4, 1.75), 0.24, '#c8b4ff', fgr, fme)
lab('MENTIRA', (-3.0, 399.2, 1.4), 0.36, '#ff2a2a', fme, a1)
E.shake.append((fme, 8, 0.03))
E.sfx += [(fgr, 'gasp'), (fme, 'impact')]; E.events.append(fme)

# b23 "Agora a parte que assusta: doze quilometros nao e' quase nada."
b = 23; a0, a1 = F[b]; fdz = WT('doze', b); fna = WT('nada', b)
E.cam(b, (D0[0] + 0.5, D0[1] - 6.6, 3.0), D0, (D0[0] + 0.2, D0[1] - 6.0, 2.9), D0, 26, 26, arc=False)
lab('12 KM', (D0[0], D0[1] - 1.2, D0[2] + 1.75), 0.3, '#ff4a2a', fdz, a1)
lab('QUASE NADA', (D0[0], D0[1] - 1.2, D0[2] - 1.45), 0.24, '#ffffff', fna, a1)
E.sfx += [(fdz, 'pop'), (fna, 'swish')]

# b24 "Se a Terra fosse uma laranja, esse buraco nem passaria da casca."
b = 24; a0, a1 = F[b]; fla = WT('laranja', b); fcs = WT('casca', b)
E.cam(b, (D0[0] + 0.3, D0[1] - 5.4, 3.4), (D0[0], D0[1], 2.9), (D0[0] + 0.1, D0[1] - 3.6, 3.6), (D0[0], D0[1], 3.35), 26, 26, arc=False)
lab('TERRA = LARANJA', (D0[0], D0[1] - 1.2, D0[2] + 1.75), 0.2, '#ffd23a', fla, fcs)
lab('NEM PASSA DA CASCA', (D0[0], D0[1] - 1.2, D0[2] + 1.6), 0.16, '#ffffff', fcs, a1)
SETF = seta((D0[0] + 0.6, D0[1] - 0.2, D0[2] + 1.55), (-0.6, 0, -0.35), 0.6, '#ff4a2a', 0.03, name='seta_furo'); so(SETF, [(fcs, a1)])
E.sfx += [(fla, 'pop'), (fcs, 'ding')]; E.events.append(fcs)

# b25 "Embaixo da casca vem o manto, rocha quente que se mexe bem devagar, por quase tres mil quilometros."
b = 25; a0, a1 = F[b]; fmn = WT('manto', b); ftm = WT('três', b)
E.cam(b, (EC[0] + 1.0, EC[1] - 9.4, EC[2] + 0.6), EC, (EC[0] + 0.5, EC[1] - 8.8, EC[2] + 0.6), EC, 26, 26, arc=False)
lab('MANTO', (EC[0] - 0.4, EC[1] - 0.5, EC[2] + 2.0), 0.3, '#ff8a5a', fmn, a1)
lab('≈2.900 KM', (EC[0] - 0.4, EC[1] - 0.5, EC[2] + 1.62), 0.2, '#ffffff', ftm, a1)
E.sfx += [(fmn, 'pop'), (ftm, 'chaching')]

# b26 "Depois vem o nucleo de fora, um mar de ferro derretido."
b = 26; a0, a1 = F[b]; fnc = WT('núcleo', b); ffe = WT('ferro', b)
E.cam(b, (EC[0] + 0.5, EC[1] - 7.6, EC[2] + 0.4), EC, (EC[0] + 0.3, EC[1] - 7.0, EC[2] + 0.3), EC, 26, 26, arc=False)
lab('NÚCLEO EXTERNO', (EC[0], EC[1] - 0.5, EC[2] + 1.75), 0.22, '#ffb03a', fnc, a1)
lab('FERRO DERRETIDO', (EC[0], EC[1] - 0.5, EC[2] - 1.75), 0.2, '#ffffff', ffe, a1)
E.sfx += [(fnc, 'pop'), (ffe, 'rumble')]

# b27 "E no meio, uma bola de ferro solido quase tao quente quanto a superficie do Sol."
b = 27; a0, a1 = F[b]; fso27 = WT('sol', b); ffe27 = WT('ferro', b)
E.cam(b, (EC[0] + 0.4, EC[1] - 7.4, EC[2] + 0.5), (EC[0] + 0.3, EC[1], EC[2] + 0.3), (EC[0] + 0.4, EC[1] - 7.0, EC[2] + 0.5), (EC[0] + 0.3, EC[1], EC[2] + 0.3), 26, 26, arc=False)
lab('FERRO SÓLIDO', (EC[0] + 0.3, EC[1] - 0.5, EC[2] - 0.85), 0.2, '#ffd23a', ffe27, a1)
lab('≈ SOL', (EC[0] + 1.3, EC[1] - 0.8, EC[2] + 2.05), 0.22, '#ffd23a', fso27, a1)
E.sfx += [(ffe27, 'pop'), (fso27, 'boom_reveal')]; E.events.append(fso27)

# b28 "A pressao la' e' mais de tres milhoes de vezes a do ar aqui em cima."
b = 28; a0, a1 = F[b]; ftr28 = WT('três', b)
E.cam(b, (EC[0] + 0.2, EC[1] - 6.2, EC[2] + 0.3), CTR, (EC[0] + 0.1, EC[1] - 5.6, EC[2] + 0.2), CTR, 26, 26, arc=False)
lab('PRESSÃO', (EC[0], EC[1] - 0.6, EC[2] + 1.65), 0.24, '#ff4a2a', FPR, a1)
lab('3 MILHÕES X', (EC[0], EC[1] - 0.6, EC[2] - 1.65), 0.24, '#ffffff', ftr28, a1)
E.shake.append((ftr28, 10, 0.025))
E.sfx += [(FPR, 'rumble'), (ftr28, 'impact')]

# b29 "Mas vamos imaginar que da' para fazer o tunel, com paredes que aguentam tudo."
b = 29; a0, a1 = F[b]; ftu = WT('túnel', b)
E.cam(b, (EC[0] + 0.8, EC[1] - 9.6, EC[2] + 0.8), EC, (EC[0] + 0.3, EC[1] - 9.0, EC[2] + 0.6), EC, 26, 26, arc=False)
lab('TÚNEL', (EC[0] + 0.95, EC[1] - 0.6, EC[2] + RE + 0.45), 0.3, '#ffd23a', ftu, a1)
E.sfx += [(ftu, 'whoosh_mid')]

# b30 "Tiram o ar la' de dentro, e voce pula."  a boca do tunel na praia
b = 30; a0, a1 = F[b]; fpu = WT('pula', b)
PJ = PD.p(-8.0, 0.0, 0.0)
def pulo(f, f0=fpu):
    g = f - f0
    if g < 0: return Vector(PJ)
    t = min(1.0, g / 16.0)
    return Vector((PJ[0], lerp(PJ[1], TB[1], t), max(-3.0, 1.2 * math.sin(min(PI, t * PI)) - (3.0 * max(0.0, (g - 10) / 10.0) ** 2))))
E.S(VT, b, 'idle', PJ, expr='determined', face=TB, f1=fpu - 6)
E.S(VT, b, 'jumpup', pulo, expr='grin', face=TB, f0=fpu - 6)
E.cam(b, PD.p(-5.0, -5.8, 2.6), PD.p(-8.0, 1.5, 0.8), PD.p(-6.0, -5.0, 3.4), PD.p(-8.0, 2.0, 0.4), 24, 24, arc=False)
lab('SEM AR', (TB[0], TB[1] - 2.9, 2.2), 0.26, '#1d1418', WT('tiram', b), a1)
E.sfx += [(fpu, 'whoosh_mid'), (fpu + 14, 'whoosh_low')]; E.events.append(fpu)

# b31 "No comeco, voce cai cada vez mais rapido."  tunel
b = 31; a0, a1 = F[b]; fra = WT('rápido', b)
E.S(VT, b, 'scared', TV, expr='shocked', face='cam')
E.cam(b, (0.4, -402.4, 0.6), (0.0, -400.0, 0.7), (0.2, -402.2, 0.4), (0.0, -400.0, 0.6), 30, 30, arc=False)
lab('CADA VEZ MAIS RÁPIDO', (0.0, -400.6, 2.2), 0.13, '#ffd23a', fra, a1)
E.sfx += [(a0 + 2, 'whoosh_low'), (fra, 'whoosh_mid')]

# b32 "No meio da Terra, passaria de 20 mil km por hora."
b = 32; a0, a1 = F[b]; fvi32 = WT('vinte', b)
E.S(VT, b, 'scared', TV, expr='scared', face='cam')
E.cam(b, (-0.3, -402.0, 1.0), (0.0, -400.0, 0.9), (-0.2, -401.8, 0.9), (0.0, -400.0, 0.9), 30, 30, arc=False)
lab('20.000 KM/H', (0.0, -400.6, 2.25), 0.18, '#ff4a2a', fvi32, a1)
E.shake.append((fvi32, a1 - fvi32, 0.03))
E.sfx += [(fvi32, 'boom'), (fvi32 + 20, 'whoosh_mid')]; E.events.append(fvi32)

# b33 "E ai' acontece uma coisa estranha: no centro, voce nao pesa nada."  centro da Terra
b = 33; a0, a1 = F[b]; fpe = WT('nada', b)
PC = (0.0, -800.0, 0.2)
def flutua(f): return Vector((0.0, -800.0, 0.2 + 0.15 * math.sin(f * 0.06)))
E.S(VT, b, 'arms_open', flutua, expr=[(0, 'curioso'), (fpe - a0, 'grin')], face='cam', rz=0.0)
E.cam(b, (0.6, -804.2, 1.6), (0.0, -800.0, 1.2), (0.3, -803.6, 1.5), (0.0, -800.0, 1.2), 26, 26, arc=False)
lab('PESO ZERO', (0.0, -800.4, 2.6), 0.24, '#ffffff', fpe, a1)
E.sfx += [(a0 + 2, 'whoosh_low'), (fpe, 'ding')]

# b34 "A Terra puxa voce igual para todos os lados."
b = 34; a0, a1 = F[b]
for s in SETAS: so(s, [(FTO - 4, a1)])
E.S(VT, b, 'idle', flutua, expr='curioso', face='cam')
E.cam(b, (0.3, -805.4, 1.3), (0.0, -800.0, 1.2), (0.2, -805.0, 1.3), (0.0, -800.0, 1.2), 26, 26, arc=False)
lab('PUXA IGUAL', (0.0, -800.6, 3.1), 0.24, '#ffd23a', FTO, a1)
E.sfx += [(FTO, 'pop')]

# b35 "Depois, voce vai freando enquanto sobe do outro lado."
b = 35; a0, a1 = F[b]; ffr = WT('freando', b)
E.S(VT, b, 'arms_open', TV, expr='happy', face='cam', rz=PI)
E.cam(b, (0.2, -402.3, 0.4), (0.0, -400.0, 0.8), (0.3, -402.4, 0.6), (0.0, -400.0, 0.9), 30, 30, arc=False)
lab('FREANDO', (0.0, -400.6, 2.2), 0.2, '#7fe0ff', ffr, a1)
E.sfx += [(ffr, 'swish')]

# b36 "Em uns quarenta minutos, voce chega na saida, no meio do mar."
b = 36; a0, a1 = F[b]; fqu = WT('quarenta', b); fmar = WT('mar', b)
PS = (400.0, 410.0, 0.0)
def sobe(f, f0=fmar - 12):
    g = f - f0
    return Vector((PS[0], PS[1], max(-2.5, min(2.6, -2.5 + g * 0.3))))
E.S(VT, b, 'arms_open', sobe, expr='happy', face='cam')
E.cam(b, (396.0, 395.0, 4.0), (400.0, 410.0, 1.0), (397.5, 397.0, 3.2), (400.0, 410.0, 1.6), 24, 24, arc=False)
lab('≈ 40 MIN', (400.0, 408.0, 4.6), 0.36, '#ffd23a', fqu, a1)
lab('PACÍFICO', (400.0, 408.0, 4.05), 0.24, '#ffffff', fmar, a1)
for k in range(3): fx.splash(fmar + k * 6, (400.0, 410.0, 0.3), n=14, speed=2.6, seed=k, size=0.08)
E.sfx += [(fqu, 'chaching'), (fmar, 'splash')]

# b37 "E para bem na boca do buraco, como uma bola no alto de um arremesso."
b = 37; a0, a1 = F[b]; fbo = WT('boca', b)
def topo(f): return Vector((400.0, 410.0, 2.6 + 0.05 * math.sin(f * 0.1)))
E.S(VT, b, 'scared', topo, expr='worried', face='cam')
E.cam(b, (401.0, 405.0, 3.2), (400.0, 410.0, 3.4), (400.6, 405.6, 3.3), (400.0, 410.0, 3.5), 26, 26, arc=False)
lab('PAROU!', (400.0, 409.5, 5.1), 0.26, '#ffffff', fbo, a1)
ARCO = make('torus:0.02', (401.6, 409.8, 3.0), (1.0, 1.0, 1.0), rot=(PI / 2, 0, 0), mat=toon('arco', '#ffd23a', flat=True), segs=32, name='arco', cut=lambda c: c.y < 0)
BOLA2 = make('sphere', (401.6, 409.7, 4.0), (0.14, 0.14, 0.14), mat=toon('bolinha', '#ff4a2a', flat=True), ol=0.01, segs=12, name='bolinha')
fb = WT('bola', b); so(ARCO, [(fb, a1)]); so(BOLA2, [(fb, a1)])
E.sfx += [(fbo, 'ding'), (fb, 'pop')]

# b38 "Se ninguem te segurar, voce cai de volta."
b = 38; a0, a1 = F[b]; fcai = WT('cai', b)
def volta(f, f0=fcai):
    g = f - f0
    return Vector((400.0, 410.0, 2.6 if g < 0 else max(-3.5, 2.6 - 0.02 * g * g)))
E.S(VT, b, 'scared', volta, expr='shocked', face='cam')
E.cam(b, (400.6, 402.4, 3.0), (400.0, 410.0, 2.0), (400.4, 402.8, 2.6), (400.0, 410.0, 1.2), 26, 26, arc=False)
lab('CAI DE VOLTA', (400.0, 409.0, 4.4), 0.24, '#ff4a2a', fcai, a1)
fx.splash(fcai + 14, (400.0, 410.0, 0.3), n=18, speed=2.8, seed=7, size=0.09)
E.sfx += [(fcai, 'whoosh_mid'), (fcai + 14, 'splash')]

# b39 "E fica indo e voltando para sempre, como um pendulo."
b = 39; a0, a1 = F[b]; fpd = WT('pêndulo', b)
E.cam(b, (EC[0] + 0.6, EC[1] - 9.0, EC[2] + 0.4), EC, (EC[0] + 0.4, EC[1] - 8.6, EC[2] + 0.4), EC, 26, 26, arc=False)
lab('PÊNDULO', (EC[0] + 1.6, EC[1] - 0.6, EC[2] + 0.2), 0.28, '#7fe0ff', fpd, a1)
lab('PARA SEMPRE', (EC[0] - 1.7, EC[1] - 0.6, EC[2] - 0.2), 0.2, '#ffffff', WT('sempre', b), a1)
E.sfx += [(fpd, 'ding')]

# b40 "Ah, e se o tunel tivesse ar?"
b = 40; a0, a1 = F[b]; fti = WT('tivesse', b)
E.cam(b, (EC[0] + 0.3, EC[1] - 7.6, EC[2] + 0.3), EC, (EC[0] + 0.2, EC[1] - 7.0, EC[2] + 0.3), EC, 26, 26, arc=False)
lab('COM AR?', (EC[0], EC[1] - 0.6, EC[2] + RE + 0.4), 0.3, '#ffffff', fti, a1)
E.sfx += [(fti, 'whoosh_low')]

# b41 "O vento ia te frear, e voce ia acabar parado, flutuando no centro da Terra."
b = 41; a0, a1 = F[b]; fve41 = WT('vento', b); ffl = WT('flutuando', b)
E.S(VT, b, 'sit', flutua, expr=[(0, 'worried'), (ffl - a0, 'sleep')], face='cam')
E.cam(b, (0.8, -804.6, 1.8), (0.0, -800.0, 1.0), (0.4, -804.0, 1.6), (0.0, -800.0, 1.0), 26, 26, arc=False)
lab('PARADO NO CENTRO', (0.0, -800.5, 2.4), 0.17, '#ffd23a', ffl, a1)
for k in range(6): fx.puff(fve41 + k * 6, (-1.5, -800.0, 1.0 + 0.2 * k), n=2, size=0.12, spread=0.2, up=0.0, life=30, seed=k, drift=(1.5, 0, 0))
E.sfx += [(fve41, 'whoosh_mid'), (ffl, 'ding')]

# b42 "E tem mais um detalhe: a Terra gira, e as paredes iam te empurrar de lado."
b = 42; a0, a1 = F[b]; fpar = WT('paredes', b)
E.cam(b, (GC[0] + 1.2, GC[1] - 11.0, GC[2] + 2.4), GC, (GC[0] + 0.4, GC[1] - 10.2, GC[2] + 1.8), GC, 26, 26, arc=False)
lab('A TERRA GIRA', (GC[0], GC[1] - 3.4, GC[2] + 3.0), 0.34, '#ffd23a', FGI, a1)
lab('EMPURRA DE LADO', (GC[0], GC[1] - 3.4, GC[2] - 2.9), 0.26, '#ff4a2a', fpar, a1)
E.sfx += [(FGI, 'whoosh_mid'), (fpar, 'impact_soft')]

# b43 "Por isso, o tunel perfeito teria que ligar um polo ao outro."
b = 43; a0, a1 = F[b]
E.cam(b, (GC[0] + 0.6, GC[1] - 12.5, GC[2] + 0.4), GC, (GC[0] + 0.3, GC[1] - 12.0, GC[2] + 0.3), GC, 26, 26, arc=False)
lab('POLO NORTE', (GC[0] + 1.4, GC[1] - 1.0, GC[2] + RG * 1.25), 0.26, '#7fe0ff', FPO, a1)
lab('POLO SUL', (GC[0] + 1.4, GC[1] - 1.0, GC[2] - RG * 1.25), 0.26, '#7fe0ff', FPO + 8, a1)
E.sfx += [(FPO, 'boom_reveal')]; E.events.append(FPO)

# b44 "Por enquanto, o mais fundo que a gente chegou foram aqueles doze quilometros."  Kola ao entardecer
b = 44; a0, a1 = F[b]; fdz44 = WT('doze', b)
E.S(VT, b, 'kneel', (-2.2, 399.2, 0.0), expr='curioso', face=(-3.0, 400.0, 0.4))
E.S(AM, b, 'point', (-3.9, 399.0, 0.0), expr='happy', face=(-3.0, 400.0, 0.4))
E.cam(b, (-3.0, 395.6, 1.9), (-3.0, 400.0, 1.0), (-3.0, 396.2, 1.7), (-3.0, 400.0, 0.9), 26, 26, arc=False)
lab('12 KM', (-3.0, 399.6, 2.3), 0.3, '#ffd23a', fdz44, a1)
E.sfx += [(fdz44, 'chaching')]

# b45 "E se desse para pular nesse buraco, voce ia ter coragem?"
b = 45; a0, a1 = F[b]; fco = WT('coragem', b)
E.S(VT, b, 'scared', PD.p(-0.9, 0.0, 0.0), expr=[(0, 'curioso'), (fco - a0, 'shocked')], face=HB)
E.S(AM, b, 'laugh_point', PD.p(1.1, 0.2, 0.0), expr='laugh', face=VT)
E.cam(b, PD.p(0.0, -3.2, 1.4), PD.p(0.0, 0.6, 1.2), PD.p(0.0, -4.4, 1.8), PD.p(0.0, 0.6, 1.1), 26, 26, arc=False)
lab('CORAGEM?', PD.p(0.0, 0.5, 2.55), 0.3, '#ffd23a', fco, a1)
E.sfx += [(fco, 'pop'), (fco + 6, 'laugh')]

# =============================================================== LUZ POR CENA
MOOD = {}
for b_ in (2, 3, 42, 43): MOOD[b_] = 'space'
for b_ in (4, 5, 6, 8, 15, 16, 17, 19, 20, 23, 24, 25, 26, 27, 28, 29, 39, 40): MOOD[b_] = 'explica'
for b_ in (31, 32, 33, 34, 35, 41, 22): MOOD[b_] = 'dark'
for b_ in (21, 44): MOOD[b_] = 'dusk'
for b_ in range(len(F)): MOOD.setdefault(b_, 'day')
E.finish(argv[0] if argv else 'export', MOOD)

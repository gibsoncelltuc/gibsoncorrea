"""E SE #04 - E Se a Terra Parasse de Girar? (versao longa, ~2:34)   blender -b -P eps/ese_girar.py -- export"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, empty
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_girar', 4)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
P3 = L.P3
FAR = -500.0

# =============================================================== utilitarios
def grupo(nome, pivot, fn, *a, **k):
    """roda fn (que cria objetos soltos) e pendura tudo que nasceu num empty no pivot (para voar/girar junto)"""
    antes = set(bpy.data.objects); fn(*a, **k)
    g = empty(nome, pivot)
    for o in list(bpy.data.objects):
        if o not in antes and o.parent is None and o is not g:
            o.parent = g; o.location = Vector(o.location) - Vector(pivot)
    return g
_SNAP = [set()]
def marca(): _SNAP[0] = set(bpy.data.objects)
def estacao(nome, faixas):
    """tudo criado desde marca() (de topo) so' aparece nas faixas [(f0, f1), ...]"""
    r = empty(nome, (0, 0, 0))
    for o in list(bpy.data.objects):
        if o not in _SNAP[0] and o.parent is None and o is not r: o.parent = r
    pr = [(0, FAR)]
    for f0, f1 in faixas: pr += [(f0 - 1, FAR), (f0, 0.0), (f1, 0.0), (f1 + 1, FAR)]
    key(r, 'location', 2, pr, 'CONSTANT')
    return r
def beam(A, B, col='#ffd23a', r=0.035, name='raio', emit=2.2):
    A = Vector(A); B = Vector(B); d = B - A; Lb = d.length
    o = make('cylcap', tuple(A), (r, r, Lb / 2), mat=toon(name + 'm', col, shade=1.0, emit=emit, flat=True), segs=8, name=name)
    o.data.transform(M.Matrix.Translation((0, 0, Lb / 2)))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def seta(A, B, col='#ffd23a', r=0.05, name='seta'):
    A = Vector(A); B = Vector(B); d = B - A; Lb = d.length; q = d.to_track_quat('Z', 'Y').to_euler()
    e = empty(name, tuple(A))
    o = make('cylcap', tuple(A + d * 0.4), (r, r, Lb * 0.4), rot=tuple(q), mat=toon(name + 'm', col, shade=0.8, emit=1.4, flat=True), parent=e, segs=8)
    make('cone', tuple(A + d * 0.88), (r * 2.6, r * 2.6, Lb * 0.14), rot=tuple(q), mat=toon(name + 'm', col, shade=0.8, emit=1.4, flat=True), parent=e, segs=10)
    return e
def escala(o, pr):
    for i in range(3): key(o, 'scale', i, pr)
def voa(g, f0, f1, dx, dz, tomb=2.0, fend=None, seed=0, freset=None):
    """objeto arrancado: acelera para o leste (+x), sobe em arco e capota; depois some (z longe) ate' freset"""
    x0, y0, z0 = g.location; r = random.Random(seed); P = []; RX = []; RY = []
    n = 10
    for k in range(n + 1):
        t = k / n; f = int(f0 + (f1 - f0) * t); e = t * t * (1.6 - 0.6 * t)
        P.append((f, x0 + dx * e, z0 + dz * math.sin(math.pi * min(1.0, t * 0.8)) * (0.6 + 0.4 * t)))
        RX.append((f, tomb * e * r.uniform(0.6, 1.2))); RY.append((f, tomb * e * r.uniform(-1.4, -0.6)))
    fend = fend or f1 + 1
    key(g, 'location', 0, [(0, x0), (f0, x0)] + [(f, x) for f, x, z in P])
    pz = [(0, z0), (f0, z0)] + [(f, z) for f, x, z in P] + [(fend, FAR)]
    rx = [(0, 0.0), (f0, 0.0)] + RX; ry = [(0, 0.0), (f0, 0.0)] + RY
    if freset:
        key(g, 'location', 0, [(0, x0), (f0, x0)] + [(f, x) for f, x, z in P] + [(freset - 1, P[-1][1]), (freset, x0)])
        pz += [(freset - 1, FAR), (freset, z0)]; rx += [(freset - 1, RX[-1][1]), (freset, 0.0)]; ry += [(freset - 1, RY[-1][1]), (freset, 0.0)]
    key(g, 'location', 2, pz); key(g, 'rotation_euler', 0, rx); key(g, 'rotation_euler', 1, ry)

# =============================================================== MODELOS NOVOS
def carro(pos, col='#e2382f', rz=0.0, name='carro'):
    """carro popular de hoje (4,2 m): carroceria, cabine com vidros, rodas, farois"""
    e = empty(name, pos); x, y, z = pos
    C = toon('car' + col, col, shade=0.6, spec=True); V = toon('vidro', '#2d4f7a', shade=0.6, spec=True); Pn = toon('pneu', '#1f1f24', shade=0.6)
    make('cube', (x, y, z + 0.62), (2.1, 0.88, 0.34), mat=C, ol=0.02, parent=e, smooth=False, bevel=0.14)
    make('cube', (x - 0.25, y, z + 1.12), (1.15, 0.8, 0.32), mat=C, ol=0.02, parent=e, smooth=False, bevel=0.14)
    for Y in (-1, 1): make('cube', (x - 0.25, y + 0.81 * Y, z + 1.14), (1.0, 0.01, 0.22), mat=V, parent=e, smooth=False)
    for X in (-1, 1): make('cube', (x - 0.25 + 1.16 * X, y, z + 1.14), (0.01, 0.7, 0.22), mat=V, parent=e, smooth=False)
    for dx in (-1.3, 1.3):
        for dy in (-0.86, 0.86):
            make('cylcap', (x + dx, y + dy, z + 0.4), (0.4, 0.4, 0.13), rot=(math.pi / 2, 0, 0), mat=Pn, ol=0.012, parent=e, segs=18)
            make('cylcap', (x + dx, y + dy * 1.02, z + 0.4), (0.18, 0.18, 0.13), rot=(math.pi / 2, 0, 0), mat=toon('calota', '#c9ced6', shade=0.5, spec=True), parent=e, segs=12)
    for Y in (-0.55, 0.55):
        make('sphere', (x + 2.12, y + Y, z + 0.7), (0.06, 0.16, 0.1), mat=toon('farol', '#fff3c4', flat=True, emit=2.2), parent=e, segs=10)
        make('sphere', (x - 2.12, y + Y, z + 0.7), (0.05, 0.16, 0.08), mat=toon('lanterna', '#ff3a2a', flat=True, emit=1.6), parent=e, segs=10)
    e.rotation_euler[2] = rz
    return e

def guarda_sol(pos, col='#e2382f', name='gsol'):
    def _f():
        x, y, z = pos
        make('cylcap', (x, y, z + 1.1), (0.03, 0.03, 1.1), mat=toon('gpole', '#f4f4f4', shade=0.8), ol=0.006, segs=8)
        make('cone', (x, y, z + 2.25), (1.25, 1.25, 0.35), mat=toon('gsol' + col, col, shade=0.7), ol=0.015, segs=16)
        make('sphere', (x, y, z + 2.6), (0.06, 0.06, 0.06), mat=toon('gpole', '#f4f4f4', shade=0.8), segs=8)
    return grupo(name, pos, _f)
def cadeira(pos, col='#3f6fb5', name='cadeira'):
    def _f():
        x, y, z = pos; Cm = toon('cad' + col, col, shade=0.65)
        make('cube', (x, y, z + 0.32), (0.32, 0.4, 0.03), rot=(0.15, 0, 0), mat=Cm, ol=0.01, smooth=False)
        make('cube', (x, y + 0.42, z + 0.62), (0.32, 0.03, 0.34), rot=(-0.35, 0, 0), mat=Cm, ol=0.01, smooth=False)
        for X in (-1, 1):
            for Y in (-1, 1): make('cylcap', (x + 0.3 * X, y + 0.35 * Y, z + 0.16), (0.02, 0.02, 0.16), mat=toon('alu', '#c9ced6', shade=0.5), segs=6)
    return grupo(name, pos, _f)
def quiosque(pos, name='quiosque'):
    def _f():
        x, y, z = pos
        P3.shop(x, y, 3.2, 2.6, '#f0c75e', z0=z, rz=math.pi, d=2.4, awn=('#2f8f9e', '#ffffff'))
    return grupo(name, pos, _f)
def casinha(pos, col='#9fc4c9', name='casa'):
    return grupo(name, pos, lambda: P3.house(pos[0], pos[1], 4.0, 3.4, col, z0=pos[2], rz=math.pi, lit=False))
def coqueiro(pos, h=6.5, seed=1, name='coq', lean=0.12):
    return grupo(name, pos, lambda: L.palm(pos[0], pos[1], h=h, seed=seed, lean=lean))

def dino(pos, s=1.0, name='dino', col='#6f9a4a'):
    """saurópode de desenho: corpo, pescoco longo, cabeca, cauda e 4 pernas (empties para andar)"""
    e = empty(name, pos); x, y, z = pos
    C = toon('dino' + col, col, shade=0.62); B = toon('dinob', '#c9d98a', shade=0.7)
    make('sphere', (x, y, z + 2.6 * s), (1.9 * s, 1.0 * s, 1.0 * s), mat=C, ol=0.03 * s, parent=e, segs=24)
    make('sphere', (x, y, z + 2.2 * s), (1.6 * s, 0.85 * s, 0.6 * s), mat=B, parent=e, segs=18)
    for k in range(9):   # pescoco
        t = k / 8.0
        make('sphere', (x + (1.6 + 1.3 * t) * s, y, z + (3.0 + 2.6 * t) * s), ((0.55 - 0.25 * t) * s,) * 3, mat=C, ol=0.02 * s, parent=e, segs=14)
    make('sphere', (x + 3.2 * s, y, z + 5.8 * s), (0.5 * s, 0.32 * s, 0.3 * s), mat=C, ol=0.02 * s, parent=e, segs=16)
    for Y in (-1, 1):
        make('sphere', (x + 3.35 * s, y + 0.25 * Y * s, z + 5.95 * s), (0.07 * s,) * 3, mat=toon('olhod', '#ffffff', flat=True), parent=e, segs=8)
        make('sphere', (x + 3.4 * s, y + 0.29 * Y * s, z + 5.96 * s), (0.035 * s,) * 3, mat=toon('pupd', '#1a1a1a', flat=True), parent=e, segs=8)
    for k in range(10):   # cauda
        t = k / 9.0
        make('sphere', (x - (1.7 + 3.0 * t) * s, y, z + (2.6 - 1.8 * t) * s), ((0.6 - 0.48 * t) * s,) * 3, mat=C, ol=0.02 * s, parent=e, segs=12)
    pernas = []
    for i, (dx, dy) in enumerate(((1.1, -0.6), (1.1, 0.6), (-1.1, -0.6), (-1.1, 0.6))):
        pe = empty('%s_p%d' % (name, i), (x + dx * s, y + dy * s, z + 2.2 * s), e)
        make('cylcap', (x + dx * s, y + dy * s, z + 1.1 * s), (0.34 * s, 0.34 * s, 1.1 * s), mat=C, ol=0.02 * s, parent=pe, segs=12)
        make('cylcap', (x + dx * s, y + dy * s, z + 0.08 * s), (0.42 * s, 0.42 * s, 0.08 * s), mat=toon('unha', '#4a5a3a', shade=0.6), parent=pe, segs=12)
        pernas.append(pe)
    return e, pernas
def dino_anda(e, pernas, f0, f1, dx, per=26):
    x0 = e.location.x
    key(e, 'location', 0, [(0, x0), (f0, x0), (f1, x0 + dx)])
    for i, pe in enumerate(pernas):
        ph = math.pi * (i % 2) + (math.pi / 2 if i >= 2 else 0)
        key(pe, 'rotation_euler', 1, [(f, 0.28 * math.sin(2 * math.pi * f / per + ph)) for f in range(f0, f1 + 1, 3)])

def nuvem_furacao(c, R, name='furacao'):
    """espiral de nuvens (furacao) num empty que gira"""
    e = empty(name, c); W = toon('furac', '#ffffff', shade=0.85)
    for k in range(46):
        t = k / 45.0; a = t * 4.2 * math.pi; rr = R * (0.12 + 0.88 * t)
        make('sphere', (c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), c[2]), ((0.2 + 0.25 * t) * R * 0.35, (0.1 + 0.12 * t) * R * 0.35, 0.05 * R), rot=(0, 0, a), mat=W, parent=e, segs=10)
    make('sphere', c, (R * 0.08, R * 0.08, 0.03 * R), mat=toon('olhof', '#2f78c8', shade=0.7), parent=e, segs=12)
    return e

# =============================================================== CENARIOS
PD = L.set_mar((0, 0), mood='day', seed=9)                      # praia de dia (perto do Equador)
L.vila_praia(PD, seed=3, mood='day', evita=((-6, 0, 7), (6, 0, 7)))
PW = L.set_mar((0, -400), mood='dusk', seed=12)                 # mesma praia ao amanhecer (final)
L.vila_praia(PW, seed=5, mood='dusk', evita=((0, 0, 6),))
ES = L.set_espaco((400, 0))                                     # espaco
G2 = L.set_espaco((800, 0))                                     # espaco: Sol + orbita (dia de 1 ano)
EX = L.set_explica((-400, 0))                                   # estudio
PS = L.set_campo((0, 400), 'day', seed=21, arvores=0, cerca=False, grama='#d9b878')     # terra seca (dia)
PN = L.set_campo((400, 400), 'night', seed=22, arvores=0, cerca=False, grama='#8a7a5a')  # terra seca (noite)
PT = L.set_campo((800, 400), 'dusk', seed=23, arvores=6, cerca=False, grama='#9aa85a')   # faixa do por do sol
PZ = L.set_campo((-400, 400), 'day', seed=24, arvores=14, cerca=False, grama='#6db84a')  # tempo dos dinossauros

# ---- praia: coisas soltas que vao voar (voltam no fim)
FRESET = F[43][0]
FCONT = WT('continua', 6)
VOAM = []
for i, (x, y, c) in enumerate(((-5.5, 3.0, '#e2382f'), (4.5, 3.6, '#f0c75e'), (8.5, 2.4, '#2f6fd6'))):
    VOAM.append(guarda_sol(PD.p(x, y, 0.0), c, 'gsol%d' % i))
for i, (x, y, c) in enumerate(((-4.6, 2.6, '#3f6fb5'), (5.2, 3.2, '#e2563a'), (-2.8, 3.4, '#3cae5a'))):
    VOAM.append(cadeira(PD.p(x, y, 0.0), c, 'cad%d' % i))
BOLA = make('sphere', PD.p(2.6, 3.8, 0.25), (0.25, 0.25, 0.25), mat=toon('bola', '#ffffff', shade=0.8), ol=0.01, segs=14, name='bola')
for k in range(3): make('sphere', PD.p(2.6, 3.8, 0.25), (0.255, 0.07, 0.255), rot=(0, 0, k * 1.05), mat=toon('bola2', ['#e2382f', '#2f6fd6', '#f0c75e'][k], shade=0.7), segs=12, name='bolaf%d' % k)
BOLAG = grupo('bola_g', PD.p(2.6, 3.8, 0.25), lambda: None)
for o in [bpy.data.objects['bola']] + [bpy.data.objects['bolaf%d' % k] for k in range(3)]: o.parent = BOLAG; o.location = Vector(o.location) - Vector(PD.p(2.6, 3.8, 0.25))
VOAM.append(BOLAG)
# rua da orla com carros e quiosque
make('cube', PD.p(0.0, -5.0, 0.01), (40.0, 2.2, 0.01), mat=toon('asfalto', '#4a4e57', shade=0.7, tex='plaster'), smooth=False)
for i in range(-9, 10): make('cube', PD.p(i * 4.0, -5.0, 0.025), (0.9, 0.06, 0.005), mat=toon('faixa', '#f4f4f4', flat=True), smooth=False)
CAR1 = carro(PD.p(-9.0, -5.6, 0.0), '#e2382f', 0.0, 'car1')
CAR2 = carro(PD.p(10.0, -4.4, 0.0), '#2f6fd6', math.pi, 'car2')
QUI = quiosque(PD.p(13.0, 1.0, 0.0))
for o_ in (CAR1, CAR2, QUI): VOAM.append(o_)
for i, g in enumerate(VOAM):
    dx = 70.0 + 10 * (i % 3); voa(g, FCONT + 2 * (i % 5), F[7][1], dx, 6.0 + 2.0 * (i % 4), tomb=3.0 if i < 7 else 1.6, seed=i, freset=FRESET)
# coqueiros perto da camera (dobram no vendaval)
COQ = [coqueiro(PD.p(x, y, 0.0), h=h, seed=s_, name='coqv%d' % k) for k, (x, y, h, s_) in enumerate(((-7.5, 1.5, 6.5, 31), (7.0, 0.5, 7.0, 32), (-12.0, -1.0, 6.0, 33)))]
F11 = F[11][0]
for k, g in enumerate(COQ):
    pr = [(0, 0.0), (F11 - 1, 0.0), (F11, 0.0), (F11 + 10, 0.45)]
    pr += [(f, 0.45 + 0.07 * math.sin(f * 0.5 + k)) for f in range(F11 + 12, F[16][0], 4)]
    pr += [(F[16][0], 0.0)]
    key(g, 'rotation_euler', 1, pr)
# muro de agua (b15)
def _muro():
    x, y = PD.o.x, PD.o.y
    A = toon('muro', '#2b6f9e', shade=0.62, spec=True); Fm = toon('espuma', '#f2f8ff', shade=0.85)
    make('cube', (x, y + 30, 3.0), (60.0, 1.6, 3.0), mat=A, ol=0.03, smooth=False, bevel=0.4)
    make('cube', (x, y + 32, 2.0), (60.0, 2.5, 2.0), mat=A, smooth=False)
    r = random.Random(3)
    for i in range(70): make('sphere', (x - 58 + i * 1.7, y + 29.0 + r.uniform(-0.6, 0.4), 6.0 + r.uniform(-0.3, 0.3)), (r.uniform(0.7, 1.2), 0.8, 0.45), mat=Fm, ol=0.01, segs=10)
    for i in range(50): make('sphere', (x - 58 + i * 2.4, y + 28.4, r.uniform(0.6, 5.0)), (0.5, 0.25, 0.4), mat=Fm, segs=8)
MURO = grupo('muro', PD.p(0, 30, 0), _muro)
F15 = F[15][0]; FINV = WT('invade', 15)
key(MURO, 'location', 1, [(0, PD.o.y + 30), (F15, PD.o.y + 30), (FINV, PD.o.y + 14), (F[15][1], PD.o.y - 14)])
key(MURO, 'location', 2, [(0, FAR), (F15 - 1, FAR), (F15, -6.0), (F15 + 14, 0.0), (F[15][1], 0.0), (F[15][1] + 1, FAR)])
# coco voando (b8)
def _coco():
    c = PD.p(-6.0, 1.0, 4.0)
    make('sphere', c, (0.35, 0.35, 0.38), mat=toon('cocov', '#5f9a3a', shade=0.62), ol=0.015, segs=18)
    make('cylcap', (c[0], c[1], c[2] + 0.38), (0.12, 0.12, 0.02), mat=toon('cocob', '#f2eccd', shade=0.8), segs=12)
    make('cylcap', (c[0] + 0.08, c[1], c[2] + 0.62), (0.025, 0.025, 0.3), rot=(0, 0.35, 0), mat=toon('canudo', '#ff5a8a', shade=0.7), segs=8)
COCO = grupo('coco_voa', PD.p(-6.0, 1.0, 4.0), _coco)
f8a, f8b = F[8]
key(COCO, 'location', 0, [(0, PD.o.x - 6.0), (f8a, PD.o.x - 6.0), (f8b, PD.o.x + 7.0)])
key(COCO, 'location', 2, [(0, FAR), (f8a - 1, FAR), (f8a, 4.0), (f8b, 4.6), (f8b + 1, FAR)])
key(COCO, 'rotation_euler', 1, [(f8a, 0.0), (f8b, -2.2)])
for k in range(12):
    f = f8a + 4 + k * 4; t = (f - f8a) / max(1, f8b - f8a)
    fx.splash(f, (PD.o.x - 6.0 + 13.0 * t, PD.o.y + 1.0, 4.4), n=6, speed=1.6, seed=k, size=0.06)
# voadores da cena 7 (pessoas, carro, casa, arvore) no ceu da praia
F7 = F[7][0]
W7 = [WT('pessoas', 7), WT('carros', 7), WT('casas', 7), WT('árvores', 7)]
CAR3 = carro(PD.p(-22.0, 14.0, 8.0), '#f0c75e', 0.0, 'car3')
CASA7 = casinha(PD.p(-24.0, 18.0, 10.0), '#e9b8c8', 'casa7')
ARV7 = coqueiro(PD.p(-22.0, 12.0, 6.0), h=5.5, seed=41, name='coq7', lean=0.1)
for g, f0, dz, z0 in ((CAR3, W7[1], 4.0, 8.0), (CASA7, W7[2], 3.0, 10.0), (ARV7, W7[3], 5.0, 6.0)):
    x0 = g.location.x
    key(g, 'location', 0, [(0, x0), (f0 - 6, x0), (F[7][1] + 10, x0 + 52.0)])
    key(g, 'location', 2, [(0, FAR), (f0 - 7, FAR), (f0 - 6, z0), (F[7][1] + 10, z0 + dz), (F[7][1] + 11, FAR)])
    key(g, 'rotation_euler', 1, [(f0 - 6, 0.0), (F[7][1] + 10, -3.5)])
    key(g, 'rotation_euler', 0, [(f0 - 6, 0.0), (F[7][1] + 10, 1.2)])

# =============================================================== ESPACO: a Terra
TC = ES.p(0, 0, 3.0); RT = 1.8
TERRA = L.globe(TC, RT, 'terra_esp')
FPARA = WT('para', 3); F17a, F17b = F[17]; F37 = F[37][0]
W0 = 2 * math.pi / 150.0      # giro visivel (exagerado)
def ang(f):
    if f <= FPARA: return W0 * f
    a = W0 * FPARA + W0 * 1.5 * ss(FPARA, FPARA + 3, f)
    if f <= F17a: return a
    if f <= F17b:   # volta a girar e vai freando devagar ate' parar
        t = (f - F17a) / (F17b - F17a); return a + W0 * (F17b - F17a) * (t - t * t / 2)
    a += W0 * (F17b - F17a) * 0.5
    if f <= F37: return a
    return a + W0 * 0.8 * (f - F37)
key(TERRA, 'rotation_euler', 2, [(f, ang(f)) for f in list(range(0, NF + 1, 3)) + [FPARA, FPARA + 3]])
# furacao (b34): espiral presa na Terra
def _fur_pos():
    d = Vector((math.cos(-0.4) * math.cos(-1.6), math.cos(-0.4) * math.sin(-1.6), math.sin(-0.4)))
    return d
FUR_E = empty('fur_base', TC, TERRA)
dF = Vector((0.0, -1.0, 0.25)).normalized()
FURc = Vector(TC) + dF * RT * 1.035
FURW = empty('fur_w', tuple(FURc), FUR_E)
FURW.rotation_euler = dF.to_track_quat('Z', 'Y').to_euler()
FUR = nuvem_furacao(tuple(FURc), RT * 0.42, 'furacao')
FUR.parent = FURW; FUR.location = (0, 0, 0)
F34a, F34b = F[34]; FPER = WT('perdem', 34)
key(FUR, 'rotation_euler', 2, [(0, 0.0), (F34a, 0.0), (FPER, -6.0), (FPER + 20, -7.2), (F34b, -7.3)])
escala(FUR, [(0, 0.0), (F34a - 1, 0.0), (F34a, 1.0), (FPER + 4, 1.0), (F34b - 6, 1.6), (F34b, 0.0)])
# campo magnetico (b35): lacos em volta da Terra
CAMPO = empty('campo', TC)
for k in range(6):
    a = k * math.pi / 3
    lp = make('torus:0.012', (TC[0] + math.cos(a) * RT * 1.25, TC[1] + math.sin(a) * RT * 1.25, TC[2]), (RT * 1.3, RT * 1.3, RT * 1.9), rot=(math.pi / 2, 0, a + math.pi / 2), mat=toon('campom', '#7fe0ff', shade=1.0, emit=1.8, flat=True), parent=CAMPO, segs=48)
F35a, F35b = F[35]; FENF = WT('enfraquecer', 35)
escala(CAMPO, [(0, 0.0), (F35a - 1, 0.0), (F35a, 0.2), (F35a + 10, 1.0), (FENF, 1.0), (FENF + 14, 0.75), (F35b - 1, 0.55), (F35b, 0.0)])
key(CAMPO, 'rotation_euler', 1, [(0, math.radians(-12))])
# Lua + mare (b38)
LUA = L.moon(ES.p(6.2, 2.0, 3.6), 0.55, 'lua_esp', glow=False)
LUAW = empty('lua_w', ES.p(6.2, 2.0, 3.6))
LUA.parent = LUAW; LUA.location = (0, 0, 0)
F38a, F38b = F[38]
key(LUAW, 'location', 2, [(0, FAR), (F38a - 1, FAR), (F38a, 3.6), (F38b, 3.6), (F38b + 1, FAR)])
MARE = make('sphere', TC, (RT * 1.16, RT * 1.04, RT * 1.04), mat=toon('mare', '#5fb6ff', shade=0.8, alpha=0.35), segs=32, name='mare')
MARE.rotation_euler = (0, 0, math.atan2(2.0, 6.2))
escala(MARE, [(0, 0.0), (F38a - 1, 0.0), (F38a, 1.0), (F38b, 1.0), (F38b + 1, 0.0)])
# Venus (b41-42)
VC = ES.p(70.0, 0.0, 3.0)
VEN = empty('venus', VC)
make('sphere', VC, (2.0, 2.0, 2.0), mat=toon('venus', '#e8c47a', shade=0.62), ol=0.03, parent=VEN, segs=40)
rv = random.Random(4)
for k in range(9):
    z = -1.6 + k * 0.4
    rr = math.sqrt(max(0.05, 4.0 - z * z)) * 1.004
    make('torus:0.04', (VC[0], VC[1], VC[2] + z), (rr, rr, rr * 0.6), mat=toon('venus2', ['#d9a95a', '#f2dca0'][k % 2], shade=0.7), parent=VEN, segs=40)
key(VEN, 'rotation_euler', 2, [(0, 0.0), (NF, 0.25)])
ORBV = make('torus:0.006', (VC[0] - 14.0, VC[1], VC[2]), (14.0, 14.0, 14.0), mat=toon('orbv', '#ffd23a', shade=1.0, flat=True), segs=96, name='orb_venus')
escala(ORBV, [(0, 0.0), (F[42][0] - 1, 0.0), (F[42][0], 1.0), (F[42][1], 1.0), (F[42][1] + 1, 0.0)])
SOLV = L.sun((VC[0] - 14.0, VC[1], VC[2]), 1.6, 'sol_venus')

# ---- G2: Sol e Terra que nao gira (b28)
SC2 = G2.p(0, 0, 3.0)
SOL2 = L.sun(SC2, 2.2, 'sol_g2')
make('torus:0.004', SC2, (8.0, 8.0, 8.0), mat=toon('orbg2', '#5a7ab8', shade=1.0, flat=True), segs=96, name='orb_g2')
T2E = empty('terra2_e', (SC2[0] + 8.0, SC2[1], SC2[2]))
T2 = L.globe((SC2[0] + 8.0, SC2[1], SC2[2]), 0.9, 'terra2', parent=T2E, nuvens=False, seed=6)
PIN = empty('pin', (SC2[0] + 8.0, SC2[1] - 0.9, SC2[2] + 0.1), T2)
make('cylcap', (SC2[0] + 8.0, SC2[1] - 1.05, SC2[2] + 0.1), (0.025, 0.15, 0.025), rot=(math.pi / 2, 0, 0), mat=toon('pinp', '#f4f4f4', shade=0.8), parent=PIN, segs=6)
make('sphere', (SC2[0] + 8.0, SC2[1] - 1.22, SC2[2] + 0.1), (0.09, 0.09, 0.09), mat=toon('pinc', '#e2382f', shade=0.7, emit=1.4), ol=0.008, parent=PIN, segs=10)
NOITE = make('sphere', (SC2[0] + 8.0, SC2[1], SC2[2]), (0.95, 0.95, 0.95), mat=toon('noite', '#050a1a', shade=1.0, flat=True, alpha=0.62), segs=32, name='noite', cut=lambda c: c.x < 0.0)
NOITE.parent = T2E; NOITE.location = (0, 0, 0)
F28a, F28b = F[28]
def orb2(f):
    t = ss(F28a, F28b, f); return math.pi * 0.15 + t * math.pi * 1.25
key(T2E, 'location', 0, [(f, SC2[0] + 8.0 * math.cos(orb2(f))) for f in range(0, NF + 1, 3)])
key(T2E, 'location', 1, [(f, SC2[1] + 8.0 * math.sin(orb2(f))) for f in range(0, NF + 1, 3)])
key(NOITE, 'rotation_euler', 2, [(f, orb2(f)) for f in range(0, NF + 1, 3)])
key(T2E, 'rotation_euler', 2, [(0, 0.0)])

# =============================================================== ESTUDIO (estacoes)
def ex(x, y, z=0.0): return EX.p(x, y, z)
# A: globo com casinha, pessoinha e ar girando juntos (b2, b9)
marca()
GA = ex(0, 0, 2.6); RA = 1.1
GAt = empty('ga_rot', GA)
gA = L.globe(GA, RA, 'terra_a', parent=GAt, nuvens=False, seed=9)
make('cube', (GA[0], GA[1] - 0.12, GA[2] + RA + 0.12), (0.14, 0.12, 0.12), mat=toon('casaA', '#f0c75e', shade=0.7), ol=0.006, parent=GAt, smooth=False)
make('cone', (GA[0], GA[1] - 0.12, GA[2] + RA + 0.3), (0.17, 0.15, 0.1), mat=toon('telhaA', '#a8432c', shade=0.7), parent=GAt, segs=4)
make('cylcap', (GA[0] + 0.25, GA[1] - 0.1, GA[2] + RA + 0.1), (0.025, 0.025, 0.1), mat=toon('pessA', '#e2382f', shade=0.7), parent=GAt, segs=6)
make('sphere', (GA[0] + 0.25, GA[1] - 0.1, GA[2] + RA + 0.24), (0.04,) * 3, mat=toon('cabA', '#f0d0b0', shade=0.7), parent=GAt, segs=8)
AR = make('sphere', GA, (RA * 1.22,) * 3, mat=toon('arA', '#9fdcff', shade=1.0, alpha=0.18, flat=True), parent=GAt, segs=32, name='ar_a')
EQA = make('torus:0.02', GA, (RA * 1.03,) * 3, mat=toon('eqA', '#ff3a2a', shade=1.0, emit=2.0, flat=True), segs=64, name='equador_a')
key(GAt, 'rotation_euler', 2, [(0, 0.0), (NF, NF * 2 * math.pi / 160.0)])
escala(EQA, [(0, 0.0), (F[9][0] - 1, 0.0), (F[9][0], 1.0)])
for k in range(4):
    a = k * math.pi / 2
    s_ = seta((GA[0] + 1.7 * math.cos(a), GA[1] + 1.7 * math.sin(a), GA[2] - 0.2), (GA[0] + 1.7 * math.cos(a + 0.6), GA[1] + 1.7 * math.sin(a + 0.6), GA[2] - 0.2), '#ffd23a', 0.035, 'setaA%d' % k)
    s_.parent = GAt; s_.location = Vector(s_.location) - Vector(GA)
estacao('est_A', [F[2], F[9]])
# C: carro bate no muro, boneco sem cinto voa (b10)
marca()
C0 = ex(12, 0, 0.0)
make('cube', (C0[0], C0[1], 0.02), (8.0, 1.6, 0.02), mat=toon('pistaC', '#4a4e57', shade=0.7, tex='plaster'), smooth=False)
MUROC = make('cube', (C0[0] + 4.6, C0[1], 1.2), (0.4, 1.8, 1.2), mat=toon('muroC', '#b8863a', shade=0.65, tex='plaster'), ol=0.02, smooth=False, bevel=0.03)
for j in range(4):
    for i in range(3): make('cube', (C0[0] + 4.18, C0[1] - 1.2 + i * 1.2 + 0.6 * (j % 2), 0.3 + j * 0.6), (0.01, 0.55, 0.27), mat=toon('tijolo', '#9a5a2a', shade=0.65), smooth=False)
CARC = carro((C0[0] - 6.0, C0[1], 0.0), '#2f6fd6', 0.0, 'carC')
BON = empty('boneco', (C0[0] - 6.3, C0[1], 1.0), CARC)
make('sphere', (C0[0] - 6.3, C0[1], 1.25), (0.2, 0.2, 0.2), mat=toon('boneco', '#f0c75e', shade=0.65), ol=0.01, parent=BON, segs=12)
make('cylcap', (C0[0] - 6.3, C0[1], 0.85), (0.16, 0.16, 0.22), mat=toon('boneco', '#f0c75e', shade=0.65), ol=0.01, parent=BON, segs=10)
for Y in (-1, 1): make('sphere', (C0[0] - 6.3 + 0.05, C0[1] + 0.08 * Y, 1.27), (0.05, 0.05, 0.05), mat=toon('bonecoq', '#1d1418', flat=True), parent=BON, segs=8)
F10a, F10b = F[10]; FMURO = WT('muro', 10); FSOM = WT('som', 10)
key(CARC, 'location', 0, [(0, C0[0] - 6.0), (FSOM + 6, C0[0] - 6.0), (FMURO, C0[0] + 2.0)])
key(BON, 'location', 0, [(0, 0.0), (FMURO, 0.0), (FMURO + 10, 7.5)])
key(BON, 'location', 2, [(0, 0.0), (FMURO, 0.0), (FMURO + 5, 1.6), (FMURO + 10, 1.2)])
key(BON, 'rotation_euler', 1, [(FMURO, 0.0), (FMURO + 10, 2.4)])
fx.debris_burst(FMURO, (C0[0] + 4.2, C0[1] - 0.6, 1.0), n=12, speed=3.0, seed=3, size=0.08)
fx.shockwave(FMURO, (C0[0] + 4.2, C0[1] - 0.6, 1.0), R=2.0)
estacao('est_C', [F[10]])
# D: barras (recorde x giro) (b12, b13)
marca()
D0 = ex(-12, 0, 0.0)
B1 = make('cube', (D0[0] - 1.1, D0[1], 0.0), (0.55, 0.45, 0.5), mat=toon('barra1', '#7fc8ff', shade=0.7), ol=0.02, smooth=False, bevel=0.03, name='barra1')
B1.data.transform(M.Matrix.Translation((0, 0, 1.0)))
B2 = make('cube', (D0[0] + 1.1, D0[1], 0.0), (0.55, 0.45, 0.5), mat=toon('barra2', '#ff5a3a', shade=0.7), ol=0.02, smooth=False, bevel=0.03, name='barra2')
B2.data.transform(M.Matrix.Translation((0, 0, 1.0)))
F12a = F[12][0]; FQUA = WT('quatrocentos', 12); FQ4 = WT('quatro', 13)
key(B1, 'scale', 2, [(0, 0.0), (F12a, 0.0), (FQUA, 0.0), (FQUA + 10, 1.0)])
key(B2, 'scale', 2, [(0, 0.0), (FQ4, 0.0), (FQ4 + 18, 4.0)])
estacao('est_D', [(F[12][0], F[13][1])])
# F: globo que muda de forma (b16-b22)
marca()
GF = ex(0, 12, 2.4); RF = 1.2
GFs = empty('gf_forma', GF)
gF = L.globe(GF, RF, 'terra_f', parent=GFs, nuvens=False, seed=11)
F19a = F[19][0]; F21s = WT('some', 21); F18m = WT('forma', 18)
pr = [(0, 1.0), (F18m, 1.0), (F18m + 8, 1.08), (F18m + 14, 1.0), (F19a, 1.0), (F19a + 14, 1.22), (F21s, 1.22), (F21s + 12, 1.0)]
key(GFs, 'scale', 0, pr); key(GFs, 'scale', 1, pr)
key(GFs, 'scale', 2, [(f, 1.0 / math.sqrt(v)) for f, v in pr])
key(GFs, 'rotation_euler', 2, [(0, 0.0), (NF, NF * 2 * math.pi / 240.0)])
F20a = F[20][0]; F20k = WT('vinte', 20)
RE = beam(GF, (GF[0] + RF * 1.22, GF[1] - 0.05, GF[2]), '#ffd23a', 0.03, 'raio_eq')
RP = beam(GF, (GF[0], GF[1] - 0.05, GF[2] + RF / math.sqrt(1.22)), '#7fe0ff', 0.03, 'raio_po')
for o_ in (RE, RP): escala(o_, [(0, 0.0), (F20a - 1, 0.0), (F20a, 1.0), (F[20][1], 1.0), (F[20][1] + 1, 0.0)])
F22a = F[22][0]; FPOL = WT('polos', 22)
for Z in (1, -1):
    for k in range(3):
        a = k * 2 * math.pi / 3 - math.pi / 2
        A_ = (GF[0] + RF * 1.15 * math.cos(a), GF[1] + RF * 1.15 * math.sin(a), GF[2] + 0.1 * Z)
        B_ = (GF[0] + RF * 0.55 * math.cos(a), GF[1] + RF * 0.55 * math.sin(a), GF[2] + RF * 1.05 * Z)
        s_ = seta(A_, B_, '#5fb6ff', 0.04, 'agua%d%d' % (k, Z))
        escala(s_, [(0, 0.0), (F22a + 2 - 1, 0.0), (F22a + 2, 1.0), (F[22][1], 1.0), (F[22][1] + 1, 0.0)])
    cap = make('sphere', GF, (RF * 1.02,) * 3, mat=toon('capF', '#2f78c8', shade=0.62, spec=True), segs=40, name='capF%d' % Z, cut=(lambda c: c.z < 0.62) if Z > 0 else (lambda c: c.z > -0.62))
    escala(cap, [(0, 0.0), (FPOL - 1, 0.0), (FPOL + 8, 1.0), (F[22][1], 1.0), (F[22][1] + 1, 0.0)])
estacao('est_F', [(F[16][0], F[16][1]), (F[18][0], F[22][1])])
# G: mapa de computador (b23)
marca()
G0 = ex(12, 12, 2.6)
make('cube', G0, (2.3, 0.08, 1.4), mat=toon('molde', '#1f2329', shade=0.6), ol=0.02, smooth=False, bevel=0.04)
make('cube', (G0[0], G0[1] - 0.09, G0[2]), (2.15, 0.01, 1.25), mat=toon('terraG', '#c9a85a', shade=0.75), smooth=False)
rg = random.Random(2)
for i in range(28):
    make('sphere', (G0[0] - 2.0 + i * 0.15, G0[1] - 0.1, G0[2] + rg.uniform(-0.35, 0.35)), (rg.uniform(0.15, 0.3), 0.01, rg.uniform(0.1, 0.25)), mat=toon('verdeG', '#5aa83c', shade=0.7), segs=8)
for Z in (1, -1):
    make('cube', (G0[0], G0[1] - 0.1, G0[2] + 0.98 * Z), (2.15, 0.012, 0.27), mat=toon('marG', '#2f78c8', shade=0.65), smooth=False)
    for i in range(10): make('sphere', (G0[0] - 2.0 + i * 0.45, G0[1] - 0.11, G0[2] + 0.72 * Z), (0.3, 0.012, 0.1 + 0.06 * (i % 3)), mat=toon('marG', '#2f78c8', shade=0.65), segs=10)
make('cylcap', (G0[0], G0[1] + 0.1, 0.6), (0.06, 0.06, 0.6), mat=toon('molde', '#1f2329', shade=0.6), segs=8)
estacao('est_G', [F[23]])
# H: a Terra nova: dois oceanos nos polos + continente no meio (b24, b25)
marca()
GH = ex(-12, 12, 2.6); RH = 1.25
GHr = empty('gh_rot', GH)
make('sphere', GH, (RH,) * 3, mat=toon('terraH', '#c9a85a', shade=0.65), ol=0.025, parent=GHr, segs=48)
rh = random.Random(8)
for k in range(30):
    lo = rh.uniform(0, 6.28); la = rh.uniform(-0.45, 0.45); d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
    make('sphere', tuple(Vector(GH) + d * RH * 0.99), (0.3, 0.3, 0.05), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=toon('verdeH', '#6a9a3c', shade=0.7), parent=GHr, segs=10)
for Z in (1, -1):
    make('sphere', GH, (RH * 1.012,) * 3, mat=toon('oceH', '#2f78c8', shade=0.62, spec=True), parent=GHr, segs=48, cut=(lambda c: c.z < 0.5) if Z > 0 else (lambda c: c.z > -0.5))
    make('sphere', (GH[0], GH[1], GH[2] + Z * RH * 1.0), (RH * 0.25, RH * 0.25, RH * 0.06), mat=toon('iceH', '#f4f8ff', shade=0.85), parent=GHr, segs=16)
key(GHr, 'rotation_euler', 2, [(0, 0.0), (NF, NF * 2 * math.pi / 300.0)])
GHr.rotation_euler[0] = math.radians(-12)
estacao('est_H', [(F[24][0], F[25][1])])
# I: lado do dia (forno) x lado da noite (gelo) (b31, b32)
marca()
GI = ex(0, -12, 2.6); RI = 1.2
gI = L.globe(GI, RI, 'terra_i', nuvens=False, seed=13)
QUENTE = make('sphere', GI, (RI * 1.04,) * 3, mat=toon('quente', '#ff5a2a', shade=1.0, emit=1.6, flat=True, alpha=0.5), segs=40, name='quente', cut=lambda c: c.x < 0.0)
FRIO = make('sphere', GI, (RI * 1.04,) * 3, mat=toon('frioI', '#e8f6ff', shade=0.9, alpha=0.75), segs=40, name='frio_i', cut=lambda c: c.x > 0.0)
SOLI = L.sun((GI[0] + 3.4, GI[1] + 0.6, GI[2] + 0.6), 0.5, 'sol_i')
F31a = F[31][0]; F32a = F[32][0]; FFOR = WT('forno', 31); FCON = WT('congela', 32)
escala(QUENTE, [(0, 0.0), (FFOR - 1, 0.0), (FFOR + 6, 1.0)])
escala(FRIO, [(0, 0.0), (FCON - 1, 0.0), (FCON + 6, 1.0)])
for k in range(6): fx.puff(FFOR + 4 + k * 6, (GI[0] + RI * 0.9, GI[1] - 0.3, GI[2] + 0.4 - 0.15 * k), n=2, size=0.12, spread=0.3, up=0.6, life=18, seed=k)
estacao('est_I', [(F31a, F[32][1])])
# J: corte da Terra, nucleo de ferro girando (b36)
marca()
GJ = ex(12, -12, 2.6); RJ = 1.25
make('sphere', GJ, (RJ,) * 3, mat=toon('crosta', '#2f78c8', shade=0.62), ol=0.025, segs=48, cut=lambda c: c.x < -0.05 and c.y < 0.05)
make('sphere', GJ, (RJ * 0.97,) * 3, mat=toon('manto', '#e2782a', shade=0.75), segs=40, cut=lambda c: c.x < -0.05 and c.y < 0.05)
NUC = empty('nucleo', GJ)
make('sphere', GJ, (RJ * 0.5,) * 3, mat=toon('nucleo', '#ffb03a', shade=1.0, emit=1.8, flat=True), parent=NUC, segs=32)
for k in range(5):
    make('torus:0.05', GJ, (RJ * 0.52, RJ * 0.52, RJ * 0.18), rot=(0.6 * k, 0.3 * k, 0), mat=toon('nucleo2', '#ffe08a', shade=1.0, emit=2.2, flat=True), parent=NUC, segs=24)
key(NUC, 'rotation_euler', 2, [(0, 0.0), (NF, NF * 2 * math.pi / 50.0)])
estacao('est_J', [F[36]])
# K: relogio de 19 horas (b40)
marca()
K0 = ex(-12, -12, 2.6)
make('cylcap', K0, (1.3, 1.3, 0.08), rot=(math.pi / 2, 0, 0), mat=toon('relo', '#fbfaf5', shade=0.85), ol=0.03, segs=48)
make('torus:0.06', K0, (1.32, 1.32, 1.32), rot=(math.pi / 2, 0, 0), mat=toon('relob', '#e2382f', shade=0.7), segs=48)
for i in range(12):
    a = i * math.pi / 6
    make('cube', (K0[0] + 1.1 * math.sin(a), K0[1] - 0.09, K0[2] + 1.1 * math.cos(a)), (0.03, 0.01, 0.1), rot=(0, -a, 0), mat=toon('marcK', '#1d1418', flat=True), smooth=False)
PONT = empty('ponteiro', (K0[0], K0[1] - 0.12, K0[2]))
make('cube', (K0[0], K0[1] - 0.12, K0[2] + 0.45), (0.04, 0.01, 0.45), mat=toon('pontK', '#1d1418', flat=True), parent=PONT, smooth=False)
make('cube', (K0[0], K0[1] - 0.13, K0[2] + 0.3), (0.06, 0.01, 0.3), mat=toon('pontK2', '#e2382f', flat=True), parent=PONT, smooth=False)
F40a, F40b = F[40]
key(PONT, 'rotation_euler', 1, [(0, 0.0), (F40a, 0.0), (F40b, 2 * math.pi * 3.2)])
estacao('est_K', [F[40]])

# =============================================================== TERRA SECA / NOITE / POR DO SOL / DINOS
def seca(S_, seed):
    r = random.Random(seed)
    for i in range(60):   # rachaduras
        x = r.uniform(-14, 14); y = r.uniform(-6, 30)
        make('cube', S_.p(x, y, 0.012), (r.uniform(0.6, 1.6), 0.025, 0.004), rot=(0, 0, r.uniform(0, 3.14)), mat=toon('racha', '#8a6a3a', flat=True), smooth=False)
    for i in range(14): make('sphere', S_.p(r.uniform(-30, 30), r.uniform(4, 40), 0.1), (r.uniform(0.3, 0.8),) * 2 + (0.25,), mat=toon('pedra', '#9a8a6a', shade=0.6), ol=0.01, segs=8)
    for i in range(6):    # cactos/arbustos secos
        x = r.uniform(-12, 12); y = r.uniform(6, 22)
        make('cylcap', S_.p(x, y, 0.7), (0.18, 0.18, 0.7), mat=toon('cacto', '#6a8a3a', shade=0.62), ol=0.012, segs=10)
        make('cylcap', S_.p(x + 0.3, y, 0.9), (0.1, 0.1, 0.3), rot=(0, 0.7, 0), mat=toon('cacto', '#6a8a3a', shade=0.62), ol=0.01, segs=8)
seca(PS, 1); seca(PN, 2)
for k, (x, y, rz, c) in enumerate(((-3.2, 5.0, 0.5, '#2f8f9e'), (3.8, 7.5, -0.4, '#e2382f'), (-8.0, 12.0, 1.2, '#f0c75e'))):
    bo = L.fishing_boat(PS.p(x, y, 0.15), s=1.0, rz=rz, col=c, name='barco_seco%d' % k); bo.rotation_euler[1] = math.radians(12 if k % 2 else -10)
SOLS = L.sun(PS.p(-4.0, 110.0, 55.0), 9.0, 'sol_seco')
L.clouds((PS.o.x, PS.o.y), n=3, seed=4)
L.birds((PS.o.x, PS.o.y + 14), n=4, R=14, z=11, seed=8, dark=True)
LUAN = L.moon(PN.p(6.0, 90.0, 30.0), 3.0, 'lua_seca')
# faixa do por do sol: casas e Sol na linha do horizonte
SOLT = L.sun(PT.p(-2.0, 120.0, 4.0), 10.0, 'sol_faixa')
for i, (x, y, c) in enumerate(((-9, 8, '#f2e3c6'), (-3, 11, '#f0c75e'), (5, 9, '#9fc4c9'), (10, 13, '#d98b6a'))):
    P3.house(PT.o.x + x, PT.o.y + y, 4.0, 3.4, c, rz=0.0, lit=True)
L.birds((PT.o.x, PT.o.y + 16), n=6, R=14, z=10, seed=9, dark=True)
L.clouds((PT.o.x, PT.o.y), n=5, seed=6)
# dinossauros
DN1, DP1 = dino(PZ.p(-6.0, 10.0, 0.0), 1.0, 'dino1', '#6f9a4a')
DN2, DP2 = dino(PZ.p(-14.0, 16.0, 0.0), 0.8, 'dino2', '#8a7a4a')
dino_anda(DN1, DP1, F[39][0] - 30, F[39][1] + 30, 6.0); dino_anda(DN2, DP2, F[39][0] - 30, F[39][1] + 30, 4.0)
for x, y in ((6, 14), (-2, 22), (12, 8)):
    for k in range(5): make('sphere', PZ.p(x + 0.4 * k, y, 0.8 + 0.6 * k), (0.9 - 0.12 * k, 0.9 - 0.12 * k, 0.5), mat=toon('feto', '#3f8a2c', shade=0.65), ol=0.01, segs=10)
VULC = make('cone', PZ.p(30.0, 80.0, 0.0), (22.0, 22.0, 24.0), mat=toon('vulcao', '#6a5a4a', shade=0.6), ol=0.05, segs=24)
for k in range(8): fx.puff(F[39][0] - 20 + k * 12, PZ.p(30.0, 80.0, 24.5), n=3, size=2.5, spread=2.0, up=3.0, life=40, seed=k)
L.birds((PZ.o.x, PZ.o.y + 20), n=3, R=18, z=14, seed=3, dark=True)
L.clouds((PZ.o.x, PZ.o.y), n=5, seed=8)

# ---- praia do amanhecer: o Sol nasce (b45)
SOLW = L.sun(PW.p(-6.0, 110.0, 0.0), 8.0, 'sol_nasce')
F45a, F45b = F[45]
key(SOLW, 'location', 2, [(0, -2.0), (F45a, -2.0), (F45b, 9.0)])

# =============================================================== ELENCO
VT = E.hero(); AM = E.person('amiga', 'AM'); P1 = E.person('povo1', 'P1'); P2 = E.person('povo2', 'P2')
CV = E.hand_prop(VT, 'coconut', 'R'); CA = E.hand_prop(AM, 'coconut', 'R')
LV = E.hand_prop(VT, 'flashlight', 'R'); LA = E.hand_prop(AM, 'flashlight', 'R')
def so(o, faixas):
    pr = [(0, 0.0)]
    for f0, f1 in faixas: pr += [(f0 - 1, 0.0), (f0, 1.0), (f1, 1.0), (f1 + 1, 0.0)]
    escala(o, pr)
so(CV, [(F[1][0], F[5][1]), (F[43][0], F[46][1])]); so(CA, [(F[1][0], F[5][1]), (F[43][0], F[46][1])])
so(LV, [F[30]]); so(LA, [F[30]])
KA = lambda S_, dx=0.0, dy=0.0: S_.p(-0.7 + dx, 1.2 + dy, 0.0)
KB = lambda S_, dx=0.0, dy=0.0: S_.p(0.7 + dx, 1.4 + dy, 0.0)

def lab(txt, pos, size, col, f0, f1, rz=None):
    rot = (math.pi / 2, 0, rz) if rz is not None else (math.pi / 2, 0, 0)
    return E.label(txt, pos, size, col, f0=f0, f1=f1, rot=rot)

# =============================================================== CENAS
# b0 "Agora mesmo, voce esta' voando a mais de mil e quinhentos km/h."  Terra girando no espaco
b = 0; a0, a1 = F[b]; fmil = WT('mil', b)
E.cam(b, (TC[0] + 1.0, TC[1] - 8.2, TC[2] + 0.8), TC, (TC[0] + 0.4, TC[1] - 7.4, TC[2] + 0.6), TC, 26, 26, arc=False)
lab('1.500 KM/H', (TC[0] + 0.5, TC[1] - 2.0, TC[2] + 1.45), 0.27, '#ffd23a', fmil, a1)
E.sfx += [(a0 + 2, 'whoosh_low'), (fmil, 'chaching')]; E.events.append(fmil)

# b1 "E nem sente."  praia: os dois tranquilos tomando agua de coco
b = 1; a0, a1 = F[b]
E.S(VT, b, 'sit_ground', KA(PD), expr='happy', face='cam', off=10)
E.S(AM, b, 'sit_ground', KB(PD), expr='happy', face=VT)
E.cam(b, PD.p(0.6, -3.4, 1.2), PD.p(0.0, 1.3, 0.7), PD.p(0.3, -2.8, 1.1), PD.p(0.0, 1.3, 0.7), 28, 28)

# b2 "E' a Terra girando, levando voce, a casa e o ar junto."  estudio: tudo gira junto
b = 2; a0, a1 = F[b]; fju = WT('junto', b)
E.cam(b, (GA[0] + 0.6, GA[1] - 5.2, GA[2] + 1.2), GA, (GA[0] + 0.2, GA[1] - 4.6, GA[2] + 1.0), GA, 26, 26, arc=False)
lab('TUDO GIRA JUNTO', (GA[0], GA[1] - 1.0, GA[2] + 1.85), 0.22, '#ffffff', fju, a1)
E.sfx += [(a0 + 3, 'whoosh_mid'), (fju, 'pop')]

# b3 "Agora imagina que, num piscar de olhos, ela para."  a Terra trava
b = 3; a0, a1 = F[b]
E.cam(b, (TC[0] - 1.0, TC[1] - 6.6, TC[2] + 0.4), TC, (TC[0] - 0.3, TC[1] - 5.4, TC[2] + 0.3), TC, 26, 27, arc=False)
lab('PAROU!', (TC[0], TC[1] - 2.0, TC[2] + 2.2), 0.62, '#ff5a3a', FPARA + 2, a1)
fx.flash_at(FPARA, (TC[0], TC[1] - RT, TC[2]), R=2.6, life=8)
E.shake.append((FPARA, 12, 0.08))
E.sfx += [(FPARA, 'boom'), (FPARA + 1, 'impact')]; E.events.append(FPARA)

# b4 "Voce esta' na praia com a Bia, tomando agua de coco."
b = 4; a0, a1 = F[b]; fbia = WT('bia', b)
E.S(VT, b, 'talk', KA(PD), expr='happy', face=AM)
E.S(AM, b, 'laugh_point', KB(PD), expr='laugh', face=VT)
E.two(b, KA(PD), KB(PD), d=3.4, h=1.2, side=0.3, l=28)
lab('BIA', PD.p(0.7, 1.5, 2.35), 0.26, '#ffffff', fbia, a1)
E.sfx += [(fbia, 'pop')]

# b5 "O chao parou. Mas voce, nao."  os dois sao arrancados para o leste
b = 5; a0, a1 = F[b]; fmas = WT('mas', b)
def voo(p, f0, f1, dx, dz):
    p = Vector(p)
    def at(f):
        t = ss(f0, f1, f); return (p.x + dx * t * t, p.y, p.z + dz * math.sin(math.pi * min(1.0, t * 0.7)))
    return at
E.S(VT, b, 'scared', voo(KA(PD), fmas, a1 + 6, 14.0, 2.6), expr=[(0, 'curioso'), (fmas - a0, 'shocked')], face='cam')
E.S(AM, b, 'scared', voo(KB(PD), fmas + 3, a1 + 6, 14.0, 2.2), expr=[(0, 'curioso'), (fmas - a0 + 3, 'scared')], face='cam')
E.cam(b, PD.p(2.0, -6.2, 1.8), PD.p(1.6, 1.3, 1.4), PD.p(3.2, -6.6, 2.0), PD.p(4.5, 1.3, 1.9), 24, 24, arc=False)
lab('O CHÃO PAROU', PD.p(0.0, 1.0, 3.3), 0.34, '#ffffff', a0 + 2, fmas)
for k in range(10): fx.gust(fmas + k * 3, PD.p(-2.0 + 1.5 * k, 1.0, 0.0), (-30.0, 0.0, 0.0), seed=k, n=3)
E.sfx += [(fmas, 'whoosh_low'), (fmas + 4, 'gasp')]; E.events.append(fmas)

# b6 "Tudo que nao esta' preso na rocha continua indo para o leste."  plano aberto: tudo desliza
b = 6; a0, a1 = F[b]; fle = WT('leste', b)
E.cam(b, PD.p(-1.0, -16.0, 5.0), PD.p(2.0, 2.0, 1.2), PD.p(-2.0, -18.0, 6.0), PD.p(6.0, 2.0, 2.0), 22, 22, arc=False)
lab('LESTE →', PD.p(3.0, 0.0, 5.6), 0.9, '#ffd23a', fle, a1 + 8)
for k in range(16): fx.gust(FCONT + k * 3, PD.p(-14.0 + 2.0 * k, -2.0 + (k % 3) * 2.5, 0.0), (-40.0, 0.0, 0.0), seed=k + 30, n=3)
for k in range(6): fx.puff(FCONT + k * 4, PD.p(-8.0 + 3.0 * k, 1.0, 0.1), n=3, size=0.5, spread=1.0, up=0.3, life=20, seed=k, drift=(0.3, 0, 0))
E.sfx += [(FCONT, 'whoosh_low'), (fle, 'whoosh_mid'), (fle + 6, 'impact_soft')]; E.events.append(FCONT)

# b7 "Pessoas, carros, casas, arvores."  ceu da praia: cada coisa passa voando na sua palavra
b = 7; a0, a1 = F[b]
E.S(P1, b, 'scared', voo(PD.p(-20.0, 13.0, 7.0), W7[0] - 6, a1 + 10, 50.0, 2.0), expr='scared', face='cam')
E.S(P2, b, 'scared', voo(PD.p(-22.0, 15.0, 8.5), W7[0] - 3, a1 + 10, 50.0, 2.5), expr='shocked', face='cam')
E.cam(b, PD.p(-4.0, -6.0, 2.0), PD.p(-4.0, 13.0, 8.5), PD.p(-3.0, -6.0, 2.2), PD.p(0.0, 13.0, 9.0), 22, 22, arc=False)
for w, txt in zip(W7, ('PESSOAS', 'CARROS', 'CASAS', 'ÁRVORES')):
    lab(txt, PD.p(-4.0, 6.0, 11.8), 0.7, '#ffffff', w, w + 9 if txt != 'ÁRVORES' else a1)
for w in W7: E.sfx.append((w, 'whoosh_mid'))

# b8 "Ate' a agua do seu coco sairia voando."  o coco atravessa a tela espirrando agua
b = 8; a0, a1 = F[b]
E.cam(b, PD.p(-6.0, -4.5, 4.6), PD.p(-5.0, 1.0, 4.2), PD.p(6.0, -4.5, 4.8), PD.p(6.5, 1.0, 4.4), 28, 28, arc=False)
E.sfx += [(a0 + 2, 'whoosh_mid'), (a0 + 10, 'splash')]

# b9 "Na linha do Equador, a mais de mil e seiscentos km/h."
b = 9; a0, a1 = F[b]; f16 = WT('seiscentos', b); feq = WT('equador', b)
E.cam(b, (GA[0] - 0.4, GA[1] - 4.6, GA[2] + 0.6), GA, (GA[0] - 0.1, GA[1] - 4.0, GA[2] + 0.5), GA, 26, 26, arc=False)
lab('EQUADOR', (GA[0], GA[1] - 1.4, GA[2] - 0.15), 0.22, '#ff5a3a', feq, a1)
lab('1.670 KM/H', (GA[0], GA[1] - 1.0, GA[2] + 1.75), 0.32, '#ffd23a', f16, a1)
E.sfx += [(feq, 'pop'), (f16, 'chaching')]

# b10 "Mais rapido que o som. Como passageiro sem cinto num carro que bateu num muro."
b = 10; a0, a1 = F[b]
E.cam(b, (C0[0] - 5.0, C0[1] - 10.5, 2.0), (C0[0] - 5.0, C0[1], 1.5), (C0[0] + 2.6, C0[1] - 10.5, 2.2), (C0[0] + 3.0, C0[1], 1.6), 24, 24, arc=False)
for txt, zz, ff in (('MAIS RÁPIDO', 2.9, FSOM - 4), ('QUE O SOM', 2.5, FSOM - 2)):
    lab(txt, (C0[0] - 6.0, C0[1] + 0.3, zz), 0.3, '#ffd23a', ff, FMURO - 2)
    for o in E._last_label:
        x0 = o.location.x
        key(o, 'location', 0, [(0, x0), (FSOM + 6, x0), (FMURO, x0 + 8.0)])
lab('SEM CINTO', (C0[0] + 3.0, C0[1] + 0.5, 3.0), 0.45, '#ff5a3a', FMURO, a1)
fx.shockwave(FSOM, (C0[0] - 6.0, C0[1], 1.0), R=2.2)
E.shake.append((FMURO, 10, 0.07))
E.sfx += [(FSOM, 'boom'), (FMURO, 'impact'), (FMURO + 2, 'glass')]; E.events.append(FMURO)

# b11 "E o ar tambem nao parou."  vendaval na praia
b = 11; a0, a1 = F[b]
E.cam(b, PD.p(-2.0, -5.5, 1.6), PD.p(-4.0, 2.0, 3.6), PD.p(-1.4, -5.0, 1.5), PD.p(-5.0, 2.0, 4.2), 22, 22, arc=False)
for k in range(14): fx.gust(a0 + k * 3, PD.p(-8.0 + 1.2 * k, 0.0 + (k % 3), 0.0), (-45.0, 0.0, 0.0), seed=k + 60, n=3)
for k in range(5): fx.puff(a0 + k * 5, PD.p(-6.0 + 2.5 * k, 0.5, 0.1), n=3, size=0.5, spread=1.0, up=0.3, life=18, seed=k + 9, drift=(0.4, 0, 0))
lab('VENTO', PD.p(-4.0, 1.0, 3.2), 0.5, '#ffffff', a0 + 4, a1)
E.sfx += [(a0 + 1, 'whoosh_low'), (a0 + 12, 'rumble')]

# b12 "O vento mais forte ja' medido passou de quatrocentos km/h."  barra do recorde
b = 12; a0, a1 = F[b]
E.cam(b, (D0[0] + 0.2, D0[1] - 7.6, 3.0), (D0[0] + 0.2, D0[1], 2.4), (D0[0] + 0.1, D0[1] - 7.0, 3.0), (D0[0] + 0.1, D0[1], 2.4), 24, 24, arc=False)
lab('RECORDE', (D0[0] - 0.55, D0[1] - 0.6, 0.45), 0.24, '#ffffff', a0 + 3, F[13][1])
lab('408 KM/H', (D0[0] - 0.55, D0[1] - 0.6, 1.8), 0.26, '#7fc8ff', FQUA + 4, F[13][1])
E.sfx += [(FQUA, 'pop')]

# b13 "Esse seria quatro vezes mais forte, varrendo o planeta inteiro."  barra do giro: 4x
b = 13; a0, a1 = F[b]
E.cam(b, (D0[0] + 0.2, D0[1] - 8.6, 2.8), (D0[0] + 0.2, D0[1], 2.6), (D0[0] + 0.2, D0[1] - 9.4, 3.0), (D0[0] + 0.2, D0[1], 2.8), 24, 24, arc=False)
lab('1.670 KM/H', (D0[0] + 1.1, D0[1] - 0.6, 3.4), 0.3, '#ffffff', FQ4 + 18, a1)
lab('4X', (D0[0] + 1.1, D0[1] - 0.6, 2.2), 0.6, '#ffffff', FQ4 + 6, a1)
E.sfx += [(FQ4, 'whoosh_mid'), (FQ4 + 18, 'boom_reveal')]; E.events.append(FQ4 + 18)

# b14 "E o oceano?"  os dois olham o mar
b = 14; a0, a1 = F[b]
E.S(VT, b, 'idle', KA(PD), expr='shocked', face=PD.p(-0.7, 30, 2), rz=0)
E.S(AM, b, 'point', KB(PD), expr='scared', face=PD.p(0.7, 30, 2))
E.cam(b, PD.p(0.3, -3.6, 1.3), PD.p(0.0, 8.0, 1.2), PD.p(0.2, -3.2, 1.25), PD.p(0.0, 10.0, 1.4), 26, 26, arc=False)
E.sfx += [(a0 + 2, 'rumble')]

# b15 "O mar continua andando e invade a terra como um muro de agua."  o muro de agua vem
b = 15; a0, a1 = F[b]
E.S(VT, b, 'run', E.walk(KA(PD), PD.p(-1.5, -6.0, 0.0), a0 + 4, a1), expr='scared', face=PD.p(-1.5, -20, 0))
E.S(AM, b, 'run', E.walk(KB(PD), PD.p(1.2, -6.0, 0.0), a0 + 2, a1), expr='scared', face=PD.p(1.2, -20, 0), ph=6)
E.cam(b, PD.p(0.0, -13.0, 2.0), PD.p(0.0, 6.0, 4.0), PD.p(0.0, -17.0, 2.4), PD.p(0.0, 4.0, 4.5), 22, 22, arc=False)
lab('MURO DE ÁGUA', PD.p(0.0, 0.0, 6.6), 0.75, '#ffffff', FINV, a1)
E.shake.append((FINV, 30, 0.06))
E.sfx += [(F15 + 2, 'rumble'), (FINV, 'boom'), (FINV + 8, 'splash')]; E.events.append(FINV)
for k in range(10): fx.splash(FINV + k * 3, PD.p(-6.0 + 1.5 * k, 6.0 - 1.6 * k, 4.0), n=8, speed=3.0, seed=k + 80, size=0.12)

# b16 "Entao vamos ser justos e trocar o cenario."  estudio: o heroi troca o plano
b = 16; a0, a1 = F[b]; fce = WT('cenário', b)
E.S(VT, b, 'present', (GF[0] - 1.9, GF[1] - 0.4, 0.0), expr='kind', face='cam', off=10)
E.cam(b, (GF[0] - 1.0, GF[1] - 5.6, 1.9), (GF[0] - 1.0, GF[1], 1.9), (GF[0] - 0.8, GF[1] - 5.0, 1.9), (GF[0] - 0.8, GF[1], 2.0), 26, 26, arc=False)
lab('PLANO B', (GF[0] - 0.9, GF[1] - 0.8, 3.95), 0.36, '#ffd23a', fce, a1)
E.sfx += [(fce, 'whip')]

# b17 "E se, em vez de frear de repente, a Terra fosse parando bem devagar?"
b = 17; a0, a1 = F[b]; fdev = WT('devagar', b)
E.cam(b, (TC[0] + 1.6, TC[1] - 7.0, TC[2] + 1.2), TC, (TC[0] + 0.6, TC[1] - 6.2, TC[2] + 0.9), TC, 26, 26, arc=False)
lab('BEM DEVAGAR...', (TC[0], TC[1] - 2.0, TC[2] + 2.3), 0.4, '#7fc8ff', fdev, a1)
E.sfx += [(a0 + 2, 'whoosh_low'), (fdev, 'ding')]

# b18 "Ninguem voaria. Mas o planeta mudaria de forma."
b = 18; a0, a1 = F[b]; fni = WT('ninguém', b)
E.cam(b, (GF[0] + 0.4, GF[1] - 8.3, GF[2] + 0.6), GF, (GF[0] + 0.1, GF[1] - 7.4, GF[2] + 0.5), GF, 26, 26, arc=False)
lab('NINGUÉM VOA', (GF[0], GF[1] - 1.2, GF[2] + 1.9), 0.24, '#ffffff', fni, F18m)
lab('FORMA', (GF[0], GF[1] - 1.2, GF[2] + 1.9), 0.34, '#ffd23a', F18m, a1)
E.sfx += [(F18m, 'pop')]

# b19 "Hoje a Terra e' um pouco achatada, gorda no meio."
b = 19; a0, a1 = F[b]; fgo = WT('gorda', b)
E.cam(b, (GF[0], GF[1] - 8.0, GF[2] + 0.3), GF, (GF[0], GF[1] - 7.4, GF[2] + 0.3), GF, 26, 26, arc=False)
lab('GORDA NO MEIO', (GF[0], GF[1] - 1.2, GF[2] + 1.75), 0.26, '#ffd23a', fgo, a1)
lab('(EXAGERADO)', (GF[0], GF[1] - 1.2, GF[2] - 1.65), 0.16, '#ffffff', a0 + 6, a1)
E.sfx += [(a0 + 4, 'whoosh_mid'), (fgo, 'pop')]

# b20 "Por causa do giro, o Equador fica uns vinte e um km mais longe do centro."
b = 20; a0, a1 = F[b]
E.cam(b, (GF[0] + 0.4, GF[1] - 7.7, GF[2] + 0.2), (GF[0] + 0.4, GF[1], GF[2] + 0.2), (GF[0] + 0.3, GF[1] - 7.0, GF[2] + 0.2), (GF[0] + 0.3, GF[1], GF[2] + 0.2), 26, 26, arc=False)
lab('+21 KM', (GF[0], GF[1] - 2.0, GF[2] + 1.5), 0.3, '#ffd23a', F20k, a1)
E.sfx += [(F20a + 2, 'whoosh_mid'), (F20k, 'chaching')]

# b21 "Sem giro, essa barriga some."
b = 21; a0, a1 = F[b]
E.cam(b, (GF[0], GF[1] - 8.0, GF[2] + 0.3), GF, (GF[0], GF[1] - 7.5, GF[2] + 0.3), GF, 26, 26, arc=False)
lab('SOME', (GF[0], GF[1] - 1.2, GF[2] + 1.75), 0.3, '#7fc8ff', F21s, a1)
E.sfx += [(F21s, 'swish')]

# b22 "E a agua desce para onde a gravidade puxa mais: os polos."
b = 22; a0, a1 = F[b]
E.cam(b, (GF[0] + 0.5, GF[1] - 8.3, GF[2] + 0.8), GF, (GF[0] + 0.2, GF[1] - 7.7, GF[2] + 0.6), GF, 26, 26, arc=False)
lab('POLOS', (GF[0], GF[1] - 1.2, GF[2] + 1.9), 0.3, '#5fb6ff', FPOL, a1)
E.sfx += [(F22a + 2, 'splash'), (FPOL, 'pop')]

# b23 "Um mapa feito por computador mostrou o resultado."
b = 23; a0, a1 = F[b]; fco = WT('computador', b)
E.cam(b, (G0[0] + 0.3, G0[1] - 6.5, G0[2] + 0.3), G0, (G0[0] + 0.1, G0[1] - 5.6, G0[2] + 0.2), G0, 26, 26, arc=False)
lab('SIMULAÇÃO', (G0[0], G0[1] - 0.3, G0[2] + 1.75), 0.3, '#ffffff', fco, a1)
E.sfx += [(a0 + 2, 'ding'), (fco, 'pop')]

# b24 "Dois oceanos enormes, um em cada polo."
b = 24; a0, a1 = F[b]; foc = WT('oceanos', b)
E.cam(b, (GH[0] + 0.3, GH[1] - 9.0, GH[2] + 0.4), GH, (GH[0] + 0.1, GH[1] - 8.0, GH[2] + 0.3), GH, 26, 26, arc=False)
lab('OCEANO', (GH[0], GH[1] - 1.4, GH[2] + 1.6), 0.24, '#7fc8ff', foc, a1)
lab('OCEANO', (GH[0], GH[1] - 1.4, GH[2] - 1.75), 0.24, '#7fc8ff', foc + 6, a1)
E.sfx += [(foc, 'pop'), (foc + 6, 'pop')]

# b25 "E no meio, um continente gigante dando a volta no planeta."
b = 25; a0, a1 = F[b]; fct = WT('continente', b)
E.cam(b, (GH[0] - 1.6, GH[1] - 7.7, GH[2] + 0.2), GH, (GH[0] + 1.6, GH[1] - 7.7, GH[2] + 0.2), GH, 26, 26, arc=False)
lab('SUPERCONTINENTE', (GH[0], GH[1] - 1.5, GH[2] + 1.65), 0.22, '#ffd23a', fct, a1, rz=0.0)
E.sfx += [(fct, 'boom_reveal')]; E.events.append(fct)

# b26 "O Brasil ficaria no meio dessa terra seca, bem longe do mar."  barcos no seco
b = 26; a0, a1 = F[b]; fbr = WT('brasil', b)
E.S(VT, b, 'walk', E.walk(PS.p(-2.0, -1.0, 0.0), PS.p(-0.6, 1.0, 0.0), a0, a0 + 50), expr='shocked', face=PS.p(3.8, 7.5, 0))
E.S(AM, b, 'point', PS.p(0.8, 0.6, 0.0), expr='shocked', face=PS.p(3.8, 7.5, 0))
E.cam(b, PS.p(-1.0, -9.0, 2.6), PS.p(1.0, 6.0, 1.6), PS.p(0.0, -10.5, 3.2), PS.p(1.0, 6.0, 1.8), 22, 22, arc=False)
lab('BRASIL', PS.p(0.0, 4.0, 4.2), 0.7, '#ffd23a', fbr, a1)
lab('SEM MAR', PS.p(0.0, 4.0, 3.3), 0.4, '#ffffff', fbr + 10, a1)
E.sfx += [(fbr, 'pop'), (fbr + 10, 'whoosh_low')]

# b27 "Agora vem a parte mais estranha."
b = 27; a0, a1 = F[b]
E.S(VT, b, 'think', PS.p(-0.6, 1.0, 0.0), expr='curioso', face='cam', off=10)
E.S(AM, b, 'idle', PS.p(0.8, 0.6, 0.0), expr='curioso', face=VT)
E.close(b, PS.p(-0.6, 1.0, 0.0), d=2.1, side=0.35, l=32)
E.sfx += [(a0 + 3, 'ooh')]

# b28 "Sem girar, um dia dura um ano inteiro."  Terra sem girar em volta do Sol: o alfinete vai do dia para a noite
b = 28; a0, a1 = F[b]; fano = WT('ano', b)
E.cam(b, (SC2[0], SC2[1] - 21.0, SC2[2] + 19.0), SC2, (SC2[0], SC2[1] - 19.5, SC2[2] + 17.5), SC2, 24, 24, arc=False)
lab('1 DIA = 1 ANO', (SC2[0], SC2[1] - 2.0, SC2[2] + 9.0), 1.2, '#ffd23a', fano, a1, rz=0.0)
E.sfx += [(a0 + 3, 'whoosh_low'), (fano, 'chaching')]; E.events.append(fano)

# b29 "Seis meses de Sol sem parar."  terra seca, Sol forte, os dois cansados
b = 29; a0, a1 = F[b]; fse = WT('seis', b)
E.S(VT, b, 'tired', PS.p(-0.6, 1.0, 0.0), expr='panting', face='cam', off=10)
E.S(AM, b, 'tired', PS.p(0.8, 0.6, 0.0), expr='panting', face=VT)
E.cam(b, PS.p(0.6, -3.8, 0.7), PS.p(-0.6, 8.0, 3.4), PS.p(0.4, -3.4, 0.65), PS.p(-1.0, 20.0, 8.0), 24, 24, arc=False)
lab('6 MESES DE SOL', PS.p(0.0, 1.4, 2.55), 0.26, '#ffd23a', fse, a1)
for k in range(4): fx.puff(a0 + 6 + k * 8, PS.p(-0.6, 0.85, 1.75), n=1, size=0.05, spread=0.1, up=-0.5, life=12, seed=k)
E.sfx += [(fse, 'pop')]

# b30 "Seis meses de noite escura."  noite: lanternas
b = 30; a0, a1 = F[b]; fse = WT('seis', b)
E.S(VT, b, 'cross', PN.p(-0.6, 1.0, 0.0), expr='worried', face='cam', off=10)
E.S(AM, b, 'scared', PN.p(0.8, 0.6, 0.0), expr='scared', face=VT)
E.cam(b, PN.p(0.4, -3.6, 1.3), PN.p(0.0, 2.0, 1.5), PN.p(0.3, -3.2, 1.25), PN.p(0.0, 2.0, 1.6), 26, 26, arc=False)
lab('6 MESES DE NOITE', PN.p(0.0, 1.4, 2.55), 0.25, '#7fc8ff', fse, a1)
E.sfx += [(fse, 'pop')]

# b31 "O lado do dia esquenta como um forno."
b = 31; a0, a1 = F[b]
E.cam(b, (GI[0] + 0.8, GI[1] - 8.0, GI[2] + 0.4), (GI[0] + 0.5, GI[1], GI[2]), (GI[0] + 0.6, GI[1] - 7.4, GI[2] + 0.3), (GI[0] + 0.5, GI[1], GI[2]), 26, 26, arc=False)
lab('FORNO', (GI[0] + 0.8, GI[1] - 1.3, GI[2] + 1.65), 0.32, '#ff5a3a', FFOR, F[32][1])
E.sfx += [(FFOR, 'whoosh_mid')]

# b32 "O lado da noite congela."
b = 32; a0, a1 = F[b]
E.cam(b, (GI[0] - 0.2, GI[1] - 8.3, GI[2] + 0.4), (GI[0] - 0.2, GI[1], GI[2]), (GI[0] - 0.4, GI[1] - 7.7, GI[2] + 0.3), (GI[0] - 0.3, GI[1], GI[2]), 26, 26, arc=False)
lab('GELO', (GI[0] - 0.9, GI[1] - 1.3, GI[2] - 1.55), 0.32, '#e8f6ff', FCON, a1)
E.sfx += [(FCON, 'glass')]

# b33 "E entre os dois, uma faixa de por do sol eterno, onde talvez desse para morar."
b = 33; a0, a1 = F[b]; fpo = WT('pôr', b); fmo = WT('morar', b)
E.S(VT, b, 'wave', PT.p(-0.7, 1.0, 0.0), expr='happy', face='cam', off=10)
E.S(AM, b, 'cheer', PT.p(0.7, 1.4, 0.0), expr='happy', face=VT)
E.cam(b, PT.p(0.5, -4.6, 1.4), PT.p(0.0, 6.0, 1.9), PT.p(0.0, -6.5, 2.0), PT.p(0.0, 20.0, 3.0), 24, 23, arc=False)
lab('PÔR DO SOL ETERNO', PT.p(0.0, 2.0, 2.85), 0.3, '#ffd23a', fpo, a1)
E.sfx += [(fpo, 'ding'), (fmo, 'laugh')]

# b34 "E sem giro, os furacoes perdem o redemoinho que faz eles girarem."
b = 34; a0, a1 = F[b]; ffu = WT('furacões', b)
FURW_pos = Vector(TC) + Vector((0.0, -1.0, 0.25)).normalized() * RT
E.cam(b, tuple(FURW_pos + Vector((0.9, -5.6, 1.6))), tuple(FURW_pos), tuple(FURW_pos + Vector((0.5, -5.0, 1.4))), tuple(FURW_pos), 26, 26, arc=False)
lab('FURACÃO', tuple(FURW_pos + Vector((0.0, -0.8, 1.2))), 0.24, '#ffffff', ffu, FPER)
lab('SEM GIRO', tuple(FURW_pos + Vector((0.0, -0.8, 1.2))), 0.24, '#ff5a3a', FPER, a1)
E.sfx += [(ffu, 'whoosh_mid'), (FPER, 'swish')]

# b35 "Tem mais: o campo magnetico que protege a gente pode enfraquecer."
b = 35; a0, a1 = F[b]; fca = WT('campo', b)
E.cam(b, (TC[0] + 0.8, TC[1] - 11.0, TC[2] + 1.2), TC, (TC[0] + 0.3, TC[1] - 10.0, TC[2] + 1.0), TC, 24, 24, arc=False)
lab('CAMPO MAGNÉTICO', (TC[0], TC[1] - 3.0, TC[2] + 3.4), 0.3, '#7fe0ff', fca, a1)
E.sfx += [(fca, 'whoosh_mid'), (FENF, 'swish')]

# b36 "Ele nasce do ferro derretido girando la' no nucleo."
b = 36; a0, a1 = F[b]; fnu = WT('núcleo', b); ffe = WT('ferro', b)
E.cam(b, (GJ[0] - 3.9, GJ[1] - 5.9, GJ[2] + 1.0), GJ, (GJ[0] - 3.4, GJ[1] - 5.0, GJ[2] + 0.8), GJ, 26, 26, arc=False)
lab('FERRO DERRETIDO', (GJ[0] - 0.5, GJ[1] - 0.8, GJ[2] + 1.6), 0.21, '#ffb03a', ffe, a1, rz=math.atan2(2.8, 4.2) * -1)
lab('NÚCLEO', (GJ[0] - 0.5, GJ[1] - 0.8, GJ[2] - 1.6), 0.24, '#ffffff', fnu, a1, rz=math.atan2(2.8, 4.2) * -1)
E.sfx += [(ffe, 'pop'), (fnu, 'pop')]

# b37 "Isso parece ficcao, mas a Terra ja' esta' freando, de verdade."
b = 37; a0, a1 = F[b]; ffr = WT('freando', b); fve = WT('verdade', b)
E.cam(b, (TC[0] - 1.2, TC[1] - 6.8, TC[2] + 0.6), TC, (TC[0] - 0.4, TC[1] - 6.0, TC[2] + 0.5), TC, 26, 26, arc=False)
lab('FREANDO', (TC[0], TC[1] - 2.0, TC[2] + 2.4), 0.5, '#ff5a3a', ffr, a1)
lab('DE VERDADE', (TC[0], TC[1] - 2.0, TC[2] - 2.6), 0.36, '#ffffff', fve, a1)
E.sfx += [(ffr, 'boom_reveal'), (fve, 'pop')]; E.events.append(ffr)

# b38 "A Lua puxa os oceanos, e esse atrito das mares vai segurando o planeta, pouquinho por pouquinho."
b = 38; a0, a1 = F[b]; flu = WT('lua', b); fma = WT('marés', b)
MID38 = (TC[0] + 3.0, TC[1] + 1.0, TC[2] + 0.3)
E.cam(b, (MID38[0], MID38[1] - 19.0, MID38[2] + 3.5), MID38, (MID38[0] - 0.5, MID38[1] - 18.0, MID38[2] + 3.0), MID38, 24, 24, arc=False)
lab('LUA', (TC[0] + 6.2, TC[1] + 1.2, TC[2] + 1.8), 0.85, '#ffffff', flu, a1)
lab('MARÉS', (TC[0] - 0.2, TC[1] - 2.2, TC[2] + 3.0), 0.85, '#5fb6ff', fma, a1)
E.sfx += [(flu, 'pop'), (fma, 'splash')]

# b39 "No tempo dos dinossauros, o dia tinha meia hora a menos."
b = 39; a0, a1 = F[b]; fdi = WT('dinossauros', b); fme = WT('meia', b)
E.cam(b, PZ.p(-2.0, -12.0, 3.0), PZ.p(-6.0, 10.0, 4.5), PZ.p(-1.0, -11.0, 3.2), PZ.p(-3.0, 10.0, 4.8), 22, 22, arc=False)
lab('23,5 HORAS', PZ.p(-3.0, 4.0, 7.4), 0.75, '#ffd23a', fme, a1)
E.sfx += [(fdi, 'rumble'), (fme, 'chaching')]

# b40 "Ha' quase um bilhao e meio de anos, o dia tinha menos de dezenove horas."
b = 40; a0, a1 = F[b]; fbi = WT('bilhão', b); fde = WT('dezenove', b)
E.cam(b, (K0[0], K0[1] - 6.2, K0[2] + 0.2), K0, (K0[0], K0[1] - 5.4, K0[2] + 0.2), K0, 26, 26, arc=False)
lab('1,4 BILHÃO DE ANOS', (K0[0], K0[1] - 0.4, K0[2] + 1.75), 0.24, '#ffffff', fbi, a1)
lab('< 19 HORAS', (K0[0], K0[1] - 0.4, K0[2] - 1.85), 0.34, '#ffd23a', fde, a1)
E.sfx += [(fbi, 'whoosh_mid'), (fde, 'chaching')]

# b41 "E tem um planeta que quase nao gira: Venus."
b = 41; a0, a1 = F[b]; fve41 = WT('vênus', b)
E.cam(b, (VC[0] + 1.5, VC[1] - 9.0, VC[2] + 1.0), VC, (VC[0] + 0.5, VC[1] - 7.5, VC[2] + 0.6), VC, 26, 26, arc=False)
lab('VÊNUS', (VC[0], VC[1] - 2.2, VC[2] + 1.85), 0.5, '#ffd23a', fve41, a1)
E.sfx += [(a0 + 2, 'whoosh_low'), (fve41, 'boom_reveal')]; E.events.append(fve41)

# b42 "La', uma volta completa demora mais que um ano inteiro."
b = 42; a0, a1 = F[b]; fvo = WT('volta', b)
E.cam(b, (VC[0] - 7.0, VC[1] - 27.0, VC[2] + 19.0), (VC[0] - 7.0, VC[1], VC[2]), (VC[0] - 7.0, VC[1] - 28.5, VC[2] + 20.0), (VC[0] - 7.0, VC[1], VC[2]), 24, 24, arc=False)
lab('1 VOLTA > 1 ANO', (VC[0] - 7.0, VC[1] - 3.0, VC[2] + 4.5), 1.1, '#ffd23a', fvo, a1, rz=0.0)
E.sfx += [(fvo, 'chaching')]

# b43 "Mas relaxa."  praia de volta ao normal
b = 43; a0, a1 = F[b]
E.S(VT, b, 'sit_ground', KA(PD), expr='happy', face='cam', off=6)
E.S(AM, b, 'sit_ground', KB(PD), expr='laugh', face=VT)
E.two(b, KA(PD), KB(PD), d=3.2, h=1.0, side=-0.3, l=28)
E.sfx += [(a0 + 2, 'laugh')]

# b44 "Nada conhecido consegue parar a Terra de uma vez."
b = 44; a0, a1 = F[b]; fna = WT('nada', b)
E.cam(b, (TC[0] + 1.6, TC[1] - 10.5, TC[2] + 0.9), TC, (TC[0] + 0.5, TC[1] - 9.4, TC[2] + 0.7), TC, 26, 26, arc=False)
lab('NADA PARA A TERRA', (TC[0], TC[1] - 2.0, TC[2] + 2.3), 0.36, '#7fe0ff', fna, a1)
E.sfx += [(fna, 'pop')]

# b45 "Entao amanha voce acorda, e o Sol nasce no mesmo lugar."  amanhecer na praia
b = 45; a0, a1 = F[b]; fna2 = WT('nasce', b)
E.S(VT, b, 'yawn', KA(PW), expr='panting', face='cam', off=6)
E.S(AM, b, 'lookup', KB(PW), expr='happy', face=PW.p(-6, 110, 6))
E.cam(b, PW.p(0.6, -4.0, 1.0), PW.p(-0.6, 20.0, 3.0), PW.p(0.4, -5.0, 1.2), PW.p(-1.5, 40.0, 6.0), 24, 24, arc=False)
lab('MESMO LUGAR', PW.p(-0.3, 2.0, 2.6), 0.3, '#ffd23a', fna2, a1)
E.sfx += [(fna2, 'ding')]

# b46 "E se a Terra parasse, para onde voce ia correr primeiro?"
b = 46; a0, a1 = F[b]; fco46 = WT('correr', b)
E.S(VT, b, 'arms_open', KA(PD), expr='happy', face='cam', off=10)
E.S(AM, b, 'cheer', KB(PD), expr='happy', face='cam')
E.cam(b, PD.p(0.0, -3.4, 1.2), PD.p(0.0, 1.3, 1.1), PD.p(-0.6, -6.8, 2.0), PD.p(-0.3, 4.0, 2.4), 26, 24, arc=False)
lab('?', PD.p(0.0, 1.3, 2.6), 0.6, '#ffd23a', fco46, a1)
E.sfx += [(fco46, 'pop')]

# =============================================================== LUZ POR CENA
MOOD = {}
for b_ in (0, 3, 17, 28, 34, 35, 37, 38, 41, 42, 44): MOOD[b_] = 'space'
for b_ in (2, 9, 10, 12, 13, 16, 18, 19, 20, 21, 22, 23, 24, 25, 31, 32, 36, 40): MOOD[b_] = 'explica'
for b_ in (11, 14, 15): MOOD[b_] = 'storm'
MOOD[30] = 'night'; MOOD[33] = 'dusk'; MOOD[45] = 'dusk'
for b_ in range(len(F)): MOOD.setdefault(b_, 'day')
E.finish(argv[0] if argv else 'export', MOOD)

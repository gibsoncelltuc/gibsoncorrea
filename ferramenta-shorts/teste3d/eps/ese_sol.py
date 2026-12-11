"""E SE #03 - E Se o Sol Apagasse? (versao longa, ~2:37)   blender -b -P eps/ese_sol.py -- export"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, empty
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_sol', 3)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
P3 = L.P3

def beam(A, B, col='#ffd23a', r=0.035, name='raio', emit=2.2):
    A = Vector(A); B = Vector(B); d = B - A; Lb = d.length
    o = make('cylcap', tuple(A), (r, r, Lb / 2), mat=toon(name + 'm', col, shade=1.0, emit=emit, flat=True), segs=8, name=name)
    o.data.transform(M.Matrix.Translation((0, 0, Lb / 2)))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def grow(o, f0, f1, fend=None, axis=2):
    pr = [(0, 0.0), (f0, 0.0), (f1, 1.0)] + ([(fend - 1, 1.0), (fend, 0.0)] if fend else [])
    key(o, 'scale', axis, pr)
    for i in (0, 1, 2):
        if i != axis: key(o, 'scale', i, [(0, 0.0), (f0, 0.0), (f0 + 1, 1.0)] + ([(fend - 1, 1.0), (fend, 0.0)] if fend else []))
def wrap(o, name):
    w = empty(name, tuple(o.location)); o.parent = w; o.location = (0, 0, 0); return w
def onoff(o, pairs): vis(o, pairs)
_SNAP = [set()]
def marca(): _SNAP[0] = set(bpy.data.objects)
def estacao(nome, f0, f1):
    """tudo que foi criado desde marca() (de topo) vai para um grupo que so' aparece de f0 a f1"""
    r = empty(nome, (0, 0, 0))
    for o in list(bpy.data.objects):
        if o not in _SNAP[0] and o.parent is None and o is not r: o.parent = r
    key(r, 'location', 2, [(0, -500.0), (f0 - 1, -500.0), (f0, 0.0), (f1, 0.0), (f1 + 1, -500.0)])
    return r

# =============================================================== PARQUE (mesmo desenho em 4 horarios)
def parque(S_, frozen=False, seed=5):
    """toalha de piquenique, cesta, lago, flores, banco; frozen = lago de gelo, grama branca"""
    ox, oy = S_.o.x, S_.o.y
    make('cube', S_.p(0.0, 2.2, 0.012), (1.25, 0.95, 0.012), mat=toon('toalha', '#e2382f', shade=0.75, tex='plaster'), ol=0.01, smooth=False)
    for i in range(-2, 3): make('cube', S_.p(i * 0.5, 2.2, 0.026), (0.07, 0.95, 0.002), mat=toon('toalha2', '#ffffff', shade=0.85), smooth=False)
    for j in range(-1, 2): make('cube', S_.p(0.0, 2.2 + j * 0.6, 0.027), (1.25, 0.07, 0.002), mat=toon('toalha2', '#ffffff', shade=0.85), smooth=False)
    cb = S_.p(0.95, 2.75, 0.0)
    make('cube', (cb[0], cb[1], 0.18), (0.26, 0.17, 0.16), mat=toon('cesta', '#b8864a', shade=0.6, tex='wood'), ol=0.012, smooth=False, bevel=0.02)
    make('torus:0.08', (cb[0], cb[1], 0.36), (0.2, 0.2, 0.2), rot=(math.pi / 2, 0, 0), mat=toon('cesta', '#b8864a', shade=0.6, tex='wood'), segs=16)
    for k in range(3): make('sphere', S_.p(-0.7 + 0.18 * k, 1.75, 0.07), (0.07, 0.07, 0.07), mat=toon('maca', '#d8352a', shade=0.6), ol=0.006, segs=10)
    # lago
    lago = S_.p(7.5, 11.0, 0.0)
    if frozen:
        make('cylcap', (lago[0], lago[1], 0.03), (5.5, 3.6, 0.03), mat=toon('gelolago', '#d8eef8', shade=0.85, spec=True), ol=0.015, segs=40)
    else:
        w = make('grid:30', (lago[0], lago[1], 0.02), (5.5, 3.6, 1), mat=toon('lagoag', '#3d86b8', shade=0.65, spec=True), smooth=True, name='lago%d' % int(oy))
        for b_ in w.data.vertices:
            if (b_.co.x) ** 2 + (b_.co.y) ** 2 > 1.0: b_.co.z = -0.5
        wv = w.modifiers.new('wave', 'WAVE'); wv.height = 0.05; wv.width = 1.2; wv.speed = 0.05
    make('torus:0.12', (lago[0], lago[1], 0.0), (5.6, 3.7, 1.0), mat=toon('pedra', '#9a958c', shade=0.6, tex='stone'), segs=40)
    # banco de praca
    bx = S_.p(-4.0, 6.0, 0.0)
    for X in (-1, 1): make('cube', (bx[0] + 0.7 * X, bx[1], 0.22), (0.05, 0.22, 0.22), mat=toon('ferro', '#2a2f3a', shade=0.6), smooth=False)
    make('cube', (bx[0], bx[1], 0.46), (0.85, 0.24, 0.035), mat=toon('banco', '#9a6a40', shade=0.6, tex='wood'), ol=0.01, smooth=False)
    make('cube', (bx[0], bx[1] + 0.22, 0.75), (0.85, 0.03, 0.18), mat=toon('banco', '#9a6a40', shade=0.6, tex='wood'), ol=0.01, smooth=False)
    # arvores perto (as de fundo vem do set_campo)
    r = random.Random(seed)
    for (x, y, h) in ((-6.5, 4.0, 5.5), (5.0, 3.5, 6.0), (-9.0, 12.0, 7.0), (2.0, 16.0, 6.5), (13.0, 7.0, 6.0)):
        P3.tree(ox + x, oy + y, h=h, seed=int(x * 3 + y))
    flores = []
    for i in range(16):
        a = i / 16 * 2 * math.pi; x = math.cos(a) * 2.0 + r.uniform(-0.2, 0.2); y = 2.2 + math.sin(a) * 1.7 + r.uniform(-0.2, 0.2)
        if abs(x) < 1.35 and abs(y - 2.2) < 1.05: continue
        g = empty('flor%d_%d' % (int(oy), i), S_.p(x, y, 0.0))
        make('cylcap', S_.p(x, y, 0.13), (0.012, 0.012, 0.13), mat=toon('caule', '#3a8a2a', shade=0.6), parent=g, segs=6)
        make('sphere', S_.p(x, y, 0.27), (0.06, 0.06, 0.04), mat=toon('petal%d' % (i % 3), ['#f2c230', '#e2382f', '#c75ad6'][i % 3], shade=0.65), ol=0.005, parent=g, segs=10)
        flores.append(g)
    S_.flores = flores
    return S_

PD = L.set_campo((0, 0), 'day', seed=5); parque(PD)
PN = L.set_campo((0, 400), 'night', seed=5); parque(PN)
PG = L.set_campo((0, 800), 'night', seed=5, grama='#d6e4ee'); parque(PG, frozen=True)
PS = L.set_campo((0, 1200), 'dusk', seed=5); parque(PS)
ES = L.set_espaco((400, 0))                       # espaco: Sol, Terra, orbita
EX = L.set_explica((-400, 0))                     # estudio de explicacao
G2 = L.set_espaco((800, 400))                     # espaco profundo: planetas errantes, galaxia
SN = (400, 400)                                   # Islandia, noite de neve
IS = L.set_campo(SN, 'night', seed=11, arvores=0, cerca=False, grama='#e6eef4')
FM = L.Set('fundo', (-400, 400), 'dark')          # fundo do mar

# ---- ceu do parque de dia: Sol, Lua palida de dia, pipa, aves, nuvens
SOL_PD = L.sun(PD.p(-10.0, 75.0, 32.0), 4.5, 'sol_ceu')
LUA_PD = L.moon(PD.p(14.0, 80.0, 30.0), 2.0, 'lua_dia', glow=False)
L.birds(PD.p(0, 12, 0), n=7, R=12, z=10, seed=3)
L.clouds(PD.p(0, 0, 0), n=7, seed=4)
L.birds(PS.p(0, 14, 0), n=5, R=12, z=11, seed=6, dark=True)
L.clouds(PS.p(0, 0, 0), n=5, seed=8, col='#f6c7a8')

def pipa(pos, s=1.0, name='pipa'):
    g = empty(name, pos); x, y, z = pos
    make('cube', pos, (0.55 * s, 0.02 * s, 0.55 * s), rot=(0, math.pi / 4, 0), mat=toon('pipa', '#ffd23a', shade=0.8), ol=0.015, parent=g, smooth=False)
    make('cube', (x, y - 0.01, z), (0.39 * s, 0.025 * s, 0.03 * s), rot=(0, math.pi / 4, 0), mat=toon('pipa2', '#e2382f', shade=0.7), parent=g, smooth=False)
    make('cube', (x, y - 0.01, z), (0.39 * s, 0.025 * s, 0.03 * s), rot=(0, -math.pi / 4, 0), mat=toon('pipa2', '#e2382f', shade=0.7), parent=g, smooth=False)
    for k in range(5): make('cube', (x + 0.08 * math.sin(k), y, z - 0.9 * s - k * 0.32 * s), (0.08 * s, 0.01, 0.04 * s), rot=(0, 0.6 * (-1) ** k, 0), mat=toon('rabo', ['#2f6fd6', '#3cae5a'][k % 2], shade=0.7), parent=g, smooth=False)
    make('cylcap', (x, y, z - 1.0 * s), (0.006, 0.006, 0.6 * s), mat=toon('linha', '#ffffff', flat=True), parent=g, segs=4)
    key(g, 'rotation_euler', 1, [(f, 0.18 * math.sin(f * 0.05)) for f in range(0, NF, 6)])
    key(g, 'location', 2, [(f, z + 0.5 * math.sin(f * 0.031)) for f in range(0, NF, 6)])
    return g
PIPA = pipa(PD.p(3.5, 14.0, 9.0), 1.0, 'pipa_dia')
PIPA_LINHA = beam(PD.p(1.4, 3.0, 0.8), PD.p(3.5, 14.0, 8.0), '#ffffff', 0.008, 'pipa_linha', emit=1.0)

# ---- parque de noite: Lua que apaga; ceu preto com estrelas (o set_campo night ja' tem estrelas)
LUA_PN = L.moon(PN.p(14.0, 80.0, 30.0), 2.0, 'lua_noite', glow=True)
SOL_PS = L.sun(PS.p(-6.0, 150.0, 0.0), 9.0, 'sol_nasce')

# =============================================================== ESPACO: Sol, Terra, frente de luz, gravidade
SUNC = ES.p(-7.0, 0.0, 3.0); RORB = 10.0
SUNE = L.sun(SUNC, 2.2, 'sol_esp')
SUNOFF = make('sphere', SUNC, (2.2, 2.2, 2.2), mat=toon('solmorto', '#140c10', shade=1.0, flat=True), segs=32, name='sol_apagado')
GIG = make('sphere', SUNC, (2.2, 2.2, 2.2), mat=toon('gigante', '#ff5a2a', shade=1.0, emit=2.2, flat=True), segs=40, name='gigante')
GIGH = make('sphere', SUNC, (2.75, 2.75, 2.75), mat=toon('giganteh', '#ff8a3a', shade=1.0, emit=1.2, flat=True, alpha=True), segs=32, name='gigante_halo')
FAPAGA = WT('apaga', 0); FVOLTA = F[39][0]; FINCHA = WT('inchar', 40)
onoff(SUNE, [(0, 1), (FAPAGA, 0), (FVOLTA, 1), (FINCHA + 20, 0)])
onoff(SUNOFF, [(0, 0), (FAPAGA, 1), (FVOLTA, 0)])
for o in (GIG, GIGH):
    for i in range(3): key(o, 'scale', i, [(0, 0.0), (FINCHA - 1, 0.0), (FINCHA, 1.0), (F[40][1] - 5, 3.2), (F[40][1], 3.2), (F[41][0], 0.0)])
# Terra: orbita ate' o fim da gravidade, depois linha reta (tangente)
TERRA = L.globe(ES.p(3.0, 0.0, 3.0), 0.9, 'terra_esp'); L.spin(TERRA, 0, NF, turns=3.0)
FGRAV = WT('acaba', 14); W_ORB = 0.0035
def terra_pos(f):
    if f <= FGRAV:
        a = W_ORB * f; return (SUNC[0] + RORB * math.cos(a), SUNC[1] + RORB * math.sin(a), SUNC[2])
    a = W_ORB * FGRAV; v = RORB * W_ORB * 1.6; t = f - FGRAV
    return (SUNC[0] + RORB * math.cos(a) - math.sin(a) * v * t, SUNC[1] + RORB * math.sin(a) + math.cos(a) * v * t, SUNC[2])
TP = [(f, terra_pos(f)) for f in range(0, NF + 2, 3)]
TERRAT = bpy.data.objects['terra_esp_tilt']
for i in range(3): key(TERRAT, 'location', i, [(f, p[i]) for f, p in TP])
ORBR = make('torus:0.004', SUNC, (RORB, RORB, RORB), mat=toon('orbita', '#5a7ab8', shade=1.0, flat=True), segs=96, name='orbita')
onoff(ORBR, [(0, 0), (F[12][0], 1), (F[15][0], 0)])
_a = W_ORB * FGRAV; P0 = Vector(terra_pos(FGRAV)); DIRT = Vector((-math.sin(_a), math.cos(_a), 0))
RETA = beam(P0, P0 + DIRT * 14.0, '#ffd23a', 0.02, 'reta', emit=1.6)
grow(RETA, FGRAV, F[14][1] - 4, F[15][0])
# frente de luz (b4) e aneis de gravidade (b13)
LUZF = make('torus:0.012', SUNC, (1, 1, 1), mat=toon('frenteluz', '#ffe48a', shade=1.0, emit=2.4, flat=True), segs=96, name='frente_luz')
fl0 = F[4][0] + 4
for i in range(3): key(LUZF, 'scale', i, [(0, 0.0), (fl0, 0.0), (fl0 + 1, 2.3), (F[4][1] - 2, RORB), (F[4][1], 0.0)])
ANEIS = []
for k in range(3):
    an = make('torus:0.03', SUNC, (1, 1, 1), mat=toon('anelg', '#9d7bff', shade=1.0, emit=1.8, flat=True), segs=64, name='anel%d' % k)
    f0 = WT('gravidade', 13) + k * 12
    for i in range(3): key(an, 'scale', i, [(0, 0.0), (f0, 0.0), (f0 + 1, 2.4), (f0 + 40, RORB * 1.05), (f0 + 41, 0.0)])
    ANEIS.append(an)
def terra_at(f): return Vector(terra_pos(f))

# =============================================================== ESPACO PROFUNDO: planetas errantes + galaxia
GC = G2.p(0.0, 0.0, 3.0)
ERR = []
rr = random.Random(7)
for k in range(6):
    R = [1.6, 0.6, 0.9, 0.5, 0.7, 0.45][k]
    p0 = (GC[0] + [0.0, -5.0, 4.5, -3.0, 6.5, 2.0][k], GC[1] + [0.0, 6.0, 8.0, 14.0, 16.0, 20.0][k], GC[2] + [0.0, 2.0, -1.5, 3.5, 2.5, -2.0][k])
    pl = empty('errante%d' % k, p0)
    make('sphere', p0, (R, R, R), mat=toon('errante%d' % k, ['#3a4a6a', '#4a3a5a', '#2f4a4a', '#5a4a3a', '#3a3a4a', '#4a5a6a'][k], shade=0.55), ol=0.02 * R, segs=28, parent=pl)
    make('torus:0.02', p0, (R * 1.08,) * 3, rot=(1.2, 0.3, 0), mat=toon('aroerr', '#7fa6ff', shade=1.0, emit=1.2, flat=True), segs=40, parent=pl)
    v = (0.0, 0.0, 0.0) if k == 0 else (rr.uniform(-0.0008, 0.0008), 0.0, rr.uniform(-0.0005, 0.0005))
    key(pl, 'location', 0, [(0, p0[0]), (NF, p0[0] + v[0] * NF)]); key(pl, 'location', 2, [(0, p0[2]), (NF, p0[2] + v[2] * NF)])
    key(pl, 'rotation_euler', 2, [(0, 0), (NF, 2.5 * (1 if k % 2 else -1))])
    ERR.append(pl)
GAL = empty('galaxia', G2.p(0.0, 60.0, 8.0))
GM = [toon('estg%d' % i, c, shade=1.0, emit=2.2, flat=True) for i, c in enumerate(('#ffffff', '#ffe9a8', '#a8c8ff', '#ffc2e0'))]
for i in range(520):
    arm = i % 2; t = rr.uniform(0.05, 1.0); ang = arm * math.pi + t * 3.2 * math.pi + rr.uniform(-0.25, 0.25)
    rad = t * 22.0; x = math.cos(ang) * rad + rr.uniform(-1.2, 1.2); y = math.sin(ang) * rad * 0.42 + rr.uniform(-0.6, 0.6); z = rr.uniform(-0.5, 0.5)
    s = rr.uniform(0.12, 0.3)
    make('sphere', (GAL.location.x + x, GAL.location.y + z, GAL.location.z + y), (s, s, s), mat=GM[i % 4], parent=GAL, segs=6)
make('sphere', tuple(GAL.location), (3.4, 2.0, 2.0), mat=toon('nucleo', '#fff3c4', shade=1.0, emit=2.6, flat=True), parent=GAL, segs=24)
make('sphere', tuple(GAL.location), (6.0, 3.0, 3.6), mat=toon('nucleoh', '#ffd8a8', shade=1.0, emit=1.2, flat=True, alpha=True), parent=GAL, segs=24)
key(GAL, 'rotation_euler', 1, [(0, 0.0), (NF, 0.9)])

# =============================================================== ESTUDIO: interruptor, Lua refletindo, termometro, folha, gelo
# interruptor (b7)
marca()
SWP = EX.p(0.0, 2.0, 2.2)
make('cube', SWP, (0.55, 0.06, 0.8), mat=toon('espelhoint', '#f4f1ea', shade=0.8), ol=0.02, smooth=False, bevel=0.06)
TECLA = make('cube', (SWP[0], SWP[1] - 0.1, SWP[2]), (0.2, 0.08, 0.36), mat=toon('tecla', '#ffffff', shade=0.85), ol=0.015, smooth=False, bevel=0.03, name='tecla')
key(TECLA, 'rotation_euler', 0, [(0, -0.35), (WT('interruptor', 7) - 1, -0.35), (WT('interruptor', 7) + 2, 0.35)])
SOL7 = L.sun(EX.p(0.0, 2.6, 3.9), 0.5, 'sol7')
SOL7X = make('sphere', EX.p(0.0, 2.6, 3.9), (0.5, 0.5, 0.5), mat=toon('solmorto', '#140c10', shade=1.0, flat=True), segs=24, name='sol7x')
onoff(SOL7, [(0, 0), (F[7][0], 1), (WT('interruptor', 7) + 2, 0)]); onoff(SOL7X, [(0, 0), (WT('interruptor', 7) + 2, 1), (F[7][1], 0)])
estacao('est_int', F[7][0], F[7][1])
# Lua refletindo (b10): Sol -> Lua -> olho na Terra
marca()
B10 = EX.p(0.0, 12.0, 0.0)
SOL10 = L.sun((B10[0] - 2.2, B10[1] + 1.0, 3.4), 0.55, 'sol10')
LUA10 = L.moon((B10[0] + 1.2, B10[1] + 0.6, 3.0), 0.38, 'lua10', glow=False)
TER10 = L.globe((B10[0] + 0.2, B10[1] - 0.4, 1.4), 0.45, 'terra10', nuvens=False, seed=3)
R1 = beam((B10[0] - 1.6, B10[1] + 0.9, 3.3), (B10[0] + 0.9, B10[1] + 0.65, 3.05), '#ffd23a', 0.035, 'raio1')
R2 = beam((B10[0] + 1.0, B10[1] + 0.55, 2.75), (B10[0] + 0.45, B10[1] - 0.3, 1.8), '#fff3c4', 0.025, 'raio2')
for o in (SOL10, LUA10, TER10): onoff(o, [(0, 0), (F[10][0], 1), (F[10][1], 0)])
grow(R1, F[10][0] + 4, F[10][0] + 14, F[10][1]); grow(R2, WT('refletia', 10), WT('refletia', 10) + 8, F[10][1])
estacao('est_lua', F[10][0], F[10][1])
# termometro (b16-18) e chao quente (b16)
marca()
TH = EX.p(0.0, 24.0, 0.0)
make('cylcap', (TH[0], TH[1], 2.4), (0.22, 0.22, 1.9), mat=toon('vidro', '#dff4ff', shade=0.9, spec=True, alpha=0.3), ol=0.015, segs=20)
make('sphere', (TH[0], TH[1], 0.45), (0.38, 0.38, 0.38), mat=toon('bulbo', '#e2382f', shade=0.7), ol=0.015, segs=20)
COL = make('cylcap', (TH[0], TH[1] - 0.26, 0.6), (0.11, 0.11, 1.0), mat=toon('mercurio', '#e2382f', shade=0.7), segs=16, name='coluna')
COL.data.transform(M.Matrix.Translation((0, 0, 1.0)))
ZTH = lambda c: (c + 80) / 110 * 3.3            # temperatura -> altura (m) acima de 0.6
def colh(c): return ZTH(c) / 2.0                # escala z da coluna (malha tem 2 m)
for c, t in ((20, '20°'), (0, '0°'), (-40, '-40°'), (-70, '-70°')):
    make('cube', (TH[0] + 0.3, TH[1], 0.6 + ZTH(c)), (0.12, 0.02, 0.012), mat=toon('marca', '#ffffff', flat=True), smooth=False)
    E.label(t, (TH[0] + 0.75, TH[1], 0.55 + ZTH(c)), 0.16, '#ffffff', f0=F[16][0] + 2, f1=F[19][0], pop=False)
key(COL, 'scale', 2, [(0, colh(20)), (F[16][1], colh(15)), (WT('zero', 17), colh(-18)), (WT('setenta', 18) + 6, colh(-73))])
CHAO = make('cube', (TH[0] - 1.05, TH[1] - 0.3, 0.3), (0.45, 0.45, 0.3), mat=toon('chaoq', '#c76a3a', shade=0.6, tex='stone'), ol=0.015, smooth=False, bevel=0.04)
estacao('est_term', F[16][0], F[19][0])
# folha (b19)
marca()
FO = EX.p(0.0, -2.0, 0.0)
FOLHA = make('sphere', (FO[0], FO[1], 2.4), (1.0, 0.06, 0.55), rot=(0, 0.35, 0), mat=toon('folha', '#4fae3a', shade=0.65), ol=0.02, segs=24, name='folha')
make('cube', (FO[0], FO[1] - 0.07, 2.4), (0.95, 0.01, 0.02), rot=(0, 0.35, 0), mat=toon('nervura', '#2f7a22', shade=0.6), smooth=False)
SOL19 = L.sun((FO[0] - 1.3, FO[1] + 1.0, 4.2), 0.45, 'sol19')
SOL19X = make('sphere', (FO[0] - 1.3, FO[1] + 1.0, 4.2), (0.45, 0.45, 0.45), mat=toon('solmorto', '#140c10', shade=1.0, flat=True), segs=24, name='sol19x')
RF = [beam((FO[0] - 1.0, FO[1] + 0.8, 3.85 - 0.25 * k), (FO[0] - 0.5 + 0.3 * k, FO[1] + 0.05, 2.75 - 0.25 * k), '#ffd23a', 0.025, 'raiof%d' % k) for k in range(3)]
for o in (FOLHA,): onoff(o, [(0, 0), (F[19][0], 1), (F[19][1], 0)])
onoff(SOL19, [(0, 0), (F[19][0], 1), (WT('param', 19), 0)]); onoff(SOL19X, [(0, 0), (WT('param', 19), 1), (F[19][1], 0)])
for o in RF: grow(o, F[19][0] + 2, F[19][0] + 8, WT('param', 19))
estacao('est_folha', F[19][0], F[19][1])
# corte do lago congelado (b24-25): agua embaixo, gelo cai por cima
marca()
IC = EX.p(0.0, -14.0, 0.0)
AGUA = make('cube', (IC[0], IC[1], 1.2), (1.8, 0.9, 1.2), mat=toon('aguacorte', '#2b6fae', shade=0.75, alpha=0.72), ol=0.015, smooth=False, name='agua_corte')
GELO = make('cube', (IC[0], IC[1], 2.55), (1.85, 0.95, 0.15), mat=toon('gelocorte', '#e6f6ff', shade=0.85, spec=True), ol=0.015, smooth=False, bevel=0.03, name='gelo_corte')
fcob = WT('cobertor', 24)
key(GELO, 'location', 2, [(0, 6.0), (fcob - 6, 6.0), (fcob + 2, 2.55), (fcob + 5, 2.62), (fcob + 8, 2.55)])
PEIXES = []
for k in range(4):
    pz = 0.6 + 0.4 * k; px = IC[0] - 1.2 + 0.7 * k
    fo = make('sphere', (px, IC[1] - 0.2, pz), (0.16, 0.05, 0.08), mat=toon('peixe', '#f2a23a', shade=0.65), ol=0.006, segs=10, name='peixe%d' % k)
    key(fo, 'location', 0, [(f, px + 0.6 * math.sin(f * 0.04 + k)) for f in range(F[24][0], F[26][0] + 2, 3)])
    PEIXES.append(fo)
estacao('est_gelo', F[24][0], F[26][0])

# =============================================================== FUNDO DO MAR (fontes hidrotermais)
fox, foy = FM.o.x, FM.o.y
M.sky_dome((fox, foy, 0), 60, '#010812', '#06233a', 'sky_fundo')
make('grid:40', (fox, foy, 0), (40, 40, 1), mat=toon('areiafundo', '#4a4238', shade=0.6, tex='sand'), name='chao_fundo')
for i in range(30):
    rq = random.Random(i)
    make('sphere', (fox + rq.uniform(-14, 14), foy + rq.uniform(-4, 18), 0.0), (rq.uniform(0.3, 1.2), rq.uniform(0.3, 1.2), rq.uniform(0.15, 0.5)), mat=toon('rochaf', '#3a3530', shade=0.6, tex='stone'), ol=0.01, segs=10)
VENTS = []
for k, (x, y, h) in enumerate(((0.0, 6.0, 3.2), (-3.2, 8.5, 2.4), (3.6, 9.5, 2.8), (-6.0, 12.0, 3.6))):
    for j in range(4):
        rj = 0.55 - j * 0.1
        make('cylcap', (fox + x, foy + y, h * j / 4 + h / 8), (rj, rj, h / 8), mat=toon('chamine', '#2f2a28', shade=0.55, tex='stone'), ol=0.015, segs=12)
        make('torus:0.08', (fox + x, foy + y, h * (j + 1) / 4 - 0.02), (rj * 1.05,) * 3, mat=toon('brasa', '#ff7a2a', shade=1.0, emit=2.2, flat=True), segs=16)
    VENTS.append((fox + x, foy + y, h + 0.1))
for (vx, vy, vz) in VENTS:
    for f in range(F[26][0] - 30, F[29][0], 7): fx.puff(f, (vx, vy, vz), n=2, size=0.45, spread=0.35, up=2.6, life=40, seed=int(vx * 7 + f))
VERMES = []
for i in range(26):
    rv = random.Random(100 + i); x = rv.uniform(-2.2, 2.2); y = rv.uniform(3.6, 6.0); h = rv.uniform(0.5, 1.1)
    g = empty('verme%d' % i, (fox + x, foy + y, 0.0))
    make('cylcap', (fox + x, foy + y, h / 2), (0.05, 0.05, h / 2), mat=toon('tubo', '#e9e2d0', shade=0.7), ol=0.006, parent=g, segs=8)
    make('sphere', (fox + x, foy + y, h + 0.06), (0.09, 0.09, 0.12), mat=toon('pluma', '#e2382f', shade=0.7, emit=1.3), ol=0.006, parent=g, segs=10)
    key(g, 'rotation_euler', 0, [(f, 0.12 * math.sin(f * 0.07 + i)) for f in range(F[26][0] - 4, F[29][0] + 2, 4)])
    VERMES.append(g)
for i in range(8):
    rb = random.Random(200 + i)
    make('cylcap', (fox + rb.uniform(-3, 3), foy + rb.uniform(3, 9), 0.02), (rb.uniform(0.4, 0.9), rb.uniform(0.3, 0.7), 0.02), mat=toon('bacteria', '#f4f0d8', shade=0.85, emit=1.2), segs=14)
CAMAROES = []
for i in range(9):
    rc = random.Random(300 + i); cx0 = fox + rc.uniform(-2.5, 2.5); cy0 = foy + rc.uniform(3.5, 7.0); cz0 = rc.uniform(0.3, 1.6)
    g = empty('camarao%d' % i, (cx0, cy0, cz0))
    make('sphere', (cx0, cy0, cz0), (0.16, 0.06, 0.06), mat=toon('camarao', '#f7c6b0', shade=0.7, emit=1.1), ol=0.005, parent=g, segs=10)
    make('cone', (cx0 - 0.18, cy0, cz0), (0.05, 0.05, 0.06), rot=(0, -math.pi / 2, 0), mat=toon('camarao', '#f7c6b0', shade=0.7, emit=1.1), parent=g, segs=6)
    ph = rc.uniform(0, 6.28); R_ = rc.uniform(0.4, 1.0)
    key(g, 'location', 0, [(f, cx0 + R_ * math.cos(f * 0.03 + ph)) for f in range(F[26][0] - 4, F[29][0] + 2, 3)])
    key(g, 'location', 1, [(f, cy0 + R_ * 0.6 * math.sin(f * 0.03 + ph)) for f in range(F[26][0] - 4, F[29][0] + 2, 3)])
    key(g, 'rotation_euler', 2, [(f, f * 0.03 + ph + math.pi / 2) for f in range(F[26][0] - 4, F[29][0] + 2, 3)])
    CAMAROES.append(g)
CRABF = [L.crab((fox + 1.4 + 0.6 * k, foy + 4.2 - 0.3 * k, 0.02), s=1.1) for k in range(2)]

# =============================================================== ISLANDIA: casas aquecidas, vapor, estufa
ix, iy = SN
for i in range(5):   # montanhas de neve
    make('sphere', (ix - 50 + i * 25, iy + 60, -6), (16, 12, 14), mat=toon('neve', '#eef4f8', shade=0.72, tex='plaster'), segs=20)
CASAS = [(-4.5, 7.5, '#e2382f'), (0.0, 9.0, '#f2e3c6'), (4.8, 7.8, '#2f6fd6'), (-9.0, 11.0, '#f0c75e'), (9.0, 11.5, '#3cae5a')]
for (x, y, c) in CASAS: P3.house(ix + x, iy + y, 3.2, 2.6, c, rz=0.0, d=3.0, lit=True, roof='#3a3f47')
for (x, y, c) in CASAS: make('cube', (ix + x, iy + y, 2.62 + 0.45 * 3.0 + 0.05), (1.9, 1.9, 0.06), mat=toon('nevet', '#f6fbff', shade=0.85), smooth=False)
POCO = (ix + 2.6, iy + 3.0, 0.0)
make('cylcap', (POCO[0], POCO[1], 0.03), (1.4, 1.0, 0.03), mat=toon('pocoq', '#7fd6e8', shade=0.8, emit=1.3), ol=0.012, segs=24)
make('torus:0.15', (POCO[0], POCO[1], 0.02), (1.45, 1.05, 1.0), mat=toon('pedra', '#6a655c', shade=0.6, tex='stone'), segs=24)
for k in range(3): make('cylcap', (ix - 2.0 + 2.0 * k, iy + 5.0, 0.25), (0.12, 0.12, 1.6), rot=(math.pi / 2, 0, 0), mat=toon('cano', '#9aa0a8', shade=0.55, spec=True), ol=0.008, segs=10)
for f in range(F[31][0] - 20, F[34][0], 6): fx.puff(f, (POCO[0], POCO[1], 0.2), n=2, size=0.55, spread=0.5, up=2.4, life=44, seed=f)
EST = (ix - 2.6, iy + 2.8, 0.0)
make('cube', (EST[0], EST[1], 1.0), (1.6, 1.0, 1.0), mat=toon('vidroest', '#cfeeff', shade=0.9, spec=True, alpha=0.22), ol=0.02, smooth=False, name='estufa')
make('cube', (EST[0], EST[1], 2.15), (1.65, 1.05, 0.15), mat=toon('vidroest', '#cfeeff', shade=0.9, spec=True, alpha=0.22), ol=0.02, smooth=False)
for X in (-1, 0, 1):
    make('cube', (EST[0] + 1.6 * X, EST[1] - 1.0, 1.1), (0.03, 0.03, 1.1), mat=toon('ferro', '#2a2f3a', shade=0.6), smooth=False)
    make('cube', (EST[0] + 0.9 * X, EST[1], 1.85), (0.5, 0.9, 0.025), mat=toon('led', '#ff5adf', shade=1.0, emit=2.6, flat=True), smooth=False)
for k in range(10):
    make('sphere', (EST[0] - 1.2 + 0.27 * k, EST[1] + (0.3 if k % 2 else -0.3), 0.35), (0.16, 0.16, 0.22), mat=toon('alface', '#5cc24a', shade=0.7, emit=1.2), ol=0.008, segs=10)
make('cube', (EST[0], EST[1], 0.1), (1.55, 0.95, 0.1), mat=toon('terra', '#5a3a22', shade=0.6), smooth=False)

# =============================================================== ELENCO
VT = E.hero(); AM = E.person('amiga', 'AM'); P1 = E.person('povo1', 'P1'); P2 = E.person('povo2', 'P2')
ICV = E.hand_prop(VT, 'icecream', 'R', col='#7fc8ff'); ICA = E.hand_prop(AM, 'icecream', 'R')
FLV = E.hand_prop(VT, 'flashlight', 'R'); FLA = E.hand_prop(AM, 'flashlight', 'R')
PH1 = E.hand_prop(P1, 'phone', 'R'); PH2 = E.hand_prop(P2, 'phone', 'R')
for w in (ICV, ICA): vis(w, [(0, 0), (F[1][0], 1), (F[7][0], 0)])
vis(FLV, [(0, 0), (F[8][0], 1), (F[34][0], 0)]); vis(FLA, [(0, 0), (F[8][0], 1), (F[34][0], 0)])
for w in (PH1, PH2): vis(w, [(0, 0), (F[41][0], 1), (F[42][0], 0)])

TOA = lambda S_, x=0.0, y=0.0: S_.p(-0.45 + x, 2.15 + y, 0)   # lugar do heroi na toalha
TOB = lambda S_, x=0.0, y=0.0: S_.p(0.5 + x, 2.3 + y, 0)      # lugar da Bia

# =============================================================== CENAS
# b0 "Hoje, ao meio-dia, o Sol apaga."  espaco: o Sol enorme, e apaga
b = 0; a0, a1 = F[b]
E.cam(b, (SUNC[0] + 2.0, SUNC[1] - 17.0, SUNC[2] + 1.0), SUNC, (SUNC[0] + 1.0, SUNC[1] - 14.0, SUNC[2] + 0.6), SUNC, 24, 24, arc=False)
fx.flash_at(FAPAGA, SUNC, R=4.0, life=10)
E.label('12:00', (SUNC[0], SUNC[1] - 3.0, SUNC[2] + 3.4), 0.8, '#ffd23a', f0=a0 + 3, f1=a1)
E.sfx += [(a0, 'whoosh_low'), (FAPAGA, 'boom_reveal')]; E.events.append(FAPAGA)

# b1 "E durante oito minutos, ninguem na Terra percebe."  parque de dia, plano aberto
b = 1; a0, a1 = F[b]; f8 = WT('oito', b)
E.S(VT, b, 'kneel', TOA(PD), expr='happy', face=AM)
E.S(AM, b, 'kneel', TOB(PD), expr='laugh', face=VT)
E.S(P1, b, 'walk', E.walk(PD.p(-7, 5, 0), PD.p(-2, 7.5, 0), a0, a1), expr='happy', face=PD.p(4, 9, 0))
E.S(P2, b, 'walk', E.walk(PD.p(6, 7.5, 0), PD.p(2.5, 6.0, 0), a0, a1), expr='kind', face=PD.p(-4, 5, 0), ph=7)
E.cam(b, PD.p(-3.5, -9.0, 4.2), PD.p(0.5, 5.0, 1.8), PD.p(-2.6, -7.6, 3.4), PD.p(0.5, 5.0, 2.2), 24, 24, arc=False)
E.label('8 MINUTOS', PD.p(0.0, 3.0, 3.6), 0.62, '#ffd23a', f0=f8, f1=a1)
E.sfx += [(f8, 'pop')]

# b2 "Voce esta' num piquenique no parque com a Bia."  os dois na toalha
b = 2; a0, a1 = F[b]; fbia = WT('bia', b)
E.S(VT, b, 'kneel', TOA(PD), expr='happy', face='cam', off=20)
E.S(AM, b, 'kneel', TOB(PD), expr='happy', face=VT)
E.two(b, TOA(PD), TOB(PD), d=3.2, h=0.9, side=-0.3, l=28)
E.label('BIA', PD.p(0.55, 2.3, 1.55), 0.24, '#ffffff', f0=fbia, f1=a1)

# b3 "Ceu azul, sorvete na mao, uma pipa la' no alto."  camera sobe da mao ate' a pipa
b = 3; a0, a1 = F[b]; fpi = WT('pipa', b)
E.S(VT, b, 'hold_out', TOA(PD), expr='happy', face='cam', off=10)
E.S(AM, b, 'lookup', TOB(PD), expr='happy', face=PD.p(3.5, 14, 9))
E.cam(b, PD.p(-0.9, 0.6, 0.9), PD.p(-0.4, 2.2, 0.85), PD.p(-1.4, -3.0, 1.0), PD.p(3.0, 14.0, 8.0), 28, 24, arc=False)
E.sfx += [(fpi, 'whoosh_mid')]

# b4 "So' que a luz que bate no seu rosto saiu do Sol oito minutos atras."  espaco: frente de luz viajando
b = 4; a0, a1 = F[b]; f84 = WT('oito', b)
pE4 = terra_at(a0); MID4 = (Vector(SUNC) + pE4) / 2
E.cam(b, (MID4.x, MID4.y - 6.0, MID4.z + 17.0), tuple(MID4), (MID4.x, MID4.y - 5.5, MID4.z + 16.0), tuple(MID4), 22, 22, arc=False)
E.label('TERRA', (pE4.x, pE4.y + 1.6, pE4.z + 0.3), 0.6, '#7fc8ff', f0=a0 + 4, f1=a1, rot=(math.radians(20), 0, 0))
E.label('8 MIN 20 S', (MID4.x + 1.5, MID4.y + 0.5, MID4.z + 0.5), 1.0, '#ffd23a', f0=f84, f1=a1, rot=(math.radians(20), 0, 0))
E.label('150 MILHÕES DE KM', (MID4.x + 1.5, MID4.y - 1.5, MID4.z + 0.5), 0.55, '#ffffff', f0=f84 + 6, f1=a1, rot=(math.radians(20), 0, 0))
E.sfx += [(a0 + 4, 'whoosh_low'), (f84, 'chaching')]; E.events.append(f84)

# b5 "Ela ainda esta' viajando. Entao o dia continua lindo."  parque: os dois rindo, sorvete
b = 5; a0, a1 = F[b]; fli = WT('lindo', b)
E.S(VT, b, 'laugh_point', TOA(PD), expr='laugh', face=AM)
E.S(AM, b, 'cheer', TOB(PD), expr='laugh', face=VT)
E.cam(b, PD.p(1.6, -2.6, 1.4), PD.p(0.0, 2.2, 0.9), PD.p(1.0, -2.0, 1.35), PD.p(0.0, 2.2, 0.95), 27, 27)
E.sfx += [(a0 + 2, 'laugh')]

# b6 "Ate' que, ao meio-dia e oito, tudo some de uma vez."  o heroi olha o relogio; o Sol no ceu some
b = 6; a0, a1 = F[b]; fso = WT('some', b)
E.S(VT, b, 'look_wrist', TOA(PD), expr=[(0, 'curioso'), (fso - a0, 'shocked')], face='cam', off=20)
E.S(AM, b, 'lookup', TOB(PD), expr=[(0, 'happy'), (fso - a0, 'shocked')], face=PD.p(-10, 75, 32))
E.cam(b, PD.p(1.2, -3.4, 0.8), PD.p(-0.6, 4.0, 3.2), PD.p(1.0, -3.0, 0.7), PD.p(-2.0, 30.0, 14.0), 26, 24, arc=False)
E.label('12:08', PD.p(-0.3, 2.6, 2.25), 0.28, '#ffd23a', f0=a0 + 4, f1=fso)
for i in range(3): key(SOL_PD, 'scale', i, [(0, 1.0), (fso, 1.0), (fso + 2, 1.2), (fso + 4, 0.0)])
fx.flash_at(fso + 2, PD.p(-10.0, 75.0, 32.0), R=9.0, life=8)
E.sfx += [(a0 + 4, 'ding'), (fso + 2, 'boom_reveal')]; E.events.append(fso + 2)

# b7 "Nao e' um por do sol. E' como apagar um interruptor."  estudio: interruptor desliga o Sol
b = 7; a0, a1 = F[b]; fin = WT('interruptor', b)
E.cam(b, EX.p(0.0, -3.4, 2.7), EX.p(0.0, 2.0, 2.9), EX.p(0.0, -2.8, 2.6), EX.p(0.0, 2.0, 2.8), 26, 26, arc=False)
E.label('NÃO É PÔR DO SOL', EX.p(0.0, 1.7, 4.75), 0.19, '#ffffff', f0=a0 + 3, f1=fin)
E.sfx += [(fin + 1, 'impact_soft')]; E.events.append(fin + 1)

# b8 "O ceu fica preto, e aparecem estrelas em pleno meio-dia."  parque de noite: estrelas ao meio-dia
b = 8; a0, a1 = F[b]; fes = WT('estrelas', b)
E.S(VT, b, 'lookup', TOA(PN, 0, -0.4), expr='shocked', face=PN.p(0, 40, 30))
E.S(AM, b, 'scared', TOB(PN, 0.2, -0.4), expr='scared', face=VT)
E.cam(b, PN.p(0.4, -3.6, 0.6), PN.p(0.0, 6.0, 4.5), PN.p(0.2, -3.2, 0.55), PN.p(0.0, 10.0, 7.5), 22, 21, arc=False)
E.label('12:08', PN.p(-1.4, 4.0, 3.6), 0.34, '#ffd23a', f0=fes, f1=a1)
E.sfx += [(a0, 'whoosh_low'), (fes, 'ding')]

# b9 "Quase ao mesmo tempo, a Lua tambem apaga."  a Lua no ceu escurece
b = 9; a0, a1 = F[b]; fap = WT('apaga', b)
E.S(VT, b, 'point_up', TOA(PN, 0, -0.4), expr='shocked', face=PN.p(14, 80, 30))
E.S(AM, b, 'lookup', TOB(PN, 0.2, -0.4), expr='scared', face=PN.p(14, 80, 30))
E.cam(b, PN.p(-1.6, -3.0, 0.7), PN.p(4.0, 30.0, 12.0), PN.p(-1.4, -2.6, 0.7), PN.p(9.0, 55.0, 20.0), 24, 24, arc=False)
for i in range(3): key(LUA_PN, 'scale', i, [(0, 1.0), (fap, 1.0), (fap + 3, 1.1), (fap + 8, 0.0)])
fx.flash_at(fap + 3, PN.p(14.0, 80.0, 30.0), R=4.0, life=8)
E.sfx += [(fap + 2, 'whoosh_low')]

# b10 "Ela nunca teve luz propria. So' refletia o Sol."  estudio: Sol -> Lua -> Terra
b = 10; a0, a1 = F[b]; fre = WT('refletia', b)
E.cam(b, (B10[0] - 0.2, B10[1] - 6.4, 2.6), (B10[0] - 0.2, B10[1] + 0.3, 2.4), (B10[0] - 0.1, B10[1] - 5.8, 2.6), (B10[0] - 0.1, B10[1] + 0.3, 2.4), 24, 24, arc=False)
E.label('SÓ REFLEXO', (B10[0] + 1.2, B10[1] + 0.6, 3.75), 0.26, '#ffffff', f0=fre, f1=a1)
E.sfx += [(a0 + 4, 'whoosh_mid'), (fre, 'ding')]

# b11 "E tem uma coisa mais estranha ainda."  close: lanterna no rosto
b = 11; a0, a1 = F[b]
E.S(VT, b, 'think', TOA(PN, 0, -0.4), expr='curioso', face='cam', off=15)
E.S(AM, b, 'idle', TOB(PN, 0.2, -0.4), expr='worried', face=VT)
E.close(b, TOA(PN, 0, -0.4), d=2.0, side=0.35, l=32)
E.sfx += [(a0 + 3, 'ooh')]

# b12 "A Terra continua girando em volta de um Sol que nao existe mais."  espaco: orbita em volta do nada
b = 12; a0, a1 = F[b]; fne = WT('existe', b)
def atras(f, k=5.5, h=2.6):
    pe = terra_at(f); u = (pe - Vector(SUNC)); u.z = 0; u.normalize(); side = Vector((-u.y, u.x, 0))
    return tuple(pe + u * k + side * 2.2 + Vector((0, 0, h))), tuple((pe + Vector(SUNC)) / 2)
c0_, t0_ = atras(a0); c1_, t1_ = atras(a1)
E.cam(b, c0_, t0_, c1_, t1_, 24, 24, arc=False)
E.label('?', (SUNC[0], SUNC[1], SUNC[2] + 3.4), 1.6, '#ffd23a', f0=fne, f1=a1, rot=(math.pi / 2, 0, math.atan2(-(c0_[0] - SUNC[0]), (c0_[1] - SUNC[1])) + math.pi))
E.sfx += [(fne, 'impact_soft')]

# b13 "Porque a gravidade tambem leva oito minutos para chegar."  aneis de gravidade saindo do Sol
b = 13; a0, a1 = F[b]; fgr = WT('gravidade', b); f813 = WT('oito', b)
c0_, t0_ = atras(a0, 7.0, 4.5); c1_, t1_ = atras(a1, 7.0, 4.5)
E.cam(b, c0_, t0_, c1_, t1_, 22, 22, arc=False)
_rz = math.atan2(-(c0_[0] - t0_[0]), (c0_[1] - t0_[1])) + math.pi
E.label('GRAVIDADE', (t0_[0], t0_[1], t0_[2] + 3.2), 0.9, '#c8b4ff', f0=fgr, f1=a1, rot=(math.pi / 2, 0, _rz))
E.label('8 MIN', (t0_[0], t0_[1], t0_[2] + 2.1), 0.7, '#ffd23a', f0=f813, f1=a1, rot=(math.pi / 2, 0, _rz))
E.sfx += [(fgr, 'whoosh_mid'), (f813, 'pop')]

# b14 "Quando ela acaba, a Terra sai em linha reta, para o escuro."  a Terra sai pela tangente
b = 14; a0, a1 = F[b]; fre14 = WT('reta', b)
pT0 = terra_at(a0); pT1 = terra_at(a1)
c0_, t0_ = atras(a0, 6.0, 4.0); c1_, t1_ = atras(a1, 6.0, 4.0)
E.cam(b, c0_, tuple(pT0), c1_, tuple(pT1), 24, 24, arc=False)
_rz = math.atan2(-(c1_[0] - pT1.x), (c1_[1] - pT1.y)) + math.pi
E.label('LINHA RETA', (pT1.x, pT1.y, pT1.z + 1.8), 0.5, '#ffd23a', f0=fre14, f1=a1, rot=(math.pi / 2, 0, _rz))
E.sfx += [(FGRAV, 'whoosh_low'), (fre14, 'pop')]; E.events.append(FGRAV)

# b15 "Agora comeca o frio."  parque escuro, os dois encolhidos
b = 15; a0, a1 = F[b]; ffr = WT('frio', b)
E.S(VT, b, 'cross', TOA(PN, 0, -0.4), expr='worried', face='cam', off=25)
E.S(AM, b, 'cross', TOB(PN, 0.2, -0.4), expr='scared', face=VT)
E.two(b, TOA(PN, 0, -0.4), TOB(PN, 0.2, -0.4), d=3.4, h=1.1, side=0.3, l=27)
E.label('FRIO', PN.p(0.0, 2.0, 2.45), 0.42, '#7fc8ff', f0=ffr, f1=a1)
E.sfx += [(ffr, 'whoosh_low')]; E.events.append(ffr)

# b16 "No primeiro dia, o chao ainda devolve o calor que guardou."  estudio: chao quente + termometro
b = 16; a0, a1 = F[b]; fca = WT('calor', b)
E.cam(b, (TH[0] - 0.45, TH[1] - 6.6, 2.4), (TH[0] - 0.45, TH[1], 2.5), (TH[0] - 0.4, TH[1] - 6.0, 2.4), (TH[0] - 0.4, TH[1], 2.5), 26, 26, arc=False)
for f in range(fca - 6, a1, 5): fx.puff(f, (TH[0] - 1.05, TH[1] - 0.3, 0.65), n=2, size=0.22, spread=0.5, up=1.2, life=26, seed=f)
E.label('1º DIA', (TH[0] - 0.55, TH[1] - 0.3, 4.75), 0.3, '#ffd23a', f0=a0 + 3, f1=a1)
E.sfx += [(fca, 'whoosh_mid')]

# b17 "Em uma semana, a media do planeta cai abaixo de zero."  termometro desce
b = 17; a0, a1 = F[b]; fze = WT('zero', b)
E.cam(b, (TH[0], TH[1] - 6.4, 2.5), (TH[0], TH[1], 2.5), (TH[0], TH[1] - 5.9, 2.3), (TH[0], TH[1], 2.3), 26, 26, arc=False)
E.label('1 SEMANA', (TH[0], TH[1] - 0.3, 4.75), 0.28, '#ffffff', f0=a0 + 3, f1=a1)
E.label('-18 °C', (TH[0] - 0.62, TH[1] - 0.3, 0.6 + ZTH(-18)), 0.2, '#7fc8ff', f0=fze, f1=a1)
E.sfx += [(a0 + 3, 'pop'), (fze, 'impact_soft')]

# b18 "Em um ano, chega perto de setenta graus negativos."
b = 18; a0, a1 = F[b]; fse = WT('setenta', b)
E.cam(b, (TH[0], TH[1] - 5.4, 1.9), (TH[0], TH[1], 1.9), (TH[0], TH[1] - 4.6, 1.6), (TH[0], TH[1], 1.6), 26, 28, arc=False)
E.label('1 ANO', (TH[0], TH[1] - 0.3, 3.55), 0.3, '#ffffff', f0=a0 + 3, f1=a1)
E.label('-73 °C', (TH[0] - 0.62, TH[1] - 0.3, 0.75 + ZTH(-73)), 0.2, '#7fc8ff', f0=fse, f1=a1)
E.sfx += [(a0 + 3, 'pop'), (fse, 'boom_reveal')]; E.events.append(fse)

# b19 "As plantas param de fazer fotossintese na mesma hora."  folha sem raios de sol
b = 19; a0, a1 = F[b]; fpa = WT('param', b)
E.cam(b, (FO[0] - 0.6, FO[1] - 5.6, 3.0), (FO[0] - 0.6, FO[1], 2.9), (FO[0] - 0.5, FO[1] - 5.0, 3.0), (FO[0] - 0.5, FO[1], 2.9), 26, 26, arc=False)
E.label('FOTOSSÍNTESE', (FO[0] - 0.2, FO[1] - 0.2, 1.4), 0.26, '#ffffff', f0=a0 + 3, f1=a1)
E.label('X', (FO[0] + 0.1, FO[1] - 0.3, 2.4), 1.0, '#ff3b30', f0=fpa, f1=a1)
E.sfx += [(fpa, 'impact')]; E.events.append(fpa)

# b20 "A grama e as plantas pequenas morrem em poucas semanas."  parque congelado: flores murcham
b = 20; a0, a1 = F[b]; fmo = WT('morrem', b)
for k, g in enumerate(PG.flores):
    key(g, 'scale', 2, [(0, 1.0), (fmo + k, 1.0), (fmo + 18 + k, 0.25)])
    key(g, 'rotation_euler', 0, [(0, 0.0), (fmo + k, 0.0), (fmo + 18 + k, 1.1 * (1 if k % 2 else -1))])
E.cam(b, PG.p(2.4, -0.4, 0.55), PG.p(0.0, 2.6, 0.2), PG.p(1.6, -0.2, 0.6), PG.p(-0.4, 2.6, 0.2), 26, 26, arc=False)
E.label('SEMANAS', PG.p(0.0, 2.8, 1.0), 0.3, '#7fc8ff', f0=fmo, f1=a1)
E.sfx += [(fmo, 'whoosh_low')]

# b21 "Mas as arvores grandes podem aguentar anos, ate' decadas, gastando o acucar que guardaram."
b = 21; a0, a1 = F[b]; fde = WT('décadas', b); fac = WT('açúcar', b)
ARV = PG.p(5.0, 3.5, 0.0)
E.S(VT, b, 'point_up', PG.p(3.4, 1.0, 0), expr='curioso', face=ARV)
E.S(AM, b, 'lookup', PG.p(6.6, 1.2, 0), expr='curioso', face=ARV)
E.cam(b, PG.p(5.0, -5.0, 2.0), PG.p(5.0, 3.0, 2.6), PG.p(5.0, -4.2, 2.2), PG.p(5.0, 3.0, 2.8), 24, 24, arc=False)
ACU = []
for k in range(6):
    cu = make('cube', PG.p(5.0 + 0.32 * math.cos(k * 2.1), 2.9, 1.0 + 0.4 * k), (0.12, 0.12, 0.12), mat=toon('acucar', '#ffffff', shade=0.9, emit=1.4), ol=0.008, smooth=False, bevel=0.02, name='acucar%d' % k)
    E.pop(cu, fac + 2 * k, a1); ACU.append(cu)
E.label('DÉCADAS', PG.p(5.0, 2.0, 6.9), 0.5, '#ffd23a', f0=fde, f1=a1)
E.label('AÇÚCAR', PG.p(5.0, 1.6, 0.5), 0.4, '#ffffff', f0=fac, f1=a1)
E.sfx += [(fde, 'chaching'), (fac, 'pop')]

# b22 "Os lagos congelam primeiro. Depois, a superficie do mar."  o mar congela a partir da praia
b = 22; a0, a1 = F[b]; fla = WT('lagos', b); fma = WT('mar', b)
MC = L.set_mar((800, 0), mood='night', seed=21)
GMAR = make('cube', (800, 6.0, 0.06), (60, 1.0, 0.06), mat=toon('gelomar', '#dff2fb', shade=0.85, spec=True), ol=0.015, smooth=False, name='gelo_mar')
GMAR.data.transform(M.Matrix.Translation((0, 1.0, 0)))
key(GMAR, 'scale', 1, [(0, 0.0), (fma - 1, 0.0), (fma + 2, 1.0), (a1, 30.0)])
for k in range(4): make('cube', (800 - 9 + 6 * k, 14 + 6 * k, 0.12), (1.6, 1.0, 0.25), rot=(0, 0, 0.4 * k), mat=toon('gelomar', '#dff2fb', shade=0.85, spec=True), ol=0.012, smooth=False)
E.cam(b, (800.0, -8.0, 6.0), (800.0, 18.0, 0.0), (800.0, -6.0, 9.0), (800.0, 30.0, 0.0), 24, 24, arc=False)
E.label('LAGOS', (800.0, 4.0, 4.2), 0.7, '#ffffff', f0=fla, f1=a1)
E.label('MAR', (803.0, 10.0, 3.6), 0.8, '#7fc8ff', f0=fma, f1=a1)
E.sfx += [(fla, 'pop'), (fma, 'whoosh_low')]; E.events.append(fma)

# b23 "E e' ai' que vem uma surpresa."  close do heroi no parque gelado
b = 23; a0, a1 = F[b]
E.S(VT, b, 'shocked', PG.p(1.0, 1.0, 0), expr='shocked', face='cam', off=10)
E.S(AM, b, 'idle', PG.p(2.1, 1.6, 0), expr='curioso', face=VT)
E.close(b, PG.p(1.0, 1.0, 0), d=2.1, side=-0.3, l=32)
E.sfx += [(a0 + 3, 'boom_reveal')]

# b24 "O gelo vira um cobertor."  corte: o gelo cai em cima da agua
b = 24; a0, a1 = F[b]
E.cam(b, (IC[0], IC[1] - 7.6, 2.4), (IC[0], IC[1], 1.8), (IC[0], IC[1] - 7.0, 2.6), (IC[0], IC[1], 1.9), 26, 26, arc=False)
E.label('COBERTOR', (IC[0], IC[1] - 1.0, 3.35), 0.4, '#ffffff', f0=fcob + 2, f1=a1)
E.sfx += [(fcob + 1, 'impact')]; E.shake.append((fcob + 1, 6, 0.01))

# b25 "Embaixo dele, o oceano continua liquido por muito, muito tempo."  camera desce para baixo do gelo
b = 25; a0, a1 = F[b]; fli2 = WT('líquido', b)
E.cam(b, (IC[0] + 1.2, IC[1] - 5.2, 2.6), (IC[0], IC[1], 1.6), (IC[0] + 0.4, IC[1] - 5.4, 1.1), (IC[0], IC[1], 1.1), 26, 26, arc=False)
E.label('LÍQUIDO', (IC[0], IC[1] - 1.0, 1.25), 0.34, '#7fc8ff', f0=fli2, f1=a1)
E.sfx += [(fli2, 'splash')]

# b26 "La' no fundo, perto das fontes quentes, existe vida que nunca viu o Sol."  fumarolas
b = 26; a0, a1 = F[b]; ffo = WT('fontes', b); fvi = WT('vida', b)
E.cam(b, (fox + 1.0, foy - 5.0, 6.0), (fox - 0.5, foy + 7.0, 2.4), (fox + 0.5, foy - 3.0, 3.2), (fox - 0.5, foy + 6.0, 1.6), 24, 24, arc=False)
E.label('FONTES QUENTES', (fox + 0.4, foy + 1.5, 3.1), 0.22, '#ff9a4a', f0=ffo, f1=a1)
E.sfx += [(a0, 'whoosh_low'), (ffo, 'rumble'), (fvi, 'ooh')]

# b27 "Bacterias, camaroes e vermes que vivem de quimica, nao de luz."
b = 27; a0, a1 = F[b]
E.cam(b, (fox - 0.4, foy + 0.6, 1.4), (fox + 0.05, foy + 5.0, 1.2), (fox + 0.4, foy + 0.6, 1.35), (fox - 0.05, foy + 5.0, 1.2), 26, 26, arc=False)
E.label('BACTÉRIAS', (fox, foy + 3.4, 2.0), 0.15, '#f4f0d8', f0=WT('bactérias', b), f1=a1)
E.label('CAMARÕES', (fox, foy + 3.4, 1.78), 0.15, '#f7c6b0', f0=WT('camarões', b), f1=a1)
E.label('VERMES', (fox, foy + 3.4, 1.56), 0.15, '#ff6b5b', f0=WT('vermes', b), f1=a1)
E.sfx += [(WT('bactérias', b), 'pop'), (WT('camarões', b), 'pop'), (WT('vermes', b), 'pop')]

# b28 "Para eles, o fim do mundo passaria quase sem ninguem notar."  plano aberto do fundo
b = 28; a0, a1 = F[b]
E.cam(b, (fox + 4.0, foy - 2.0, 2.4), (fox - 1.0, foy + 7.0, 1.4), (fox + 3.0, foy - 3.2, 3.0), (fox - 1.0, foy + 7.0, 1.4), 24, 24, arc=False)
E.sfx += [(a0 + 4, 'whoosh_low')]

# b29 "E as pessoas?"  parque gelado, os dois com lanterna
b = 29; a0, a1 = F[b]
E.S(VT, b, 'cross', PG.p(1.0, 1.0, 0), expr='worried', face='cam', off=20)
E.S(AM, b, 'cross', PG.p(2.1, 1.6, 0), expr='worried', face=VT)
E.two(b, PG.p(1.0, 1.0, 0), PG.p(2.1, 1.6, 0), d=3.4, h=1.2, side=0.3, l=27)
E.label('?', PG.p(1.6, 1.4, 2.45), 0.5, '#ffd23a', f0=a0 + 3, f1=a1)

# b30 "A Bia pergunta: da' para morar perto de um vulcao?"
b = 30; a0, a1 = F[b]; fvu = WT('vulcão', b)
E.S(AM, b, 'talk', PG.p(2.1, 1.6, 0), expr='curioso', face=VT, tocam=0.4)
E.S(VT, b, 'listen', PG.p(1.0, 1.0, 0), expr='curioso', face=PG.p(1.0, 8.0, 0))
E.close(b, PG.p(2.1, 1.6, 0), d=2.2, side=0.4, l=32)
E.label('VULCÃO?', PG.p(2.1, 1.6, 2.3), 0.26, '#ff9a4a', f0=fvu, f1=a1)

# b31 "Da'. Na Islandia, quase todas as casas sao aquecidas com o calor que vem de dentro da Terra."
b = 31; a0, a1 = F[b]; fis = WT('islândia', b); fcs = WT('casas', b)
E.S(VT, b, 'present', (ix + 0.6, iy + 1.0, 0), expr='happy', face='cam', off=20)
E.S(AM, b, 'lookup', (ix - 0.5, iy + 1.4, 0), expr='happy', face=(ix, iy + 9, 0))
E.cam(b, (ix + 2.0, iy - 9.0, 3.4), (ix, iy + 6.0, 1.8), (ix + 1.0, iy - 7.0, 2.6), (ix, iy + 6.0, 1.8), 24, 24, arc=False)
E.label('ISLÂNDIA', (ix, iy + 9.0, 6.4), 0.7, '#ffffff', f0=fis, f1=a1)
E.label('9 EM CADA 10 CASAS', (ix, iy + 9.0, 5.5), 0.42, '#ffd23a', f0=fcs, f1=a1)
E.sfx += [(fis, 'whoosh_mid'), (fcs, 'chaching')]

# b32 "Com esse calor, energia nuclear e estufas com luz artificial, um grupo pequeno poderia resistir."
b = 32; a0, a1 = F[b]; fnu = WT('nuclear', b); fet = WT('estufas', b)
E.S(VT, b, 'idle', (EST[0] + 2.3, EST[1] - 1.0, 0), expr='happy', face=(EST[0], EST[1], 1))
E.S(AM, b, 'point', (EST[0] + 2.9, EST[1] - 0.2, 0), expr='happy', face=(EST[0], EST[1], 1))
E.cam(b, (EST[0] - 0.6, EST[1] - 6.8, 2.3), (EST[0] + 0.8, EST[1], 1.3), (EST[0] - 0.2, EST[1] - 6.2, 2.2), (EST[0] + 0.8, EST[1], 1.3), 24, 24, arc=False)
E.label('CALOR DA TERRA', (EST[0] + 1.1, EST[1] - 1.0, 3.25), 0.2, '#ff9a4a', f0=a0 + 3, f1=a1)
E.label('NUCLEAR', (EST[0] + 1.1, EST[1] - 1.0, 2.95), 0.2, '#7fe0a0', f0=fnu, f1=a1)
E.label('ESTUFA', (EST[0] + 1.1, EST[1] - 1.0, 2.62), 0.22, '#ff9ade', f0=fet, f1=a1)
E.sfx += [(fnu, 'pop'), (fet, 'pop')]

# b33 "Mas o ceu nunca mais ficaria azul."  o heroi olha o ceu preto
b = 33; a0, a1 = F[b]; faz = WT('azul', b)
E.S(VT, b, 'lookup', (ix + 0.6, iy + 1.0, 0), expr='sad', face=(ix, iy + 30, 30))
E.S(AM, b, 'sad', (ix - 0.5, iy + 1.4, 0), expr='sad', face=VT)
E.cam(b, (ix - 0.7, iy + 4.3, 0.9), (ix + 0.6, iy + 1.0, 1.8), (ix - 0.6, iy + 4.0, 0.85), (ix + 0.6, iy + 1.0, 2.1), 24, 24, arc=False)
E.sfx += [(faz, 'whoosh_low')]

# b34 "A Terra viraria um planeta errante, vagando sem estrela."  a Terra sozinha no escuro
b = 34; a0, a1 = F[b]; fer = WT('errante', b)
pA = terra_at(a0); pB = terra_at(a1)
pM = (pA + pB) / 2; dd = (pB - pA).normalized(); nn = Vector((dd.y, -dd.x, 0))
CP = pM + nn * 13.0 + Vector((0, 0, 2.0))
E.cam(b, tuple(CP), tuple(pM), tuple(CP + dd * 0.8), tuple(pM + dd * 0.8), 24, 24, arc=False)
E.label('PLANETA ERRANTE', (pM.x, pM.y, pM.z + 2.2), 0.6, '#ffffff', f0=fer, f1=a1, rot=(math.pi / 2, 0, math.atan2(nn.x, -nn.y)))
E.sfx += [(fer, 'whoosh_low')]

# b35 "E aqui vem a parte que quase ninguem sabe."  close: heroi
b = 35; a0, a1 = F[b]
E.S(VT, b, 'present', (ix + 0.6, iy + 1.0, 0), expr='smug', face='cam', off=10)
E.S(AM, b, 'listen', (ix - 0.5, iy + 1.4, 0), expr='curioso', face=VT)
E.close(b, (ix + 0.6, iy + 1.0, 0), d=2.1, side=0.3, l=32)
E.sfx += [(a0 + 3, 'ooh')]

# b36 "Isso ja' existe."  planeta errante de verdade
b = 36; a0, a1 = F[b]; fex = WT('existe', b)
E.cam(b, (GC[0] + 2.0, GC[1] - 6.0, GC[2] + 0.8), GC, (GC[0] + 1.4, GC[1] - 4.8, GC[2] + 0.6), GC, 26, 26, arc=False)
E.label('JÁ EXISTE', (GC[0], GC[1] - 1.0, GC[2] + 2.3), 0.5, '#ffd23a', f0=fex, f1=a1)
E.sfx += [(fex, 'boom_reveal')]; E.events.append(fex)

# b37 "Os astronomos ja' encontraram planetas sozinhos, vagando no escuro entre as estrelas."
b = 37; a0, a1 = F[b]; fpl = WT('planetas', b)
E.cam(b, (GC[0] + 3.0, GC[1] - 10.0, GC[2] + 2.0), (GC[0] + 0.5, GC[1] + 10.0, GC[2] + 0.5), (GC[0] - 1.0, GC[1] - 9.0, GC[2] + 3.0), (GC[0] + 0.5, GC[1] + 12.0, GC[2] + 0.5), 24, 24, arc=False)
E.label('PLANETAS SOZINHOS', (GC[0] + 0.5, GC[1] + 4.0, GC[2] + 4.0), 0.55, '#ffffff', f0=fpl, f1=a1)
E.sfx += [(fpl, 'whoosh_mid')]

# b38 "Pode haver bilhoes deles so' na nossa galaxia."  a galaxia
b = 38; a0, a1 = F[b]; fbi = WT('bilhões', b)
GP = tuple(GAL.location)
E.cam(b, (GP[0] + 6.0, GP[1] - 40.0, GP[2] + 6.0), GP, (GP[0] + 2.0, GP[1] - 30.0, GP[2] + 4.0), GP, 24, 24, arc=False)
E.label('BILHÕES', (GP[0], GP[1] - 6.0, GP[2] + 9.0), 2.6, '#ffd23a', f0=fbi, f1=a1)
E.sfx += [(fbi, 'chaching')]; E.events.append(fbi)

# b39 "E o nosso Sol? Ele nao vai apagar assim, de repente."  o Sol de volta, inteiro
b = 39; a0, a1 = F[b]; fna = WT('não', b)
E.cam(b, (SUNC[0], SUNC[1] - 12.0, SUNC[2] + 1.0), SUNC, (SUNC[0], SUNC[1] - 10.5, SUNC[2] + 0.8), SUNC, 24, 24, arc=False)
fx.flash_at(a0 + 2, SUNC, R=4.0, life=10)
E.label('NÃO VAI APAGAR', (SUNC[0], SUNC[1] - 2.6, SUNC[2] + 3.1), 0.55, '#ffffff', f0=fna, f1=a1)
E.sfx += [(a0 + 2, 'boom_reveal')]

# b40 "Daqui a uns cinco bilhoes de anos, ele vai inchar e virar uma gigante vermelha."
b = 40; a0, a1 = F[b]; fci = WT('cinco', b); fgi = WT('gigante', b)
E.cam(b, (SUNC[0], SUNC[1] - 16.0, SUNC[2] + 2.0), (SUNC[0], SUNC[1], SUNC[2] + 1.0), (SUNC[0], SUNC[1] - 28.0, SUNC[2] + 3.0), (SUNC[0], SUNC[1], SUNC[2] + 2.0), 24, 24, arc=False)
E.label('5 BILHÕES DE ANOS', (SUNC[0], SUNC[1] - 3.0, SUNC[2] + 3.4), 0.6, '#ffd23a', f0=fci, f1=FINCHA)
E.label('GIGANTE VERMELHA', (SUNC[0], SUNC[1] - 9.0, SUNC[2] + 9.0), 1.0, '#ff7a4a', f0=fgi, f1=a1)
E.sfx += [(fci, 'pop'), (FINCHA, 'rumble'), (fgi, 'boom_reveal')]; E.events.append(fgi)

# b41 "Ate' la', ele nasce todo dia, e quase ninguem olha para ele."  amanhecer: gente no celular
b = 41; a0, a1 = F[b]; fns = WT('nasce', b)
key(SOL_PS, 'location', 2, [(0, 2.0), (a0, 2.0), (a1, 16.0)])
E.S(VT, b, 'kneel', TOA(PS), expr='kind', face=PS.p(-4, 90, 4))
E.S(AM, b, 'kneel', TOB(PS), expr='happy', face=PS.p(-4, 90, 4))
E.S(P1, b, 'walk', E.walk(PS.p(-2.6, -2.6, 0), PS.p(0.9, -2.9, 0), a0, a1), expr='neutral', face=PS.p(6, -3, 0))
E.S(P2, b, 'walk', E.walk(PS.p(2.4, -1.0, 0), PS.p(0.2, -1.2, 0), a0, a1), expr='neutral', face=PS.p(-6, -1, 0), ph=7)
E.cam(b, PS.p(0.4, -7.6, 1.4), PS.p(-0.6, 20.0, 4.0), PS.p(0.3, -7.0, 1.4), PS.p(-0.8, 30.0, 6.0), 24, 24, arc=False)
E.sfx += [(fns, 'ooh')]

# b42 "Entao, da proxima vez que sentir o sol no rosto, lembra: essa luz saiu de la' oito minutos atras."
b = 42; a0, a1 = F[b]; f842 = WT('oito', b)
for i in range(3): key(SOL_PD, 'scale', i, [(F[6][1], 0.0), (a0, 0.0), (a0 + 1, 1.0)])
E.S(VT, b, 'lookup', TOA(PD), expr='kind', face=PD.p(-10, 75, 32))
E.S(AM, b, 'kneel', TOB(PD), expr='happy', face=VT)
T42 = Vector(TOA(PD))
E.cam(b, tuple(T42 + Vector((0.5, 2.3, 1.5))), tuple(T42 + Vector((0, 0, 1.45))), tuple(T42 + Vector((0.4, 2.0, 1.45))), tuple(T42 + Vector((0, 0, 1.5))), 30, 30, arc=False)
E.label('8 MIN', tuple(T42 + Vector((0.45, 0.4, 2.15))), 0.22, '#ffd23a', f0=f842, f1=a1, rot=(math.pi / 2, 0, math.pi))
E.sfx += [(f842, 'ding')]

# b43 "E se o Sol apagasse agora, qual seria a ultima coisa que voce ia querer ver?"
b = 43; a0, a1 = F[b]; ful = WT('última', b)
E.S(VT, b, 'arms_open', TOA(PD), expr='happy', face='cam', off=10)
E.S(AM, b, 'cheer', TOB(PD), expr='happy', face='cam')
E.cam(b, PD.p(0.0, -3.2, 1.2), PD.p(0.0, 2.2, 1.1), PD.p(-1.5, -8.0, 5.0), PD.p(-4.0, 40.0, 18.0), 26, 24, arc=False)
E.label('?', PD.p(0.0, 2.2, 2.6), 0.6, '#ffd23a', f0=ful, f1=a1)
E.sfx += [(ful, 'pop')]

# =============================================================== LUZ POR CENA
MOOD = {0: 'space', 4: 'space', 7: 'explica', 10: 'explica', 12: 'space', 13: 'space', 14: 'space', 16: 'explica', 17: 'explica', 18: 'explica', 19: 'explica',
        24: 'explica', 25: 'explica', 34: 'space', 36: 'space', 37: 'space', 38: 'space', 39: 'space', 40: 'space', 41: 'dusk'}
for b_ in (8, 9, 11, 15, 20, 21, 22, 23, 29, 30): MOOD[b_] = 'dark'
for b_ in (26, 27, 28): MOOD[b_] = 'dark'
for b_ in (31, 32, 33, 35): MOOD[b_] = 'night'
for b_ in range(len(F)): MOOD.setdefault(b_, 'day')
E.finish(argv[0] if argv else 'export', MOOD)

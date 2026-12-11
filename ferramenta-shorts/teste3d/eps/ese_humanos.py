"""E SE #07 - E Se Todos os Humanos Sumissem? (versao longa, ~2:44)   blender -b -P eps/ese_humanos.py -- export
Cenario rico (ordem do Gibson 11/12): rua com carros/cafe/multidao, usina, Terra a noite com luzes, metro alagando, casa com
gato/cachorros, fazenda e rua virando floresta, Pripyat com bichos, reatores, casas/ponte/arranha-ceus caindo, garrafa, piramides,
Rushmore, Lua com pegadas, Voyager, OVNI sobre a floresta."""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
import decor as D
empty = M.empty
lathe = M.lathe
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_humanos', 7)
F = E.F; NF = E.NF
fx = E.fxobj()
FAR = -500.0
PI = math.pi

def WT(w, b, k=0):
    try: return E.WT(w, b, k)
    except KeyError: return F[b][0] + 12 + 6 * k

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
def grupo(nome, pivot, fn, *a, **k):
    antes = set(bpy.data.objects); fn(*a, **k)
    g = empty(nome, pivot)
    for o in list(bpy.data.objects):
        if o not in antes and o.parent is None and o is not g:
            o.parent = g; o.location = Vector(o.location) - Vector(pivot)
    return g
def escala(o, pr):
    for i in range(3): key(o, 'scale', i, pr)
def so(o, faixas, s=1.0):
    pr = [(0, 0.0)]
    for f0, f1 in faixas: pr += [(f0 - 1, 0.0), (f0, s), (f1, s), (f1 + 1, 0.0)]
    escala(o, pr)
def cresce(o, f0, f1, s=1.0, s0=0.0):
    escala(o, [(0, s0), (f0, s0), (f1, s)])
def lab(txt, pos, size, col, f0, f1, rz=0.0):
    return E.label(txt, pos, size, col, f0=f0, f1=f1, rot=(PI / 2, 0, rz))
def rel(o, ax, pairs):
    base = o.location[ax]
    key(o, 'location', ax, [(f, base + v) for f, v in pairs])
def fim(b): return F[b][1]
def ini(b): return F[b][0]

# =============================================================== MODELOS NOVOS
def carro(pos, col='#d9402f', rz=0.0, name='carro'):
    e = empty(name, pos); x, y, z = pos
    C = toon('car' + col, col, shade=0.62, spec=True); G = toon('carvid', '#9fd0e8', shade=0.8, spec=True); K = toon('carpneu', '#1f2227', shade=0.55)
    make('cube', (x, y, z + 0.45), (1.0, 0.45, 0.28), mat=C, ol=0.015, parent=e, smooth=False, bevel=0.1)
    make('cube', (x - 0.1, y, z + 0.85), (0.55, 0.4, 0.22), mat=G, ol=0.012, parent=e, smooth=False, bevel=0.08)
    make('cube', (x - 0.1, y, z + 1.08), (0.5, 0.38, 0.03), mat=C, parent=e, smooth=False, bevel=0.02)
    for X in (-0.62, 0.62):
        for Y in (-1, 1):
            make('cylcap', (x + X, y + 0.43 * Y, z + 0.24), (0.24, 0.24, 0.08), rot=(PI / 2, 0, 0), mat=K, ol=0.01, parent=e, segs=14)
            make('cylcap', (x + X, y + 0.46 * Y, z + 0.24), (0.11, 0.11, 0.085), rot=(PI / 2, 0, 0), mat=toon('carroda', '#c9ced6', shade=0.5, spec=True), parent=e, segs=10)
    for Y in (-1, 1): make('sphere', (x + 1.0, y + 0.3 * Y, z + 0.5), (0.07, 0.1, 0.07), mat=toon('farol', '#fff0b0', flat=True, emit=1.5), parent=e, segs=8)
    e.rotation_euler[2] = rz
    return e
def gato(pos, s=1.0, rz=0.0, name='gato', col='#e39a48'):
    e = empty(name, pos); x, y, z = pos
    C = toon('gato' + col, col, shade=0.65); B = toon('gatob', '#f4e6d0', shade=0.75); K = toon('gatok', '#1d1418', flat=True)
    make('sphere', (x, y, z + 0.2 * s), (0.11 * s, 0.26 * s, 0.11 * s), mat=C, ol=0.008 * s, parent=e, segs=14)
    make('sphere', (x, y - 0.27 * s, z + 0.3 * s), (0.1 * s, 0.1 * s, 0.09 * s), mat=C, ol=0.008 * s, parent=e, segs=14)
    make('sphere', (x, y - 0.35 * s, z + 0.28 * s), (0.05 * s, 0.04 * s, 0.035 * s), mat=B, parent=e, segs=8)
    for X in (-1, 1):
        make('cone', (x + 0.06 * X * s, y - 0.25 * s, z + 0.4 * s), (0.035 * s, 0.025 * s, 0.06 * s), mat=C, parent=e, segs=4)
        make('sphere', (x + 0.045 * X * s, y - 0.34 * s, z + 0.33 * s), (0.014 * s,) * 3, mat=K, parent=e, segs=6)
        for Y in (-1, 1): make('cylcap', (x + 0.06 * X * s, y + 0.15 * Y * s, z + 0.08 * s), (0.025 * s, 0.025 * s, 0.09 * s), mat=C, parent=e, segs=6)
    make('cylcap', (x, y + 0.34 * s, z + 0.3 * s), (0.02 * s, 0.02 * s, 0.22 * s), rot=(-0.9, 0, 0), mat=C, parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e
def cachorro(pos, s=1.0, rz=0.0, name='cao', col='#b8864e'):
    e = empty(name, pos); x, y, z = pos
    C = toon('cao' + col, col, shade=0.65); B = toon('caob', '#3a2a1c', shade=0.6); K = toon('caok', '#1d1418', flat=True)
    make('sphere', (x, y, z + 0.5 * s), (0.18 * s, 0.42 * s, 0.17 * s), mat=C, ol=0.01 * s, parent=e, segs=14)
    make('sphere', (x, y - 0.45 * s, z + 0.66 * s), (0.13 * s, 0.15 * s, 0.12 * s), mat=C, ol=0.01 * s, parent=e, segs=14)
    make('sphere', (x, y - 0.6 * s, z + 0.61 * s), (0.07 * s, 0.09 * s, 0.06 * s), mat=B, parent=e, segs=8)
    for X in (-1, 1):
        make('sphere', (x + 0.12 * X * s, y - 0.42 * s, z + 0.62 * s), (0.04 * s, 0.07 * s, 0.1 * s), mat=B, parent=e, segs=8)
        make('sphere', (x + 0.06 * X * s, y - 0.55 * s, z + 0.72 * s), (0.015 * s,) * 3, mat=K, parent=e, segs=6)
        for Y in (-1, 1): make('cylcap', (x + 0.09 * X * s, y + 0.27 * Y * s, z + 0.2 * s), (0.035 * s, 0.035 * s, 0.2 * s), mat=C, ol=0.006 * s, parent=e, segs=8)
    make('cylcap', (x, y + 0.5 * s, z + 0.62 * s), (0.03 * s, 0.03 * s, 0.22 * s), rot=(-1.0, 0, 0), mat=C, parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e
def cavalo(pos, s=1.0, rz=0.0, name='cavalo'):
    e = empty(name, pos); x, y, z = pos
    C = toon('cavalo', '#8a5a34', shade=0.62); B = toon('cavalom', '#2a1a10', shade=0.6)
    make('sphere', (x, y, z + 1.05 * s), (0.3 * s, 0.7 * s, 0.32 * s), mat=C, ol=0.015 * s, parent=e, segs=16)
    make('cylcap', (x, y - 0.65 * s, z + 1.45 * s), (0.12 * s, 0.12 * s, 0.4 * s), rot=(0.55, 0, 0), mat=C, ol=0.012 * s, parent=e, segs=10)
    make('sphere', (x, y - 0.92 * s, z + 1.75 * s), (0.13 * s, 0.26 * s, 0.14 * s), rot=(0.5, 0, 0), mat=C, ol=0.01 * s, parent=e, segs=12)
    make('cube', (x, y - 0.6 * s, z + 1.55 * s), (0.02 * s, 0.1 * s, 0.25 * s), rot=(0.55, 0, 0), mat=B, parent=e, smooth=False)
    for X in (-1, 1):
        make('cone', (x + 0.07 * X * s, y - 0.82 * s, z + 1.95 * s), (0.04 * s, 0.03 * s, 0.08 * s), mat=C, parent=e, segs=4)
        for Y in (-1, 1): make('cylcap', (x + 0.15 * X * s, y + 0.5 * Y * s, z + 0.45 * s), (0.05 * s, 0.05 * s, 0.5 * s), mat=C, ol=0.008 * s, parent=e, segs=8)
    make('cylcap', (x, y + 0.75 * s, z + 0.95 * s), (0.04 * s, 0.04 * s, 0.4 * s), rot=(-0.3, 0, 0), mat=B, parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e
def lince(pos, s=1.0, rz=0.0, name='lince'):
    e = gato(pos, s * 2.6, rz, name, col='#c9a672')
    return e
def garrafa(pos, s=1.0, name='garrafa'):
    e = empty(name, pos)
    mt = toon('garrafa', '#a8dcf0', shade=0.9, spec=True, alpha=0.55)
    lathe([(0, 0.0), (0.0, 0.09), (0.28, 0.09), (0.34, 0.07), (0.4, 0.035), (0.46, 0.03), (0.47, 0.0)], (pos[0], pos[1], pos[2]), mt, segs=18, ol=0.0, parent=e)
    make('cylcap', (pos[0], pos[1], pos[2] + 0.47), (0.04, 0.04, 0.03), mat=toon('tampa', '#2f6fd6', shade=0.7), parent=e, segs=10)
    make('cube', (pos[0], pos[1] - 0.09, pos[2] + 0.2), (0.07, 0.003, 0.07), mat=toon('rotulo', '#2f6fd6', flat=True), parent=e, smooth=False)
    e.scale = (s, s, s)
    return e
def torre_resf(pos, s=1.0, name='resfria'):
    e = empty(name, pos)
    lathe([(0, 1.0), (0.5, 0.82), (1.1, 0.6), (1.7, 0.64), (2.2, 0.74)], (pos[0], pos[1], pos[2]), toon('resf', '#c9c3b8', shade=0.7, tex='concrete'), segs=24, ol=0.02, parent=e)
    e.scale = (s, s, s)
    return e
def usina(pos, name='usina'):
    e = empty(name, pos); x, y, z = pos
    make('cube', (x, y, z + 1.2), (3.2, 1.6, 1.2), mat=toon('usinab', '#bfc4cc', shade=0.68, tex='concrete'), ol=0.03, parent=e, smooth=False, bevel=0.06)
    make('cube', (x, y - 1.62, z + 1.2), (2.6, 0.03, 0.5), mat=toon('usinaj', '#ffe08a', shade=1.0, emit=1.6, flat=True), parent=e, smooth=False, name='usina_janelas')
    for dx in (-1.9, 0.0, 1.9):
        make('cylcap', (x + dx, y + 0.3, z + 3.2), (0.28, 0.28, 2.0), mat=toon('chamine', '#d9d4c9', shade=0.65, tex='concrete'), ol=0.02, parent=e, segs=14)
        make('cylcap', (x + dx, y + 0.3, z + 4.1), (0.29, 0.29, 0.1), mat=toon('chamr', '#e2382f', shade=0.65), parent=e, segs=14)
    for k in range(5):
        make('cylcap', (x - 3.8 + k * 0.45, y - 0.6, z + 0.5), (0.1, 0.1, 0.5), mat=toon('tubo', '#8a8f99', shade=0.5, spec=True), parent=e, segs=8)
    return e
def ufo(pos, s=1.0, name='ufo'):
    e = empty(name, pos); x, y, z = pos
    C = toon('ufo', '#c9ced6', shade=0.5, spec=True)
    lathe([(0, 0.35), (0.12, 1.1), (0.2, 1.2), (0.3, 0.95), (0.4, 0.35)], (x, y, z), C, segs=28, ol=0.03, parent=e)
    make('sphere', (x, y, z + 0.38), (0.45, 0.45, 0.38), mat=toon('ufov', '#7fe0ff', shade=0.9, spec=True, alpha=0.7), ol=0.02, parent=e, segs=18)
    for k in range(8):
        a = k * PI / 4
        make('sphere', (x + 1.05 * math.cos(a), y + 1.05 * math.sin(a), z + 0.2), (0.07,) * 3, mat=toon('ufol', '#7fff9f', flat=True, emit=2.2), parent=e, segs=8)
    e.scale = (s, s, s)
    return e
def voyager(pos, s=1.0, name='voyager'):
    e = empty(name, pos); x, y, z = pos
    G = toon('voyg', '#c9ced6', shade=0.5, spec=True); GO = toon('voyd', '#ffd23a', shade=1.0, spec=True, emit=1.3)
    make('sphere', (x, y, z + 0.5), (0.55, 0.55, 0.18), rot=(0, 0, 0), mat=G, ol=0.015, parent=e, segs=24)
    make('cylcap', (x, y, z + 0.2), (0.12, 0.12, 0.22), mat=G, parent=e, segs=10)
    make('cylcap', (x, y - 0.18, z - 0.05), (0.2, 0.2, 0.12), mat=toon('voyb', '#8a8f99', shade=0.6), ol=0.01, parent=e, segs=8)
    make('cylcap', (x + 0.9, y, z + 0.05), (0.02, 0.02, 0.9), rot=(0, PI / 2, 0), mat=G, parent=e, segs=6)
    make('sphere', (x + 1.8, y, z + 0.05), (0.1, 0.1, 0.1), mat=G, parent=e, segs=10)
    make('cylcap', (x - 0.4, y, z - 0.1), (0.14, 0.015, 0.14), rot=(PI / 2, 0, 0), mat=GO, ol=0.008, parent=e, segs=24, name='disco_ouro')
    e.scale = (s, s, s)
    return e
def cabeca_pedra(pos, s=1.0, name='cabeca'):
    e = empty(name, pos); x, y, z = pos
    S_ = toon('rushm', '#b9b2a4', shade=0.62, tex='stone'); S2 = toon('rushk', '#8e877a', shade=0.6, tex='stone')
    make('sphere', (x, y, z), (0.9 * s, 0.75 * s, 1.15 * s), mat=S_, ol=0.03 * s, parent=e, segs=18)
    make('sphere', (x, y - 0.62 * s, z - 0.12 * s), (0.2 * s, 0.38 * s, 0.5 * s), mat=S_, ol=0.02 * s, parent=e, segs=10)
    D_ = toon('rushd', '#4a463e', shade=0.6)
    make('cube', (x, y - 0.66 * s, z - 0.62 * s), (0.3 * s, 0.08 * s, 0.035 * s), mat=D_, parent=e, smooth=False)
    for X in (-1, 1): make('sphere', (x + 0.3 * X * s, y - 0.6 * s, z + 0.2 * s), (0.17 * s, 0.1 * s, 0.1 * s), mat=D_, parent=e, segs=8)
    make('cube', (x, y - 0.55 * s, z + 0.4 * s), (0.7 * s, 0.2 * s, 0.08 * s), mat=S2, parent=e, smooth=False, bevel=0.03)
    for X in (-1, 1): make('sphere', (x + 0.3 * X * s, y - 0.62 * s, z + 0.25 * s), (0.18 * s, 0.08 * s, 0.06 * s), mat=S2, parent=e, segs=8)
    make('cube', (x, y - 0.6 * s, z - 0.35 * s), (0.28 * s, 0.1 * s, 0.04 * s), mat=S2, parent=e, smooth=False)
    return e

# =============================================================== CENARIOS (cada um num ponto do mundo)
RA = L.set_rua((0, 0), mood='day', seed=3)                               # rua de cidade (dia): carros, cafe, multidao
ESP = L.set_espaco((-400, 0))                                            # espaco: Terra, Voyager, ondas
SAL = L.set_sala((0, 400), parede='#e8d9b0', chao='#a8744a', mood='interior', janela_noite=False, seed=6)   # casa com gato
TUN = L.Set('tunel', (0, -400), 'interior')
RV = L.set_rua((400, 0), mood='day', vazia=True, verde=0.35, seed=5, arv_frente=False)     # rua abandonada, mato crescendo
RF = L.set_rua((400, 400), mood='day', vazia=True, verde=1.7, seed=7, arv_frente=False)    # rua virada floresta
PR = L.set_rua((400, 800), mood='dusk', vazia=True, verde=1.0, seed=9, arv_frente=False)   # Pripyat
FZ = L.set_campo((800, 0), 'day', seed=21, arvores=8, cerca=True)        # fazenda de milho
EX = L.set_explica((-400, 400), col='#3a1f4e', line='#6a3f8e')           # sala de ciencia (reatores, energia)
CD = L.set_campo((800, 400), 'day', seed=23, arvores=6, cerca=False)     # casas de madeira e ponte caindo
DE = L.set_campo((800, 800), 'day', seed=25, arvores=0, cerca=False, grama='#d9b878')   # deserto das piramides
RU = L.set_campo((800, 1200), 'day', seed=27, arvores=14, cerca=False, grama='#6d8a52') # Rushmore
LU = L.set_lua((-400, -400))
FL = L.set_campo((800, 1600), 'dusk', seed=29, arvores=60, cerca=False, grama='#3f8a35')  # floresta (OVNI)
def P(S_, x, y, z=0.0): return S_.p(x, y, z)

# ---------------------------------------------------------------- RUA (b0-b3)
marca()
C_RA = L.crowd(-14, 14, 2.4, rows=3, ytier=1.2, s=1.9, seed=7)
for o in C_RA: so(o, [(0, F[0][1] + 6)], 1.9)          # a multidao some de uma vez no fim do b0
FV0 = fim(0) + 6
for k, (x, y, c) in enumerate(((-6, 0.8, '#d9402f'), (-1.5, -1.6, '#2f6fd6'), (4.5, 0.6, '#f2c230'), (9.0, -1.4, '#3cae5a'), (-11, -1.2, '#7a4fb0'))):
    car = carro(P(RA, x, y, 0.05), c, rz=0.0 if y < 0 else PI, name='carro_rua%d' % k)
    for j in range(14): fx.puff(F[2][0] + 6 + j * 11, P(RA, x + (-1.0 if y < 0 else 1.0), y, 0.35), n=2, size=0.12, spread=0.1, up=0.6, life=34, seed=k * 20 + j)
# cafe na calcada
CF = P(RA, 1.8, 5.6, 0)
P3.table(CF[0], CF[1], w=1.2, d=0.8)
P3.chair(CF[0] - 0.9, CF[1], rz=PI / 2); P3.chair(CF[0] + 0.9, CF[1], rz=-PI / 2)
make('cylcap', (CF[0], CF[1], 0.86), (0.07, 0.07, 0.06), mat=toon('xicara', '#fbfaf5', shade=0.8), ol=0.008, segs=14, name='xicara')
make('cylcap', (CF[0], CF[1], 0.915), (0.062, 0.062, 0.004), mat=toon('cafe', '#4a2a14', flat=True), segs=14)
make('cylcap', (CF[0] + 0.22, CF[1] + 0.1, 0.84), (0.05, 0.05, 0.03), mat=toon('prato', '#e8d6a8', shade=0.8), segs=12)
make('sphere', (CF[0] + 0.22, CF[1] + 0.1, 0.9), (0.06, 0.06, 0.04), mat=toon('bolo', '#c0824a', shade=0.7), segs=10)
for j in range(14): fx.puff(F[3][0] + 4 + j * 9, (CF[0], CF[1], 0.95), n=1, size=0.07, spread=0.03, up=0.4, life=36, seed=300 + j)
with D.Junta('enf_rua'):
    for k in range(5): D.planta(D.Pl(-12 + k * 6.5, -6.8, 0, 0), h=1.1, seed=k + 3)
    for k in range(4): D.poster(D.Pl(-9 + k * 6.5, 9.6, 0, PI), zc=2.2, seed=k + 20)
for k in range(5): P3.house(-12 + k * 6.2, 14.5, 4.4, 5.0, ['#f2e3c6', '#d98b6a', '#9fc4c9', '#f0c75e', '#b9d98a'][k], d=4.0)
L.clouds((0, 0), n=6, seed=2); L.birds((0, 6), n=6, R=12, z=8, s=1.2, seed=3)
estacao('est_rua', [(0, fim(3))])

# ---------------------------------------------------------------- ESPACO: Terra a noite (b4-b8)
marca()
GL = L.globe(P(ESP, 0, 0, 0), 2.0, 'terra_esp'); GLS = GL
L.spin(GL, 0, NF, 0.5, 2)
rr = random.Random(11); LUZ = []
for k in range(90):
    a = rr.uniform(-1.2, 1.2); b_ = rr.uniform(-1.0, 1.0)       # hemisferio voltado para a camera (-y)
    px = 2.1 * math.sin(a) * math.cos(b_); pz = 2.1 * math.sin(b_); py = -2.1 * math.cos(a) * math.cos(b_)
    o = make('sphere', P(ESP, px, py, pz), (0.07,) * 3, mat=toon('luzcid', '#ffd878', flat=True, emit=3.0), segs=6)
    LUZ.append(o)
    f0 = ini(8) + 12 + int(rr.uniform(0, 1) * (fim(8) - ini(8) - 50))
    escala(o, [(0, 0.0), (ini(8), 0.0), (ini(8) + 1, 1.0), (f0, 1.0), (f0 + 10, 0.0)])
estacao('est_esp', [(ini(4), fim(8))])

# ---------------------------------------------------------------- USINA (b6-b7) em set separado (campo FZ -> x+30)
marca()
US = usina(P(FZ, 14, 18, 0))
for j in range(20): fx.puff(ini(6) + j * 8, P(FZ, 14.4, 18.3, 5.4), n=3, size=0.22, spread=0.15, up=0.7, life=60, seed=500 + j, drift=(0.03, 0.0, 0.0))
for k, (x, y) in enumerate(((2, 16), (24, 14), (6, 28), (22, 28))):
    P3.tree(FZ.o.x + x, FZ.o.y + y, h=5.0, seed=k + 70)
estacao('est_usina', [(ini(6), fim(7))])

# ---------------------------------------------------------------- TUNEL DO METRO (b9-b10)
marca()
T0 = TUN.o
make('cube', (T0.x, T0.y + 25, -0.25), (4.0, 30, 0.25), mat=toon('tunchao', '#4a4a50', shade=0.6, tex='concrete'), smooth=False)
for X in (-1, 1):
    make('cube', (T0.x + 4.0 * X, T0.y + 25, 2.3), (0.25, 30, 2.3), mat=toon('tunparede', '#8a8f99', shade=0.62, tex='concrete'), ol=0.015, smooth=False)
    make('cube', (T0.x + 1.3 * X, T0.y + 25, 0.08), (0.06, 30, 0.04), mat=toon('trilho', '#6a6a72', shade=0.5, spec=True), smooth=False)
    for k in range(7):
        make('cube', (T0.x + 3.6 * X, T0.y + 3 + k * 8, 1.0), (0.14, 0.14, 1.0), mat=toon('tunpilar', '#5a5f68', shade=0.6), smooth=False)
make('cube', (T0.x, T0.y + 25, 4.7), (4.2, 30, 0.25), mat=toon('tunteto', '#6a6f78', shade=0.6, tex='concrete'), smooth=False)
for k in range(8): make('cube', (T0.x, T0.y + 2 + k * 6, 4.35), (1.4, 0.18, 0.06), mat=toon('tunluz', '#fff3c4', flat=True, emit=2.2), smooth=False)
for k in range(3): make('cube', (T0.x, T0.y + 9 + k * 5.2, 1.2), (1.35, 2.5, 1.0), mat=toon('trem', ['#3c6fb0', '#e2382f', '#f2c230'][k], shade=0.62, spec=True), ol=0.02, smooth=False, bevel=0.1)
make('cube', (T0.x, T0.y + 28, 1.8), (1.4, 0.2, 0.2), mat=toon('placa', '#2f8a3c', flat=True, emit=1.0), smooth=False)
PUMPS = []
for X in (-1, 1):
    o = make('cylcap', (T0.x + 3.3 * X, T0.y + 6, 0.6), (0.4, 0.4, 0.6), mat=toon('bomba', '#e2a82f', shade=0.6, spec=True), ol=0.02, segs=14)
    make('cylcap', (T0.x + 3.3 * X, T0.y + 6, 1.35), (0.12, 0.12, 0.2), mat=toon('bombac', '#8a8f99', shade=0.5), segs=8)
    PUMPS.append(o)
for j in range(10): fx.puff(ini(9) + 6 + j * 8, (T0.x + 3.0, T0.y + 6, 1.7), n=2, size=0.1, spread=0.1, up=0.6, life=30, seed=700 + j)
AGUA = make('cube', (T0.x, T0.y + 25, -0.6), (3.9, 30, 1.0), mat=toon('agua_tun', '#3c8ad0', shade=0.85, spec=True, alpha=0.62), smooth=False, name='agua_tun')
key(AGUA, 'location', 2, [(0, -1.7), (ini(10), -1.7), (fim(10) - 4, 0.8)])
estacao('est_tun', [(ini(9), fim(10))])

# ---------------------------------------------------------------- CASA: gato e cachorros (b11-b13)
marca()
with D.Junta('enf_casa'):
    D.estante(D.Pl(SAL.o.x - 1.2, SAL.o.y + 2.85, 0, 0), w=1.5, h=1.8, seed=4)
    D.planta(D.Pl(SAL.o.x - 4.2, SAL.o.y + 2.5, 0, 0), h=1.5, seed=6)
    D.poster(D.Pl(SAL.o.x + 1.4, SAL.o.y + 3.18, 0, 0), zc=1.8, seed=33)
    D.escrivaninha(D.Pl(SAL.o.x + 4.45, SAL.o.y + 0.4, 0, -PI / 2), moderno=True, seed=3)
    D.bagunca(D.Pl(SAL.o.x + 0.4, SAL.o.y + 1.6, 0, 0), seed=7)
P3.rug(SAL.o.x + 0.0, SAL.o.y - 0.6, 3.0, 2.0, col='#b0452f', border='#e8d6a8')
L.sofa(P(SAL, -2.6, 0.8, 0), rz=-PI / 2, col='#3c6fb0', name='sofa_casa')
make('cylcap', P(SAL, 2.2, -1.0, 0.1), (0.3, 0.3, 0.1), mat=toon('tigela_c', '#e2382f', shade=0.65), ol=0.01, segs=16)
make('cube', P(SAL, 3.9, -0.6, 0.6), (0.3, 0.45, 0.6), mat=toon('aquario', '#7fd0ff', shade=0.9, alpha=0.5), ol=0.01, smooth=False)
GT = gato(P(SAL, 0.0, 0.3, 0.0), 1.6, rz=0.0, name='gato_casa')
RT = empty('rato_casa', P(SAL, 2.4, 1.6, 0))
make('sphere', P(SAL, 2.4, 1.6, 0.09), (0.16, 0.09, 0.08), mat=toon('rato_c', '#d9d4c9', shade=0.7), ol=0.008, parent=RT, segs=12)
make('sphere', P(SAL, 2.52, 1.6, 0.1), (0.07, 0.055, 0.055), mat=toon('rato_c', '#d9d4c9', shade=0.7), parent=RT, segs=10)
fc = WT('caçador', 12)
rel(GT, 0, [(0, 0.0), (ini(12), 0.0), (fc - 6, 0.0), (fc + 18, 2.2), (fim(12), 2.2)])
rel(GT, 1, [(0, 0.0), (ini(12), 0.0), (fc - 6, 0.0), (fc + 18, 1.2), (fim(12), 1.2)])
key(GT, 'rotation_euler', 2, [(0, 0.0), (fc - 6, 0.0), (fc + 18, -1.0), (fim(12), -1.0)])
rel(RT, 0, [(0, 0.0), (ini(12), 0.0), (fc + 24, 0.0), (fc + 34, 1.2)])
escala(RT, [(0, 1.0), (fc + 36, 1.0), (fc + 40, 0.0)])
estacao('est_casa', [(ini(11), fim(12))])
# matilha de cachorros (b13) na rua abandonada RV
marca()
MAT = []
for k in range(6):
    c = cachorro(P(RV, -9 + k * 2.1 + (k % 2) * 0.6, -1.5 + (k % 3) * 1.1, 0.12), 1.7 if k % 2 else 1.4, rz=-PI / 2, name='matilha%d' % k, col=['#b8864e', '#4a3a2c', '#d9c8a8', '#7a5a3a', '#2a2a2a', '#c0a070'][k])
    x0 = c.location.x
    f0, f1 = ini(13), fim(13)
    rel(c, 0, [(0, 0.0), (f0, 0.0), (f1, 14.0)])
    rel(c, 2, [(f, 0.1 * abs(math.sin((f - f0) * 0.35 + k))) for f in range(f0, f1, 2)])
    MAT.append(c)
estacao('est_matilha', [(ini(13), fim(13))])

# ---------------------------------------------------------------- FAZENDA: milho engolido pelo mato (b14)
marca()
rr = random.Random(21)
MILHO = toon('milho', '#d9b83a', shade=0.65); FOLHA = toon('milhof', '#5aa83c', shade=0.65, tex='grass')
for r_ in range(7):
    for c_ in range(22):
        x = FZ.o.x - 11 + c_ * 1.0 + rr.uniform(-0.1, 0.1); y = FZ.o.y + 4 + r_ * 1.2
        make('cylcap', (x, y, 0.8), (0.025, 0.025, 0.8), mat=FOLHA, parent=None, segs=6)
        make('sphere', (x + 0.05, y, 1.0), (0.05, 0.05, 0.16), mat=MILHO, segs=8)
        make('cube', (x, y, 1.45), (0.25, 0.02, 0.05), rot=(0, 0.4, rr.uniform(0, 3)), mat=FOLHA, smooth=False)
for k in range(110):
    x = FZ.o.x - 12 + rr.uniform(0, 24); y = FZ.o.y + 3.6 + rr.uniform(0, 9)
    o = make('sphere', (x, y, 0.35), (rr.uniform(0.35, 0.9), rr.uniform(0.35, 0.9), rr.uniform(0.3, 1.0)), mat=toon('matof%d' % (k % 3), ['#4f9a35', '#6db84a', '#3f8a35'][k % 3], shade=0.7, tex='grass'), ol=0.01, segs=8)
    f0 = ini(14) + 6 + (k * 3) % 70
    escala(o, [(0, 0.0), (f0, 0.0), (f0 + 40, 1.6)])
P3.house(FZ.o.x + 14.0, FZ.o.y + 9.0, 5.0, 4.4, '#b0452f', d=4.0)
make('cube', (FZ.o.x + 10.0, FZ.o.y + 7.5, 1.0), (1.0, 1.4, 0.8), mat=toon('trator', '#2f8a3c', shade=0.62, spec=True), ol=0.02, smooth=False, bevel=0.08)
for X in (-0.7, 0.7): make('cylcap', (FZ.o.x + 10.0 + X, FZ.o.y + 6.2, 0.55), (0.55, 0.55, 0.12), rot=(0, PI / 2, 0), mat=toon('tratorp', '#1f2227', shade=0.55), segs=14)
L.birds((FZ.o.x, FZ.o.y + 12), n=6, R=10, z=8, s=1.2, seed=15)
estacao('est_fazenda', [(ini(14), fim(14))])

# ---------------------------------------------------------------- ASFALTO RACHADO (b16) na rua RV
marca()
AS0 = RV.p(0, -1.0, 0.0)
make('cube', (AS0[0], AS0[1], 0.012), (2.2, 1.2, 0.012), mat=toon('asfalto_c', '#3c3f46', shade=0.65, tex='asphalt'), smooth=False)
rr = random.Random(9)
for k in range(9):
    x = AS0[0] - 1.8 + k * 0.45; y = AS0[1] + rr.uniform(-0.5, 0.5)
    make('cube', (x, y, 0.03), (0.28, 0.02, 0.012), rot=(0, 0, rr.uniform(-0.8, 0.8)), mat=toon('rachadura', '#14161a', flat=True), smooth=False)
    pl = make('cone', (x, y, 0.1), (0.05, 0.05, 0.28), mat=toon('broto%d' % (k % 2), ['#3cae5a', '#6db84a'][k % 2], shade=0.7), ol=0.006, segs=6)
    f0 = ini(16) + 6 + k * 5
    escala(pl, [(0, 0.0), (f0, 0.0), (f0 + 22, 1.0 + 0.3 * (k % 3))])
    fl = make('sphere', (x, y, 0.4), (0.07, 0.07, 0.03), mat=toon('flor%d' % (k % 3), ['#ffd23a', '#ff7fb0', '#ffffff'][k % 3], flat=True), segs=6)
    escala(fl, [(0, 0.0), (f0 + 20, 0.0), (f0 + 30, 1.0)])
estacao('est_asfalto', [(ini(16), fim(16))])

# ---------------------------------------------------------------- PRIPYAT (b18-b21)
marca()
for k, (x, c, h) in enumerate(((-16, '#c9c3b8', 16), (-5, '#b7b3a5', 20), (7, '#c9c3b8', 14), (18, '#d1c8b4', 18))):
    P3.tower_block(PR.o.x + x, PR.o.y + 17, 8, 5, h, c, face=-1, seed=k + 2, axis='y')
for k, (x, y, h) in enumerate(((-9, 9, 7), (2, 11, 9), (11, 9, 6), (-2, -7, 5), (13, -6, 6), (-13, -6, 8), (6, -8, 7))):
    P3.tree(PR.o.x + x, PR.o.y + y, h=h, seed=k + 80)
rr = random.Random(14)
for k in range(60):
    make('sphere', (PR.o.x + rr.uniform(-25, 25), PR.o.y + rr.uniform(-6, 12), 0.15), (rr.uniform(0.4, 1.2), rr.uniform(0.4, 1.2), rr.uniform(0.25, 0.7)), mat=toon('prato%d' % (k % 2), ['#4f9a35', '#6db84a'][k % 2], shade=0.7, tex='grass'), segs=8)
make('cylcap', P(PR, 14, 3, 0.9), (0.04, 0.04, 0.9), mat=toon('pripp', '#8a8f99', shade=0.6), segs=8)
make('cube', P(PR, 14, 3, 1.9), (0.5, 0.03, 0.3), mat=toon('pripplaca', '#2f6fd6', flat=True), smooth=False)
make('cube', P(PR, 14, 2.95, 1.9), (0.42, 0.01, 0.06), mat=toon('pripplacat', '#ffffff', flat=True), smooth=False)
# predio cortado com arvore dentro (b20)
PD = PR.p(-4, 1.5, 0)
for X in (-1, 1): make('cube', (PD[0] + 2.2 * X, PD[1], 2.0), (0.15, 1.6, 2.0), mat=toon('pdparede', '#b7b3a5', shade=0.65, tex='concrete'), ol=0.02, smooth=False)
make('cube', (PD[0], PD[1] + 1.5, 2.0), (2.2, 0.15, 2.0), mat=toon('pdfundo', '#a8a496', shade=0.65, tex='concrete'), ol=0.02, smooth=False)
make('cube', (PD[0], PD[1], 0.06), (2.2, 1.6, 0.06), mat=toon('pdchao', '#7a7468', shade=0.6, tex='concrete'), smooth=False)
make('cube', (PD[0], PD[1], 2.05), (2.2, 1.6, 0.08), mat=toon('pdlaje', '#8a8478', shade=0.6, tex='concrete'), smooth=False)
make('cube', (PD[0], PD[1], 4.1), (2.2, 1.6, 0.08), mat=toon('pdlaje', '#8a8478', shade=0.6, tex='concrete'), smooth=False)
for X in (-1, 1): make('cube', (PD[0] + 2.2 * X, PD[1], 5.0), (0.15, 1.6, 0.9), mat=toon('pdparede', '#b7b3a5', shade=0.65, tex='concrete'), smooth=False)
TRI = P3.tree(PD[0] + 0.2, PD[1] + 0.3, h=5.6, seed=91)
for k in range(5): make('sphere', (PD[0] - 1.4 + k * 0.7, PD[1] + 0.8, 0.12), (0.4, 0.4, 0.25), mat=toon('pdmato', '#4f9a35', shade=0.7, tex='grass'), segs=8)
for k in range(2): make('cube', (PD[0] + (k * 2 - 1) * 0.9, PD[1] - 1.58, 1.0), (0.6, 0.02, 0.5), mat=toon('pdjan', '#14161a', flat=True), smooth=False)
# bichos de Pripyat (b21)
LB1 = L.wolf(P(PR, -3.5, -1.5, 0), 1.3, rz=0.3, name='lobo_pr1'); LB2 = L.wolf(P(PR, 0.5, -3.0, 0), 1.2, rz=-0.5, name='lobo_pr2')
LN1 = lince(P(PR, 5.5, -2.0, 0), 1.0, rz=0.9, name='lince_pr'); CV1 = cavalo(P(PR, 9.0, -0.5, 0), 1.2, rz=PI / 2 + 0.3, name='cavalo_pr'); CV2 = cavalo(P(PR, 11.5, -3.0, 0), 1.0, rz=PI / 2 - 0.3, name='cavalo_pr2')
for o_, dx in ((LB1, 1.6), (LB2, -1.2), (LN1, 1.0), (CV1, -1.2), (CV2, -1.0)):
    f0, f1 = ini(21), fim(21)
    rel(o_, 0, [(0, 0.0), (f0, 0.0), (f1, dx)])
    rel(o_, 2, [(f, 0.03 * abs(math.sin(f * 0.3))) for f in range(f0, f1, 3)])
estacao('est_pripyat', [(ini(18), fim(21))])

# ---------------------------------------------------------------- REATORES (b22-b25) no estudio EX
marca()
for k, x in enumerate((-3.6, -1.2, 1.2, 3.6)):
    torre_resf(EX.p(x, 6.5, 0), 0.75, 'torre%d' % k)
    for j in range(8): fx.puff(ini(23) + 8 + j * 10, EX.p(x, 6.5, 1.8), n=2, size=0.25, spread=0.15, up=0.7, life=50, seed=900 + k * 10 + j)
ATOM_ = L.atom(EX.p(0, 3.2, 3.4), 0.7, 'atomo_reator'); L.spin(ATOM_, 0, NF, 3.0, 2)
VT_F = []
for k in range(14):
    a = k * 0.45
    f = make('sphere', EX.p(-2.6 + (k % 7) * 0.85, 5.0 + 0.2 * (k // 7), 0.5), (0.3, 0.3, 0.45), mat=toon('fogo%d' % (k % 3), ['#ff6a1f', '#ffb03a', '#e2382f'][k % 3], flat=True, emit=2.2), segs=8)
    f0 = ini(24) + 4 + k * 3
    key(f, 'scale', 0, [(0, 0.0), (f0, 0.0)] + [(ff, 0.8 + 0.4 * math.sin(ff * 0.5 + k)) for ff in range(f0 + 4, fim(24) + 1, 3)])
    key(f, 'scale', 1, [(0, 0.0), (f0, 0.0)] + [(ff, 0.8 + 0.3 * math.cos(ff * 0.45 + k)) for ff in range(f0 + 4, fim(24) + 1, 3)])
    key(f, 'scale', 2, [(0, 0.0), (f0, 0.0)] + [(ff, 1.1 + 0.6 * math.sin(ff * 0.6 + k)) for ff in range(f0 + 4, fim(24) + 1, 3)])
    VT_F.append(f)
for k in range(10): fx.sparks(ini(24) + 8 + k * 8, EX.p(-2.4 + k * 0.55, 5.0, 1.0), n=6, speed=1.6, seed=950 + k, up=1.4)
for j in range(12): fx.puff(ini(24) + 6 + j * 8, EX.p(-1.0 + (j % 4), 5.0, 1.4), n=3, size=0.4, spread=0.3, up=0.9, life=50, seed=980 + j)
RAD = []
for k in range(4):
    r_ = make('torus:0.04', EX.p(0, 5.0, 1.2), (1.0, 1.0, 1.0), rot=(PI / 2, 0, 0), mat=toon('rad', '#6aff6a', flat=True, emit=2.4, alpha=0.8), segs=40)
    f0 = ini(24) + 14 + k * 12
    escala(r_, [(0, 0.0), (f0, 0.2), (f0 + 40, 4.5), (f0 + 41, 0.0)])
    RAD.append(r_)
estacao('est_reator', [(ini(22), fim(24))])
# Chernobyl hoje (b25): reaproveita Pripyat
# ---------------------------------------------------------------- CASAS DE MADEIRA (b26-b28)
marca()
CS = []
for k, (x, c) in enumerate(((-6, '#d9c8a8'), (0, '#c0a070'), (6, '#9fc4c9'))):
    h = grupo('casa_cd%d' % k, (CD.o.x + x, CD.o.y + 6, 0), P3.house, CD.o.x + x, CD.o.y + 6, 4.4, 4.2, c, d=3.6)
    CS.append(h)
with D.Junta('enf_cd'):
    for k in range(5): D.planta(D.Pl(CD.o.x - 10 + k * 5, CD.o.y + 1.5, 0, 0), h=1.2, seed=k + 50)
for k in range(8): make('cube', (CD.o.x - 9 + k * 2.6, CD.o.y + 1.0, 0.45), (0.06, 0.04, 0.45), mat=toon('cerca_cd', '#8a6a3a', shade=0.6, tex='wood'), smooth=False)
CUP = []
rr = random.Random(5)
for k in range(24):
    t = make('sphere', (CD.o.x + rr.uniform(-4, 4), CD.o.y + 4.2, rr.uniform(0.3, 2.0)), (0.05, 0.05, 0.03), mat=toon('cupim', '#c98a4a', shade=0.6), segs=6)
    f0 = WT('cupins', 28) + k % 6
    key(t, 'location', 1, [(0, t.location.y), (f0, t.location.y), (f0 + 40, t.location.y - 2.2 * (1 + (k % 3) * 0.2))])
    escala(t, [(0, 0.0), (f0 - 1, 0.0), (f0, 1.0), (fim(28), 1.0), (fim(28) + 1, 0.0)])
# a casa do meio inclina e desaba no b27/b28 (grupo de pivo no chao)
PV = []
for k, h in enumerate(CS):
    pass
estacao('est_cd', [(ini(26), fim(28))])
# ---------------------------------------------------------------- PONTE (b29) e ARRANHA-CEUS (b30)
marca()
RIO = CD.p(0, 40, 0)
make('cube', (RIO[0], RIO[1], 0.02), (40, 6, 0.04), mat=toon('rio', '#3c8ad0', shade=0.85, spec=True), smooth=False)
for X in (-1, 1): make('cube', (RIO[0] + 14 * X, RIO[1], 0.4), (6, 8, 0.4), mat=toon('margem', '#7a8a4a', shade=0.7, tex='grass'), smooth=False)
PO = []
for i, dx in enumerate((-6.5, 6.5)):
    o = empty('ponte_m%d' % i, (RIO[0] + dx, RIO[1], 2.2))
    CP_ = toon('ponte%d' % i, '#c0522f', shade=0.6, spec=True); GR = toon('pontegr', '#a83f23', shade=0.6)
    make('cube', (RIO[0] + dx, RIO[1], 2.2), (6.5, 1.2, 0.18), mat=CP_, ol=0.03, parent=o, smooth=False, bevel=0.03)
    for j in range(6): make('cube', (RIO[0] + dx - 5.2 + j * 2.1, RIO[1] - 1.1, 3.1), (0.05, 0.05, 0.9), mat=GR, parent=o, smooth=False)
    make('cube', (RIO[0] + dx, RIO[1] - 1.1, 3.95), (6.4, 0.05, 0.05), mat=GR, parent=o, smooth=False)
    PO.append(o)
for X in (-1, 1): make('cylcap', (RIO[0] + 0.0, RIO[1] + 1.0 * X, 0.8), (0.28, 0.28, 1.6), mat=toon('pontepe', '#8a8f99', shade=0.6, tex='concrete'), segs=10)
fp = WT('enferrujam', 29)
for k, o in enumerate(PO):
    sg = -1 if k == 0 else 1
    key(o, 'rotation_euler', 1, [(0, 0.0), (fp + 10, 0.0), (fp + 50, 0.9 * sg)])
    key(o, 'location', 2, [(0, 2.2), (fp + 10, 2.2), (fp + 50, -1.4)])
for k in range(10): fx.splash(fp + 44 + k * 3, (RIO[0] + (k % 3 - 1) * 2.5, RIO[1], -0.1), n=10, speed=3.0, seed=1100 + k, size=0.12)
estacao('est_ponte', [(ini(29), fim(29))])
marca()
BL = []
for k, (x, c, h) in enumerate(((-10, '#7fa6c9', 12), (-3.5, '#a8b4c0', 17), (3.5, '#8a9aa8', 14), (10, '#c9b79a', 11))):
    t = grupo('arranha%d' % k, (CD.o.x + x, CD.o.y + 78, 0), P3.tower_block, CD.o.x + x, CD.o.y + 78, 3.4, 3.4, h, c, face=-1, seed=k + 5)
    t.rotation_euler[2] = PI / 2; BL.append((t, x, h))


estacao('est_arranha', [(ini(30), fim(30))])
# ---------------------------------------------------------------- GARRAFA, PIRAMIDES, RUSHMORE (b32-b34)
marca()
GA = garrafa(DE.p(0, 8, 0.05), 1.8, 'garrafa_pl')
rr = random.Random(31)
for k in range(12): make('sphere', DE.p(-6 + rr.uniform(0, 12), 5 + rr.uniform(-1, 8), 0.04), (rr.uniform(0.2, 0.7), rr.uniform(0.2, 0.7), 0.05), mat=toon('areia_d', '#d9bd85', shade=0.7, tex='sand'), segs=8)
make('cube', DE.p(-3.6, 8, 0.3), (0.2, 0.1, 0.18), mat=toon('lixo_a', '#e2382f', shade=0.6), smooth=False)
make('cylcap', DE.p(3.2, 7.2, 0.1), (0.11, 0.11, 0.1), mat=toon('lata', '#c9ced6', shade=0.5, spec=True), segs=10)
estacao('est_garrafa', [(ini(32), fim(32))])
marca()
L.pyramid(DE.p(-6, 42, 0), 26, 'piramide1'); L.pyramid(DE.p(20, 55, 0), 20, 'piramide2'); L.pyramid(DE.p(-30, 52, 0), 17, 'piramide3'); L.pyramid(DE.p(34, 40, 0), 9, 'piramide4'); L.pyramid(DE.p(8, 30, 0), 7, 'piramide5')
make('sphere', DE.p(-14, 22, 0.8), (1.3, 3.0, 0.9), mat=toon('esfinge', '#d9b878', shade=0.68, tex='stone'), ol=0.03, segs=12)
make('sphere', DE.p(-14, 19.5, 2.0), (0.8, 0.8, 0.95), mat=toon('esfinge', '#d9b878', shade=0.68, tex='stone'), ol=0.03, segs=12)
L.palm(DE.o.x + 10, DE.o.y + 18, h=5.0, seed=3); L.palm(DE.o.x + 13, DE.o.y + 20, h=4.0, seed=4)
for k in range(5): make('cube', DE.p(-24 + k * 1.4, 14, 0.25), (0.25, 0.25, 0.25), mat=toon('bloco_d', '#c9a96a', shade=0.65, tex='stone'), smooth=False, bevel=0.03)
estacao('est_piramide', [(ini(33), fim(33))])
marca()
RS0 = RU.p(0, 26, 0)
make('sphere', (RS0[0], RS0[1] + 6, 4.5), (11.0, 5.0, 5.5), mat=toon('serra', '#8e877a', shade=0.6, tex='stone'), ol=0.04, segs=20)
make('cube', (RS0[0], RS0[1] + 1.8, 7.2), (9.5, 2.2, 4.8), mat=toon('paredao', '#a39c8c', shade=0.62, tex='stone'), ol=0.04, smooth=False, bevel=0.2)
CBS = [cabeca_pedra((RS0[0] - 3.9 + 2.6 * k, RS0[1] - 0.6, 8.2), 1.15, 'rushmore%d' % k) for k in range(4)]
for k in range(10): P3.tree(RU.o.x - 14 + k * 3.2, RU.o.y + 14 + (k % 3) * 1.4, h=5.5 + (k % 2), seed=k + 120)
for k in range(24): make('cube', (RS0[0] - 6 + rr.uniform(0, 12), RS0[1] - 1.0 + rr.uniform(0, 1.5), 0.2), (0.15, 0.15, 0.1), mat=toon('lasca', '#9a9484', shade=0.6, tex='stone'), smooth=False)
estacao('est_rushmore', [(ini(34), fim(35))])

# ---------------------------------------------------------------- LUA: pegadas (b36)
marca()
for k in range(9):
    for Y in (-1, 1):
        make('sphere', LU.p(-4.5 + k * 1.3, 1.0 + 0.55 * Y + 0.25 * math.sin(k), 0.06), (0.26, 0.55, 0.02), mat=toon('pegada', '#46443e', shade=0.6, flat=True), segs=10)
make('cylcap', LU.p(2.2, 3.8, 1.2), (0.03, 0.03, 1.2), mat=toon('bastao', '#c9ced6', shade=0.5), segs=6)
make('cube', LU.p(2.65, 3.8, 1.8), (0.44, 0.01, 0.28), mat=toon('bandeira', '#ffffff', flat=True), smooth=False)
for k in range(5): make('cube', LU.p(2.45 + 0.1 * k, 3.79, 1.62 + 0.11 * k * 0.0), (0.44 - 0.0, 0.012, 0.025), mat=toon('bandeirar', '#e2382f', flat=True), smooth=False) if k < 0 else None
make('cube', LU.p(2.45, 3.79, 1.9), (0.16, 0.012, 0.13), mat=toon('bandeiraz', '#2f6fd6', flat=True), smooth=False)
for k in range(10): make('sphere', LU.p(-9 + (k * 1.9) % 16, 8 + (k * 3.1) % 10, 0.0), (1.0 + 0.1 * k, 1.0 + 0.1 * k, 0.1), mat=toon('cratera', '#7e7c76', shade=0.6, tex='concrete'), segs=14)
estacao('est_lua', [(ini(36), fim(36))])

# ---------------------------------------------------------------- VOYAGER e ondas (b37-b38)
marca()
VOY = voyager(ESP.p(-3.5, 6.0, 0.4), 1.4, 'voyager_ex')
rel(VOY, 0, [(0, 0.0), (ini(37), 0.0), (fim(37), 6.5)])
key(VOY, 'rotation_euler', 2, [(f, 0.12 * math.sin(f * 0.04)) for f in range(ini(37), fim(37), 4)])
estacao('est_voyager', [(ini(37), fim(37))])
marca()
mini = L.globe(ESP.p(-3.5, 6.0, 0.0), 0.7, 'terra_mini')
for k in range(5):
    r_ = make('torus:0.03', ESP.p(-3.5, 6.0, 0.0), (1.0, 1.0, 1.0), rot=(PI / 2, 0, 0), mat=toon('onda%d' % k, ['#7fe0ff', '#ffd23a'][k % 2], flat=True, emit=2.0, alpha=0.8), segs=48)
    f0 = ini(38) + 8 + k * 14
    escala(r_, [(0, 0.0), (f0, 1.0), (f0 + 90, 11.0), (f0 + 91, 0.0)])
for k in range(8): make('sphere', ESP.p(-3.5 + 3.5 * (k % 4) + 1.5, 6.0 + 4.0 + k * 1.2, (k % 3) * 0.6), (0.06,) * 3, mat=toon('estrelaV', '#ffffff', flat=True, emit=2.5), segs=6)
estacao('est_ondas', [(ini(38), fim(38))])

marca()
GL2 = L.globe(ESP.p(0, 20, 0), 2.0, 'terra_viva', nuvens=True, seed=7)
L.spin(GL2, 0, NF, 0.5, 2)
for k in range(10):
    a = k * 0.6; make('sphere', ESP.p(2.6 * math.cos(a), 20 - 2.6 * math.sin(a) * 0.3, 0.8 * math.sin(a * 1.7)), (0.06,) * 3, mat=toon('vida_v', '#7fff9f', flat=True, emit=2.0), segs=6)
estacao('est_terra2', [(ini(42), fim(42))])
# ---------------------------------------------------------------- OVNI sobre a floresta (b39-b41)
marca()
UF = ufo(FL.p(0, 14, 7.0), 1.6, 'ufo_floresta')
rel(UF, 0, [(0, -3.0), (ini(39), -3.0), (fim(41), 3.0)])
key(UF, 'rotation_euler', 2, [(f, 0.2 * f * 0.1) for f in range(ini(39), fim(41), 4)])
rel(UF, 2, [(f, 0.25 * math.sin(f * 0.07)) for f in range(ini(39), fim(41), 4)])
FACHO = make('cone', FL.p(0, 14, 3.0), (2.0, 2.0, 3.6), rot=(PI, 0, 0), mat=toon('facho', '#9fffb8', flat=True, emit=1.4, alpha=0.28), segs=20, name='facho')
for k in range(4): P3.tree(FL.o.x - 8 + k * 5.4, FL.o.y + 9.0, h=6.5, seed=k + 140)
LB3 = L.wolf(FL.p(-3.0, 6.0, 0), 1.3, rz=0.3, name='lobo_fl'); CV3 = cavalo(FL.p(4.0, 5.0, 0), 1.2, rz=-0.4, name='cavalo_fl'); LN3 = lince(FL.p(1.0, 3.0, 0), 1.0, rz=0.6, name='lince_fl')
# ruinas e pistas (b41): carro coberto de mato, arranha-ceu em ruinas, garrafa, disco
CARRU = carro(FL.p(-5.5, 3.0, 0.05), '#8a5a34', rz=0.5, name='carro_ruina')
for k in range(12): make('sphere', FL.p(-6.8 + (k % 5) * 0.55, 3.0 + (k // 5) * 0.4, 0.5 + 0.35 * (k % 3)), (0.34, 0.34, 0.3), mat=toon('trepa%d' % (k % 2), ['#3f8a35', '#4f9a35'][k % 2], shade=0.7, tex='grass'), segs=8)
P3.tower_block(FL.o.x + 9, FL.o.y + 10, 3.4, 3.0, 11, '#8a9aa8', face=-1, seed=9, axis='y')
for k in range(14): make('sphere', FL.p(7.2 + (k % 6) * 0.6, 9.0 + (k // 6) * 0.5, 0.8 + 1.3 * (k % 5)), (0.45, 0.4, 0.4), mat=toon('trepa%d' % (k % 2), ['#3f8a35', '#4f9a35'][k % 2], shade=0.7, tex='grass'), segs=8)
garrafa(FL.p(1.6, 2.0, 0.02), 1.4, 'garrafa_ru')
estacao('est_ovni', [(ini(39), fim(41))])

# =============================================================== ELENCO
VT = E.hero(); AM = E.person('amiga', 'AM'); P1 = E.person('prof', 'P1')

# =============================================================== CENAS
# b0 "Imagina que amanha, as oito da manha, todos os humanos somem de uma vez."
b = 0; a0, a1 = F[b]; fsom = WT('somem', b)
E.S(VT, b, 'arms_open', P(RA, 0.0, -2.3, 0), expr='happy', face='cam')
E.cam(b, P(RA, 0, -6.4, 1.8), P(RA, 0, 2.0, 1.7), P(RA, 0.0, -6.0, 1.7), P(RA, 0, 2.0, 1.7), 20, 20, arc=False)
E.label_cam('08:00', b, 0.3, '#ffd23a', a0 + 6, fsom)
E.sfx += [(a0 + 4, 'whoosh_mid')]
for k in range(10): fx.puff(fim(b) + 4, P(RA, -12 + k * 2.7, 2.6 + (k % 3) * 1.2, 1.2), n=6, size=0.35, spread=0.5, up=0.4, life=26, seed=40 + k)

# b1 "Sem guerra, sem doenca. So somem."
b = 1; a0, a1 = F[b]; fso = WT('somem', b)
E.S(VT, b, 'shocked', P(RA, 0.0, -2.3, 0), expr='shocked', face='cam')
E.cam(b, P(RA, 1.0, -6.4, 1.7), P(RA, 0, 2.0, 1.6), P(RA, 0.4, -6.0, 1.7), P(RA, 0, 2.0, 1.6), 22, 22, arc=False)
E.label_cam('SÓ SOMEM', b, 0.26, '#ffffff', fso, a1)
E.sfx += [(a0 + 2, 'pop')]

# b2 "Os carros param no meio da rua, com o motor ainda ligado."
b = 2; a0, a1 = F[b]; fpa = WT('param', b)
E.cam(b, P(RA, -9, -6.0, 1.4), P(RA, -2, 0.0, 0.9), P(RA, -6.0, -6.0, 1.5), P(RA, 0.0, 0.0, 0.9), 22, 22, arc=False)
E.label_cam('MOTOR LIGADO', b, 0.24, '#ffd23a', fpa, a1)
E.sfx += [(a0 + 2, 'chaching')]

# b3 "O cafe fica esfriando em cima da mesa."
b = 3; a0, a1 = F[b]; fcf = WT('café', b)
E.cam(b, (CF[0] + 0.5, CF[1] - 5.0, 1.7), (CF[0], CF[1], 0.9), (CF[0] + 0.2, CF[1] - 4.2, 1.5), (CF[0], CF[1], 0.9), 36, 36, arc=False)
E.label_cam('ESFRIANDO', b, 0.22, '#7fe0ff', fcf, a1)
E.sfx += [(fcf, 'pop')]

# b4 "E o planeta continua girando, como se nada tivesse acontecido."
b = 4; a0, a1 = F[b]; fgi = WT('girando', b)
E.cam(b, ESP.p(0, -11.5, 0.6), ESP.p(0, 0, 0), ESP.p(1.0, -9.5, 0.8), ESP.p(0, 0, 0), 30, 30, arc=False)
E.label_cam('GIRANDO', b, 0.26, '#7fe0ff', fgi, a1)
E.sfx += [(a0 + 4, 'whoosh_mid')]

# b5 "Mas a Terra percebe muito rapido que a gente foi embora."
b = 5; a0, a1 = F[b]; fpe = WT('percebe', b)
E.S(P1, b, 'present', ESP.p(-3.4, -4.5, -1.0), expr='shocked', face='cam')
E.cam(b, ESP.p(1.5, -10.5, 0.9), ESP.p(0, 0, 0), ESP.p(-0.5, -9.0, 0.7), ESP.p(0, 0, 0), 30, 30, arc=False)
E.label_cam('A TERRA PERCEBE', b, 0.16, '#ffd23a', fpe, a1)
E.sfx += [(fpe, 'pop')]

# b6 "Nas primeiras horas, as usinas de energia ficam sem ninguem para cuidar."
b = 6; a0, a1 = F[b]; fus = WT('usinas', b)
E.cam(b, P(FZ, 7.0, 3.0, 3.0), P(FZ, 14.0, 18.0, 2.2), P(FZ, 9.0, 5.0, 2.6), P(FZ, 14.0, 18.0, 2.4), 30, 30, arc=False)
E.label_cam('SEM NINGUÉM', b, 0.24, '#ffd23a', fus, a1)
E.sfx += [(fus, 'pop')]

# b7 "Em um ou dois dias, quase todas as luzes do mundo se apagam."
b = 7; a0, a1 = F[b]; fap = WT('apagam', b)
E.cam(b, P(FZ, 12.0, 6.0, 2.8), P(FZ, 14.0, 18.0, 2.2), P(FZ, 14.0, 7.5, 2.6), P(FZ, 14.0, 18.0, 2.2), 32, 32, arc=False)
E.label_cam('LUZES SE APAGAM', b, 0.22, '#7fe0ff', fap, a1)
E.sfx += [(fap, 'ding')]
JAN = bpy.data.objects.get('usina_janelas')
if JAN: escala(JAN, [(0, 1.0), (fap, 1.0), (fap + 8, 0.0)])

# b8 "Vista do espaco, a noite da Terra fica escura como nao ficava ha mais de cem anos."
b = 8; a0, a1 = F[b]; fes = WT('escura', b)
E.cam(b, ESP.p(0, -10.5, 0.5), ESP.p(0, 0, 0), ESP.p(0, -9.0, 0.3), ESP.p(0, 0, 0), 30, 30, arc=False)
E.label_cam('NOITE ESCURA', b, 0.24, '#c8b4ff', fes, a1)
E.sfx += [(fes, 'whoosh_mid')]

# b9 "Em Nova York, param as bombas que tiram a agua dos tuneis do metro."
b = 9; a0, a1 = F[b]; fbo = WT('bombas', b)
E.cam(b, (T0.x + 0.0, T0.y - 3.0, 1.8), (T0.x + 0.3, T0.y + 12, 1.3), (T0.x + 0.0, T0.y - 0.5, 1.7), (T0.x + 0.3, T0.y + 12, 1.3), 30, 30, arc=False)
E.label_cam('BOMBAS PARAM', b, 0.22, '#ffd23a', fbo, a1)
E.sfx += [(fbo, 'pop')]

# b10 "Em uns dois dias, os tuneis ficam alagados."
b = 10; a0, a1 = F[b]; fal = WT('alagados', b)
E.cam(b, (T0.x + 0.0, T0.y - 1.0, 1.6), (T0.x + 0.3, T0.y + 14, 0.9), (T0.x + 0.0, T0.y + 1.0, 1.6), (T0.x + 0.3, T0.y + 14, 0.9), 32, 32, arc=False)
E.label_cam('ALAGADOS', b, 0.24, '#7fe0ff', fal, a1)
E.sfx += [(fal, 'splash')]

# b11 "Os bichos de estimacao vao ter que se virar sozinhos."
b = 11; a0, a1 = F[b]; fvi = WT('virar', b)
E.cam(b, P(SAL, 1.2, -4.8, 1.4), P(SAL, 0.0, 0.4, 0.5), P(SAL, 0.6, -3.6, 1.2), P(SAL, 0.0, 0.4, 0.5), 30, 30, arc=False)
E.label_cam('SOZINHOS', b, 0.24, '#ffd23a', fvi, a1)
E.sfx += [(fvi, 'pop')]

# b12 "O gato se da bem: e um cacador nato."
b = 12; a0, a1 = F[b]
E.cam(b, P(SAL, 1.2, -4.4, 1.5), P(SAL, 1.4, 0.9, 0.4), P(SAL, 1.6, -3.4, 1.1), P(SAL, 1.6, 1.0, 0.4), 30, 30, arc=False)
E.label_cam('CAÇADOR NATO', b, 0.22, '#ffd23a', fc, a1)
E.sfx += [(fc, 'pop')]

# b13 "Os cachorros grandes se juntam em matilhas."
b = 13; a0, a1 = F[b]; fma = WT('matilhas', b)
E.cam(b, P(RV, -3.0, -6.2, 1.4), P(RV, 2.0, -0.5, 0.6), P(RV, 1.0, -6.2, 1.4), P(RV, 5.0, -0.5, 0.6), 22, 22, arc=False)
E.label_cam('MATILHAS', b, 0.24, '#ffd23a', fma, a1)
E.sfx += [(fma, 'whoosh_mid')]

# b14 "Nas fazendas, o milho e o trigo sao engolidos pelo mato em poucos anos."
b = 14; a0, a1 = F[b]; fmi = WT('milho', b)
E.cam(b, P(FZ, -3.0, -2.0, 2.6), P(FZ, 1.0, 8.0, 0.7), P(FZ, 5.0, -1.4, 2.5), P(FZ, 2.0, 8.0, 0.7), 28, 28, arc=False)
E.label_cam('MATO ENGOLE', b, 0.24, '#3cff6a', WT('engolidos', b), a1)
E.sfx += [(fmi, 'pop')]

# b15 "E ai a natureza comeca a tomar a cidade de volta."
b = 15; a0, a1 = F[b]; fna = WT('natureza', b)
E.cam(b, P(RF, -3.0, -6.2, 1.8), P(RF, 2.0, 1.0, 1.6), P(RF, 1.0, -6.2, 2.0), P(RF, 2.0, 1.0, 1.7), 22, 22, arc=False)
E.label_cam('NATUREZA VOLTA', b, 0.22, '#3cff6a', fna, a1)
E.sfx += [(fna, 'whoosh_mid')]

# b16 "As plantas furam o asfalto pelas rachaduras."
b = 16; a0, a1 = F[b]; ffu = WT('furam', b)
E.cam(b, (AS0[0] + 0.4, AS0[1] - 2.3, 1.2), (AS0[0], AS0[1] + 0.1, 0.18), (AS0[0] + 0.2, AS0[1] - 1.7, 0.9), (AS0[0], AS0[1] + 0.1, 0.2), 34, 34, arc=False)
E.label_cam('RACHADURAS', b, 0.2, '#ffd23a', ffu, a1)
E.sfx += [(ffu, 'pop')]

# b17 "Em algumas decadas, as ruas viram mato, e depois floresta."
b = 17; a0, a1 = F[b]; ffl = WT('floresta', b)
E.cam(b, P(RF, -5.0, -6.2, 2.0), P(RF, 3.0, 2.0, 2.2), P(RF, 3.0, -6.2, 2.4), P(RF, 3.0, 2.0, 2.4), 22, 22, arc=False)
E.label_cam('FLORESTA', b, 0.26, '#3cff6a', ffl, a1)
E.sfx += [(ffl, 'chaching')]

# b18 "E isso nao e chute: ja aconteceu."
b = 18; a0, a1 = F[b]; fja = WT('aconteceu', b)
E.S(VT, b, 'point', P(PR, -1.0, -3.0, 0), expr='determined', face='cam')
E.cam(b, P(PR, -3.0, -6.2, 1.8), P(PR, 1.0, 2.0, 2.2), P(PR, 0.0, -6.2, 1.9), P(PR, 1.0, 2.0, 2.4), 22, 22, arc=False)
E.label_cam('JÁ ACONTECEU', b, 0.24, '#ffd23a', fja, a1)
E.sfx += [(fja, 'pop')]

# b19 "Em 1986, a cidade de Pripyat, na Ucrania, foi esvaziada..."
b = 19; a0, a1 = F[b]; fpr = WT('Pripyat', b)
E.cam(b, P(PR, 11.0, -5.5, 1.9), P(PR, 14.0, 3.0, 1.7), P(PR, 12.5, -5.0, 1.8), P(PR, 14.0, 3.0, 1.8), 28, 28, arc=False)
E.label_cam('PRIPYAT · 1986', b, 0.22, '#ffd23a', fpr, a1)
E.sfx += [(fpr, 'pop')]

# b20 "Hoje, tem arvore crescendo dentro dos predios."
b = 20; a0, a1 = F[b]; fdn = WT('dentro', b)
E.cam(b, (PD[0] + 0.5, PD[1] - 7.6, 2.6), (PD[0], PD[1], 2.4), (PD[0] + 0.2, PD[1] - 7.2, 2.7), (PD[0], PD[1], 2.5), 24, 24, arc=False)
E.label_cam('ÁRVORE DENTRO', b, 0.22, '#3cff6a', fdn, a1)
E.sfx += [(fdn, 'pop')]

# b21 "E por la andam lobos, linces e ate cavalos selvagens."
b = 21; a0, a1 = F[b]; flo = WT('lobos', b)
E.cam(b, P(PR, 1.0, -6.2, 1.5), P(PR, 4.0, -1.5, 0.8), P(PR, 5.0, -6.2, 1.5), P(PR, 6.0, -1.5, 0.9), 22, 22, arc=False)
E.label_cam('LOBOS · LINCES · CAVALOS', b, 0.16, '#ffd23a', flo, a1)
E.sfx += [(flo, 'whoosh_mid')]

# b22 "So que, sem a gente, tem um perigo escondido: as usinas nucleares."
b = 22; a0, a1 = F[b]; fng = WT('nucleares', b)
E.cam(b, EX.p(0, -7.0, 2.2), EX.p(0, 4.5, 1.8), EX.p(1.0, -6.0, 2.3), EX.p(0, 4.5, 2.0), 20, 20, arc=False)
E.label_cam('USINAS NUCLEARES', b, 0.2, '#ff6a6a', fng, a1)
E.sfx += [(fng, 'pop')]

# b23 "O mundo tem mais de quatrocentos reatores."
b = 23; a0, a1 = F[b]; fqu = WT('quatrocentos', b)
E.cam(b, EX.p(-3, -7.0, 2.2), EX.p(0, 5.0, 1.6), EX.p(3, -7.0, 2.2), EX.p(0, 5.0, 1.6), 20, 20, arc=False)
E.label_cam('+400 REATORES', b, 0.24, '#ffd23a', fqu, a1)
E.sfx += [(fqu, 'chaching')]

# b24 "Sem ninguem para resfriar, muitos podem pegar fogo e soltar radiacao."
b = 24; a0, a1 = F[b]; fpe2 = WT('fogo', b)
E.cam(b, EX.p(-1.0, -5.5, 1.6), EX.p(0, 5.0, 1.2), EX.p(1.0, -4.5, 1.6), EX.p(0, 5.0, 1.3), 22, 22, arc=False)
E.label_cam('FOGO + RADIAÇÃO', b, 0.22, '#ff6a6a', fpe2, a1)
E.sfx += [(fpe2, 'boom')]
E.shake += [(fpe2, fpe2 + 14, 0.05)]

# b25 "Mesmo assim, a vida continua. Chernobyl e a prova."
b = 25; a0, a1 = F[b]; fch = WT('Chernobyl', b)
E.cam(b, P(PR, 2.0, -6.2, 1.5), P(PR, 3.0, -1.5, 0.8), P(PR, 4.0, -6.2, 1.5), P(PR, 4.0, -1.5, 0.9), 22, 22, arc=False)
E.label_cam('A VIDA CONTINUA', b, 0.22, '#3cff6a', fch, a1)
E.sfx += [(fch, 'ding')]

# b26 "Agora, o tempo comeca a correr."
b = 26; a0, a1 = F[b]; fte = WT('tempo', b)
E.cam(b, P(CD, -4.0, -8.0, 2.4), P(CD, 0.0, 6.0, 1.8), P(CD, 4.0, -7.0, 2.8), P(CD, 0.0, 6.0, 2.0), 28, 28, arc=False)
E.label_cam('O TEMPO CORRE', b, 0.24, '#ffd23a', fte, a1)
E.sfx += [(fte, 'whoosh_mid')]

# b27 "Em cem anos, a maioria das casas de madeira ja desabou."
b = 27; a0, a1 = F[b]; fce = WT('cem', b)
E.cam(b, P(CD, 0.0, -7.5, 2.5), P(CD, 0.0, 6.0, 2.0), P(CD, 1.0, -6.5, 2.7), P(CD, 0.0, 6.0, 2.0), 28, 28, arc=False)
E.label_cam('100 ANOS', b, 0.28, '#ffd23a', fce, a1)
E.sfx += [(fce, 'pop')]
for k, h in enumerate(CS):
    sgn = (-1, 1, -1)[k]; f0 = fce + 14 + 10 * k; f1 = f0 + 36
    key(h, 'rotation_euler', 1, [(0, 0.0), (f0, 0.0), (f1, 0.35 * sgn), (f1 + 24, 0.8 * sgn)])
    key(h, 'location', 2, [(0, 0.0), (f0, 0.0), (f1, -0.4), (f1 + 24, -1.3)])
    fx.puff(f1, P(CD, -6 + 6 * k, 6, 0.4), n=14, size=0.5, spread=1.4, up=0.6, life=40, seed=1200 + k)
    fx.shockwave(f1, P(CD, -6 + 6 * k, 6, 0.1), R=3.0, life=16)
    E.sfx += [(f1, 'boom')]

# b28 "O telhado cai, a chuva entra, e os cupins fazem o resto."
b = 28; a0, a1 = F[b]; fcp = WT('cupins', b)
E.cam(b, P(CD, -1.5, -3.4, 1.4), P(CD, 0.0, 4.4, 1.2), P(CD, 0.5, -2.6, 1.3), P(CD, 0.0, 4.4, 1.2), 30, 30, arc=False)
E.label_cam('CUPINS', b, 0.24, '#ffd23a', fcp, a1)
E.sfx += [(fcp, 'pop')]

# b29 "Em algumas centenas de anos, as pontes de aco enferrujam e caem no rio."
b = 29; a0, a1 = F[b]; fen = WT('enferrujam', b)
E.cam(b, (RIO[0] - 3.0, RIO[1] - 12.0, 3.4), (RIO[0], RIO[1], 2.0), (RIO[0] + 4.0, RIO[1] - 10.0, 3.0), (RIO[0], RIO[1], 1.4), 28, 28, arc=False)
E.label_cam('FERRUGEM', b, 0.24, '#e2a82f', fen, a1)
E.sfx += [(fp + 40, 'boom')]
E.shake += [(fp + 40, fp + 56, 0.06)]

# b30 "Os arranha-ceus vao tombando, um por um."
b = 30; a0, a1 = F[b]; ftb = WT('tombando', b)
E.cam(b, (CD.o.x + 0.0, CD.o.y + 36, 4.0), (CD.o.x + 0.0, CD.o.y + 78, 7.0), (CD.o.x + 1.0, CD.o.y + 38, 3.8), (CD.o.x + 0.0, CD.o.y + 78, 7.0), 20, 20, arc=False)
E.label_cam('TOMBANDO', b, 0.26, '#ff6a6a', ftb, a1)
for k, (t, x, h) in enumerate(BL):
    f0 = ini(30) + 10 + k * 18; sg = (-1, 1, -1, 1)[k]
    key(t, 'rotation_euler', 0, [(0, 0.0), (f0, 0.0), (f0 + 14, 0.25), (f0 + 34, 1.45)])
    key(t, 'rotation_euler', 1, [(0, 0.0), (f0, 0.0), (f0 + 34, 0.15 * sg)])
    key(t, 'location', 2, [(0, 0.0), (f0 + 30, 0.0), (f0 + 40, -h * 0.35)])
    fx.puff(f0 + 34, (CD.o.x + x, CD.o.y + 78 + h * 0.8, 0.6), n=16, size=0.7, spread=2.0, up=0.5, life=44, seed=1300 + k)
    fx.shockwave(f0 + 34, (CD.o.x + x, CD.o.y + 78 + h * 0.8, 0.1), R=4.0, life=18)
    E.sfx += [(f0 + 34, 'boom')]
    E.shake += [(f0 + 34, f0 + 46, 0.05)]

# b31 "Mas algumas coisas aguentam muito mais."
b = 31; a0, a1 = F[b]; fag = WT('aguentam', b)
E.S(VT, b, 'arms_open', P(DE, 0.0, 2.0, 0), expr='happy', face='cam')
E.cam(b, P(DE, 0.0, -2.8, 1.5), P(DE, 0.0, 6.5, 1.3), P(DE, 0.5, -1.8, 1.5), P(DE, 0.0, 6.5, 1.3), 30, 30, arc=False)
E.label_cam('AGUENTAM MAIS', b, 0.22, '#ffd23a', fag, a1)
E.sfx += [(fag, 'pop')]

# b32 "O plastico pode durar centenas de anos."
b = 32; a0, a1 = F[b]; fpl = WT('plástico', b)
E.cam(b, DE.p(0.5, 3.8, 1.2), DE.p(0, 8.0, 0.9), DE.p(0.2, 4.6, 1.1), DE.p(0, 8.0, 0.9), 34, 34, arc=False)
E.label_cam('CENTENAS DE ANOS', b, 0.2, '#ffd23a', fpl, a1)
E.sfx += [(fpl, 'pop')]

# b33 "As piramides do Egito continuam de pe por milhares de anos."
b = 33; a0, a1 = F[b]; fpi = WT('pirâmides', b)
E.cam(b, DE.p(-2.0, -10.0, 4.0), DE.p(-4, 42, 9.0), DE.p(4.0, -8.0, 4.0), DE.p(-4, 42, 9.0), 20, 20, arc=False)
E.label_cam('MILHARES DE ANOS', b, 0.2, '#ffd23a', fpi, a1)
E.sfx += [(fpi, 'chaching')]

# b34 "E o Monte Rushmore, com os rostos de pedra, gasta so uns dois centimetros e meio a cada dez mil anos."
b = 34; a0, a1 = F[b]; fru = WT('Rushmore', b)
E.cam(b, (RS0[0] + 12.0, RS0[1] - 20.0, 7.0), (RS0[0] - 1.0, RS0[1], 8.3), (RS0[0] + 7.0, RS0[1] - 21.0, 7.2), (RS0[0] - 1.0, RS0[1], 8.3), 26, 26, arc=False)
E.label_cam('2,5 CM EM 10.000 ANOS', b, 0.17, '#ffd23a', WT('centímetros', b), a1)
E.sfx += [(fru, 'pop')]

# b35 "So que quem dura mais esta longe daqui."
b = 35; a0, a1 = F[b]; flo2 = WT('longe', b)
E.cam(b, (RS0[0] + 4.0, RS0[1] - 12.0, 6.0), (RS0[0], RS0[1], 8.5), (RS0[0] - 3.0, RS0[1] - 22.0, 9.0), (RS0[0], RS0[1], 12.0), 30, 22, arc=False)
E.label_cam('LONGE DAQUI', b, 0.26, '#7fe0ff', flo2, a1)
E.sfx += [(flo2, 'whoosh_mid')]

# b36 "Na Lua, as pegadas dos astronautas podem ficar por milhoes de anos..."
b = 36; a0, a1 = F[b]; fpg = WT('pegadas', b)
E.cam(b, LU.p(-5.0, -2.2, 2.6), LU.p(-1.0, 1.2, 0.0), LU.p(-2.5, -1.8, 2.2), LU.p(1.5, 1.2, 0.0), 26, 26, arc=False)
E.label_cam('MILHÕES DE ANOS', b, 0.2, '#ffd23a', fpg, a1)
E.sfx += [(fpg, 'pop')]

# b37 "E a sonda Voyager segue viajando pelo espaco, com um disco de ouro cheio de sons da Terra."
b = 37; a0, a1 = F[b]; fvo = WT('Voyager', b)
E.cam(b, ESP.p(-5.5, -1.0, 1.8), ESP.p(-3.0, 6.0, 0.4), ESP.p(-1.5, -0.8, 1.6), ESP.p(1.0, 6.0, 0.4), 28, 28, arc=False)
E.label_cam('DISCO DE OURO', b, 0.22, '#ffd23a', WT('ouro', b), a1)
E.sfx += [(fvo, 'pop')]

# b38 "Nossos sinais de radio e de TV tambem continuam voando entre as estrelas."
b = 38; a0, a1 = F[b]; frd = WT('rádio', b)
E.cam(b, ESP.p(-3.5, -1.8, 1.4), ESP.p(-3.5, 6.0, 0.0), ESP.p(-0.5, -1.2, 1.8), ESP.p(-1.0, 6.0, 0.0), 30, 30, arc=False)
E.label_cam('SINAIS DE RÁDIO E TV', b, 0.17, '#7fe0ff', frd, a1)
E.sfx += [(frd, 'whoosh_mid')]

# b39 "Entao, se um dia alguem de outro planeta passar por aqui..."
b = 39; a0, a1 = F[b]; fal2 = WT('alguém', b)
E.cam(b, FL.p(0.0, -8.0, 2.0), FL.p(0.0, 14.0, 7.0), FL.p(0.0, -7.0, 2.2), FL.p(0.0, 14.0, 7.0), 26, 26, arc=False)
E.label_cam('ALGUÉM DE FORA', b, 0.22, '#9fffb8', fal2, a1)
E.sfx += [(a0 + 6, 'whoosh_mid')]

# b40 "Vai encontrar florestas, bichos e silencio."
b = 40; a0, a1 = F[b]; ffl2 = WT('florestas', b)
E.cam(b, FL.p(0.0, -4.0, 1.6), FL.p(0.5, 5.0, 1.0), FL.p(1.5, -3.0, 1.5), FL.p(0.5, 5.0, 1.0), 30, 30, arc=False)
E.label_cam('FLORESTAS · BICHOS · SILÊNCIO', b, 0.15, '#3cff6a', ffl2, a1)
E.sfx += [(ffl2, 'pop')]

# b41 "E umas pistas de que, um dia, alguem morou aqui."
b = 41; a0, a1 = F[b]; fpt = WT('pistas', b)
E.cam(b, FL.p(-2.0, -4.0, 1.6), FL.p(-5.5, 3.0, 0.9), FL.p(2.0, -4.0, 2.0), FL.p(9.0, 10.0, 5.0), 24, 24, arc=False)
E.label_cam('PISTAS', b, 0.26, '#ffd23a', fpt, a1)
E.sfx += [(fpt, 'ding')]

# b42 "O planeta vai muito bem sem a gente."
b = 42; a0, a1 = F[b]; fbe = WT('bem', b)
E.cam(b, ESP.p(0, 10.5, 0.4), ESP.p(0, 20, 0), ESP.p(-0.8, 12.5, 0.6), ESP.p(0, 20, 0), 30, 30, arc=False)
E.label_cam('VAI BEM', b, 0.3, '#3cff6a', fbe, a1)
E.sfx += [(fbe, 'ding')]

# b43 "A pergunta e outra: a gente vai bem sem ele?"
b = 43; a0, a1 = F[b]; fge = WT('gente', b)
E.S(VT, b, 'think', P(RF, 1.0, -2.0, 0), expr='curioso', face='cam')
E.close(b, P(RF, 1.0, -2.0, 0), d=2.6, side=0.3, l=30)
E.label_cam('?', b, 0.5, '#ffd23a', fge, a1)
E.sfx += [(fge, 'pop')]

# b44 "E se voce fosse o ultimo humano da Terra, o que ia fazer primeiro?"
b = 44; a0, a1 = F[b]; fult = WT('último', b)
E.S(VT, b, 'arms_open', P(RF, 0.0, -2.0, 0), expr='happy', face='cam')
E.cam(b, P(RF, 1.5, -6.2, 1.8), P(RF, 0.0, 1.0, 1.6), P(RF, 1.0, -6.0, 1.7), P(RF, 0, 1.0, 1.6), 22, 22, arc=False)
E.label_cam('O ÚLTIMO HUMANO?', b, 0.22, '#ffd23a', fult, a1)
E.sfx += [(fult, 'pop')]

# =============================================================== LUZ POR CENA
MOOD = {}
for b_ in (0, 1, 2, 3, 11, 12): MOOD[b_] = 'interior' if b_ in (11, 12) else 'day'
for b_ in (4, 5, 8, 37, 38, 42): MOOD[b_] = 'space'
for b_ in (36,): MOOD[b_] = 'space'
for b_ in (9, 10): MOOD[b_] = 'interior'
for b_ in (22, 23, 24): MOOD[b_] = 'explica'
for b_ in (6, 7): MOOD[b_] = 'dusk'
for b_ in (18, 19, 20, 21, 25): MOOD[b_] = 'dusk'
for b_ in (39, 40, 41): MOOD[b_] = 'dusk'
for b_ in range(len(F)): MOOD.setdefault(b_, 'day')
E.finish(argv[0] if argv else 'export', MOOD)

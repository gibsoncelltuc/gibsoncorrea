"""E SE #05 - E Se Voce Nunca Mais Dormisse? (versao longa, ~2:46)   blender -b -P eps/ese_sono.py -- export"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
empty = M.empty
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_sono', 5)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
FAR = -500.0
PI = math.pi

# =============================================================== utilitarios
def grupo(nome, pivot, fn, *a, **k):
    antes = set(bpy.data.objects); fn(*a, **k)
    g = empty(nome, pivot)
    for o in list(bpy.data.objects):
        if o not in antes and o.parent is None and o is not g:
            o.parent = g; o.location = Vector(o.location) - Vector(pivot)
    return g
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

# =============================================================== MODELOS NOVOS
def golfinho(pos, s=1.0, name='golfinho'):
    e = empty(name, pos); x, y, z = pos
    C = toon('golf', '#7f9fb8', shade=0.62, spec=True); B = toon('golfb', '#e8eef2', shade=0.75)
    make('sphere', (x, y, z), (1.1 * s, 0.32 * s, 0.34 * s), mat=C, ol=0.02 * s, parent=e, segs=24)
    make('sphere', (x + 0.05 * s, y, z - 0.12 * s), (0.9 * s, 0.26 * s, 0.2 * s), mat=B, parent=e, segs=20)
    make('cone', (x + 1.2 * s, y, z - 0.04 * s), (0.1 * s, 0.1 * s, 0.28 * s), rot=(0, PI / 2, 0), mat=C, ol=0.012 * s, parent=e, segs=12)
    make('cone', (x - 0.05 * s, y, z + 0.42 * s), (0.22 * s, 0.05 * s, 0.22 * s), rot=(0, -0.5, 0), mat=C, ol=0.012 * s, parent=e, segs=8)
    make('cube', (x - 1.15 * s, y, z + 0.05 * s), (0.08 * s, 0.38 * s, 0.03 * s), mat=C, ol=0.01 * s, parent=e, smooth=False, bevel=0.02 * s)
    for Y in (-1, 1):
        make('sphere', (x + 0.82 * s, y + 0.25 * Y * s, z + 0.08 * s), (0.05 * s,) * 3, mat=toon('golfo', '#1d1418', flat=True), parent=e, segs=8)
        make('cone', (x + 0.3 * s, y + 0.32 * Y * s, z - 0.18 * s), (0.16 * s, 0.04 * s, 0.16 * s), rot=(0.6 * Y, 0.4, 0), mat=C, parent=e, segs=6)
    return e
def rato(pos, s=1.0, name='rato', rz=0.0):
    e = empty(name, pos); x, y, z = pos; C = toon('rato', '#f2f2ee', shade=0.72); R_ = toon('ratop', '#f2a6b8', shade=0.7)
    make('sphere', (x, y, z + 0.09 * s), (0.17 * s, 0.1 * s, 0.09 * s), mat=C, ol=0.008 * s, parent=e, segs=14)
    make('sphere', (x + 0.17 * s, y, z + 0.11 * s), (0.08 * s, 0.065 * s, 0.065 * s), mat=C, ol=0.008 * s, parent=e, segs=12)
    for Y in (-1, 1):
        make('sphere', (x + 0.14 * s, y + 0.06 * Y * s, z + 0.19 * s), (0.04 * s, 0.012 * s, 0.045 * s), mat=R_, ol=0.004 * s, parent=e, segs=10)
        make('sphere', (x + 0.22 * s, y + 0.035 * Y * s, z + 0.13 * s), (0.012 * s,) * 3, mat=toon('ratoo', '#d02040', flat=True), parent=e, segs=6)
    make('cylcap', (x - 0.3 * s, y, z + 0.05 * s), (0.008 * s, 0.008 * s, 0.14 * s), rot=(0, PI / 2 - 0.2, 0), mat=R_, parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e
def pardal(pos, s=1.0, name='pardal', rz=0.0):
    e = empty(name, pos); x, y, z = pos
    C = toon('pard', '#9a6a40', shade=0.65); Bc = toon('pardb', '#e9dcc6', shade=0.75); K = toon('pardk', '#2a2a2a', shade=0.6)
    make('sphere', (x, y, z), (0.16 * s, 0.11 * s, 0.11 * s), mat=C, ol=0.008 * s, parent=e, segs=14)
    make('sphere', (x + 0.03 * s, y, z - 0.03 * s), (0.12 * s, 0.09 * s, 0.07 * s), mat=Bc, parent=e, segs=12)
    make('sphere', (x + 0.14 * s, y, z + 0.08 * s), (0.075 * s,) * 3, mat=C, ol=0.008 * s, parent=e, segs=12)
    make('cone', (x + 0.23 * s, y, z + 0.07 * s), (0.025 * s, 0.025 * s, 0.04 * s), rot=(0, PI / 2, 0), mat=toon('pardbk', '#f2b93b', shade=0.7), parent=e, segs=6)
    for Y in (-1, 1): make('sphere', (x + 0.19 * s, y + 0.05 * Y * s, z + 0.1 * s), (0.014 * s,) * 3, mat=K, parent=e, segs=6)
    make('cube', (x - 0.2 * s, y, z + 0.02 * s), (0.1 * s, 0.04 * s, 0.01 * s), rot=(0, -0.3, 0), mat=K, parent=e, smooth=False)
    for Y in (-1, 1): make('sphere', (x - 0.02 * s, y + 0.1 * Y * s, z + 0.02 * s), (0.12 * s, 0.02 * s, 0.06 * s), mat=toon('parda', '#7a4f2a', shade=0.65), parent=e, segs=10)
    for X in (-1, 1): make('cylcap', (x + 0.03 * X * s, y, z - 0.13 * s), (0.008 * s, 0.008 * s, 0.05 * s), mat=toon('pardpe', '#c98a4a', shade=0.6), parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e
def gaiola(pos, w=0.7, h=0.5, d=0.45, name='gaiola'):
    def _f():
        x, y, z = pos; Mt = toon('grade', '#c9ced6', shade=0.5, spec=True)
        make('cube', (x, y, z + 0.02), (w / 2, d / 2, 0.02), mat=toon('gbase', '#4a5a6a', shade=0.6), ol=0.008, smooth=False)
        make('cube', (x, y, z + h), (w / 2, d / 2, 0.015), mat=Mt, smooth=False)
        for i in range(9):
            for Y in (-1, 1): make('cylcap', (x - w / 2 + i * w / 8, y + Y * d / 2, z + h / 2), (0.008, 0.008, h / 2), mat=Mt, segs=6)
        for i in range(6):
            for X in (-1, 1): make('cylcap', (x + X * w / 2, y - d / 2 + i * d / 5, z + h / 2), (0.008, 0.008, h / 2), mat=Mt, segs=6)
    return grupo(name, pos, _f)
def vela(pos, name='vela'):
    e = empty(name, pos); x, y, z = pos
    make('cylcap', (x, y, z + 0.35), (0.12, 0.12, 0.35), mat=toon('vela', '#f6f1e2', shade=0.8), ol=0.01, parent=e, segs=16)
    make('cylcap', (x, y, z + 0.03), (0.22, 0.22, 0.03), mat=toon('pires', '#c9a24a', shade=0.55, spec=True), ol=0.008, parent=e, segs=18)
    ch = empty(name + '_chama', (x, y, z + 0.74), e)
    make('sphere', (x, y, z + 0.82), (0.06, 0.06, 0.13), mat=toon('chama', '#ffb03a', flat=True, emit=2.6), parent=ch, segs=12)
    make('sphere', (x, y, z + 0.8), (0.03, 0.03, 0.07), mat=toon('chama2', '#fff3c4', flat=True, emit=3.0), parent=ch, segs=10)
    make('sphere', (x, y, z + 0.84), (0.2, 0.2, 0.24), mat=toon('halo', '#ffcf6a', flat=True, emit=1.2, alpha=0.2), parent=ch, segs=12)
    return e, ch
def placa(pos, name='placa'):
    """placa de rua: poste + placa verde; o 'rosto' (olhos, boca, bracos) aparece por cima"""
    e = empty(name, pos); x, y, z = pos; P_ = toon('postep', '#8a8f99', shade=0.6)
    make('cylcap', (x, y, z + 1.3), (0.05, 0.05, 1.3), mat=P_, ol=0.008, parent=e, segs=8)
    make('cube', (x, y - 0.06, z + 2.35), (0.55, 0.03, 0.26), mat=toon('placav', '#2f8f55', shade=0.7), ol=0.012, parent=e, smooth=False, bevel=0.02)
    for k in range(3): make('cube', (x - 0.25 + k * 0.25, y - 0.095, z + 2.28), (0.08, 0.005, 0.025), mat=toon('placal', '#f4f4f4', flat=True), parent=e, smooth=False)
    rosto = empty(name + '_rosto', (x, y - 0.1, z + 2.35), e)
    for X in (-1, 1):
        make('sphere', (x + 0.18 * X, y - 0.1, z + 2.42), (0.08, 0.02, 0.08), mat=toon('olhop', '#ffffff', flat=True), ol=0.006, parent=rosto, segs=10)
        make('sphere', (x + 0.18 * X, y - 0.12, z + 2.42), (0.035, 0.01, 0.035), mat=toon('pupp', '#1d1418', flat=True), parent=rosto, segs=8)
        make('cylcap', (x + 0.75 * X, y - 0.06, z + 2.15), (0.025, 0.025, 0.28), rot=(0, 0.9 * X, 0), mat=P_, parent=rosto, segs=6)
        make('sphere', (x + 0.97 * X, y - 0.06, z + 1.97), (0.06,) * 3, mat=toon('luvap', '#ffffff', shade=0.8), ol=0.006, parent=rosto, segs=8)
    make('torus:0.2', (x, y - 0.1, z + 2.26), (0.1, 0.1, 0.05), rot=(PI / 2, 0, 0), mat=toon('pupp', '#1d1418', flat=True), parent=rosto, segs=12, cut=lambda c: c.y > 0.0)
    return e, rosto
def virus(pos, R=0.18, name='virus'):
    e = empty(name, pos); V = toon('virus', '#6ac24a', shade=0.65)
    make('sphere', pos, (R,) * 3, mat=V, ol=0.01, parent=e, segs=14)
    for k in range(12):
        a = k * 2.4; b_ = math.acos(1 - 2 * (k + 0.5) / 12); d = Vector((math.sin(b_) * math.cos(a), math.sin(b_) * math.sin(a), math.cos(b_)))
        make('sphere', tuple(Vector(pos) + d * R * 1.25), (R * 0.2,) * 3, mat=toon('virus2', '#e2382f', shade=0.7), parent=e, segs=8)
    return e
def medidor(pos, name='medidor'):
    """mostrador do cerebro: arco verde -> vermelho e ponteiro"""
    e = empty(name, pos); x, y, z = pos
    make('cylcap', pos, (1.1, 1.1, 0.05), rot=(PI / 2, 0, 0), mat=toon('medf', '#1f2329', shade=0.6), ol=0.02, parent=e, segs=40, cut=lambda c: c.y < -0.15)
    for i, c in enumerate(('#3cae5a', '#9ac23a', '#f0c75e', '#f08a3a', '#e2382f')):
        a = PI - (i + 0.5) * PI / 5
        make('cube', (x + 0.85 * math.cos(a), y - 0.06, z + 0.85 * math.sin(a)), (0.17, 0.01, 0.07), rot=(0, -a + PI / 2, 0), mat=toon('med%d' % i, c, flat=True, emit=1.3), parent=e, smooth=False)
    pt = empty(name + '_pt', (x, y - 0.08, z), e)
    make('cube', (x, y - 0.08, z + 0.4), (0.03, 0.01, 0.4), mat=toon('medp', '#ffffff', flat=True), parent=pt, smooth=False)
    make('cylcap', (x, y - 0.09, z), (0.07, 0.07, 0.02), rot=(PI / 2, 0, 0), mat=toon('medp', '#ffffff', flat=True), parent=e, segs=12)
    return e, pt
def relogio_parede(pos, name='relogio'):
    e = empty(name, pos); x, y, z = pos
    make('cylcap', pos, (0.32, 0.32, 0.03), rot=(PI / 2, 0, 0), mat=toon('relq', '#fbfaf5', shade=0.85), ol=0.012, parent=e, segs=32)
    make('torus:0.1', pos, (0.33, 0.33, 0.33), rot=(PI / 2, 0, 0), mat=toon('relqb', '#3a3a44', shade=0.6), parent=e, segs=32)
    for k in range(12):
        a = k * PI / 6; make('cube', (x + 0.26 * math.sin(a), y - 0.035, z + 0.26 * math.cos(a)), (0.012, 0.004, 0.03), rot=(0, a, 0), mat=toon('relp', '#1d1418', flat=True), parent=e, smooth=False)
    hh = empty(name + '_h', (x, y - 0.04, z), e); mm = empty(name + '_m', (x, y - 0.045, z), e)
    make('cube', (x, y - 0.04, z + 0.1), (0.015, 0.005, 0.1), mat=toon('relp', '#1d1418', flat=True), parent=hh, smooth=False)
    make('cube', (x, y - 0.045, z + 0.15), (0.01, 0.005, 0.15), mat=toon('relp', '#1d1418', flat=True), parent=mm, smooth=False)
    return e, hh, mm

# =============================================================== CENARIOS
QT = L.set_sala((0, 0), parede='#cfd8ea', chao='#a8744a', janela_noite=True)            # quarto (noite)
QD = L.set_sala((0, 800), parede='#cfd8ea', chao='#a8744a', janela_noite=False, seed=3)  # o mesmo quarto de manha
RN = L.set_rua((400, 0), mood='night', seed=6)                                            # cidade acordada
RD = L.set_rua((400, 400), mood='day', seed=8)                                            # rua de 1964 (placa)
EX = L.set_explica((-400, 0), col='#3a1f4e', line='#6a3f8e')                              # estudio (cerebro)
SF = L.set_sala((0, 400), parede='#e8d9b0', chao='#8a6a4a', janela_noite=False, seed=4)   # casa do Randy, 1964
MR = L.set_mar((-400, 400), mood='day', areia=False, seed=14)                             # mar aberto (golfinhos)
CP = L.set_campo((800, 0), 'day', seed=31, arvores=20, cerca=False)                       # campo (pardais)

def quarto(S_, tv_on=True):
    P3.bed(S_.o.x + 2.3, S_.o.y + 1.9, rz=PI, blanket='#6a4fb0')
    P3.nightstand(S_.o.x + 3.6, S_.o.y + 2.5)
    L.tv(S_.p(-4.85, 1.2, 0.93), 1.3, 0.8, '#7fd0ff' if tv_on else '#2a3a4a', name='tv_%d' % int(S_.o.y), rz=PI / 2)
    make('cube', S_.p(-4.4, 1.2, 0.05), (0.18, 0.12, 0.05), mat=toon('console', '#1f2329', shade=0.6), ol=0.008, smooth=False, bevel=0.02)
    L.sofa(S_.p(-2.3, 1.2, 0), rz=-PI / 2, col='#3c6fb0', name='sofa_%d' % int(S_.o.y))
    make('cylcap', S_.p(-3.3, 0.2, 0.12), (0.26, 0.26, 0.12), mat=toon('tigela', '#e2382f', shade=0.65), ol=0.01, segs=18)
    r = random.Random(int(S_.o.y) + 1)
    for k in range(14): make('sphere', S_.p(-3.3 + r.uniform(-0.18, 0.18), 0.2 + r.uniform(-0.18, 0.18), 0.25 + r.uniform(0, 0.08)), (0.05,) * 3, mat=toon('pipoca', '#fff3c4', shade=0.8), segs=8)
quarto(QT); quarto(QD, tv_on=False)
import decor as D
def enfeite_quarto(S_, seed):   # cenario rico: estante, planta, escrivaninha, posteres, guarda-roupa, tapete, bagunca
    ox, oy = S_.o.x, S_.o.y
    with D.Junta('enf_q%d' % seed):
        D.estante(D.Pl(ox - 0.9, oy + 2.85, 0, 0), w=1.4, h=1.6, seed=seed)
        D.planta(D.Pl(ox - 4.3, oy + 2.6, 0, 0), h=1.5, seed=seed)
        D.escrivaninha(D.Pl(ox + 4.45, oy - 0.6, 0, -PI / 2), moderno=True, seed=seed)
        for k, y in enumerate((-0.6, 0.6)): D.poster(D.Pl(ox + 4.93, oy + y, 0, -PI / 2), zc=1.75, seed=seed + k)
        D.poster(D.Pl(ox + 0.9, oy + 3.18, 0, 0), w=0.5, h=0.7, zc=1.5, seed=seed + 7)
        D.guarda_roupa(D.Pl(ox + 4.6, oy - 2.4, 0, -PI / 2))
        D.bagunca(D.Pl(ox - 0.3, oy + 1.9, 0, 0), seed=seed)
    P3.rug(ox + 1.0, oy + 0.3, 2.4, 1.6, col='#3c6fb0', border='#e8d6a8')
enfeite_quarto(QT, 3); enfeite_quarto(QD, 3)
REL, RELH, RELM = relogio_parede(QT.p(0.3, 3.15, 2.5), 'relogio_qt')
REL2, RELH2, RELM2 = relogio_parede(QD.p(0.3, 3.15, 2.5), 'relogio_qd')
RELH2.rotation_euler[1] = PI            # 6:00
F9a = F[9][0]; F10a = F[10][0]
key(RELH, 'rotation_euler', 1, [(0, 0.0), (F10a - 1, 0.0), (F10a, PI / 2)])      # 0:00 -> 3:00
key(RELM, 'rotation_euler', 1, [(0, 0.0), (F9a, 0.0), (F10a, 2 * PI * 3)])
TRAV = make('sphere', QT.p(2.3, 2.6, 0.72), (0.32, 0.18, 0.1), mat=toon('trav', '#f6f1e2', shade=0.8), ol=0.01, segs=14, name='travesseiro_voa')
# cidade a noite: multidao, luzes, letreiros
C_RN = L.crowd(400 - 12, 400 + 12, 2.6, rows=3, ytier=1.2, s=1.9, seed=31)
L.crowd_anim(C_RN, NF, cheer=[F[6]], clap=[F[7]], seed=2)
for k in range(10):
    make('sphere', RN.p(-12 + k * 2.6, 3.6, 4.6 + (k % 3) * 0.4), (0.22, 0.22, 0.22), mat=toon('lamp%d' % (k % 3), ['#ffd46b', '#ff7fb0', '#7fd0ff'][k % 3], flat=True, emit=2.0), segs=10)
make('cylcap', RN.p(0, 3.6, 4.7), (13, 0.012, 0.012), rot=(0, PI / 2, 0), mat=toon('fio', '#1d1418', flat=True), segs=6)
L.moon(RN.p(8.0, 90.0, 40.0), 3.5, 'lua_rua', glow=True)
# casa do Randy (1964): mesas com cartazes de feira, calendario, cama
for i, (x, c) in enumerate(((-3.4, '#e2382f'), (3.4, '#2f6fd6'))):
    P3.table(SF.o.x + x, SF.o.y + 1.9)
    make('cube', SF.p(x, 2.25, 1.25), (0.55, 0.02, 0.42), mat=toon('cartaz%d' % i, '#fbfaf5', shade=0.85), ol=0.012, smooth=False)
    make('cube', SF.p(x, 2.23, 1.5), (0.45, 0.01, 0.08), mat=toon('cartazt%d' % i, c, flat=True), smooth=False)
    for k in range(3): make('cube', SF.p(x - 0.2 + k * 0.2, 2.23, 1.0 + 0.06 * k), (0.06, 0.01, 0.08 + 0.06 * k), mat=toon('cartazb', '#3a6fb5', flat=True), smooth=False)
CAL = [L.calendar(SF.p(0.4, 3.12, 2.45), '%d' % d, 0.8, name='cal%d' % d) for d in range(1, 12)]
for c in CAL: so(c, [])
CAL64 = L.calendar(SF.p(-0.9, 3.12, 2.45), '1964', 0.8, name='cal64', col='#2f6fd6')
P3.bed(SF.o.x + 1.6, SF.o.y + 1.9, rz=PI, blanket='#3cae5a')
with D.Junta('enf_sf'):   # casa de 1964: escrivaninha com radio, guarda-roupa, planta, bagunca, flamula
    D.escrivaninha(D.Pl(SF.o.x - 4.45, SF.o.y - 0.8, 0, PI / 2), moderno=False, seed=5)
    D.guarda_roupa(D.Pl(SF.o.x + 4.6, SF.o.y - 1.0, 0, -PI / 2))
    D.planta(D.Pl(SF.o.x - 4.5, SF.o.y + 0.7, 0, 0), h=1.5, seed=9)
    D.bagunca(D.Pl(SF.o.x - 2.6, SF.o.y + 0.3, 0, 0), seed=4, moderno=False)
    D.poster(D.Pl(SF.o.x - 4.93, SF.o.y - 0.8, 0, PI / 2), zc=1.7, seed=12)
    D.poster(D.Pl(SF.o.x + 4.93, SF.o.y + 1.2, 0, -PI / 2), zc=1.7, seed=13)
    D.estante(D.Pl(SF.o.x + 2.0, SF.o.y + 2.85, 0, 0), w=1.4, h=1.7, seed=6)
    D.poster(D.Pl(SF.o.x - 2.3, SF.o.y + 2.93, 0, 0), zc=1.8, seed=14)
    D.planta(D.Pl(SF.o.x + 3.4, SF.o.y + 2.5, 0, 0), h=1.2, seed=15)
P3.rug(SF.o.x + 0.0, SF.o.y + 0.6, 2.8, 1.8, col='#b0452f')
# rua de 1964 com a placa que 'vira gente'
PLACA, ROSTO = placa(RD.p(1.4, 2.6, 0.12), 'placa64')
# mar: golfinhos pulando
F36a = F[36][0]; F37b = F[37][1]
GOLF = []
for k, (x, y, s) in enumerate(((-2.0, 6.0, 1.2), (3.0, 9.0, 1.0), (-6.0, 12.0, 1.0))):
    g = golfinho(MR.p(x, y, 0.0), s, 'golf%d' % k); GOLF.append(g)
    x0 = g.location.x; per = 70 + 10 * k; fr = list(range(F36a - 30, F37b + 4, 3))
    key(g, 'location', 0, [(f, x0 + 0.03 * (f - F36a)) for f in fr])
    key(g, 'location', 2, [(f, -0.75 + max(-0.2, 1.7 * math.sin(2 * PI * f / per + k))) for f in fr])
    key(g, 'rotation_euler', 1, [(f, -0.6 * math.cos(2 * PI * f / per + k)) for f in fr])
for k in range(10): fx.splash(F36a + k * 10, MR.p(-2.0 + (k % 3) * 2.5, 6.0 + (k % 2) * 3, 0.0), n=8, speed=2.4, seed=k, size=0.08)
L.birds((MR.o.x, MR.o.y + 10), n=8, R=14, z=9, s=1.6, seed=7, col='#f4f4f4', wing='#3a3a44', speed=0.008)
L.clouds((MR.o.x, MR.o.y), n=7, seed=3)
L.fishing_boat(MR.p(14.0, 40.0, -0.2), s=1.2, rz=0.4, col='#e2382f')
# campo: bando de pardais e um no galho
L.birds((CP.o.x, CP.o.y + 12), n=14, R=12, z=7, s=0.45, seed=11, col='#9a6a40', wing='#7a4f2a', speed=0.02)
L.clouds((CP.o.x, CP.o.y), n=6, seed=5)
P3.tree(CP.o.x + 1.4, CP.o.y + 3.2, h=4.0, seed=3)
make('cylcap', CP.p(0.5, 2.6, 2.3), (0.05, 0.05, 0.9), rot=(0, PI / 2, 0), mat=toon('galho', '#7a5030', shade=0.62, tex='wood'), ol=0.01, segs=8)
PARD = pardal(CP.p(0.0, 2.6, 2.5), 1.3, 'pardal_galho', 0.3)

# =============================================================== ESTUDIO (estacoes)
def ex(x, y, z=0.0): return EX.p(x, y, z)
# A: barra da vida (b2-b4)
marca()
A0 = ex(0, 0, 2.4)
VIDA = []
for i in range(3):
    c = '#6a4fb0' if i == 2 else '#f0c75e'
    o = make('cube', (A0[0] - 1.2 + i * 1.2, A0[1], A0[2]), (0.58, 0.2, 0.32), mat=toon('vida%d' % i, c, shade=0.7), ol=0.02, smooth=False, bevel=0.04, name='vida%d' % i)
    escala(o, [(0, 0.0), (F[2][0] + 4 * i, 0.0), (F[2][0] + 4 * i + 8, 1.0)]); VIDA.append(o)
FVO = WT('volta', 4)
GANHA = make('cube', (A0[0] + 1.2, A0[1] - 0.05, A0[2]), (0.6, 0.21, 0.33), mat=toon('vidaganha', '#ffd23a', shade=0.75, emit=1.3), ol=0.02, smooth=False, bevel=0.04, name='vida_ganha')
so(GANHA, [(FVO, F[4][1])])
estacao('est_A', [(F[2][0], F[4][1])])
# B: cerebro + medidor (b12-b16)
marca()
CB = ex(0, 12, 2.9)
CER = L.brain(CB, 0.9, 'cerebro_b')
MED, MEDP = medidor(ex(0, 11.2, 1.05), 'medidor')
F13 = WT('dezessete', 13); F14 = WT('vinte', 14)
key(MEDP, 'rotation_euler', 1, [(0, -1.25), (F13, -1.25), (F13 + 16, 0.35), (F14, 0.35), (F14 + 16, 1.2)])
APAGA = make('sphere', CB, (0.98, 0.68, 0.72), mat=toon('apaga', '#0a0612', shade=1.0, flat=True, alpha=0.7), segs=24, name='apaga')
FMS = WT('microssonos', 15)
pr = [(0, 0.0)]
for on, off in ((FMS + 4, FMS + 12), (FMS + 24, FMS + 30)):
    pr += [(on - 1, 0.0), (on, 1.0), (off, 1.0), (off + 1, 0.0)]
escala(APAGA, pr)
estacao('est_B', [(F[12][0], F[15][1])])
# C: faxina do cerebro (b25-b30)
marca()
CC = ex(0, -12, 2.9)
CER2 = L.brain(CC, 0.9, 'cerebro_c')
FLU = make('sphere', CC, (1.06, 0.74, 0.78), mat=toon('liquor', '#5fb6ff', shade=0.9, alpha=0.32, flat=True), segs=28, name='liquor')
F28a, F28b = F[28]; FLAV = WT('lava', 28); F29a, F29b = F[29]
escala(FLU, [(0, 0.0), (FLAV - 1, 0.0), (FLAV + 6, 1.0), (F28b, 1.0), (F28b + 1, 0.0)])
key(FLU, 'rotation_euler', 2, [(FLAV, 0.0), (F28b, 1.2)])
rl = random.Random(5)
for k in range(16):
    a = rl.uniform(0, 6.28); r0 = rl.uniform(0.25, 0.6)
    o = make('cube', (CC[0] + r0 * math.cos(a), CC[1] - 0.5, CC[2] + r0 * 0.7 * math.sin(a)), (0.06, 0.06, 0.06), rot=(rl.uniform(0, 3), rl.uniform(0, 3), 0), mat=toon('lixo', '#8a6a3a', shade=0.6), ol=0.005, smooth=False, name='lixo%d' % k)
    x0, y0, z0 = o.location
    key(o, 'location', 0, [(0, x0), (FLAV + 4, x0), (FLAV + 34, x0 + 2.6 * math.cos(a)), (F29a, x0)])
    key(o, 'location', 2, [(0, z0), (FLAV + 4, z0), (FLAV + 34, z0 + 2.0 * math.sin(a)), (F29a, z0)])
    escala(o, [(0, 0.0), (F28a - 1, 0.0), (F28a, 1.0), (FLAV + 30, 1.0), (FLAV + 36, 0.0), (F29a, 0.0), (F29a + 6 + k * 3, 1.0), (F29b, 2.2), (F29b + 1, 0.0)])
F30a, F30b = F[30]; FMEM = WT('memórias', 30)
for k in range(8):
    a = k * PI / 4
    o = make('cube', (CC[0] + 2.4 * math.cos(a), CC[1] - 0.3, CC[2] + 1.6 * math.sin(a)), (0.16, 0.01, 0.11), mat=toon('memo%d' % (k % 3), ['#ffd23a', '#7fe0ff', '#ff7fb0'][k % 3], shade=0.9, emit=1.6, flat=True), ol=0.006, smooth=False, name='memo%d' % k)
    x0, y0, z0 = o.location
    key(o, 'location', 0, [(0, x0), (F30a + 4 * k, x0), (F30a + 4 * k + 30, CC[0] + 0.3 * math.cos(a))])
    key(o, 'location', 2, [(0, z0), (F30a + 4 * k, z0), (F30a + 4 * k + 30, CC[2] + 0.25 * math.sin(a))])
    escala(o, [(0, 0.0), (F30a - 1, 0.0), (F30a, 1.0), (F30a + 4 * k + 32, 1.0), (F30a + 4 * k + 36, 0.0)])
estacao('est_C', [(F[25][0], F[30][1])])
# D: laboratorio dos ratos (b32)
marca()
D0 = ex(12, 0, 0.0)
P3.table(D0[0], D0[1] + 0.6, w=2.4, d=1.0)
gaiola((D0[0] - 0.6, D0[1] + 0.6, 0.78), name='gaiola1'); gaiola((D0[0] + 0.6, D0[1] + 0.6, 0.78), name='gaiola2')
RT1 = rato((D0[0] - 0.6, D0[1] + 0.6, 0.82), 1.0, 'rato1', 0.4); RT2 = rato((D0[0] + 0.6, D0[1] + 0.6, 0.82), 1.0, 'rato2', 2.8)
for k, (rr_, r0) in enumerate(((RT1, 0.4), (RT2, 2.8))):
    key(rr_, 'rotation_euler', 2, [(f, r0 + 0.5 * math.sin(f * 0.08 + k)) for f in range(F[32][0], F[32][1] + 1, 4)])
estacao('est_D', [F[32]])
# E: vela (b33-b34)
marca()
VE, CHAMA = vela(ex(-12, 0, 0.0), 'vela')
make('cylcap', ex(-12, 0, 0.0), (1.2, 1.2, 0.02), mat=toon('mesav', '#2a1a3a', shade=0.7), segs=32)
FNS = WT('sobrevive', 34)
key(CHAMA, 'scale', 0, [(0, 1.0), (FNS, 1.0), (FNS + 10, 0.0)])
key(CHAMA, 'scale', 1, [(0, 1.0), (FNS, 1.0), (FNS + 10, 0.0)])
key(CHAMA, 'scale', 2, [(f, 1.0 + 0.12 * math.sin(f * 0.7)) for f in range(F[33][0], FNS, 2)] + [(FNS + 10, 0.0)])
for k in range(3): fx.puff(FNS + 8 + k * 6, ex(-12, 0, 0.85), n=1, size=0.08, spread=0.05, up=0.6, life=30, seed=k)
estacao('est_E', [(F[33][0], F[34][1])])
# F: laboratorio militar: pardal na gaiola (b40)
marca()
G0 = ex(12, 12, 0.0)
P3.table(G0[0], G0[1] + 0.6, w=1.8, d=1.0)
gaiola((G0[0], G0[1] + 0.6, 0.78), 0.6, 0.6, 0.5, 'gaiola_p')
make('cylcap', (G0[0], G0[1] + 0.6, 1.0), (0.012, 0.012, 0.25), rot=(PI / 2, 0, 0), mat=toon('poleiro', '#7a5030', shade=0.6), segs=6)
pardal((G0[0], G0[1] + 0.6, 1.14), 1.0, 'pardal_lab', 0.3)
FSO = WT('soldados', 40)
BAL = empty('balao', (G0[0] + 1.6, G0[1] + 0.2, 3.3))
make('sphere', (G0[0] + 1.6, G0[1] + 0.2, 3.3), (0.75, 0.08, 0.5), mat=toon('balao', '#ffffff', shade=0.9), ol=0.015, parent=BAL, segs=20)
for k in range(3): make('sphere', (G0[0] + 1.25 - 0.18 * k, G0[1] + 0.2, 2.65 - 0.17 * k), (0.07 - 0.015 * k,) * 3, mat=toon('balao', '#ffffff', shade=0.9), ol=0.008, parent=BAL, segs=10)
make('sphere', (G0[0] + 1.6, G0[1] + 0.1, 3.47), (0.14, 0.03, 0.1), mat=toon('capsold', '#4a5a3a', shade=0.6), ol=0.006, parent=BAL, segs=12)
make('sphere', (G0[0] + 1.6, G0[1] + 0.12, 3.33), (0.08, 0.02, 0.09), mat=toon('rostosold', '#f0c9a0', shade=0.7), ol=0.006, parent=BAL, segs=10)
make('cylcap', (G0[0] + 1.6, G0[1] + 0.12, 3.12), (0.09, 0.02, 0.13), mat=toon('capsold', '#4a5a3a', shade=0.6), ol=0.006, parent=BAL, segs=8)
so(BAL, [(FSO - 2, F[40][1])])
estacao('est_F', [F[40]])

# =============================================================== ELENCO
VT = E.hero(); AM = E.person('amiga', 'AM'); RA = E.person('rafa', 'RA'); P1 = E.person('prof', 'P1'); P2 = E.person('povo2', 'P2')
PHN = E.hand_prop(VT, 'phone', 'R', col='#2a2f3a')
TOUCA = E.hat(VT, 'touca', '#9b7cf0', '#ffffff')
E.hat(P2, 'capacete', '#4a5a3a')
E.hand_prop(P1, 'paper', 'L')
so(PHN, [F[44]])
so(TOUCA, [(F[42][0], F[43][1])])
SOFA1 = QT.p(-2.3, 0.7, 0); SOFA2 = QT.p(-2.3, 1.7, 0); TVP = QT.p(-4.85, 1.2, 1.0)

# =============================================================== CENAS
# b0 "Hoje a' noite, voce toma uma decisao: nunca mais vai dormir."  joga o travesseiro longe
b = 0; a0, a1 = F[b]; fnu = WT('nunca', b)
E.S(VT, b, 'throw', QT.p(1.2, 0.6, 0), expr=[(0, 'determined'), (fnu - a0, 'grin')], face='cam', off=-15, rel=fnu - a0 + 4)
E.cam(b, QT.p(0.6, -4.4, 1.5), QT.p(1.0, 1.0, 1.5), QT.p(0.4, -3.8, 1.45), QT.p(1.0, 1.0, 1.5), 24, 24)
x0, y0, z0 = TRAV.location
key(TRAV, 'location', 0, [(0, x0), (fnu + 4, x0), (fnu + 22, x0 - 5.5)])
key(TRAV, 'location', 1, [(0, y0), (fnu + 4, y0), (fnu + 22, y0 - 2.2)])
key(TRAV, 'location', 2, [(0, z0), (fnu + 4, z0), (fnu + 12, 2.2), (fnu + 22, 0.2)])
key(TRAV, 'rotation_euler', 1, [(fnu + 4, 0.0), (fnu + 22, 4.0)])
lab('NUNCA MAIS', QT.p(0.9, 0.8, 2.6), 0.32, '#ffd23a', fnu, a1)
E.sfx += [(fnu, 'pop'), (fnu + 4, 'whoosh_mid'), (fnu + 22, 'impact_soft')]; E.events.append(fnu)

# b1 "Parece um superpoder."
b = 1; a0, a1 = F[b]; fsu = WT('superpoder', b)
E.S(VT, b, 'arms_open', QT.p(1.2, 0.6, 0), expr='proud', face='cam')
E.close(b, QT.p(1.2, 0.6, 0), d=2.4, side=-0.3, l=30)
E.label_cam('SUPERPODER', b, 0.24, '#7fe0ff', fsu, a1)
for k in range(6): fx.sparks(fsu + k * 3, QT.p(1.2 + 0.3 * math.cos(k), 0.7, 1.5 + 0.2 * k), n=6, speed=1.2, seed=k, up=0.8)
E.sfx += [(fsu, 'chaching')]

# b2 "A gente passa um terco da vida dormindo."  barra da vida
b = 2; a0, a1 = F[b]; fte = WT('terço', b)
E.cam(b, (A0[0], A0[1] - 6.0, A0[2] + 0.2), A0, (A0[0], A0[1] - 5.5, A0[2] + 0.2), A0, 26, 26, arc=False)
lab('VIDA', (A0[0] - 0.3, A0[1] - 0.3, A0[2] + 0.75), 0.24, '#ffd23a', a0 + 6, F[3][1])
lab('1/3 DORMINDO', (A0[0] + 0.3, A0[1] - 0.3, A0[2] - 0.75), 0.17, '#c8b4ff', fte, F[3][1])
E.sfx += [(fte, 'pop')]

# b3 "Numa vida inteira, sao uns vinte e cinco anos de olhos fechados."
b = 3; a0, a1 = F[b]; f25 = WT('vinte', b)
E.cam(b, (A0[0] + 0.5, A0[1] - 5.4, A0[2] + 0.1), (A0[0] + 0.6, A0[1], A0[2]), (A0[0] + 0.6, A0[1] - 5.0, A0[2] + 0.1), (A0[0] + 0.7, A0[1], A0[2]), 26, 26, arc=False)
lab('25 ANOS', (A0[0] + 0.7, A0[1] - 0.3, A0[2] + 0.75), 0.26, '#ffffff', f25, a1)
E.sfx += [(f25, 'chaching')]

# b4 "Imagina ganhar esses anos de volta."
b = 4; a0, a1 = F[b]
E.cam(b, (A0[0], A0[1] - 6.0, A0[2] + 0.2), A0, (A0[0], A0[1] - 5.6, A0[2] + 0.2), A0, 26, 26, arc=False)
lab('+25 ANOS!', (A0[0], A0[1] - 0.3, A0[2] + 0.85), 0.3, '#ffd23a', FVO, a1)
E.sfx += [(FVO, 'chaching')]; E.events.append(FVO)

# b5 "Dava para aprender tres linguas, ver todas as series e ainda zerar todos os jogos."  sofa + TV
b = 5; a0, a1 = F[b]; fl = WT('línguas', b); fse = WT('séries', b); fjo = WT('jogos', b)
E.S(VT, b, 'sit', SOFA1, expr='happy', face=TVP)
E.cam(b, QT.p(-1.0, -1.6, 1.5), QT.p(-3.5, 1.0, 1.1), QT.p(-1.1, -1.3, 1.5), QT.p(-3.6, 1.0, 1.15), 26, 26, arc=False)
for i, w in enumerate(('OLÁ', 'HELLO', 'HOLA')):
    lab(w, QT.p(-4.6 + i * 0.25, 1.2 - 0.35 + i * 0.35, 1.75 + (i % 2) * 0.22), 0.16, ['#ffd23a', '#7fd0ff', '#ff7fb0'][i], fl - 6 + i * 5, fse - 2)
lab('SÉRIES', QT.p(-4.5, 1.2, 1.85), 0.18, '#ffffff', fse, fjo - 2)
lab('100%', QT.p(-4.5, 1.2, 1.85), 0.2, '#3cff6a', fjo, a1)
E.sfx += [(fl, 'pop'), (fse, 'pop'), (fjo, 'ding')]

# b6 "As cidades nunca apagariam as luzes."  cidade de noite cheia de gente
b = 6; a0, a1 = F[b]
E.cam(b, RN.p(-1.0, -6.3, 1.0), RN.p(0, 2.0, 2.3), RN.p(0.6, -6.0, 1.1), RN.p(0, 2.0, 2.4), 21, 21)
E.sfx += [(a0 + 4, 'ooh')]

# b7 "Padarias, escolas e parques abertos a madrugada inteira."
b = 7; a0, a1 = F[b]
E.cam(b, RN.p(0.0, -6.0, 2.0), RN.p(0.0, 6.0, 4.0), RN.p(0.0, -6.8, 2.2), RN.p(0.0, 6.0, 4.2), 21, 21, arc=False)
for k, (w, txt, z) in enumerate((('padarias', 'PADARIA', 6.4), ('escolas', 'ESCOLA', 5.7), ('parques', 'PARQUE', 5.0))):
    lab(txt, RN.p(0.0, 6.2, z), 0.45, ['#ffd23a', '#7fd0ff', '#3cff6a'][k], WT(w, b), a1)
    E.sfx.append((WT(w, b), 'pop'))
lab('ABERTO 24 H', RN.p(0.0, 6.2, 4.2), 0.4, '#ffffff', WT('madrugada', b), a1)

# b8 "Entao voce e a Bia combinam: a primeira noite em claro comeca agora."
b = 8; a0, a1 = F[b]; fbi = WT('bia', b); fag = WT('agora', b)
E.S(VT, b, 'talk', QT.p(-0.6, -0.2, 0), expr='grin', face=AM)
E.S(AM, b, 'listen', QT.p(0.6, 0.0, 0), expr='happy', face=VT, f1=fag - 6)
E.S(AM, b, 'cheer', QT.p(0.6, 0.0, 0), expr='laugh', face=VT, f0=fag - 6)
E.cam(b, QT.p(0.1, -2.9, 1.45), QT.p(0.0, 0.0, 1.3), QT.p(0.0, -2.5, 1.45), QT.p(0.0, 0.0, 1.3), 28, 28, arc=False)
lab('BIA', QT.p(0.6, 0.2, 2.25), 0.22, '#ffffff', fbi, fag)
lab('NOITE EM CLARO', QT.p(0.0, 0.2, 2.35), 0.22, '#ffd23a', fag, a1)
E.sfx += [(fag, 'whip')]

# b9 "Meia-noite. Tudo tranquilo. Videogame, pipoca e muita conversa."  no sofa, de frente
b = 9; a0, a1 = F[b]; fvi = WT('videogame', b); fpi = WT('pipoca', b)
E.S(VT, b, 'sit', SOFA1, expr='happy', face=TVP)
E.S(AM, b, 'sit', SOFA2, expr='laugh', face=VT)
E.cam(b, QT.p(-3.9, -0.3, 1.5), QT.p(-2.3, 1.2, 1.1), QT.p(-3.8, -0.1, 1.45), QT.p(-2.3, 1.2, 1.1), 26, 26, arc=False)
E.label_cam('00:00', b, 0.26, '#7fd0ff', a0 + 2, a1, dist=1.3, up=0.7)
E.sfx += [(a0 + 2, 'ding'), (fvi, 'pop'), (fpi, 'pop')]

# b10 "Tres da manha. As piadas comecam a ficar estranhamente engracadas."
b = 10; a0, a1 = F[b]; fpia = WT('piadas', b)
E.S(VT, b, 'sit', SOFA1, expr='laugh', face=AM)
E.S(AM, b, 'sit', SOFA2, expr='laugh', face=VT)
E.cam(b, QT.p(-3.75, -0.15, 1.4), QT.p(-2.3, 1.2, 1.15), QT.p(-3.65, -0.05, 1.4), QT.p(-2.3, 1.2, 1.15), 28, 28, arc=False)
E.label_cam('03:00', b, 0.22, '#7fd0ff', a0 + 2, a1, dist=1.0, up=0.72)
E.label_cam('HAHAHA', b, 0.17, '#ffd23a', fpia, a1, dist=1.0, up=0.55)
E.sfx += [(a0 + 2, 'ding'), (fpia + 4, 'laugh')]

# b11 "Seis da manha. O sol nasce, e os olhos ardem."  quarto de manha
b = 11; a0, a1 = F[b]; far = WT('ardem', b)
E.S(VT, b, 'facepalm', QD.p(-0.6, 0.0, 0), expr='pain', face='cam', off=10)
E.S(AM, b, 'sleep_stand', QD.p(0.7, 0.3, 0), expr='sleep', face='cam')
E.cam(b, QD.p(0.2, -3.6, 1.5), QD.p(0.0, 0.5, 1.5), QD.p(0.1, -3.1, 1.45), QD.p(0.0, 0.5, 1.5), 26, 26)
lab('06:00', QD.p(0.0, 0.8, 2.45), 0.3, '#ffd23a', a0 + 2, a1)
E.sfx += [(a0 + 2, 'ding'), (far, 'swish')]

# b12 "Agora um dado real assusta."  o cerebro e o medidor
b = 12; a0, a1 = F[b]
E.cam(b, (CB[0], CB[1] - 7.4, 2.2), (CB[0], CB[1], 2.1), (CB[0], CB[1] - 6.9, 2.2), (CB[0], CB[1], 2.1), 26, 26, arc=False)
lab('DADO REAL', (CB[0], CB[1] - 0.6, 4.2), 0.3, '#ffd23a', a0 + 3, a1)
E.sfx += [(a0 + 3, 'boom_reveal')]

# b13 "Depois de dezessete horas acordado, o cerebro funciona parecido com o de alguem que bebeu."
b = 13; a0, a1 = F[b]; fbe = WT('bebeu', b)
E.cam(b, (CB[0], CB[1] - 7.4, 2.2), (CB[0], CB[1], 2.1), (CB[0], CB[1] - 7.0, 2.2), (CB[0], CB[1], 2.1), 26, 26, arc=False)
lab('17 HORAS', (CB[0], CB[1] - 0.6, 4.2), 0.3, '#ffffff', F13, a1)
lab('= QUEM BEBEU', (CB[0], CB[1] - 0.9, 0.3), 0.2, '#f08a3a', fbe, a1)
E.sfx += [(F13, 'pop'), (fbe, 'swish')]

# b14 "Com vinte e quatro horas, fica pior ainda."
b = 14; a0, a1 = F[b]
E.cam(b, (CB[0], CB[1] - 7.0, 1.9), (CB[0], CB[1], 1.9), (CB[0], CB[1] - 6.6, 1.9), (CB[0], CB[1], 1.9), 26, 26, arc=False)
lab('24 HORAS', (CB[0], CB[1] - 0.6, 4.2), 0.3, '#e2382f', F14, a1)
E.shake.append((F14 + 14, 8, 0.03))
E.sfx += [(F14, 'impact_soft')]

# b15 "E ai' comeca uma coisa esquisita: os microssonos."  o cerebro 'apaga' por instantes
b = 15; a0, a1 = F[b]
E.cam(b, (CB[0] + 0.4, CB[1] - 5.6, 3.0), CB, (CB[0] + 0.2, CB[1] - 5.1, 3.0), CB, 26, 26, arc=False)
lab('MICROSSONO', (CB[0], CB[1] - 0.8, 4.05), 0.28, '#c8b4ff', FMS, a1)
E.sfx += [(FMS, 'whoosh_low'), (FMS + 4, 'swish')]

# b16 "O cerebro desliga sozinho por alguns segundos, mesmo de olhos abertos."  o heroi 'apaga' em pe
b = 16; a0, a1 = F[b]; fseg = WT('segundos', b)
E.S(VT, b, 'sleep_stand', QD.p(-0.3, 0.0, 0), expr=[(0, 'shocked'), (10, 'sleep'), (34, 'shocked'), (46, 'sleep'), (72, 'shocked')], face='cam', off=6)
E.close(b, QD.p(-0.3, 0.0, 0), d=2.3, side=0.3, l=32)
E.label_cam('ALGUNS SEGUNDOS', b, 0.2, '#c8b4ff', fseg, a1)
E.sfx += [(fseg, 'swish')]

# b17 "Voce nem percebe que dormiu."
b = 17; a0, a1 = F[b]
E.S(VT, b, 'shocked', QD.p(-0.3, 0.0, 0), expr='shocked', face='cam', off=6)
E.S(AM, b, 'laugh_point', QD.p(0.9, 0.3, 0), expr='laugh', face=VT)
E.two(b, QD.p(-0.3, 0.0, 0), QD.p(0.9, 0.3, 0), d=3.0, h=1.3, side=-0.2, l=28)
lab('?!', QD.p(-0.3, 0.2, 2.3), 0.3, '#ffd23a', a0 + 3, a1)
E.sfx += [(a0 + 2, 'whip'), (a0 + 8, 'laugh')]

# b18 "Mas alguem ja' foi muito mais longe do que uma noite."  a casa de 1964
b = 18; a0, a1 = F[b]
so(CAL64, [(a0, F[19][1])])
E.cam(b, SF.p(0.9, -3.9, 1.7), SF.p(0.4, 2.5, 1.7), SF.p(0.7, -3.3, 1.75), SF.p(0.2, 2.5, 1.9), 20, 20, arc=False)
lab('ALGUÉM?', SF.p(-0.9, 2.9, 3.35), 0.26, '#ffffff', a0 + 4, a1)
E.sfx += [(a0 + 4, 'whoosh_mid')]

# b19 "Em 1964, um estudante americano chamado Randy Gardner topou um desafio de feira de ciencias."
b = 19; a0, a1 = F[b]; fra = WT('randy', b); ffe = WT('feira', b)
E.S(RA, b, 'present', SF.p(-0.9, 0.6, 0), expr='proud', face='cam', off=-10)
E.S(P1, b, 'listen', SF.p(1.0, 0.9, 0), expr='happy', face=RA)
E.two(b, SF.p(-0.9, 0.6, 0), SF.p(1.0, 0.9, 0), d=4.0, h=1.5, side=0.2, l=26)
lab('1964', SF.p(-0.9, 2.9, 3.35), 0.3, '#2f6fd6', a0 + 4, a1)
lab('RANDY GARDNER', SF.p(-0.9, 0.9, 2.3), 0.16, '#ffffff', fra, a1)
lab('FEIRA DE CIÊNCIAS', SF.p(0.2, 1.0, 2.62), 0.15, '#ffd23a', ffe, a1)
E.sfx += [(fra, 'pop'), (ffe, 'pop')]

# b20 "Ele ficou onze dias seguidos sem dormir."  o calendario vira de 1 a 11
b = 20; a0, a1 = F[b]; fon = WT('onze', b)
step = max(3, (a1 - a0 - 10) // 11)
for d_, c in enumerate(CAL):
    t0 = a0 + d_ * step; t1 = a0 + (d_ + 1) * step if d_ < 10 else a1
    so(c, [(t0, t1 - 1)])
E.S(RA, b, 'cheer', SF.p(0.0, 1.2, 0), expr='grin', face='cam')
E.cam(b, SF.p(0.3, -3.2, 1.8), SF.p(0.3, 2.6, 2.0), SF.p(0.3, -2.8, 1.85), SF.p(0.3, 2.8, 2.2), 26, 26, arc=False)
lab('11 DIAS', SF.p(0.4, 2.9, 3.4), 0.3, '#e2382f', fon, a1)
E.sfx += [(a0 + d * step, 'clink') for d in range(0, 11, 2)] + [(fon, 'chaching')]

# b21 "No comeco, tudo bem."
b = 21; a0, a1 = F[b]
E.S(RA, b, 'arms_open', SF.p(0.0, 1.2, 0), expr='happy', face='cam')
E.close(b, SF.p(0.0, 1.2, 0), d=2.3, side=-0.3, l=30)
E.label_cam('TUDO BEM', b, 0.2, '#3cff6a', a0 + 2, a1)

# b22 "Depois, ele ficou irritado, esquecia palavras e embolava a fala."
b = 22; a0, a1 = F[b]; fir = WT('irritado', b); fes = WT('esquecia', b); fem = WT('embolava', b)
E.S(RA, b, 'talk', SF.p(-0.2, 1.2, 0), expr=[(0, 'angry'), (fes - a0, 'worried'), (fem - a0, 'pain')], face=P1)
E.S(P1, b, 'think', SF.p(1.2, 0.9, 0), expr='worried', face=RA)
E.two(b, SF.p(-0.2, 1.2, 0), SF.p(1.2, 0.9, 0), d=3.2, h=1.35, side=-0.2, l=28)
lab('GRRR', SF.p(-0.2, 1.4, 2.35), 0.2, '#e2382f', fir, fes)
lab('...?', SF.p(-0.2, 1.4, 2.35), 0.24, '#ffffff', fes, fem)
lab('BLA#@*?', SF.p(-0.2, 1.4, 2.35), 0.2, '#ffd23a', fem, a1)
E.sfx += [(fir, 'pop'), (fes, 'pop'), (fem, 'whip')]

# b23 "Teve uma hora em que ele achou que uma placa de rua era uma pessoa."
b = 23; a0, a1 = F[b]; fpe = WT('pessoa', b)
so(ROSTO, [(fpe, a1)])
E.S(RA, b, 'idle', RD.p(-0.5, 1.6, 0.12), expr='curioso', face=RD.p(1.4, 2.6, 1.5), f1=fpe - 2)
E.S(RA, b, 'wave', RD.p(-0.5, 1.6, 0.12), expr='happy', face=RD.p(1.4, 2.6, 1.5), f0=fpe - 2)
E.cam(b, RD.p(0.2, -2.8, 1.6), RD.p(0.5, 2.0, 1.9), RD.p(0.3, -2.4, 1.6), RD.p(0.6, 2.2, 2.0), 26, 26, arc=False)
lab('OI!', RD.p(-0.5, 1.8, 2.35), 0.2, '#ffffff', fpe + 4, a1)
E.sfx += [(fpe, 'pop'), (fpe + 6, 'laugh')]

# b24 "Quando o desafio acabou, ele dormiu catorze horas seguidas."
b = 24; a0, a1 = F[b]; fca = WT('catorze', b)
E.S(RA, b, 'lie_back', SF.p(1.6, 0.5, 0.45), expr='sleep')
E.cam(b, SF.p(0.2, -1.8, 2.2), SF.p(1.6, 1.3, 0.8), SF.p(0.5, -1.4, 2.0), SF.p(1.6, 1.3, 0.8), 26, 26, arc=False)
lab('14 HORAS', SF.p(1.6, 1.6, 2.0), 0.24, '#7fd0ff', fca, a1)
for k in range(3): lab('Z', SF.p(1.9 + 0.25 * k, 1.3, 1.2 + 0.3 * k), 0.12 + 0.04 * k, '#c8b4ff', a0 + 6 + k * 8, a1)
E.sfx += [(fca, 'ding')]

# b25 "Mas por que o corpo cobra tao caro?"
b = 25; a0, a1 = F[b]
E.cam(b, (CC[0], CC[1] - 6.6, 2.6), CC, (CC[0], CC[1] - 6.1, 2.7), CC, 26, 26, arc=False)
lab('?', (CC[0], CC[1] - 0.6, 4.15), 0.5, '#ffd23a', a0 + 3, a1)
E.sfx += [(a0 + 3, 'pop')]

# b26 "Porque dormir nao e' desligar."
b = 26; a0, a1 = F[b]; fdes = WT('desligar', b)
E.cam(b, (CC[0] + 0.3, CC[1] - 6.0, 2.8), CC, (CC[0] + 0.1, CC[1] - 5.6, 2.8), CC, 26, 26, arc=False)
lab('NÃO É DESLIGAR', (CC[0], CC[1] - 0.7, 4.1), 0.22, '#ffffff', fdes, a1)
for k in range(8): fx.sparks(a0 + k * 4, (CC[0] + 0.6 * math.cos(k), CC[1] - 0.55, CC[2] + 0.4 * math.sin(k)), n=4, speed=0.9, seed=k, up=0.3)
E.sfx += [(fdes, 'ding')]

# b27 "E' hora da faxina."
b = 27; a0, a1 = F[b]; ffa = WT('faxina', b)
E.cam(b, (CC[0], CC[1] - 5.6, 2.9), CC, (CC[0], CC[1] - 5.2, 2.9), CC, 26, 26, arc=False)
lab('FAXINA', (CC[0], CC[1] - 0.7, 4.05), 0.32, '#7fe0ff', ffa, a1)
E.sfx += [(ffa, 'whip')]

# b28 "Enquanto voce dorme, um liquido lava o cerebro e leva embora o lixo que sobrou do dia."
b = 28; a0, a1 = F[b]; flx = WT('lixo', b)
E.cam(b, (CC[0] + 0.4, CC[1] - 7.4, 2.9), CC, (CC[0] + 0.2, CC[1] - 7.0, 2.9), CC, 26, 26, arc=False)
lab('LÍQUIDO', (CC[0], CC[1] - 0.8, 4.15), 0.26, '#5fb6ff', FLAV, a1)
lab('LIXO', (CC[0] + 1.3, CC[1] - 0.6, 1.6), 0.2, '#c9a25a', flx, a1)
E.sfx += [(FLAV, 'splash'), (flx, 'swish')]

# b29 "Sem sono, esse lixo vai se acumulando."
b = 29; a0, a1 = F[b]; fac = WT('acumulando', b)
E.cam(b, (CC[0], CC[1] - 6.2, 2.8), CC, (CC[0], CC[1] - 5.8, 2.8), CC, 26, 26, arc=False)
lab('ACUMULA', (CC[0], CC[1] - 0.8, 4.15), 0.28, '#c9a25a', fac, a1)
E.sfx += [(a0 + 6, 'pop'), (fac, 'impact_soft')]

# b30 "E tem mais: dormindo, o cerebro organiza o que voce aprendeu e guarda as memorias."
b = 30; a0, a1 = F[b]
E.cam(b, (CC[0], CC[1] - 8.4, 2.9), CC, (CC[0], CC[1] - 7.8, 2.9), CC, 26, 26, arc=False)
lab('MEMÓRIAS', (CC[0], CC[1] - 0.8, 4.4), 0.3, '#ffd23a', FMEM, a1)
E.sfx += [(F30a + 4, 'whoosh_mid'), (FMEM, 'ding')]

# b31 "Quem dorme menos de seis horas pega resfriado com muito mais facilidade."  virus cercando o heroi
b = 31; a0, a1 = F[b]; fre = WT('resfriado', b)
E.S(VT, b, 'scared', QD.p(0.0, 0.2, 0), expr='worried', face='cam', off=6)
for k in range(7):
    a = k * 2 * PI / 7; v = virus(QD.p(1.0 * math.cos(a), 0.2 + 0.4 * math.sin(a), 1.4 + 0.5 * math.sin(a * 2)), 0.13, 'virus%d' % k)
    so(v, [(fre - 4 + k * 2, a1)])
    key(v, 'location', 2, [(f, v.location.z + 0.08 * math.sin(f * 0.2 + k)) for f in range(a0, a1 + 1, 3)])
E.cam(b, QD.p(0.3, -3.6, 1.5), QD.p(0.0, 0.3, 1.45), QD.p(0.2, -3.2, 1.5), QD.p(0.0, 0.3, 1.45), 26, 26)
lab('MENOS DE 6 H', QD.p(0.0, 0.6, 2.5), 0.22, '#ffd23a', a0 + 4, a1)
E.sfx += [(fre, 'pop'), (fre + 8, 'whip')]

# b32 "Em laboratorio, ratos impedidos de dormir morreram em poucas semanas."
b = 32; a0, a1 = F[b]; fla = WT('laboratório', b); fse32 = WT('semanas', b)
E.cam(b, (D0[0] + 0.4, D0[1] - 4.2, 1.9), (D0[0], D0[1] + 0.6, 1.1), (D0[0] + 0.2, D0[1] - 3.8, 1.8), (D0[0], D0[1] + 0.6, 1.1), 26, 26, arc=False)
lab('LABORATÓRIO', (D0[0], D0[1] + 0.3, 2.0), 0.22, '#ffffff', fla, a1)
lab('POUCAS SEMANAS', (D0[0], D0[1] + 0.3, 1.72), 0.16, '#e2382f', fse32, a1)
E.sfx += [(fla, 'pop'), (fse32, 'impact_soft')]

# b33 "E existe uma doenca rarissima em que a pessoa perde a capacidade de dormir."  uma vela
b = 33; a0, a1 = F[b]; fra33 = WT('raríssima', b)
VC = ex(-12, 0, 0.6)
E.cam(b, (VC[0], VC[1] - 3.2, 1.2), VC, (VC[0], VC[1] - 2.8, 1.1), VC, 28, 28, arc=False)
lab('DOENÇA RARÍSSIMA', (VC[0], VC[1] - 0.2, 1.65), 0.14, '#c8b4ff', fra33, F[34][1])
E.sfx += [(fra33, 'ooh')]

# b34 "Ela nao sobrevive."  a vela apaga
b = 34; a0, a1 = F[b]
E.cam(b, (VC[0], VC[1] - 2.6, 1.0), VC, (VC[0], VC[1] - 2.4, 1.0), VC, 28, 28, arc=False)
E.sfx += [(FNS, 'swish')]

# b35 "Entao, nunca dormir nao e' superpoder. E' uma armadilha."
b = 35; a0, a1 = F[b]; fsu35 = WT('superpoder', b); far35 = WT('armadilha', b)
E.S(VT, b, 'facepalm', QT.p(1.0, 0.4, 0), expr='worried', face='cam', off=8)
E.close(b, QT.p(1.0, 0.4, 0), d=2.4, side=-0.3, l=30)
E.label_cam('SUPERPODER?', b, 0.2, '#7fe0ff', fsu35, far35)
E.label_cam('ARMADILHA', b, 0.24, '#e2382f', far35, a1)
E.shake.append((far35, 10, 0.04))
E.sfx += [(far35, 'impact')]; E.events.append(far35)

# b36 "Mas a natureza tem uns truques curiosos."  mar aberto, golfinhos pulando
b = 36; a0, a1 = F[b]; fna = WT('natureza', b)
E.cam(b, MR.p(0.0, -8.0, 2.4), MR.p(0.0, 10.0, 1.2), MR.p(-1.0, -9.0, 3.0), MR.p(-1.0, 10.0, 1.4), 24, 24, arc=False)
lab('NATUREZA', MR.p(0.0, 3.0, 4.0), 0.5, '#ffffff', fna, a1)
E.sfx += [(a0 + 6, 'splash'), (fna, 'pop')]

# b37 "O golfinho dorme com metade do cerebro de cada vez, para continuar nadando e respirando."
b = 37; a0, a1 = F[b]; fme = WT('metade', b)
GC = Vector(MR.p(-2.0, 6.0, 0.6)); xg = GC.x + 0.03 * (a0 - F36a)
GC2 = Vector((xg + 1.5, GC.y, 0.6))
E.cam(b, tuple(GC2 + Vector((-1.0, -5.6, 1.6))), tuple(GC2 + Vector((0, 0, 1.3))), tuple(GC2 + Vector((0.5, -5.2, 1.5))), tuple(GC2 + Vector((0, 0, 1.3))), 26, 26, arc=False)
CBG = L.brain(tuple(GC2 + Vector((0.0, 0.0, 3.0))), 0.55, 'cerebro_golf')
METADE = make('sphere', tuple(GC2 + Vector((-0.28, -0.02, 3.0))), (0.3, 0.38, 0.42), mat=toon('metade', '#1a0a2a', shade=1.0, flat=True, alpha=0.6), segs=16, name='metade')
so(CBG, [(a0, a1)]); so(METADE, [(fme, a1)])
lab('METADE DORME', tuple(GC2 + Vector((0.0, -0.5, 3.75))), 0.2, '#c8b4ff', fme, a1)
E.sfx += [(fme, 'ding')]

# b38 "Algumas aves marinhas cochilam enquanto voam, por poucos segundos."
b = 38; a0, a1 = F[b]; fco = WT('cochilam', b)
E.cam(b, MR.p(0.0, -4.0, 4.0), MR.p(0.0, 10.0, 9.5), MR.p(0.2, -4.0, 4.2), MR.p(0.3, 10.0, 9.7), 24, 24, arc=False)
E.label_cam('COCHILO NO AR', b, 0.4, '#ffffff', fco, a1, dist=3.0, up=0.6)
for k_, (ox_, oz_, ph_) in enumerate(((-0.6, 8.3, 0.0), (0.9, 7.4, 2.1), (0.2, 9.0, 4.2))):   # gaivotas planando bem na frente da camera
    for g_ in L.birds((MR.o.x, MR.o.y + 6), n=1, s=1.5, seed=40 + k_, col='#f4f4f4', wing='#3a3a44'):
        g_['fly'] = '%.2f,%.2f,%.2f,%.2f,%.2f,%.4f,%.2f' % (MR.o.x + ox_, MR.o.y + 6.0, oz_, 2.2, 1.0, 0.012, ph_); g_['flap'] = 0.2
for k_ in range(3): lab('z', MR.p(-1.2 + 1.1 * k_, 6.0, 8.9 + 0.35 * k_), 0.25 + 0.06 * k_, '#c8b4ff', fco + 4 + k_ * 6, a1)
E.sfx += [(fco, 'whoosh_mid')]

# b39 "E um pardal americano dorme so' um terco do normal durante a migracao."
b = 39; a0, a1 = F[b]; fpa = WT('pardal', b); fte39 = WT('terço', b)
E.cam(b, CP.p(0.5, -1.8, 2.6), CP.p(0.0, 2.6, 2.6), CP.p(0.4, -1.5, 2.6), CP.p(0.0, 2.6, 2.65), 28, 28, arc=False)
lab('PARDAL', CP.p(0.0, 2.3, 3.05), 0.18, '#ffffff', fpa, a1)
lab('1/3 DO SONO', CP.p(0.0, 2.3, 2.05), 0.16, '#ffd23a', fte39, a1)
key(PARD, 'rotation_euler', 2, [(f, 0.3 + 0.25 * math.sin(f * 0.1)) for f in range(a0, a1 + 1, 4)])
E.sfx += [(fpa, 'pop'), (fte39, 'chaching')]

# b40 "Uma agencia militar dos Estados Unidos chegou a pagar estudos com esse pardal, sonhando com soldados que nao precisassem dormir."
b = 40; a0, a1 = F[b]; fmi = WT('militar', b)
E.S(P1, b, 'present', (G0[0] - 0.9, G0[1] - 0.2, 0.0), expr='happy', face='cam', off=-20)
E.S(P2, b, 'think', (G0[0] + 1.3, G0[1] - 0.3, 0.0), expr='determined', face='cam', off=20)
E.cam(b, (G0[0] + 0.3, G0[1] - 5.4, 1.9), (G0[0] + 0.3, G0[1], 1.8), (G0[0] + 0.2, G0[1] - 5.0, 1.9), (G0[0] + 0.2, G0[1], 1.85), 26, 26, arc=False)
lab('ESTUDO MILITAR', (G0[0], G0[1] + 0.2, 3.55), 0.22, '#ffd23a', fmi, a1)
E.sfx += [(fmi, 'pop'), (FSO, 'whoosh_mid')]

# b41 "Ate' hoje, ninguem descobriu como fazer isso."
b = 41; a0, a1 = F[b]; fni = WT('ninguém', b)
E.S(VT, b, 'arms_open', QD.p(0.0, 0.2, 0), expr='happy', face='cam')
E.close(b, QD.p(0.0, 0.2, 0), d=2.4, side=0.3, l=30)
E.label_cam('NINGUÉM', b, 0.24, '#ffffff', fni, a1)
E.sfx += [(fni, 'pop')]

# b42 "Entao, pensando bem, dormir e' que e' o superpoder."  dormindo na cama de touca
b = 42; a0, a1 = F[b]; fsu42 = WT('superpoder', b)
E.S(VT, b, 'lie_back', QT.p(2.3, 0.5, 0.45), expr='sleep')
E.cam(b, QT.p(0.8, -1.8, 2.0), QT.p(2.3, 1.4, 0.7), QT.p(1.0, -1.4, 1.9), QT.p(2.3, 1.4, 0.7), 26, 26, arc=False)
lab('SUPERPODER', QT.p(2.3, 1.6, 1.9), 0.22, '#7fe0ff', fsu42, a1)
for k in range(3): lab('Z', QT.p(2.6 + 0.25 * k, 1.3, 1.2 + 0.3 * k), 0.12 + 0.04 * k, '#c8b4ff', a0 + 6 + k * 8, a1)
E.sfx += [(fsu42, 'chaching')]; E.events.append(fsu42)

# b43 "E' o momento em que o seu corpo se conserta sozinho."
b = 43; a0, a1 = F[b]; fcon = WT('conserta', b)
E.S(VT, b, 'lie_back', QT.p(2.3, 0.5, 0.45), expr='sleep')
E.cam(b, QT.p(2.6, -1.6, 1.7), QT.p(2.3, 1.2, 0.8), QT.p(2.5, -1.3, 1.6), QT.p(2.3, 1.2, 0.8), 28, 28, arc=False)
for k in range(10): fx.sparks(fcon - 6 + k * 4, QT.p(2.3 + 0.3 * math.sin(k), 0.6 + 0.2 * k, 0.9), n=5, speed=0.8, seed=k + 20, up=1.0)
lab('CONSERTO', QT.p(2.3, 1.4, 1.75), 0.2, '#3cff6a', fcon, a1)
E.sfx += [(fcon, 'ding')]

# b44 "Se voce esta' vendo isso de madrugada, ja' sabe o que fazer."  celular de madrugada
b = 44; a0, a1 = F[b]; fsa = WT('sabe', b)
E.S(VT, b, 'hold_out', QT.p(1.0, 0.2, 0), expr=[(0, 'curioso'), (fsa - a0, 'kind')], face='cam', off=5)
E.close(b, QT.p(1.0, 0.2, 0), d=2.3, side=-0.25, l=32)
lab('ZZZ...', QT.p(1.0, 0.5, 2.25), 0.2, '#c8b4ff', fsa, a1)
E.sfx += [(fsa, 'pop')]

# b45 "E se voce nunca mais dormisse, o que ia fazer com tantas horas a mais?"
b = 45; a0, a1 = F[b]; fho = WT('horas', b)
E.S(VT, b, 'arms_open', QD.p(-0.6, 0.0, 0), expr='happy', face='cam')
E.S(AM, b, 'cheer', QD.p(0.6, 0.2, 0), expr='laugh', face='cam')
E.cam(b, QD.p(0.0, -3.4, 1.3), QD.p(0.0, 0.4, 1.3), QD.p(0.0, -4.6, 1.6), QD.p(0.0, 0.6, 1.5), 26, 26, arc=False)
lab('?', QD.p(0.0, 0.4, 2.55), 0.5, '#ffd23a', fho, a1)
E.sfx += [(fho, 'pop')]

# =============================================================== LUZ POR CENA
MOOD = {}
for b_ in (0, 1, 5, 8, 9, 10, 35, 42, 43, 44): MOOD[b_] = 'interior'
for b_ in (11, 16, 17, 31, 41, 45): MOOD[b_] = 'interior'
for b_ in (18, 19, 20, 21, 22, 24): MOOD[b_] = 'interior'
for b_ in (2, 3, 4, 12, 13, 14, 15, 25, 26, 27, 28, 29, 30, 32, 40): MOOD[b_] = 'explica'
for b_ in (6, 7): MOOD[b_] = 'night'
for b_ in (33, 34): MOOD[b_] = 'dark'
for b_ in range(len(F)): MOOD.setdefault(b_, 'day')
E.finish(argv[0] if argv else 'export', MOOD)

"""E SE #02 - E Se a Lua Desaparecesse? (versao longa, 2:45)   blender -b -P eps/ese_lua.py -- export"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, empty
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_lua', 2)
WT = E.WT; F = E.F
fx = E.fxobj()

def beam(A, B, col='#3cff6a', r=0.035, name='laser'):
    """feixe de luz de A ate' B (cresce pela escala z)"""
    A = Vector(A); B = Vector(B); d = B - A; Lb = d.length
    o = make('cylcap', tuple(A), (r, r, Lb / 2), mat=toon(name + 'm', col, shade=1.0, emit=2.5, flat=True), segs=8, name=name)
    o.data.transform(M.Matrix.Translation((0, 0, Lb / 2)))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def grow(o, f0, f1, fend=None, axis=2):
    pr = [(0, 0.0), (f0, 0.0), (f1, 1.0)] + ([(fend - 1, 1.0), (fend, 0.0)] if fend else [])
    key(o, 'scale', axis, pr)
    for i in (0, 1, 2):
        if i != axis: key(o, 'scale', i, [(0, 0.0), (f0, 0.0), (f0 + 1, 1.0)] + ([(fend - 1, 1.0), (fend, 0.0)] if fend else []))
def wrap(o, name):
    """grupo por fora (vis no grupo; a escala animada fica no objeto)"""
    w = empty(name, tuple(o.location)); o.parent = w; o.location = (0, 0, 0); return w

# =============================================================== CENARIOS
PN = L.set_mar((0, 0), mood='night', seed=9)                 # praia da vila, noite
L.vila_praia(PN, seed=3, mood='night', evita=((-14, -3, 8.5), (-12, 3, 4)))
PD = L.set_mar((0, 400), mood='dusk', seed=12)               # mesma praia na madrugada (mare baixa)
L.vila_praia(PD, seed=5, mood='dusk', evita=((-7, 1, 5), (0, 2, 5)))
ES = L.set_espaco((400, 0))                                  # espaco
EX = L.set_explica((-400, 0))                                # estudio de explicacao
LS = L.set_lua((0, -400))                                    # superficie da Lua
SL = L.set_sala((400, 400))                                  # sala de casa

# ---- ceu da praia: a Lua cheia (some e volta)
MOON_POS = PN.p(5.0, 70.0, 24.0)
LUA = L.moon(MOON_POS, 3.4, 'lua_ceu')
refl = make('cube', PN.p(4.0, 30.0, -0.02), (1.6, 24.0, 0.01), mat=toon('luar', '#fff3c4', shade=1.0, emit=1.6, flat=True, alpha=True), name='luar_mar')
FSOME = WT('some', 0); FVOLTA = F[42][0]
pr = [(0, 1), (FSOME + 2, 1), (FSOME + 5, 1.15), (FSOME + 10, 0.0), (FVOLTA - 1, 0.0), (FVOLTA, 0.2), (FVOLTA + 6, 1.1), (FVOLTA + 10, 1.0)]
for i in range(3): key(LUA, 'scale', i, pr)
vis(refl, [(0, 1), (FSOME + 8, 0), (FVOLTA + 6, 1)])

sea_ad = PN.sea.animation_data_create(); sea_ad.action = bpy.data.actions.new('seaA')
_wv = [(0, 0.16), (F[14][0], 0.04), (F[19][0], 0.16)]
fcv = sea_ad.action.fcurves.new('modifiers["wave"].height'); fcv.keyframe_points.add(len(_wv)); fcv.keyframe_points.foreach_set('co', [c for p_ in _wv for c in p_]); fcv.keyframe_points.foreach_set('interpolation', [0] * len(_wv)); fcv.update()
# ---- praia (noite): barco do avo, rede, ninho de tartaruga
BARCO = L.fishing_boat(PN.p(2.4, 4.2, -0.15), s=0.9, rz=0.35, col='#2f8f9e', name='barco_avo')
for i in range(5): make('sphere', PN.p(0.9 + i * 0.28, 2.0, 0.05), (0.2, 0.13, 0.06), mat=toon('rede', '#2f8f55', shade=0.6), segs=8)
NINHO = L.nest(PN.p(-14.0, 1.0, 0.0), n=12, seed=3, s=1.0, name='ninho')
TT = []
rr = random.Random(5)
for i in range(34):
    x0 = -14.0 + rr.uniform(-0.4, 0.4); y0 = 1.0 + rr.uniform(-0.4, 0.4)
    t = L.turtle(PN.p(x0, y0, 0.0), s=1.1, name='tt%d' % i); TT.append((t, x0, y0))
# ---- madrugada: barco encalhado, caranguejos, mexilhoes, peixinhos na poca
BENC = L.fishing_boat(PD.p(-0.6, 3.9, 0.05), s=0.95, rz=0.25, col='#2f8f9e', name='barco_enc')
BENC.rotation_euler = (0.0, math.radians(14), 0.25)
L.mussels(PD.p(3.2, 5.0, 0.0), n=14, seed=2, s=0.7); L.mussels(PD.p(4.1, 5.5, 0.0), n=10, seed=4, s=0.55)
CAIXA = make('cube', PD.p(-2.0, 1.6, 0.22), (0.32, 0.26, 0.22), mat=toon('caixa', '#9a6a40', shade=0.65, tex='wood'), ol=0.015, smooth=False, bevel=0.02)
CRABS = [L.crab(PD.p(2.4 + 0.7 * k, 4.2 + 0.3 * (k % 2), 0.02), s=0.9) for k in range(3)]
POCA = make('cylcap', PD.p(1.6, 5.2, 0.02), (0.9, 0.6, 0.02), mat=toon('poca', '#3d86b8', shade=0.7, spec=True), segs=20)
FISH = []
for k in range(3):
    fo = make('sphere', PD.p(1.4 + 0.3 * k, 5.1 + 0.1 * k, 0.07), (0.1, 0.04, 0.035), mat=toon('peixe', '#f2a23a', shade=0.65), ol=0.006, segs=10, name='peixe%d' % k); FISH.append(fo)
# ---- eclipse no ceu do amanhecer (b41)
SOLD = L.sun(PD.p(-6.0, 80.0, 30.0), 4.0, 'sol_ecl')
LUAD = make('sphere', PD.p(-5.7, 78.0, 29.9), (3.7, 3.7, 3.7), mat=toon('luanegra', '#10131c', shade=1.0, flat=True), segs=32, name='lua_ecl')

# =============================================================== ESPACO
TERRA = L.globe(ES.p(0, 0, 3.0), 1.8, 'terra_esp'); L.spin(TERRA, 0, E.NF, turns=1.6)
ORB = empty('lua_orb', ES.p(0, 0, 3.0))
LUA_E = L.moon(ES.p(3.6, 0, 3.0), 0.5, 'lua_esp', glow=False); LUA_E.parent = ORB; LUA_E.location = (3.6, 0, 0)
key(ORB, 'rotation_euler', 2, [(0, 0.2), (E.NF, 7.2)])
TRILHA = make('torus:0.004', ES.p(0, 0, 3.0), (3.6, 3.6, 3.6), mat=toon('orbita', '#5a7ab8', shade=1.0, flat=True), segs=64, name='trilha')
TRW = wrap(TRILHA, 'trilha_w')

# =============================================================== ESTUDIO
GX = EX.p(0.0, 2.0, 3.0)
TILT = empty('tilt', GX)
TX = L.globe(GX, 0.9, 'terra_ex', nuvens=False, seed=7); TX.parent = TILT; TX.location = (0, 0, 0)
EIXO = make('cylcap', GX, (0.025, 0.025, 1.35), mat=toon('eixo', '#ffd23a', flat=True), name='eixo_ex'); EIXO.parent = TILT; EIXO.location = (0, 0, 0)
BOJO = empty('bojo', GX)
for X in (1, -1): make('sphere', (GX[0] + 0.52 * X, GX[1], GX[2]), (0.55, 0.62, 0.62), mat=toon('bojo', '#5fb6ff', shade=0.7, alpha=True), parent=BOJO, segs=24)
LUX = L.moon((GX[0] + 1.55, GX[1] - 0.2, GX[2] + 0.1), 0.3, 'lua_ex', glow=False); LUXW = wrap(LUX, 'lua_ex_w')
SOLX = L.sun((GX[0] - 1.75, GX[1] + 1.0, GX[2] + 0.9), 0.42, 'sol_ex')
PIAO = L.spinning_top(EX.p(-1.25, 0.9, 0.0), 0.95, 'piao')
# barras de luz (b8)
BAR1 = make('cube', EX.p(-0.8, 1.0, 0.0), (0.38, 0.3, 1.0), mat=toon('barL', '#ffe48a', shade=0.8, emit=1.4), ol=0.015, smooth=False, name='bar_lua'); BAR1.data.transform(M.Matrix.Translation((0, 0, 1.0)))
BAR2 = make('cube', EX.p(0.8, 1.0, 0.0), (0.38, 0.3, 1.0), mat=toon('barE', '#8fa8d8', shade=0.8), ol=0.015, smooth=False, name='bar_est'); BAR2.data.transform(M.Matrix.Translation((0, 0, 1.0)))
LUA8 = L.moon(EX.p(-0.8, 1.0, 3.75), 0.38, 'lua_bar', glow=True)
ESTR = empty('estrelas', EX.p(0.8, 1.0, 3.9))
for k in range(7):
    a = k * 0.9; make('sphere', (EX.p(0.8, 1.0, 3.9)[0] + 0.35 * math.cos(a), EX.p(0.8, 1.0, 3.9)[1], 3.9 + 0.3 * math.sin(a * 1.3)), (0.06,) * 3, mat=toon('estr', '#ffffff', shade=1.0, emit=2.0, flat=True), parent=ESTR, segs=8)
# diorama das tartarugas (b20-21): areia | mar, lua com reflexo, casinha acesa
DIO = EX.p(0.0, -30.0, 0.0)
make('cube', (DIO[0], DIO[1] - 0.9, 0.15), (1.0, 0.9, 0.15), mat=toon('sand', '#e8cf98', shade=0.7, tex='sand'), ol=0.015, smooth=False)
make('cube', (DIO[0], DIO[1] + 0.9, 0.1), (1.0, 0.9, 0.1), mat=toon('sea', '#2b6f9e', shade=0.62, spec=True), ol=0.015, smooth=False)
LUA20 = L.moon((DIO[0] + 0.3, DIO[1] + 2.6, 2.0), 0.35, 'lua_dio', glow=True)
REF20 = make('cube', (DIO[0] + 0.25, DIO[1] + 0.9, 0.205), (0.16, 0.85, 0.005), mat=toon('luar2', '#fff3c4', shade=1.0, emit=1.8, flat=True), name='luar_dio')
make('cube', (DIO[0] - 0.82, DIO[1] - 1.55, 0.42), (0.14, 0.12, 0.12), mat=toon('casinha', '#f0c75e', shade=0.7, tex='plaster'), ol=0.008, smooth=False)
make('cube', (DIO[0] - 0.82, DIO[1] - 1.55, 0.58), (0.17, 0.15, 0.04), mat=toon('casinha_t', '#a8432c', shade=0.6, tex='tile'), ol=0.008, smooth=False)
make('cube', (DIO[0] - 0.82, DIO[1] - 1.42, 0.43), (0.05, 0.005, 0.045), mat=toon('casinha_j', '#ffd46b', flat=True, emit=1.8), smooth=False)
LUZC = make('sphere', (DIO[0] - 0.82, DIO[1] - 1.45, 0.45), (0.28, 0.28, 0.28), mat=toon('halo', '#ffcf6a', shade=1.0, emit=2.0, flat=True, alpha=True), segs=16, name='halo_casa')
DT = [L.turtle((DIO[0] - 0.45 + 0.3 * k, DIO[1] - 0.8, 0.3), s=0.9, name='dt%d' % k) for k in range(4)]
# calendario e fases da lua (b26)
CALX = L.calendar(EX.p(0.0, 30.0, 2.75), 'MÊS', w=1.0, name='cal_mes')
FASES = []
for k in range(5):
    c = EX.p(-1.24 + k * 0.62, 29.6, 1.55); fz = empty('fase%d' % k, c)
    make('sphere', c, (0.26,) * 3, mat=toon('moonm', '#efe9d2', shade=0.7, emit=1.15, flat=True), parent=fz, segs=24)
    if k != 2:
        sx = [-1, -1, 0, 1, 1][k]; dd = [0.08, 0.2, 0, 0.2, 0.08][k]
        make('sphere', (c[0] + sx * dd, c[1] - 0.04, c[2]), (0.265, 0.265, 0.265), mat=toon('sombra', '#14325e', shade=1.0, flat=True), parent=fz, segs=24)
    FASES.append(fz)
# eclipse no estudio (b27, b39-40)
EC0 = ES.p(0.0, 60.0, 0.0)
SOLE = L.sun((EC0[0], EC0[1] + 10.0, 3.0), 1.6, 'sol_e')
LUAE = make('sphere', (EC0[0], EC0[1] - 1.0, 3.0), (0.5, 0.5, 0.5), mat=toon('luanegra', '#10131c', shade=1.0, flat=True), segs=32, name='lua_e')
# superficie da Lua: espelho, modulo, bandeira, pegadas, laser (b36-37)
REFL = L.reflector(LS.p(0.6, 2.0, 0.0), 1.2, 'refletor', rz=0.2)
LEM = empty('modulo', LS.p(-2.6, 6.0, 0.0))
make('cube', LS.p(-2.6, 6.0, 1.0), (0.9, 0.9, 0.45), mat=toon('lemg', '#c9a24a', shade=0.55, spec=True), ol=0.02, parent=LEM, smooth=False, bevel=0.06)
make('cube', LS.p(-2.6, 6.0, 1.75), (0.65, 0.65, 0.35), mat=toon('lems', '#c9ced6', shade=0.6, spec=True), ol=0.02, parent=LEM, smooth=False, bevel=0.05)
for X, Y in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    make('cylcap', LS.p(-2.6 + 1.05 * X, 6.0 + 1.05 * Y, 0.5), (0.04, 0.04, 0.55), rot=(0.35 * Y, -0.35 * X, 0), mat=toon('lemp', '#9aa0a8', shade=0.55), parent=LEM, segs=6)
    make('cylcap', LS.p(-2.6 + 1.25 * X, 6.0 + 1.25 * Y, 0.03), (0.2, 0.2, 0.03), mat=toon('lemp', '#9aa0a8', shade=0.55), parent=LEM, segs=12)
L.P3.flag(LS.o.x - 0.8, LS.o.y + 5.0, 0.0, h=2.2, col='#2f4fa6', col2='#ffffff')
for k in range(10): make('cube', LS.p(-1.6 + 0.25 * k, 3.0 + 0.3 * (k % 2), 0.01), (0.08, 0.14, 0.01), mat=toon('pegada', '#6e6c66', shade=0.6), smooth=False)
LZ_A = Vector(LS.terra.location) + Vector((1.5, -6.0, -1.5)); LZ_B = Vector(LS.p(0.6, 1.95, 0.55))
LAS1 = beam(LZ_A, LZ_B, '#3cff6a', 0.05, 'laser_ida'); LAS2 = beam(LZ_B + Vector((0.2, 0, 0.1)), LZ_A + Vector((0.6, 0, 0.4)), '#9dffb0', 0.03, 'laser_volta')

# =============================================================== ELENCO
VT = E.hero(); AV = E.person('avo', 'AV'); AM = E.person('amiga', 'AM')
P1 = E.person('povo1', 'P1'); P2 = E.person('povo2', 'P2'); P3_ = E.person('povo3', 'P3'); P4 = E.person('povo4', 'P4')
E.hat(AV, 'boina', '#3a4a6a')
LANT = [E.hand_prop(p, 'lantern', 'R') for p in (P1, P2, P3_, P4)]
LANTV = E.hand_prop(VT, 'lantern', 'L')
TV1 = E.hand_prop(VT, 'turtle', 'R'); TV2 = E.hand_prop(AM, 'turtle', 'R')
for w in LANT: vis(w, [(0, 0), (F[10][0], 1), (F[11][0], 0)])
vis(LANTV, [(0, 0), (F[13][0], 1), (F[15][0], 0)])
for w in (TV1, TV2): vis(w, [(0, 0), (F[23][0], 1), (F[24][0], 0)])

# =============================================================== CENAS
# b0 "Hoje, as nove da noite, a Lua some do ceu."  praia, lua cheia enorme; clarao e some
b = 0; a0, a1 = F[b]
E.S(VT, b, 'point_up', PN.p(-0.5, 0.6, 0), expr=[(0, 'happy'), (FSOME - a0 + 4, 'shocked')], face=AV, tocam=0.5, f1=FSOME + 4)
E.S(VT, b, 'shocked', PN.p(-0.5, 0.6, 0), expr='shocked', face='cam', f0=FSOME + 4)
E.S(AV, b, 'lookup', PN.p(0.7, 0.9, 0), expr=[(0, 'kind'), (FSOME - a0 + 6, 'worried')], face=VT, tocam=0.6)
E.cam(b, PN.p(0.6, -4.6, 0.5), PN.p(0.6, 4.0, 2.6), PN.p(0.4, -4.0, 0.55), PN.p(1.6, 12.0, 4.4), 21, 22, arc=False, evk=0.0)
fx.flash_at(FSOME + 5, MOON_POS, R=7.0, life=12)
E.sfx += [(a0, 'whoosh_low'), (FSOME + 4, 'boom_reveal')]; E.events.append(FSOME + 4)
E.label('21:00', PN.p(-0.9, 2.4, 3.3), 0.32, '#ffd23a', f0=a0 + 4, f1=FSOME + 2)

# b1 "Sem explosao, sem barulho. Ela so' nao esta mais la'."  plano aberto: vila, mar, ceu vazio
b = 1; a0, a1 = F[b]
E.S(VT, b, 'idle', PN.p(-0.5, 0.6, 0), expr='worried', face=PN.p(5, 60, 20))
E.S(AV, b, 'lookup', PN.p(0.7, 0.9, 0), expr='worried')
E.cam(b, PN.p(-7.0, -13.0, 6.5), PN.p(0.0, 10.0, 4.0), PN.p(-5.0, -11.0, 5.2), PN.p(1.0, 20.0, 7.0), 24, 24, arc=False)
E.sfx += [(a0 + 4, 'ooh')]

# b2 "Voce esta' na praia com seu avo, pescador ha' cinquenta anos."  dois perto do barco e da rede
b = 2; a0, a1 = F[b]; f50 = WT('cinquenta', b)
E.S(VT, b, 'talk', PN.p(0.4, 1.6, 0), expr='curioso', face=AV, tocam=0.4)
E.S(AV, b, 'cross', PN.p(1.6, 2.6, 0), expr='serious', face=VT, tocam=0.5)
E.cam(b, PN.p(-1.4, -2.6, 1.3), PN.p(1.0, 2.2, 1.2), PN.p(-0.8, -2.0, 1.3), PN.p(1.0, 2.2, 1.25), 25, 26)
E.label('50 ANOS', PN.p(1.9, 3.6, 2.75), 0.28, '#ffd23a', f0=f50, f1=a1)
E.sfx += [(f50, 'pop')]

# b3 "Ele olha para cima e solta uma frase..."  o avo olha o ceu vazio
b = 3; a0, a1 = F[b]
E.S(AV, b, 'lookup', PN.p(1.6, 2.6, 0), expr='serious', face=PN.p(5, 60, 20))
E.S(VT, b, 'listen', PN.p(0.4, 1.6, 0), expr='curioso', face=AV)
E.cam(b, PN.p(0.6, 6.4, 0.7), PN.p(1.4, 2.4, 1.85), PN.p(0.8, 6.0, 0.6), PN.p(1.4, 2.4, 1.95), 26, 27, arc=False)

# b4 "Amanha, o mar nao vai subir."  close do avo
b = 4; a0, a1 = F[b]; fm = WT('mar', b)
E.S(AV, b, 'talk', PN.p(1.6, 2.6, 0), expr='serious', face='cam', off=15)
E.S(VT, b, 'listen', PN.p(0.4, 1.6, 0), expr='curioso', face=AV)
E.close(b, PN.p(1.6, 2.6, 0), d=2.0, side=-0.4, l=34)
E.sfx += [(fm, 'impact_soft')]; E.events.append(fm)

# b5 "Voce ri. Ele nao ri."
b = 5; a0, a1 = F[b]; fe = WT('ele', b)
E.S(VT, b, 'laugh_point', PN.p(0.4, 1.6, 0), expr='laugh', face=AV, tocam=0.4, f1=fe)
E.S(VT, b, 'idle', PN.p(0.4, 1.6, 0), expr='worried', face=AV, f0=fe)
E.S(AV, b, 'cross', PN.p(1.6, 2.6, 0), expr='serious', face=VT, tocam=0.3)
E.two(b, PN.p(0.4, 1.6, 0), PN.p(1.6, 2.6, 0), d=3.0, h=1.3, side=-0.3, l=28)
E.sfx += [(a0 + 2, 'laugh')]

# b6 "Nas proximas horas... E que isso era so' o comeco."  camera sobe alto sobre a praia escura
b = 6; a0, a1 = F[b]; fc = WT('começo', b)
E.S(VT, b, 'idle', PN.p(0.4, 1.6, 0), expr='worried', face=PN.p(5, 60, 20))
E.S(AV, b, 'cross', PN.p(1.6, 2.6, 0), expr='serious', face=PN.p(5, 60, 20))
E.cam(b, PN.p(0.0, -3.5, 1.6), PN.p(1.0, 2.0, 1.2), PN.p(-2.0, -10.0, 13.0), PN.p(1.0, 6.0, 1.0), 26, 24, arc=False)
E.sfx += [(a0, 'whoosh_mid'), (fc, 'rumble')]; E.events.append(fc)

# b7 "Primeiro, vem a escuridao."  os dois assustados no escuro
b = 7; a0, a1 = F[b]
E.S(VT, b, 'scared', PN.p(0.4, 1.6, 0), expr='scared', face=AV, ph=0.0)
E.S(AV, b, 'idle', PN.p(1.6, 2.6, 0), expr='worried', face=VT)
E.two(b, PN.p(0.4, 1.6, 0), PN.p(1.6, 2.6, 0), d=3.6, h=1.2, side=0.4, l=26)
E.label('1', PN.p(-0.6, 2.4, 3.1), 0.5, '#ffd23a', f0=a0 + 2, f1=a1)
E.sfx += [(a0 + 2, 'whoosh_low')]

# b8 "A Lua cheia deixa a noite mais de cem vezes mais clara que as estrelas sozinhas."  barras no estudio
b = 8; a0, a1 = F[b]; fcem = WT('cem', b); fest = WT('estrelas', b)
E.cam(b, EX.p(0.0, -6.4, 2.2), EX.p(0.0, 1.0, 2.1), EX.p(0.0, -5.9, 2.25), EX.p(0.0, 1.0, 2.15), 25, 25, arc=False)
key(BAR1, 'scale', 2, [(0, 0.0), (a0 + 3, 0.0), (fcem + 2, 1.15), (fcem + 8, 1.05), (a1 - 1, 1.05), (a1, 0.0)])
key(BAR2, 'scale', 2, [(0, 0.0), (fest, 0.0), (fest + 6, 0.06), (a1 - 1, 0.06), (a1, 0.0)])
for o in (LUA8, ESTR): vis(o, [(0, 0), (a0, 1), (a1, 0)])
E.label('100x', EX.p(-0.8, 1.0, 3.05), 0.36, '#ffd23a', f0=fcem, f1=a1)
E.label('LUA', EX.p(-0.8, 0.2, 0.45), 0.24, '#ffffff', f0=a0 + 4, f1=a1)
E.label('ESTRELAS', EX.p(0.8, 0.2, 0.45), 0.2, '#ffffff', f0=fest, f1=a1)
E.sfx += [(fcem, 'chaching'), (fest, 'pop')]; E.events.append(fcem)

# b9 "Agora a praia fica preta como o fundo de uma caverna."
b = 9; a0, a1 = F[b]
E.S(VT, b, 'scared', PN.p(0.4, 1.6, 0), expr='scared', face='cam', off=25)
E.S(AV, b, 'cross', PN.p(1.6, 2.6, 0), expr='worried', face=VT)
E.cam(b, PN.p(-1.6, -5.4, 1.9), PN.p(0.8, 2.6, 1.6), PN.p(-1.0, -4.2, 1.7), PN.p(0.8, 2.6, 1.5), 24, 26)
E.sfx += [(a0 + 4, 'whoosh_low')]

# b10 "Na vila, todo mundo sai de casa com lanterna, olhando para o ceu vazio."
b = 10; a0, a1 = F[b]; fl = WT('lanterna', b)
for k, (p, x0, x1) in enumerate(((P1, -4.0, -2.8), (P2, -1.5, -1.0), (P3_, 1.2, 1.6), (P4, 3.6, 2.9))):
    y0, y1 = -12.5 + 0.4 * k, -7.6 + 0.5 * (k % 2)
    E.S(p, b, 'walk', E.walk(PN.p(x0, y0, 0), PN.p(x1, y1, 0), a0, a0 + 75), expr='worried', face=PN.p(x1, y1 + 4, 0), f1=a0 + 75, ph=k * 7)
    E.S(p, b, 'lookup', PN.p(x1, y1, 0), expr=['worried', 'scared', 'shocked', 'worried'][k], f0=a0 + 75)
E.cam(b, PN.p(0.4, -1.0, 1.4), PN.p(0.0, -10.0, 1.9), PN.p(0.2, -2.2, 1.6), PN.p(0.0, -10.0, 2.4), 22, 23, arc=False)
E.sfx += [(fl, 'ooh')]

# b11 "La' em cima, nada cai. Nenhum pedaco vem na direcao da Terra."  espaco: so' a Terra
b = 11; a0, a1 = F[b]; fn = WT('nada', b)
E.cam(b, ES.p(-3.0, -11.5, 5.0), ES.p(0, 0, 3.0), ES.p(-1.5, -8.5, 4.0), ES.p(0, 0, 3.0), 30, 30, arc=False)
vis(ORB, [(0, 0), (F[34][0], 1)]); vis(TRW, [(0, 0), (F[34][0], 1)])
E.label('NADA CAI', ES.p(0.0, 0.0, 5.35), 0.42, '#ffffff', f0=fn, f1=a1)
E.sfx += [(a0, 'whoosh_low'), (fn, 'impact_soft')]

# b12 "A Terra so' continua girando sozinha, sem a companheira de quatro bilhoes e meio de anos."
b = 12; a0, a1 = F[b]; fq = WT('quatro', b)
E.cam(b, ES.p(5.0, -10.0, 2.0), ES.p(0, 0, 3.4), ES.p(7.0, -7.5, 3.0), ES.p(0, 0, 3.4), 22, 22, arc=False)
E.label('4,5 BILHÕES', ES.p(-0.6, 2.0, 5.3), 0.36, '#ffd23a', f0=fq, f1=a1, rot=(math.pi / 2, 0, math.radians(35)))
E.label('DE ANOS', ES.p(-0.4, 2.0, 4.85), 0.26, '#ffd23a', f0=fq + 4, f1=a1, rot=(math.pi / 2, 0, math.radians(35)))
E.sfx += [(fq, 'chaching')]

# b13 "Seis horas depois, chega a hora da mare cheia."  a beira d'agua, os dois esperando com lanterna
b = 13; a0, a1 = F[b]
E.S(AV, b, 'cross', PN.p(1.0, 5.0, 0), expr='serious', face=PN.p(1.0, 12, 0))
E.S(VT, b, 'idle', PN.p(-0.2, 4.6, 0), expr='curioso', face=PN.p(-0.2, 12, 0))
E.cam(b, PN.p(-2.6, 0.4, 2.2), PN.p(0.6, 7.0, 0.9), PN.p(-1.8, 1.2, 2.0), PN.p(0.6, 7.5, 0.9), 22, 24)
E.label('03:00', PN.p(-0.7, 7.8, 2.4), 0.36, '#ffd23a', f0=a0 + 3, f1=a1)
E.sfx += [(a0 + 3, 'ding')]

# b14 "E o mar quase nao se mexe."  rente a' agua: mar baixo e parado
b = 14; a0, a1 = F[b]
E.S(AV, b, 'cross', PN.p(1.0, 5.0, 0), expr='sad', face=PN.p(1.0, 12, 0))
E.S(VT, b, 'shocked', PN.p(-0.2, 4.6, 0), expr='shocked', face=AV)
E.cam(b, PN.p(-2.2, 1.2, 2.9), PN.p(1.2, 11.0, 0.1), PN.p(-1.8, 1.8, 2.7), PN.p(1.2, 11.5, 0.1), 30, 30, arc=False)
E.sfx += [(a0 + 4, 'impact_soft')]

# b15 "Quem mais puxa a agua dos oceanos e' a Lua. O Sol tambem puxa, mas com menos da metade da forca."
b = 15; a0, a1 = F[b]; fla = WT('lua', b); fso = WT('sol', b); fme = WT('metade', b)
E.cam(b, EX.p(-0.1, -5.6, 3.2), EX.p(-0.1, 2.0, 3.2), EX.p(-0.1, -5.2, 3.25), EX.p(-0.1, 2.0, 3.25), 22, 22, arc=False)
vis(TILT, [(0, 0), (a0, 1), (F[17][0], 0)]); vis(LUXW, [(0, 0), (a0, 1), (F[17][0], 0)]); vis(SOLX, [(0, 0), (a0, 1), (F[17][0], 0)])
key(BOJO, 'scale', 0, [(0, 0.0), (fla - 1, 0.0), (fla + 6, 1.08), (fla + 10, 1.0), (F[16][0] + 15, 1.0), (F[16][0] + 40, 0.55), (F[17][0] - 1, 0.55), (F[17][0], 0.0)])
for i in (1, 2): key(BOJO, 'scale', i, [(0, 0.0), (fla - 1, 0.0), (fla + 1, 1.0), (F[17][0] - 1, 1.0), (F[17][0], 0.0)])
E.label('LUA', (GX[0] + 1.55, GX[1] - 0.3, GX[2] + 0.62), 0.22, '#ffffff', f0=fla, f1=F[16][0] + 10)
E.label('SOL', (GX[0] - 1.75, GX[1] + 0.9, GX[2] + 1.6), 0.22, '#ffd23a', f0=fso, f1=a1)
E.label('< METADE', (GX[0] - 0.6, GX[1] - 0.6, GX[2] - 1.35), 0.24, '#ffd23a', f0=fme, f1=a1)
E.sfx += [(fla, 'whoosh_mid'), (fso, 'pop'), (fme, 'impact_soft')]; E.events.append(fla)

# b16 "Sem ela, as mares encolhem para menos da metade."  a Lua some do estudio, o bojo encolhe
b = 16; a0, a1 = F[b]; fs_ = WT('sem', b); fe2 = WT('encolhem', b)
E.cam(b, EX.p(0.3, -5.2, 3.1), EX.p(0.1, 2.0, 3.1), EX.p(0.2, -4.8, 3.1), EX.p(0.1, 2.0, 3.1), 22, 22, arc=False)
for i in range(3): key(LUX, 'scale', i, [(0, 1), (fs_, 1), (fs_ + 4, 1.2), (fs_ + 9, 0.0), (F[30][0], 0.0), (WT('lua', 30), 0.0), (WT('lua', 30) + 5, 1.15), (WT('lua', 30) + 9, 1.0), (F[31][0] + 6, 1.0), (F[31][0] + 11, 0.0)])
fx.flash_at(fs_ + 4, (GX[0] + 1.55, GX[1] - 0.2, GX[2] + 0.1), R=0.8, life=8)
E.label('-50%', (GX[0] - 0.1, GX[1] - 0.5, GX[2] + 1.35), 0.4, '#ff6b5b', f0=fe2, f1=a1)
E.sfx += [(fs_ + 3, 'boom_reveal'), (fe2, 'whoosh_low')]; E.events.append(fe2)

# b17 "O barco do seu avo, que flutuava toda madrugada, fica encalhado na areia."  amanhecer: barco no seco
b = 17; a0, a1 = F[b]; fen = WT('encalhado', b)
E.S(AV, b, 'sad', PD.p(-1.9, 1.3, 0), expr='sad', face=PD.p(-0.6, 3.9, 0))
E.S(VT, b, 'push', PD.p(0.05, 0.95, 0), expr='strain', face=PD.p(-0.6, 3.9, 0), ph=1.0)
E.cam(b, PD.p(4.0, -1.0, 1.5), PD.p(-0.6, 2.0, 0.8), PD.p(3.4, -0.6, 1.4), PD.p(-0.6, 2.0, 0.8), 30, 30)
E.label('ENCALHADO', PD.p(-0.8, 2.2, 2.4), 0.26, '#ff6b5b', f0=fen, f1=a1, rot=(math.pi / 2, 0, math.radians(61)))
E.sfx += [(fen, 'impact')]; E.events.append(fen); E.shake.append((fen, 10, 0.015))

# b18 "E caranguejos, mexilhoes e peixinhos que vivem onde a mare vai e volta perdem a casa."  close baixo
b = 18; a0, a1 = F[b]; fcr = WT('caranguejos', b); fmx = WT('mexilhões', b); fpx = WT('peixinhos', b)
E.cam(b, PD.p(1.2, 2.1, 0.55), PD.p(2.6, 4.9, 0.2), PD.p(1.6, 2.4, 0.6), PD.p(3.0, 5.0, 0.2), 26, 26, arc=False)
for k, c in enumerate(CRABS):
    x0 = c.location.x
    key(c, 'location', 0, [(0, x0), (fcr, x0), (a1, x0 + (1.6 if k % 2 else -1.2))])
    key(c, 'rotation_euler', 2, [(f, 0.12 * math.sin(f * 0.9 + k)) for f in range(fcr, a1, 2)])
for k, fo in enumerate(FISH):
    key(fo, 'location', 2, [(f, 0.07 + 0.06 * abs(math.sin(f * 0.45 + k * 1.3))) for f in range(fpx - 4, a1 + 2, 2)])
    key(fo, 'rotation_euler', 1, [(f, 0.8 * math.sin(f * 0.45 + k * 1.3)) for f in range(fpx - 4, a1 + 2, 2)])
key(POCA, 'scale', 0, [(0, 1.0), (fpx, 1.0), (a1, 0.6)]); key(POCA, 'scale', 1, [(0, 1.0), (fpx, 1.0), (a1, 0.6)])
E.sfx += [(fcr, 'pop'), (fmx, 'pop'), (fpx, 'splash')]

# b19 "Tres dias depois, os ovos de tartaruga da praia comecam a abrir."  ninho a noite
b = 19; a0, a1 = F[b]; fov = WT('ovos', b); fab = WT('abrir', b)
E.cam(b, PN.p(-13.4, -1.4, 1.1), PN.p(-14.0, 1.0, 0.1), PN.p(-13.6, -0.9, 0.9), PN.p(-14.0, 1.0, 0.15), 26, 28, arc=False)
E.label('3 DIAS DEPOIS', PN.p(-14.6, 2.6, 1.55), 0.22, '#ffd23a', f0=a0 + 3, f1=fov + 10)
E.sfx += [(fab, 'pop'), (fab + 12, 'pop'), (fab + 20, 'pop')]

# tartarugas: saem do ninho (b19), correm para a vila (b22)
f22 = F[22][0]
for i, (t, x0, y0) in enumerate(TT):
    if i < 5:
        fb_ = fab + i * 6
        for j in range(3): key(t, 'scale', j, [(0, 0.0), (fb_, 0.0), (fb_ + 5, 1.15), (fb_ + 8, 1.0)])
        L.turtle_crawl(t, [PN.p(x0, y0, 0.03), PN.p(x0 + 0.3 * math.cos(i * 1.3), y0 - 0.6 - 0.1 * i, 0.03)], fb_, F[19][1])
    else:
        for j in range(3): key(t, 'scale', j, [(0, 0.0), (F[21][1] - 2, 0.0), (F[21][1], 1.0)])
    r_ = random.Random(i + 50); xs = PN.p(-14.0 + r_.uniform(-2.0, 2.0), 0.4 - r_.uniform(0, 1.0), 0.03)
    xe = PN.p(-14.0 + r_.uniform(-2.6, 2.6) + 0.8 * (xs[0] + 14.0), -6.5 - r_.uniform(0, 3.5), 0.03)
    L.turtle_crawl(t, [xs, xe], f22 + r_.randint(0, 10), F[23][1])
    for j in range(3): key(t, 'scale', j, [(F[23][1], 1.0), (F[23][1] + 1, 0.0)])

# b20 "Os filhotes sempre correm para o lado mais claro do horizonte: o mar brilhando de luar."  diorama
b = 20; a0, a1 = F[b]; fcl = WT('claro', b); flu = WT('luar', b)
E.cam(b, (DIO[0] + 0.3, DIO[1] - 4.4, 2.9), (DIO[0] + 0.05, DIO[1] + 0.4, 0.95), (DIO[0] + 0.2, DIO[1] - 4.0, 2.8), (DIO[0] + 0.05, DIO[1] + 0.4, 1.0), 25, 25, arc=False)
for k, t in enumerate(DT):
    x = DIO[0] - 0.45 + 0.3 * k
    L.turtle_crawl(t, [(x, DIO[1] - 0.8, 0.3), (x + 0.05, DIO[1] - 0.25, 0.3), (x + 0.1, DIO[1] + 0.25, 0.21)], a0 + 6, a1 - 4)
    L.turtle_crawl(t, [(x + 0.1, DIO[1] + 0.25, 0.21), (x, DIO[1] - 0.35, 0.3), (DIO[0] - 0.7 + 0.12 * (k - 1.5), DIO[1] - 1.2, 0.3)], F[21][0] + 25, F[21][1] - 3)
vis(LUZC, [(0, 0), (WT('luzes', 21), 1), (F[21][1], 0)])
for i in range(3): key(LUA20, 'scale', i, [(0, 1), (F[21][0] + 4, 1), (F[21][0] + 8, 1.15), (F[21][0] + 13, 0.0)])
for i in range(3): key(REF20, 'scale', i, [(0, 1), (F[21][0] + 8, 1), (F[21][0] + 13, 0.0)])
E.label('LUAR', (DIO[0] + 0.3, DIO[1] + 2.6, 2.6), 0.26, '#fff3c4', f0=flu, f1=a1)
E.sfx += [(fcl, 'whoosh_mid'), (flu, 'ding')]

# b21 "So' que agora nao existe luar. O lado mais claro sao as luzes da vila."
b = 21; a0, a1 = F[b]; fz = WT('luzes', b)
E.cam(b, (DIO[0] - 0.3, DIO[1] - 4.4, 2.9), (DIO[0] - 0.05, DIO[1] + 0.2, 0.95), (DIO[0] - 0.4, DIO[1] - 4.0, 2.8), (DIO[0] - 0.1, DIO[1] + 0.1, 1.0), 25, 25, arc=False)
E.label('LUZES DA VILA', (DIO[0] - 0.45, DIO[1] - 1.4, 0.95), 0.2, '#ffcf6a', f0=fz, f1=a1)
fx.flash_at(F[21][0] + 9, (DIO[0] + 0.3, DIO[1] + 2.6, 2.0), R=0.6, life=8)
E.sfx += [(a0 + 8, 'boom_reveal'), (fz, 'ding')]; E.events.append(fz)

# b22 "Centenas de tartaruguinhas correm para a rua."  baixo, atras delas, a vila acesa no fundo
b = 22; a0, a1 = F[b]
E.cam(b, PN.p(-13.2, 2.8, 0.55), PN.p(-14.0, -8.0, 1.2), PN.p(-13.6, 0.8, 0.5), PN.p(-14.0, -9.0, 1.3), 24, 24, arc=False)
E.label('CENTENAS', PN.p(-14.0, -5.0, 2.1), 0.42, '#ff6b5b', f0=a0 + 3, f1=a1, rot=(math.pi / 2, 0, math.pi))
E.sfx += [(a0 + 2, 'whoosh_mid'), (a0 + 6, 'gasp')]

# b23 "Voce e a Bia passam a madrugada inteira levando os filhotes de volta para a agua, um por um."
b = 23; a0, a1 = F[b]
E.S(VT, b, 'walk', E.walk(PN.p(-12.6, -4.0, 0), PN.p(-12.2, 4.6, 0), a0, a1), expr='determined', face=PN.p(-12.2, 12, 0), per=24)
E.S(AM, b, 'walk', E.walk(PN.p(-14.6, -3.2, 0), PN.p(-14.3, 5.0, 0), a0 + 8, a1), expr='kind', face=PN.p(-14.3, 12, 0), per=26)
E.cam(b, PN.p(-12.0, 9.5, 1.3), PN.p(-13.3, 0.0, 1.0), PN.p(-12.2, 8.8, 1.3), PN.p(-13.3, 2.5, 1.0), 24, 24, arc=False)
E.label('UM POR UM', PN.p(-13.4, 3.0, 2.6), 0.3, '#ffd23a', f0=WT('um', b), f1=a1, rot=(math.pi / 2, 0, math.pi))
E.sfx += [(WT('água', b), 'splash')]

# b24 "No fim, a Bia pergunta baixinho: e se ela nunca mais voltar?"  sentados na areia
b = 24; a0, a1 = F[b]; fp = WT('pergunta', b)
E.S(AM, b, 'sit_ground', PN.p(-12.9, 4.0, 0), expr=[(0, 'sad'), (fp - a0, 'worried')], face=PN.p(-12, 60, 20))
E.S(VT, b, 'sit_ground', PN.p(-11.9, 3.8, 0), expr='worried', face=AM)
E.cam(b, PN.p(-11.4, 7.2, 0.85), PN.p(-12.4, 3.9, 0.75), PN.p(-11.8, 6.7, 0.8), PN.p(-12.4, 3.9, 0.72), 28, 30)
E.sfx += [(fp, 'impact_soft')]

# b25 "Um mes depois, ate' o calendario fica estranho."  sala: calendario sem fases
b = 25; a0, a1 = F[b]; fca = WT('calendário', b)
CAL = L.calendar(SL.p(-0.9, 3.1, 2.7), '?', w=1.0, name='cal_sala')
vis(CAL, [(0, 0), (a0, 1), (a1, 0)])
E.S(VT, b, 'think', SL.p(0.35, 1.5, 0), expr='curioso', face='cam')
E.cam(b, SL.p(0.1, -1.9, 1.95), SL.p(-0.35, 2.4, 2.35), SL.p(0.0, -1.6, 1.95), SL.p(-0.35, 2.4, 2.35), 26, 26)
E.label('1 MÊS DEPOIS', SL.p(-0.5, 2.9, 3.3), 0.2, '#ffd23a', f0=a0 + 3, f1=a1)
E.sfx += [(fca, 'pop')]

# b26 "A palavra mes nasceu da Lua. A Pascoa e o Ramada sao marcados por ela."
b = 26; a0, a1 = F[b]; fpa = WT('páscoa', b); fra = WT('ramadã', b)
E.cam(b, EX.p(0.0, 24.0, 1.9), EX.p(0.0, 30.0, 1.9), EX.p(0.0, 24.5, 1.95), EX.p(0.0, 30.0, 1.95), 20, 20, arc=False)
vis(CALX, [(0, 0), (a0, 1), (a1, 0)])
for k, fz_ in enumerate(FASES): E.pop(fz_, a0 + 4 + 4 * k, a1)
E.label('PÁSCOA', EX.p(-0.75, 29.6, 0.85), 0.24, '#ffffff', f0=fpa, f1=a1)
E.label('RAMADÃ', EX.p(0.75, 29.6, 0.85), 0.24, '#ffffff', f0=fra, f1=a1)
E.sfx += [(a0 + 4, 'pop'), (fpa, 'ding'), (fra, 'ding')]

# b27 "E nunca mais vai existir um eclipse do Sol."  estudio: sol + lua tapando; a lua some
b = 27; a0, a1 = F[b]; fec = WT('eclipse', b)
E.cam(b, (EC0[0], EC0[1] - 6.0, 3.0), (EC0[0], EC0[1] + 10, 3.0), (EC0[0], EC0[1] - 5.6, 3.0), (EC0[0], EC0[1] + 10, 3.0), 30, 30, arc=False)
key(LUAE, 'location', 0, [(0, EC0[0] - 1.2), (a0, EC0[0] - 1.2), (fec, EC0[0]), (F[39][0], EC0[0]), (F[40][1], EC0[0] + 0.05)])
key(LUAE, 'location', 1, [(0, EC0[1] - 1.0), (F[39][0] + 3, EC0[1] - 1.0), (WT('pequena', 39) + 20, EC0[1] + 2.2)])
for i in range(3): key(LUAE, 'scale', i, [(0, 0.0), (a0 - 1, 0.0), (a0, 1.0), (fec + 14, 1), (fec + 18, 1.15), (fec + 22, 0.0), (F[39][0] - 1, 0.0), (F[39][0], 1.0), (F[40][1] - 1, 1.0), (F[40][1], 0.0)])
E.label('NUNCA MAIS', (EC0[0], EC0[1] + 2.0, 1.4), 0.3, '#ff6b5b', f0=fec + 18, f1=a1)
E.sfx += [(fec, 'whoosh_low'), (fec + 18, 'boom_reveal')]; E.events.append(fec + 18)

# b28 "Mas o pior esta' escondido, e e' muito maior."  espaco: mergulho na Terra
b = 28; a0, a1 = F[b]; fpi = WT('pior', b)
E.cam(b, ES.p(-1.0, -14.0, 7.0), ES.p(0, 0, 3.0), ES.p(-0.4, -5.4, 3.6), ES.p(0, 0, 3.0), 26, 30, arc=False)
E.sfx += [(a0, 'whoosh_mid'), (fpi, 'rumble')]; E.events.append(fpi); E.shake.append((fpi, 18, 0.02))

# b29 "A Terra gira inclinada, e e' essa inclinacao que cria o verao e o inverno."
b = 29; a0, a1 = F[b]; fin = WT('inclinada', b); fve = WT('verão', b); fiv = WT('inverno', b)
vis(TILT, [(a0, 1), (F[33][0], 0)]); vis(SOLX, [(a0, 1), (F[30][0], 0)])
key(TILT, 'rotation_euler', 0, [(0, 0.0), (fin - 2, 0.0), (fin + 10, math.radians(23.4)), (F[31][0] + 10, math.radians(23.4))]
    + [(f, math.radians(23.4) + math.radians(30) * math.sin((f - F[31][0] - 10) * 0.12) * ss(F[31][0] + 10, F[31][0] + 30, f)) for f in range(F[31][0] + 12, F[33][0] + 2, 2)])
E.cam(b, EX.p(-0.3, -5.4, 3.3), EX.p(-0.2, 2.0, 3.1), EX.p(-0.2, -5.0, 3.3), EX.p(-0.2, 2.0, 3.1), 22, 22, arc=False)
E.label('23°', (GX[0] + 0.55, GX[1] - 0.3, GX[2] + 1.45), 0.26, '#ffd23a', f0=fin + 8, f1=a1)
E.label('VERÃO', (GX[0] - 1.1, GX[1] - 0.6, GX[2] + 0.9), 0.2, '#ff8a3a', f0=fve, f1=a1)
E.label('INVERNO', (GX[0] + 0.95, GX[1] - 0.6, GX[2] - 1.15), 0.2, '#8fd8ff', f0=fiv, f1=a1)
E.sfx += [(fin, 'whoosh_mid'), (fve, 'pop'), (fiv, 'pop')]

# b30 "Quem segura essa inclinacao firme, como a mao que segura um piao, e' a Lua."  piao girando firme + Lua
b = 30; a0, a1 = F[b]; fpo = WT('pião', b); flu2 = WT('lua', b)
vis(PIAO, [(0, 0), (a0, 1), (F[32][0], 0)]); vis(LUXW, [(F[30][0], 1), (F[31][0] + 12, 0)])
L.spin(PIAO, a0, F[32][0], turns=14)
key(PIAO, 'rotation_euler', 0, [(0, 0.0), (F[31][0] + 8, 0.0)] + [(f, 0.28 * math.sin((f - F[31][0]) * 0.13) * ss(F[31][0] + 8, F[31][0] + 30, f)) for f in range(F[31][0] + 10, F[32][0] + 2, 2)])
E.cam(b, EX.p(0.0, -6.0, 2.4), EX.p(0.05, 1.8, 2.0), EX.p(0.05, -5.6, 2.4), EX.p(0.05, 1.8, 2.0), 22, 22, arc=False)
E.label('PIÃO', EX.p(-1.25, 0.9, 1.5), 0.22, '#ffffff', f0=fpo, f1=a1)
E.sfx += [(fpo, 'whoosh_mid'), (flu2, 'ding')]

# b31 "Sem ela, ao longo de milhoes de anos, o eixo da Terra poderia balancar muito mais."  balanca
b = 31; a0, a1 = F[b]; fmi = WT('milhões', b); fba = WT('balançar', b)
E.cam(b, EX.p(0.0, -6.2, 2.6), EX.p(0.05, 1.8, 2.2), EX.p(0.05, -5.8, 2.6), EX.p(0.05, 1.8, 2.2), 22, 22, arc=False)
E.label('MILHÕES DE ANOS', EX.p(0.1, 1.6, 4.55), 0.24, '#ffd23a', f0=fmi, f1=a1)
E.sfx += [(a0 + 6, 'boom_reveal'), (fba, 'whoosh_mid')]; E.events.append(fba); E.shake.append((fba, 20, 0.015))

# b32 "Veroes de calor extremo e invernos de gelo, trocando de lugar no planeta."
b = 32; a0, a1 = F[b]; fca2 = WT('calor', b); fge = WT('gelo', b)
QUENTE = make('sphere', GX, (0.99, 0.99, 0.99), mat=toon('quente', '#ff5a2a', shade=1.0, emit=1.4, flat=True, alpha=True), segs=24, cut=lambda v: v.z < 0.3, parent=TILT, name='quente')
GELO = make('sphere', GX, (0.995, 0.995, 0.995), mat=toon('gelo', '#e8f6ff', shade=0.9), segs=24, cut=lambda v: v.z > -0.3, parent=TILT, name='gelo')
vis(QUENTE, [(0, 0), (fca2, 1), (a1, 0)]); vis(GELO, [(0, 0), (fge, 1), (a1, 0)])
E.cam(b, EX.p(-0.1, -4.8, 3.2), EX.p(0.0, 2.0, 3.0), EX.p(-0.05, -4.5, 3.15), EX.p(0.0, 2.0, 3.0), 23, 23, arc=False)
E.label('CALOR', (GX[0] - 0.45, GX[1] - 0.9, GX[2] + 1.35), 0.26, '#ff6b3a', f0=fca2, f1=a1)
E.label('GELO', (GX[0] + 0.15, GX[1] - 0.9, GX[2] - 1.45), 0.26, '#8fd8ff', f0=fge, f1=a1)
E.sfx += [(fca2, 'impact_soft'), (fge, 'glass')]

# b33 "Seu avo senta no barco encalhado e diz: o mar sempre teve dona."
b = 33; a0, a1 = F[b]; fdo = WT('dona', b)
E.S(AV, b, 'sit', PD.p(-2.0, 1.6, 0.0), expr=[(0, 'sad'), (max(0, fdo - a0 - 10), 'kind')], face='cam', off=-20)
E.S(VT, b, 'listen', PD.p(-0.9, 1.0, 0), expr='sad', face=AV)
E.cam(b, PD.p(-0.6, -2.4, 1.25), PD.p(-1.5, 1.4, 1.1), PD.p(-0.8, -1.9, 1.2), PD.p(-1.5, 1.4, 1.1), 26, 27)
E.sfx += [(fdo, 'ooh')]

# b34 "Agora, a parte que quase ninguem sabe."  espaco: a Lua de volta, de verdade
b = 34; a0, a1 = F[b]
E.cam(b, ES.p(0.0, -14.0, 9.0), ES.p(0, 0, 2.6), ES.p(-1.0, -13.0, 8.0), ES.p(0, 0, 2.6), 19, 19, arc=False)
for i in range(3): key(LUA_E, 'scale', i, [(0, 1.0), (a0, 0.0), (a0 + 6, 1.2), (a0 + 10, 1.0)])
E.label('NA VIDA REAL', ES.p(0.0, 0.0, 5.8), 1.1, '#ffd23a', f0=a0 + 4, f1=a1)
E.sfx += [(a0 + 2, 'boom_reveal')]; E.events.append(a0 + 4)

# b35 "A Lua ja' esta' indo embora. De verdade."  a orbita abre devagar
b = 35; a0, a1 = F[b]; fem = WT('embora', b)
E.cam(b, ES.p(1.0, -15.0, 11.0), ES.p(0, 0, 2.4), ES.p(0.5, -17.5, 12.5), ES.p(0, 0, 2.4), 18, 18, arc=False)
key(LUA_E, 'location', 0, [(0, 3.6), (fem - 6, 3.6), (a1, 5.2)])
for i in range(3): key(TRILHA, 'scale', i, [(0, 3.6), (fem - 6, 3.6), (a1, 5.2)])
E.label('INDO EMBORA', ES.p(0.0, 0.0, 6.6), 1.25, '#ff6b5b', f0=fem, f1=a1)
E.sfx += [(fem, 'whoosh_low')]

# b36 "Os astronautas da Apollo deixaram espelhos la' em cima."  superficie: modulo, bandeira, espelho
b = 36; a0, a1 = F[b]; fes = WT('espelhos', b)
E.cam(b, LS.p(3.5, -4.6, 1.6), LS.p(-1.0, 4.0, 1.0), LS.p(2.2, -2.2, 1.2), LS.p(0.6, 2.0, 0.6), 24, 26, arc=False)
E.label('APOLLO', LS.p(-2.6, 6.0, 3.0), 0.34, '#ffffff', f0=a0 + 6, f1=a1)
E.label('ESPELHO', LS.p(0.6, 2.0, 1.55), 0.22, '#7fc8ff', f0=fes, f1=a1)
E.sfx += [(a0 + 3, 'whoosh_mid'), (fes, 'ding')]

# b37 "Ate' hoje, cientistas disparam laser nesses espelhos e medem a distancia."  laser vai e volta
b = 37; a0, a1 = F[b]; fla2 = WT('laser', b); fdi = WT('distância', b)
grow(LAS1, fla2, fla2 + 10, F[38][1]); grow(LAS2, fla2 + 12, fla2 + 22, F[38][1])
fx.flash_at(fla2 + 10, tuple(LZ_B), R=0.5, life=8)
E.cam(b, LS.p(3.2, -2.6, 0.6), LS.p(0.4, 4.0, 2.4), LS.p(3.0, -2.2, 0.7), LS.p(-0.4, 8.0, 4.0), 22, 22, arc=False)
E.label('LASER', LS.p(-1.0, 8.0, 4.4), 0.32, '#3cff6a', f0=fla2 + 4, f1=a1)
E.sfx += [(fla2, 'whoosh_mid'), (fla2 + 10, 'ding'), (fdi, 'pop')]; E.events.append(fla2 + 10)

# b38 "Ela se afasta quase quatro centimetros por ano. Mais ou menos o quanto a sua unha cresce."
b = 38; a0, a1 = F[b]; fqu = WT('quatro', b); fun = WT('unha', b)
E.S(VT, b, 'look_wrist', SL.p(0.0, 0.8, 0), expr=[(0, 'curioso'), (fun - a0, 'shocked')], face='cam', off=10, side='L')
E.cam(b, SL.p(0.3, -3.3, 1.75), SL.p(0.05, 0.8, 1.75), SL.p(0.25, -3.0, 1.75), SL.p(0.05, 0.8, 1.72), 30, 30, arc=False)
E.label('3,8 CM', SL.p(0.05, 1.0, 2.62), 0.2, '#ffd23a', f0=fqu, f1=fun - 1)
E.label('POR ANO', SL.p(0.05, 1.0, 2.44), 0.14, '#ffd23a', f0=fqu + 4, f1=fun - 1)
E.label('= SUA UNHA', SL.p(0.05, 1.0, 2.55), 0.17, '#ffffff', f0=fun, f1=a1)
E.sfx += [(fqu, 'chaching'), (fun, 'pop')]

# b39 "Daqui a uns seiscentos milhoes de anos, ela vai parecer pequena demais para cobrir o Sol."
b = 39; a0, a1 = F[b]; fsm = WT('seiscentos', b); fpq = WT('pequena', b)
E.cam(b, (EC0[0], EC0[1] - 6.0, 3.0), (EC0[0], EC0[1] + 10, 3.0), (EC0[0], EC0[1] - 6.2, 3.0), (EC0[0], EC0[1] + 10, 3.0), 30, 30, arc=False)
E.label('600 MILHÕES', (EC0[0], EC0[1] + 2.0, 1.55), 0.26, '#ffd23a', f0=fsm, f1=a1)
E.label('DE ANOS', (EC0[0], EC0[1] + 2.0, 1.2), 0.2, '#ffd23a', f0=fsm + 4, f1=a1)
E.sfx += [(fsm, 'chaching'), (fpq, 'whoosh_low')]

# b40 "E os eclipses totais vao acabar sozinhos."
b = 40; a0, a1 = F[b]; fac = WT('acabar', b)
E.cam(b, (EC0[0], EC0[1] - 5.6, 3.0), (EC0[0], EC0[1] + 10, 3.0), (EC0[0], EC0[1] - 5.2, 3.0), (EC0[0], EC0[1] + 10, 3.0), 30, 30, arc=False)
E.label('FIM DO ECLIPSE TOTAL', (EC0[0], EC0[1] + 2.0, 1.45), 0.18, '#ff6b5b', f0=fac, f1=a1)
E.sfx += [(fac, 'impact_soft')]
vis(SOLE, [(0, 0), (F[27][0], 1), (F[28][0], 0), (F[39][0], 1), (F[41][0], 0)])

# b41 "Ou seja: voce nasceu na epoca certa para ver um."  praia, eclipse total no ceu; comemoram
b = 41; a0, a1 = F[b]; fce = WT('certa', b)
E.S(VT, b, 'point_up', PD.p(-7.2, 0.6, 0), expr='grin', face=PD.p(-6, 80, 30), f1=fce)
E.S(VT, b, 'cheer', PD.p(-7.2, 0.6, 0), expr='laugh', face='cam', off=-20, f0=fce)
E.S(AM, b, 'lookup', PD.p(-6.1, 1.0, 0), expr='happy', face=PD.p(-6, 80, 30))
E.cam(b, PD.p(-5.2, -3.8, 0.6), PD.p(-6.8, 8.0, 3.6), PD.p(-5.6, -3.2, 0.6), PD.p(-6.8, 12.0, 5.2), 20, 20, arc=False)
vis(SOLD, [(0, 0), (a0, 1), (a1, 0)]); vis(LUAD, [(0, 0), (a0, 1), (a1, 0)])
E.sfx += [(fce, 'ooh'), (fce, 'chaching')]; E.events.append(fce)

# b42 "Hoje a' noite, olha para cima. Ela ainda esta' la'. Por enquanto."  a Lua de volta no ceu da praia
b = 42; a0, a1 = F[b]; fpe = WT('enquanto', b)
E.S(VT, b, 'lookup', PN.p(-0.4, 0.6, 0), expr='happy', face=MOON_POS)
E.S(AV, b, 'lookup', PN.p(0.8, 0.9, 0), expr='kind', face=MOON_POS)
E.cam(b, PN.p(0.3, -3.6, 1.0), PN.p(0.2, 1.0, 1.5), PN.p(0.6, -4.4, 0.6), PN.p(3.0, 40.0, 14.0), 24, 22, arc=False)
E.sfx += [(a0 + 2, 'boom_reveal'), (fpe, 'impact_soft')]; E.events.append(a0 + 2)

# b43 "E se a Lua sumisse hoje, qual seria a primeira coisa que voce ia notar?"
b = 43; a0, a1 = F[b]
E.S(VT, b, 'think', PN.p(-0.4, 0.6, 0), expr='curioso', face='cam', off=-10)
E.S(AV, b, 'lookup', PN.p(0.8, 0.9, 0), expr='kind', face=MOON_POS)
E.cam(b, PN.p(-0.1, -2.6, 1.1), PN.p(-0.2, 0.6, 1.75), PN.p(-0.2, -2.1, 1.15), PN.p(-0.2, 0.6, 1.8), 26, 27, arc=False)
E.label('?', PN.p(-1.25, 1.2, 2.35), 0.6, '#ffd23a', f0=a0 + 30, f1=a1)
E.sfx += [(a0 + 30, 'pop')]

MOODS = {k: 'night' for k in range(E.nb)}
MOODS.update({7: 'dark', 9: 'dark', 10: 'dark', 8: 'explica', 11: 'space', 12: 'space', 15: 'explica', 16: 'explica', 17: 'dusk', 18: 'dusk', 20: 'explica', 21: 'explica',
              25: 'interior', 26: 'explica', 27: 'explica', 28: 'space', 29: 'explica', 30: 'explica', 31: 'explica', 32: 'explica', 33: 'dusk', 34: 'space', 35: 'space',
              36: 'space', 37: 'space', 38: 'interior', 39: 'explica', 40: 'explica', 41: 'dusk'})
E.finish(argv[0] if argv else 'export', MOODS)

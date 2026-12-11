"""E SE #03 - E Se Todo Mundo Pulasse ao Mesmo Tempo?   blender -b -P eps/ese_pulo.py -- export"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_pulo', 3)
WT = E.WT; F = E.F; NF = E.NF

RUA = L.set_rua((0, 0), seed=3)
CP = L.set_campo((400, 0), mood='day', seed=8, arvores=10, cerca=False)
EX = L.set_explica((-400, 0))
ES = L.set_espaco((0, 400))
fx = E.fxobj()

# ---------------- multidoes
C_RUA = L.crowd(-13, 13, 2.6, rows=4, ytier=1.1, s=1.9, seed=11)
C_CP = L.crowd(400 - 30, 400 + 30, 3.0, rows=16, ytier=1.3, s=1.9, seed=21, fill=0.95)
fp = E.WT('pulam', 0); f_pula = E.WT('pula', 4)
L.crowd_anim(C_RUA, NF, jumps=[fp, f_pula], cheer=[(F[9][0], F[9][1])], clap=[(F[4][0], f_pula - 4)])
L.crowd_anim(C_CP, NF, cheer=[(F[2][0], F[2][1])], seed=3)

# ---------------- objetos
BLOCO = L.weight_block(EX.p(0.0, 1.8, 0), w=2.4, h=1.6, txt='500 MILHÕES t', name='bloco')
f_ton = E.WT('toneladas', 3)
key(BLOCO, 'location', 2, [(0, 14.0), (f_ton - 14, 14.0), (f_ton, 0.0)], 'LINEAR')
TERRA_X = L.globe(EX.p(-1.35, 1.6, 1.25), 0.7, 'terra_bal', nuvens=False)
# gangorra: a Terra de um lado (desce), nos do outro (sobe)
GANG = M.empty('gang', EX.p(-0.5, 1.6, 1.0))
PIV = make('cone', EX.p(-0.5, 1.6, 0.5), (0.45, 0.45, 0.5), mat=toon('piv', '#c9ced6', shade=0.55, spec=True), ol=0.015, segs=4, smooth=False)
make('cube', EX.p(-0.5, 1.6, 1.02), (1.45, 0.12, 0.05), mat=toon('beam', '#9a6a40', shade=0.6, tex='wood'), ol=0.012, parent=GANG, smooth=False)
TINY = make('cube', EX.p(0.75, 1.6, 1.17), (0.12, 0.12, 0.1), mat=toon('tiny', '#4a4e57', shade=0.5, spec=True), ol=0.006, parent=GANG, smooth=False)
_TT = M.bpy.data.objects['terra_bal_tilt']; _TT.parent = GANG; _TT.location = (-0.85, 0, 0.77)
GANG.rotation_euler = (0, 0, 0)
f5 = F[5][0]
key(GANG, 'rotation_euler', 1, [(0, 0.0), (f5 + 8, 0.0), (f5 + 22, -0.42), (f5 + 26, -0.38)])
ATOMO = L.atom(ES.p(2.2, -1.0, 4.4), 0.55)
TERRA_E = L.globe(ES.p(-0.6, 1.0, 3.0), 2.2, 'terra_esp'); L.spin(TERRA_E, 0, NF, 0.5)

# ---------------- elenco
VT = E.hero(); AM = E.person('amiga', 'AM'); PF = E.person('prof', 'PF')
E.hand_prop(PF, 'paper', 'L')

# b0: "Oito bilhoes de pessoas pulam juntas, e a Terra nem sente."
b = 0; a0, a1 = F[b]
E.S(VT, b, 'jumpup', (-0.5, -0.4, 0), expr='laugh', face='cam', off=-10, f0=fp - 8, per=34)
E.S(VT, b, 'cheer', (-0.5, -0.4, 0), expr='happy', face='cam', f1=fp - 8)
E.S(AM, b, 'jumpup', (0.55, -0.2, 0), expr='grin', face='cam', off=10, f0=fp - 6, per=34)
E.S(AM, b, 'cheer', (0.55, -0.2, 0), expr='happy', face='cam', f1=fp - 6, ph=1.2)
E.cam(b, (0.3, -6.8, 0.9), (0, 2.0, 1.9), (0.2, -6.0, 1.0), (0, 2.0, 2.0), 22, 23)
E.label('8 BILHÕES', (0, 3.5, 4.3), 0.55, '#ffd23a', f0=a0 + 4, f1=a1)
for k in range(5): fx.puff(fp + 18, (-8 + k * 4, 2.5, 0.05), n=5, size=0.4, spread=1.4, up=0.3, life=26, seed=k)
E.sfx += [(fp + 16, 'impact_soft'), (fp, 'ooh')]; E.shake.append((fp + 16, 10, 0.02))

# b1: "Mas o problema de verdade seria outro."
b = 1; a0, a1 = F[b]
E.S(VT, b, 'talk', (-0.5, -0.4, 0), expr=[(0, 'laugh'), (25, 'curioso')], face=AM, tocam=0.5)
E.S(AM, b, 'laugh_point', (0.55, -0.2, 0), expr='laugh', face=VT, tocam=0.5)
E.two(b, (-0.5, -0.4, 0), (0.55, -0.2, 0), d=2.7, h=1.45, side=-0.3, l=30)

# b2: "Somos mais de oito bilhoes de pessoas."   (campo lotado, a camera sobe)
b = 2; a0, a1 = F[b]
E.cam(b, CP.p(0, -7, 2.0), CP.p(0, 6, 1.5), CP.p(0, -14, 13), CP.p(0, 10, 0), 24, 22, arc=False)
E.label('8.000.000.000', CP.p(0, 4, 6.5), 0.9, '#ffd23a', f0=a0 + 6, f1=a1, rot=(math.radians(60), 0, 0))
E.sfx += [(a0 + 6, 'ooh')]

# b3: "Juntas, pesamos mais de quinhentos milhoes de toneladas."   (o bloco cai do ceu)
b = 3; a0, a1 = F[b]
E.S(PF, b, 'present', EX.p(-1.0, -0.4, 0), expr='serious', face='cam', off=-15, side='L')
E.S(VT, b, 'shocked', EX.p(1.1, -0.6, 0), expr=[(0, 'curioso'), (f_ton - a0, 'shocked')], face='cam', off=15)
E.cam(b, EX.p(0, -5.4, 1.5), EX.p(0, 0.8, 1.55), EX.p(0, -5.0, 1.45), EX.p(0, 0.8, 1.5), 24, 25)
vis(BLOCO, [(0, 0), (a0, 1), (a1, 0)])
fx.puff(f_ton, EX.p(0, 2.6, 0.1), n=8, size=0.3, spread=1.6, up=0.3, life=24); fx.shockwave(f_ton, EX.p(0, 1.8, 0.05), R=3.5)
E.sfx += [(f_ton, 'boom')]; E.shake.append((f_ton, 14, 0.06)); E.events.append(f_ton)

# b4: "Todo mundo conta ate' tres, e pula!"   (3, 2, 1 e o pulo de verdade)
b = 4; a0, a1 = F[b]
E.S(VT, b, 'jumpup', (-0.5, -0.4, 0), expr='laugh', face='cam', f0=f_pula - 8, per=34)
E.S(VT, b, 'talk', (-0.5, -0.4, 0), expr='grin', face='cam', f1=f_pula - 8)
E.S(AM, b, 'jumpup', (0.55, -0.2, 0), expr='laugh', face='cam', f0=f_pula - 6, per=34)
E.S(AM, b, 'cheer', (0.55, -0.2, 0), expr='grin', face='cam', f1=f_pula - 6, ph=0.6)
E.cam(b, (-0.8, -5.8, 0.6), (0, 2.0, 2.0), (-0.3, -6.6, 0.7), (0, 2.0, 2.2), 21, 21)
n3 = max(6, (f_pula - a0) // 3)
for i, t in enumerate(('3', '2', '1')):
    E.label(t, (0, 3.0, 4.4), 1.2, '#ffffff', f0=a0 + i * n3, f1=a0 + (i + 1) * n3)
E.label('PULA!', (0, 3.0, 4.4), 1.0, '#ffd23a', f0=f_pula, f1=a1)
for k in range(7): fx.puff(f_pula + 17, (-12 + k * 4, 2.5, 0.05), n=6, size=0.45, spread=1.6, up=0.35, life=28, seed=k + 9)
E.sfx += [(f_pula + 16, 'boom'), (f_pula, 'ooh')]; E.shake.append((f_pula + 16, 16, 0.05)); E.events.append(f_pula)
E.notext.add(4)

# b5: "Acontece que a Terra pesa trilhoes de vezes mais que nos."   (gangorra: a Terra desce, nos subimos)
b = 5; a0, a1 = F[b]
E.S(PF, b, 'present', EX.p(1.5, -1.0, 0), expr='smug', face='cam', off=20, side='R')
E.cam(b, EX.p(0.0, -7.4, 2.0), EX.p(0.0, 1.0, 1.5), EX.p(0.1, -6.9, 1.9), EX.p(0.0, 1.0, 1.5), 22, 23)
vis(GANG, [(0, 0), (a0, 1), (a1, 0)]); vis(PIV, [(0, 0), (a0, 1), (a1, 0)])
E.label('NÓS', EX.p(0.62, 1.5, 1.85), 0.16, '#ffffff', f0=a0 + 24, f1=a1)
E.label('TRILHÕES DE VEZES', EX.p(0.0, 1.6, 3.3), 0.3, '#ffd23a', f0=a0 + 20, f1=a1)
E.sfx += [(a0 + 20, 'impact_soft')]

# b6: "Ela se mexeria menos que a largura de um atomo."   (espaco: o atomo do lado do planeta)
b = 6; a0, a1 = F[b]; fa = WT('átomo', b); fl = WT('largura', b)
E.cam(b, ES.p(0.6, -9.5, 4.2), ES.p(0.6, 0, 3.6), ES.p(1.5, -6.2, 4.4), ES.p(1.6, -0.9, 4.2), 26, 28, arc=False)
E.pop(ATOMO, fl - 6)
key(ATOMO, 'rotation_euler', 2, [(0, 0), (NF, 9.0)])
E.label('< 1 ÁTOMO', ES.p(1.85, -1.0, 5.25), 0.24, '#ffd23a', f0=fl, f1=a1)
E.sfx += [(fa, 'pop')]

# b7: "Se todos se juntassem num lugar so', o caos seria a volta."
b = 7; a0, a1 = F[b]
E.S(PF, b, 'talk', CP.p(-0.55, -1.0, 0), expr='serious', face=VT, tocam=0.5)
E.S(VT, b, 'scared', CP.p(0.6, -1.3, 0), expr='worried', face=PF, tocam=0.5)
E.cam(b, CP.p(0.1, -5.2, 1.5), CP.p(0, 2.0, 1.7), CP.p(0.2, -4.6, 1.6), CP.p(0, 2.0, 1.8), 24, 25)

# b8: "Bilhoes de pessoas sem estrada, comida ou agua para voltar."
b = 8; a0, a1 = F[b]
E.S(VT, b, 'tired', CP.p(0.5, -1.3, 0), expr='panting', face='cam', off=15)
E.S(PF, b, 'present', CP.p(-0.6, -1.0, 0), expr='worried', face='cam', off=-15, side='L')
E.cam(b, CP.p(-0.4, -5.6, 1.6), CP.p(0, 1.5, 1.9), CP.p(-0.2, -5.0, 1.7), CP.p(0, 1.5, 2.0), 23, 24)
for i, w in enumerate(('estrada', 'comida', 'água')):
    fw = WT(w, b); E.label('SEM ' + w.upper(), CP.p(0, 0.5, 3.6 - i * 0.45), 0.26, ['#ff6b5b', '#ffb43a', '#5fb6ff'][i], f0=fw, f1=a1)
    E.sfx.append((fw, 'pop'))

# b9: "Pode pular ai'. Agora imagina que..."
b = 9; a0, a1 = F[b]
E.S(VT, b, 'jumpup', (-0.2, -0.6, 0), expr='laugh', face='cam', per=30)
E.S(AM, b, 'cheer', (0.75, -0.2, 0), expr='grin', face='cam', ph=0.4)
E.cam(b, (0.6, -3.6, 1.3), (0.2, 0, 1.7), (0.4, -3.2, 1.25), (0.2, 0, 1.75), 26, 27)

E.finish(argv[0] if argv else 'export', {0: 'day', 1: 'day', 2: 'day', 3: 'explica', 4: 'day', 5: 'explica', 6: 'space', 7: 'day', 8: 'dusk', 9: 'day'})

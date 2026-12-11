"""E SE #05 - E Se Voce Cavasse um Buraco Ate o Outro Lado da Terra?   blender -b -P eps/ese_buraco.py -- export"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_buraco', 5)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
INK = toon('ink', '#1d1418', flat=True)

# ---------------- cenarios
CN = L.set_campo((0, 0), mood='day', seed=5, cerca=True)                        # quintal onde ele cava
KO = L.set_campo((0, 400), mood='day', seed=8, arvores=10, cerca=False, grama='#e6edf2')   # Russia: neve e o poco tampado
EX = L.set_explica((-400, 0), col='#3b1d14', line='#6b3a24')                    # estudio (calor / camadas)
MR = L.set_mar((400, 0), mood='day', areia=False, seed=4)                       # meio do Pacifico
TN = M.empty('tunel_o', (0, -400, 0))                                           # dentro do tunel
M.sky_dome((0, -400, 0), 40, '#120a06', '#2a160c', 'sky_tunel')

# quintal: buraco + monte de terra
HOLE = (0.55, 0.45, 0); DIG = (0.55, 1.3, 0)
make('cylcap', (HOLE[0], HOLE[1], 0.012), (0.62, 0.62, 0.01), mat=INK, segs=28, name='buraco')
make('torus:0.25', (HOLE[0], HOLE[1], 0.03), (0.66, 0.66, 0.66), mat=toon('terra', '#7a4a2a', shade=0.6, tex='dirt'), ol=0.01, segs=28)
for i in range(7): make('sphere', (1.85 + 0.25 * math.cos(i), 1.5 + 0.2 * math.sin(i * 1.7), 0.1), (0.45 - i * 0.04, 0.4, 0.32 - i * 0.03), mat=toon('terra', '#7a4a2a', shade=0.6, tex='dirt'), ol=0.012, segs=14)
# Russia: tampa de metal soldada no chao de concreto
KC = KO.p(0.3, 1.1, 0)
make('cube', (KC[0], KC[1], 0.04), (0.8, 0.8, 0.04), mat=toon('concreto', '#a7a39b', shade=0.7, tex='concrete'), ol=0.012, smooth=False)
CAP = make('cylcap', (KC[0], KC[1], 0.2), (0.32, 0.32, 0.12), mat=toon('ferrugem', '#8c4a26', shade=0.55, tex='metal'), ol=0.015, segs=24)
for k in range(8): make('sphere', (KC[0] + 0.27 * math.cos(k * 0.785), KC[1] + 0.27 * math.sin(k * 0.785), 0.33), (0.03, 0.03, 0.03), mat=toon('parafuso', '#4a3a30', shade=0.5), segs=8)
# estudio: termometro
TX = EX.p(1.15, 0.6, 0)
TERM = M.empty('termometro', (TX[0], TX[1], 0))
make('cylcap', (TX[0], TX[1], 1.75), (0.16, 0.16, 1.2), mat=toon('vidro', '#e9f4ff', shade=0.85), ol=0.015, parent=TERM, segs=18)
make('sphere', (TX[0], TX[1], 0.45), (0.3, 0.3, 0.3), mat=toon('merc', '#e2382f', shade=0.7), ol=0.015, parent=TERM, segs=18)
MERC = make('cube', (TX[0], TX[1] - 0.05, 0.6), (0.09, 0.09, 1.0), mat=toon('merc', '#e2382f', shade=0.7), parent=TERM, smooth=False, name='merc_col')
for k in range(7): make('cube', (TX[0] - 0.17, TX[1] - 0.15, 0.9 + k * 0.28), (0.07, 0.01, 0.01), mat=INK, parent=TERM, smooth=False)
# estudio: Terra cortada ao meio (camadas)
DC = EX.p(0.35, 1.2, 2.85)
CORTE = M.empty('corte', DC)
for R_, c, em in ((1.55, '#7b5236', 0), (1.42, '#e0662a', 0), (0.85, '#f2a93a', 0.4), (0.45, '#fff1a0', 1.2)):
    make('cylcap', DC, (R_, R_, 0.04 + (1.6 - R_) * 0.02), rot=(math.pi / 2, 0, 0), mat=toon('cam' + c, c, shade=0.75, flat=em > 0, emit=em) if em else toon('cam' + c, c, shade=0.72), ol=0.015, parent=CORTE, segs=40)
make('cube', (DC[0], DC[1] - 0.12, DC[2] + 0.78), (0.035, 0.01, 0.78), mat=INK, parent=CORTE, smooth=False)    # o buraco ate o centro
SETA = make('cone', (DC[0] - 0.25, DC[1] - 0.14, DC[2] + 0.2), (0.09, 0.09, 0.14), rot=(math.pi, 0, 0), mat=toon('seta', '#ffd23a', flat=True), parent=CORTE, segs=10)
make('cube', (DC[0] - 0.25, DC[1] - 0.14, DC[2] + 0.95), (0.025, 0.01, 0.62), mat=toon('seta', '#ffd23a', flat=True), parent=CORTE, smooth=False)
NUCLEO = make('sphere', (DC[0], DC[1] - 0.2, DC[2]), (0.5, 0.5, 0.5), mat=toon('brilho', '#fff3b0', flat=True, emit=2.5), segs=20, name='nucleo_brilho')
SOL = M.empty('sol', EX.p(1.45, 1.0, 4.35))
make('sphere', EX.p(1.45, 1.0, 4.35), (0.55, 0.55, 0.55), mat=toon('sol', '#ffc02e', flat=True, emit=2.2), ol=0.02, parent=SOL, segs=28)
for k in range(10): make('cone', EX.p(1.45 + 0.8 * math.cos(k * 0.628), 1.0, 4.35 + 0.8 * math.sin(k * 0.628)), (0.08, 0.08, 0.16), rot=(0, math.pi / 2 - k * 0.628, 0), mat=toon('sol', '#ffc02e', flat=True, emit=2.2), parent=SOL, segs=8)
# tunel: aneis de terra passando para cima cada vez mais rapido
RINGS = []
for k in range(20):
    c = ['#2e180c', '#d98a3a', '#5a3018', '#f2b25a'][k % 4]
    RINGS.append(make('torus:0.12', (0, -400, 0), (3.6, 3.6, 3.6), mat=toon('tun' + c, c, shade=0.6, tex='dirt'), ol=0.02, segs=36, name='anel%d' % k))
b6a, b6b = F[6][0], F[6][1]
for k, o in enumerate(RINGS):
    KZ = []
    for f in range(b6a - 2, b6b + 2, 2):
        g = max(0, f - b6a); d = 0.06 * g + 0.0016 * g * g    # aceleracao
        KZ.append((f, -9.0 + ((k * 1.0 + d) % 20.0)))
    key(o, 'location', 2, KZ)
# Pacifico: buraco no meio do mar com espuma
HP = MR.p(0, 1.2, 0)
make('cylcap', (HP[0], HP[1], 0.14), (0.7, 0.7, 0.02), mat=INK, segs=28, name='buraco_mar')
make('torus:0.1', (HP[0], HP[1], 0.15), (0.74, 0.74, 0.74), mat=toon('espuma', '#dff1ff', shade=0.85), segs=28)

# ---------------- elenco
VT = E.hero(); AM = E.person('amiga', 'AM'); PF = E.person('prof', 'PF'); AV = E.person('avo', 'AV')
PA = E.hand_prop(VT, 'shovel', 'R')
vis(PA, [(0, 1), (F[1][0], 0), (F[9][0], 1)])
E.hat(AV, 'capacete', '#f2c12e')
E.hand_prop(PF, 'paper', 'L')

# b0: "Um buraco atravessando a Terra sairia no meio do Pacifico."   (ele cava; agua do mar espirra do buraco)
b = 0; a0, a1 = F[b]; fp = WT('Pacífico', b)
E.S(VT, b, 'dig', DIG, expr=[(0, 'happy'), (fp - a0, 'shocked')], face=(HOLE[0], HOLE[1], 0), f1=fp)
E.S(VT, b, 'shocked', DIG, expr='shocked', face='cam', off=-25, f0=fp)
E.cam(b, (0.7, -3.9, 1.6), (0.55, 0.8, 1.1), (0.6, -3.4, 1.8), (0.55, 0.8, 1.2), 24, 24, evk=0.06)
for k in range(9): fx.splash(fp + k * 3, (HOLE[0], HOLE[1], 0.2), n=12, speed=3.2 + 0.2 * k, seed=k, size=0.08)
E.label('PACÍFICO', (-0.3, 1.0, 2.3), 0.22, '#5fb6ff', f0=fp, f1=a1)
E.sfx += [(a0 + 6, 'dig'), (a0 + 30, 'dig'), (fp, 'splash')]; E.events.append(fp)

# b1: "E quem pulasse nele cairia para sempre."   (ele pula no buraco; a amiga em choque)
b = 1; a0, a1 = F[b]; fj = WT('pulasse', b)
def queda(f, a0=a0, fj=fj):
    if f < fj: return DIG
    g = f - fj
    y = lerp(DIG[1], HOLE[1], ss(0, 12, g)); z = 0.9 * math.sin(math.pi * min(1, g / 16.0)) if g < 16 else -0.028 * (g - 16) ** 2
    return (HOLE[0], y, max(-4.0, z))
E.S(VT, b, 'jumpup', queda, expr=[(0, 'laugh'), (fj - a0 + 14, 'scared')], face='cam', off=-20)
E.S(AM, b, 'shocked', (-0.55, 0.2, 0), expr=[(0, 'happy'), (fj - a0 + 6, 'shocked')], face=(HOLE[0], HOLE[1], 0), tocam=0.55)
E.cam(b, (0.1, -4.4, 1.6), (0.1, 0.7, 1.2), (0.2, -4.0, 1.9), (0.35, 0.6, 0.8), 24, 24)
E.sfx += [(fj, 'whoosh_mid'), (fj + 18, 'whoosh_low')]

# b2: "O buraco mais fundo do mundo tem doze quilometros, na Russia."   (poco de Kola tampado)
b = 2; a0, a1 = F[b]; fd = WT('doze', b); fr = WT('Rússia', b)
E.S(AV, b, 'present', KO.p(-0.45, -0.1, 0), expr='proud', face='cam', off=20, side='L')
E.S(VT, b, 'think', KO.p(-1.25, -0.3, 0), expr='curioso', face=(KC[0], KC[1], 0), tocam=0.6)
E.cam(b, KO.p(0.0, -4.8, 1.5), KO.p(-0.1, 0.6, 1.1), KO.p(-0.05, -4.3, 1.4), KO.p(0.0, 0.6, 1.0), 24, 24)
E.label('12 KM', (KC[0] + 0.0, KC[1] + 0.3, 2.85), 0.34, '#ffd23a', f0=fd, f1=a1)
E.label('RÚSSIA', (KC[0] + 0.0, KC[1] + 0.3, 2.5), 0.22, '#ffffff', f0=fr, f1=a1)
E.sfx += [(fd, 'pop'), (fr, 'pop')]

# b3: "La embaixo, faz cento e oitenta graus."   (termometro sobe; ele sua)
b = 3; a0, a1 = F[b]; fg = WT('cento', b)
E.S(PF, b, 'present', EX.p(0.25, 0.3, 0), expr='serious', face='cam', off=-15, side='R')
E.S(VT, b, 'tired', EX.p(-0.85, -0.3, 0), expr='panting', face='cam', off=15)
E.cam(b, EX.p(0.1, -5.6, 1.8), EX.p(0.2, 0.6, 1.85), EX.p(0.15, -5.1, 1.8), EX.p(0.25, 0.6, 1.9), 24, 24)
vis(TERM, [(0, 0), (a0, 1), (a1, 0)])
key(MERC, 'scale', 2, [(0, 0.15), (a0, 0.15), (fg, 0.3), (fg + 22, 1.35), (a1, 1.35)])
key(MERC, 'location', 2, [(0, 0.6), (a0, 0.6)])
E.label('180°C', (TX[0] - 0.2, TX[1] - 0.2, 3.3), 0.34, '#ff6b5b', f0=fg + 10, f1=a1)
for k in range(4): fx.puff(fg + k * 8, EX.p(-0.85, -0.3, 2.3), n=2, size=0.1, spread=0.3, up=0.6, life=20, seed=k)
E.sfx += [(fg, 'whoosh_mid'), (fg + 12, 'ding')]

# b4: "O centro da Terra fica a mais de seis mil quilometros."   (corte da Terra com a seta ate o centro)
b = 4; a0, a1 = F[b]; fs = WT('seis', b)
E.S(PF, b, 'point', EX.p(-1.0, -0.2, 0), expr='serious', face='cam', off=-30, side='R')
E.cam(b, EX.p(-0.1, -6.2, 2.4), EX.p(0.0, 1.0, 2.5), EX.p(0.0, -5.6, 2.5), EX.p(0.1, 1.0, 2.6), 24, 24)
vis(CORTE, [(0, 0), (a0, 1), (F[5][1], 0)])
E.pop(SETA, fs, F[5][1])
E.label('6.000 KM', (DC[0], DC[1] - 0.3, DC[2] + 1.95), 0.3, '#ffd23a', f0=fs, f1=a1)
E.sfx += [(a0 + 3, 'whoosh_low'), (fs, 'pop')]; E.events.append(fs)

# b5: "E e' quase tao quente quanto a superficie do Sol."   (o nucleo acende; o Sol aparece do lado)
b = 5; a0, a1 = F[b]; fsol = WT('Sol', b); fq = WT('quente', b)
E.S(VT, b, 'shocked', EX.p(-0.95, -0.4, 0), expr='shocked', face='cam', off=-20)
E.cam(b, EX.p(0.2, -6.4, 2.6), EX.p(0.45, 1.0, 2.9), EX.p(0.3, -6.0, 2.7), EX.p(0.5, 1.0, 3.0), 24, 24, arc=False)
vis(NUCLEO, [(0, 0), (fq, 1), (a1, 0)])
key(NUCLEO, 'scale', 0, [(fq, 0.6), (fq + 6, 1.2), (fq + 14, 1.0)])
E.pop(SOL, fq + 4, a1)
key(SOL, 'rotation_euler', 1, [(a0, 0), (a1, 0.6)])
E.label('≈', EX.p(1.05, 0.7, 3.6), 0.4, '#ffffff', f0=WT('quanto', b), f1=a1)
E.sfx += [(fq, 'whoosh_mid'), (fq + 4, 'boom_reveal')]; E.events.append(fq + 4)

# b6: "Acontece que, se desse para pular, voce cairia cada vez mais rapido."   (dentro do tunel: as paredes passam cada vez mais rapido)
b = 6; a0, a1 = F[b]; fr6 = WT('rápido', b)
E.S(VT, b, 'cheer', (0, -400, 0.2), expr='scared', face='cam', ph=0.3)
E.cam(b, (0.25, -402.5, 1.4), (0, -400, 1.3), (0.1, -402.3, 1.3), (0, -400, 1.25), 24, 23, arc=False)
for k in range(10): fx.gust(a0 + k * 6, (0.6 - 0.12 * k, -400.4, 2.6), (0, 0, 2.5 + 0.4 * k), seed=k)
E.shake.append((fr6 - 4, 30, 0.03))
E.sfx += [(a0, 'whoosh_low'), (fr6, 'whoosh_mid')]

# b7: "Sairia do outro lado em uns quarenta minutos."   (no meio do mar: ele sai voando do buraco)
b = 7; a0, a1 = F[b]; fm = WT('quarenta', b)
T7 = a0 + 6
def sobe(f):
    g = max(0, f - T7); z = -2.2 + 4.0 * ss(0, 18, g) - 0.0 * g
    return (HP[0], HP[1], min(1.8, z))
def cai(f):
    g = f - F[8][0]; z = 1.8 + 0.04 * min(g, 18) - 0.012 * max(0, g - 10) ** 2
    return (HP[0], HP[1], max(-3.0, z))
E.S(VT, b, 'cheer', sobe, expr='laugh', face='cam', ph=0.2)
E.cam(b, MR.p(0.1, -4.6, 1.6), MR.p(0.0, 1.2, 2.2), MR.p(0.0, -4.4, 1.8), MR.p(0.0, 1.2, 2.5), 22, 22, arc=False)
for k in range(5): fx.splash(T7 + 4 + k * 2, (HP[0], HP[1], 0.2), n=12, speed=3.0, seed=k + 20, size=0.08)
E.label('40 MIN', MR.p(0.0, 1.6, 4.3), 0.36, '#ffd23a', f0=fm, f1=a1)
E.sfx += [(T7 + 4, 'splash'), (fm, 'ding')]

# b8: "E, sem ninguem para segurar, cairia de volta."   (no alto ele tenta se agarrar no nada e cai de novo)
b = 8; a0, a1 = F[b]; fv = WT('volta', b)
E.S(VT, b, 'scared', cai, expr='scared', face='cam', ph=0.5)
E.cam(b, MR.p(-0.4, -4.4, 2.2), MR.p(0.0, 1.2, 2.4), MR.p(-0.2, -4.2, 1.6), MR.p(0.0, 1.2, 1.0), 22, 22, arc=False)
fz = F[8][0] + 22
fx.splash(fz + 8, (HP[0], HP[1], 0.2), n=16, speed=3.0, seed=40, size=0.08)
E.sfx += [(a0 + 4, 'whoosh_mid'), (fz + 8, 'splash')]

# b9: "Ninguem conseguiu ainda. Mas imagina que..."   (de volta ao quintal: ele olha o buraco e pega a pa de novo)
b = 9; a0, a1 = F[b]
E.S(VT, b, 'think', DIG, expr='curioso', face='cam', f1=a0 + 30)
E.S(VT, b, 'dig', DIG, expr='grin', face=(HOLE[0], HOLE[1], 0), f0=a0 + 30)
E.S(AM, b, 'facepalm', (-0.5, 0.35, 0), expr='smug', face='cam', off=20)
E.cam(b, (0.0, -4.4, 1.6), (0.05, 0.7, 1.3), (0.3, -3.7, 1.6), (0.3, 0.8, 1.15), 24, 24)

E.finish(argv[0] if argv else 'export', {0: 'day', 1: 'day', 2: 'day', 3: 'explica', 4: 'explica', 5: 'explica', 6: 'dark', 7: 'day', 8: 'day', 9: 'dusk'})

"""E SE #04 - E Se Ninguem Precisasse Dormir?   blender -b -P eps/ese_sono.py -- export"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_sono', 4)
WT = E.WT; F = E.F; NF = E.NF

QT = L.set_sala((0, 0), parede='#cfd8ea', chao='#a8744a', janela_noite=True)          # quarto do heroi (noite)
RN = L.set_rua((400, 0), mood='night', seed=6)                                          # cidade acordada
EX = L.set_explica((-400, 0), col='#3a1f4e', line='#6a3f8e')                            # estudio (cerebro)
SL = L.set_sala((0, 400), parede='#e8d9b0', chao='#8a5a3a', janela_noite=False, seed=4)  # sala de 1964
fx = E.fxobj()

# quarto: cama, criado-mudo, TV
P3.bed(QT.o.x + 2.3, QT.o.y + 1.9, rz=math.pi, blanket='#6a4fb0')
P3.nightstand(QT.o.x + 3.4, QT.o.y + 2.5)
TV = L.tv(QT.p(-3.7, 2.95, 1.25), 1.2, 0.75, '#7fd0ff')
L.sofa(QT.p(-3.2, 1.3, 0), rz=0.0, col='#3c6fb0')
# cidade a noite: multidao e luzes
C_RN = L.crowd(400 - 12, 400 + 12, 2.6, rows=3, ytier=1.2, s=1.9, seed=31)
L.crowd_anim(C_RN, NF, cheer=[(F[2][0], F[2][1])], clap=[(F[1][0], F[1][1])], seed=2)
for k in range(10):
    make('sphere', RN.p(-12 + k * 2.6, 3.6, 4.6 + (k % 3) * 0.4), (0.22, 0.22, 0.22), mat=toon('lamp%d' % (k % 3), ['#ffd46b', '#ff7fb0', '#7fd0ff'][k % 3], flat=True, emit=2.0), segs=10)
make('cylcap', RN.p(0, 3.6, 4.7), (13, 0.012, 0.012), rot=(0, math.pi / 2, 0), mat=toon('fio', '#1d1418', flat=True), segs=6)
# sala de 1964: calendario, mesa, relogio
CAL = [L.calendar(SL.p(-0.8, 3.1, 2.95), '%d' % d, 0.95, name='cal%d' % d) for d in range(1, 12)]
CAL64 = L.calendar(SL.p(1.2, 3.1, 2.0), '1964', 0.95, name='cal64', col='#2f6fd6')
P3.table(SL.o.x - 1.6, SL.o.y + 1.8); P3.chair(SL.o.x - 1.0, SL.o.y + 1.2, rz=0.3)
# estudio: cerebro + vassoura de brilho (faxina)
CER = L.brain(EX.p(0, 1.4, 2.75), 0.85)
# alucinacoes (coisas que nao existem)
GAL = L.chicken(SL.p(0.8, 0.0, 1.85), s=1.0, name='galinha_alu')
key(GAL, 'location', 2, [(f, 1.85 + 0.15 * math.sin(f * 0.15)) for f in range(F[6][0], F[6][1], 3)])
key(GAL, 'rotation_euler', 2, [(F[6][0], 0.0), (F[6][1], 6.0)])
vis(GAL, [(0, 0), (F[6][0] + 18, 1), (F[6][1], 0)])
PEIXE = M.empty('peixe_alu', SL.p(-0.72, 0.2, 2.05))
make('sphere', SL.p(-0.72, 0.2, 2.05), (0.3, 0.12, 0.2), mat=toon('fish', '#ff7f2a', shade=0.65), ol=0.01, parent=PEIXE, segs=16)
make('cone', SL.p(-1.07, 0.2, 2.05), (0.18, 0.05, 0.18), rot=(0, math.pi / 2, 0), mat=toon('fish', '#ff7f2a', shade=0.65), ol=0.01, parent=PEIXE, segs=4)
make('sphere', SL.p(-0.5, 0.09, 2.1), (0.035, 0.02, 0.035), mat=toon('ink', '#1d1418', flat=True), parent=PEIXE, segs=8)
key(PEIXE, 'location', 2, [(f, 2.05 + 0.12 * math.sin(f * 0.11)) for f in range(F[6][0], F[6][1], 3)])
vis(PEIXE, [(0, 0), (F[6][0] + 30, 1), (F[6][1], 0)])

# ---------------- elenco
VT = E.hero(); AM = E.person('amiga', 'AM'); RA = E.person('rafa', 'RA'); PF = E.person('prof', 'PF')
CUP = E.hand_prop(VT, 'cup', 'R', col='#e2382f')
TOUCA = E.hat(VT, 'touca', '#9b7cf0', '#ffffff')
vis(CUP, [(0, 1), (F[1][0], 0)])
E.hand_prop(PF, 'paper', 'L')

# b0: "Ninguem precisa mais dormir, e voce ganha 25 anos acordado."   (quarto: larga a cama, festa com cafe)
b = 0; a0, a1 = F[b]; f25 = WT('ganha', b)
E.S(VT, b, 'cheer', QT.p(0.0, -0.3, 0), expr='laugh', face='cam', off=-10)
E.cam(b, QT.p(0.4, -4.8, 1.5), QT.p(0.15, 0.8, 1.7), QT.p(0.25, -4.2, 1.5), QT.p(0.1, 0.8, 1.75), 24, 24)
E.label('+25 ANOS', QT.p(0.1, 0.6, 2.62), 0.3, '#ffd23a', f0=f25, f1=a1)
E.sfx += [(f25, 'chaching')]; E.events.append(f25)

# b1: "Mas o preco disso aparece em poucos dias."   (rua a noite: todos com sono)
b = 1; a0, a1 = F[b]
E.S(VT, b, 'sleep_stand', RN.p(-0.5, -0.3, 0), expr='sleep', face='cam', off=-10)
E.S(AM, b, 'sleep_stand', RN.p(0.5, -0.3, 0), expr='sad', face='cam', off=10)
E.cam(b, RN.p(0.1, -4.6, 1.4), RN.p(0, 0.6, 1.6), RN.p(0.0, -4.1, 1.4), RN.p(0, 0.6, 1.6), 24, 24)
E.sfx += [(a0 + 10, 'whoosh_low')]

# b2: "Cidades funcionariam vinte e quatro horas por dia."
b = 2; a0, a1 = F[b]
E.S(VT, b, 'cheer', RN.p(-0.5, -0.3, 0), expr='laugh', face='cam')
E.S(AM, b, 'cheer', RN.p(0.5, -0.3, 0), expr='grin', face='cam', ph=1.0)
E.cam(b, RN.p(-1.0, -6.3, 1.0), RN.p(0, 2.0, 2.3), RN.p(0.6, -6.0, 1.1), RN.p(0, 2.0, 2.4), 21, 21)
E.sfx += [(a0 + 4, 'ooh')]

# b3: "Daria para aprender tres linguas e ver todas as series."   (sofa + TV; ola/hello/hola)
b = 3; a0, a1 = F[b]; fl = WT('línguas', b); fs = WT('séries', b)
E.S(VT, b, 'talk', QT.p(-1.4, -0.4, 0), expr='happy', face=AM, tocam=0.6)
E.S(AM, b, 'present', QT.p(-0.3, -0.1, 0), expr='grin', face='cam', off=-30, side='R')
E.cam(b, QT.p(-1.0, -4.8, 1.7), QT.p(-0.9, 1.2, 1.7), QT.p(-0.9, -4.3, 1.7), QT.p(-0.9, 1.4, 1.7), 24, 24)
for i, w in enumerate(('OLÁ', 'HELLO', 'HOLA')):
    E.label(w, QT.p(-1.75 + i * 0.85, 1.0, 2.95 - (i % 2) * 0.32), 0.22, ['#ffd23a', '#7fd0ff', '#ff7fb0'][i], f0=fl - 6 + i * 5, f1=a1)
E.sfx += [(fl, 'pop'), (fs, 'pop')]

# b4: "Em 1964, um estudante americano resolveu testar."   (sala de 1964: Randy acena)
b = 4; a0, a1 = F[b]
E.S(RA, b, 'wave', SL.p(-0.3, 0.0, 0), expr='grin', face='cam', off=10)
E.cam(b, SL.p(0.4, -4.8, 1.6), SL.p(0.4, 1.2, 1.7), SL.p(0.3, -4.1, 1.6), SL.p(0.4, 1.2, 1.7), 24, 25)
vis(CAL64, [(0, 0), (a0, 1), (a1, 0)])
E.sfx += [(a0 + 4, 'whoosh_mid')]

# b5: "Randy Gardner ficou onze dias seguidos acordado."   (o calendario passa: dia 1 ... dia 11)
b = 5; a0, a1 = F[b]; f11 = WT('onze', b)
E.S(RA, b, 'talk', SL.p(-0.3, 0.0, 0), expr=[(0, 'grin'), (f11 - a0, 'panting')], face=PF, tocam=0.6)
E.S(PF, b, 'cross', SL.p(-1.5, 0.3, 0), expr='curioso', face=RA, tocam=0.5)
E.cam(b, SL.p(-0.3, -5.2, 1.7), SL.p(-0.2, 1.0, 1.75), SL.p(-0.1, -4.6, 1.7), SL.p(-0.1, 1.0, 1.75), 24, 25)
step = max(3, (a1 - a0 - 10) // 11)
for d in range(11):
    t0 = a0 + d * step; t1 = a0 + (d + 1) * step if d < 10 else a1
    vis(CAL[d], [(0, 0), (t0, 1), (t1, 0)])
E.sfx += [(a0 + d * step, 'clink') for d in range(0, 11, 2)]

# b6: "Acontece que ele esquecia palavras e via coisas que nao existiam."   (alucinacoes flutuando)
b = 6; a0, a1 = F[b]; fv = WT('via', b)
E.S(RA, b, 'scared', SL.p(-0.1, -0.2, 0), expr=[(0, 'curioso'), (fv - a0, 'shocked')], face='cam', ph=0.5)
E.cam(b, SL.p(0.2, -4.5, 1.75), SL.p(0.0, 0.3, 1.85), SL.p(0.15, -4.1, 1.8), SL.p(0.0, 0.3, 1.9), 26, 26)
for k in range(5): fx.sparks(fv + k * 6, SL.p(-0.8 + k * 0.4, 0.2, 2.5), n=6, speed=0.8, seed=k, up=0.4)
E.sfx += [(fv, 'whoosh_mid')]

# b7: "Dormindo, o cerebro faz uma faxina do que acumulou no dia."   (cerebro brilha e solta a sujeira)
b = 7; a0, a1 = F[b]; ff = WT('faxina', b)
E.S(PF, b, 'present', EX.p(-0.75, -0.6, 0), expr='serious', face='cam', off=-15, side='L')
E.S(VT, b, 'think', EX.p(0.8, -0.7, 0), expr='curioso', face=PF, tocam=0.6)
E.cam(b, EX.p(0, -6.6, 2.0), EX.p(0, 0.8, 2.0), EX.p(0.05, -6.1, 2.0), EX.p(0, 0.8, 2.05), 24, 24)
for k in range(6):
    fx.puff(ff + k * 5, EX.p(-0.8 + k * 0.3, 1.0, 3.2), n=3, size=0.18, spread=0.5, up=0.9, life=26, seed=k + 3)
    fx.sparks(ff + k * 5, EX.p(-0.6 + k * 0.25, 1.0, 3.3), n=5, speed=1.2, seed=k + 7, up=1.2)
key(CER, 'rotation_euler', 2, [(0, 0.0), (a0, -0.18), (a1, 0.18)])
E.sfx += [(ff, 'swish'), (ff + 12, 'swish')]; E.events.append(ff)

# b8: "Se esta' vendo isso de madrugada, vai dormir. E imagina que..."   (boceja e cai na cama)
b = 8; a0, a1 = F[b]; fdorm = WT('dormir', b)
E.S(VT, b, 'yawn', QT.p(1.0, -0.2, 0), expr='sleep', face='cam', off=-20, f1=fdorm)
E.S(VT, b, 'lie_back', QT.p(2.3, 0.5, 0.45), expr='sleep', f0=fdorm)
vis(TOUCA, [(0, 0), (a0, 1)])
E.cam(b, QT.p(0.2, -3.6, 1.8), QT.p(1.4, 1.0, 1.2), QT.p(0.9, -2.6, 2.4), QT.p(2.2, 1.6, 0.8), 26, 28)
E.label('ZZZ', QT.p(2.6, 1.6, 1.9), 0.3, '#ffffff', f0=fdorm + 12, f1=a1)
E.sfx += [(fdorm, 'impact_soft')]

E.finish(argv[0] if argv else 'export', {0: 'interior', 1: 'night', 2: 'night', 3: 'interior', 4: 'interior', 5: 'interior', 6: 'interior', 7: 'explica', 8: 'night'})

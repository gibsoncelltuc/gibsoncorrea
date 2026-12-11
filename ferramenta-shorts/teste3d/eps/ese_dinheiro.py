"""E SE #06 - E Se o Dinheiro Sumisse do Mundo?   blender -b -P eps/ese_dinheiro.py -- export"""
import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector, P3
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_dinheiro', 6)
WT = E.WT; F = E.F; NF = E.NF
fx = E.fxobj()
INK = toon('ink', '#1d1418', flat=True)

# ---------------- cenarios
RU = L.set_rua((0, 0), mood='day', seed=3)                                    # rua: o dinheiro some
PD = L.set_sala((400, 0), parede='#f3dcc0', chao='#9a6a44', janela_noite=False, seed=5)   # padaria
YP = L.set_mar((0, 400), mood='day', seed=7)                                  # ilha de Yap
PR = L.set_sala((-400, 400), parede='#8d9199', chao='#5d5f63', janela_noite=True, seed=6)  # prisao
EX = L.set_explica((-400, 0), col='#1f3d2a', line='#3d6b4c')                  # estudio (confianca)

# rua: notas e moedas no chao, um caixa eletronico na parede
PILE = L.coin_pile(RU.p(0.55, -0.2, 0), n=16, seed=2, s=1.6)
NOTAS = []
r = random.Random(4)
for k in range(10):
    NOTAS.append(make('cube', RU.p(-0.4 + r.uniform(-0.6, 0.6), 0.2 + r.uniform(-0.4, 0.4), 0.015 + k * 0.004), (0.16, 0.08, 0.004), rot=(0, 0, r.uniform(0, 3)), mat=toon('nota', '#6fbf73', shade=0.75), ol=0.005, smooth=False))
# padaria: balcao, paes, xicara
P3.table(PD.o.x + 0.6, PD.o.y + 1.2, w=2.2, d=0.8, h=1.0, cloth='#e9dcc6')
for k in range(5): make('sphere', PD.p(0.0 + k * 0.32, 1.25, 1.1), (0.15, 0.08, 0.07), mat=toon('bread', '#d89a4a', shade=0.6), ol=0.008, segs=14)
XIC = M.empty('xicara', PD.p(-0.35, 1.0, 1.0))
make('cylcap', PD.p(-0.35, 1.0, 1.08), (0.07, 0.07, 0.07), mat=toon('cup', '#f4f4f4', shade=0.75), ol=0.006, parent=XIC, segs=16)
make('torus:0.3', PD.p(-0.27, 1.0, 1.09), (0.04, 0.04, 0.04), rot=(math.pi / 2, 0, 0), mat=toon('cup', '#f4f4f4', shade=0.75), parent=XIC, segs=10)
make('cylcap', PD.p(-0.35, 1.0, 1.15), (0.06, 0.06, 0.004), mat=toon('cafe', '#5a3320', flat=True), parent=XIC, segs=16)
for k in range(3): fx.puff(F[2][0] + 6 + k * 14, PD.p(-0.35, 1.0, 1.25), n=1, size=0.06, spread=0.05, up=0.5, life=30, seed=k)
# Yap: pedras-moeda (disco com furo) e coqueiros
def rai(pos, R=1.2, name='rai'):
    e = M.empty(name, pos); x, y, z = pos; ST = toon('pedra', '#a9a294', shade=0.6, tex='concrete')
    make('torus:0.62', (x, y, z + R), (R, R, R), rot=(math.pi / 2, 0, 0), mat=ST, ol=0.02 * R, parent=e, segs=40)
    make('cylcap', (x, y, z + R), (R * 0.42, R * 0.42, R * 0.4), rot=(math.pi / 2, 0, 0), mat=toon('furo', '#3a3530', flat=True), parent=e, segs=24)
    return e
RAI = rai(YP.p(0.9, 1.2, 0), 1.25, 'rai_grande')
RAI2 = rai(YP.p(-2.6, 2.6, 0), 0.8, 'rai_2')
def coqueiro(x, y, h=4.5, seed=0):
    r = random.Random(seed); T = toon('tronco', '#8a6a44', shade=0.6, tex='bark'); Fo = toon('folha', '#3c9a4a', shade=0.65)
    for k in range(7): make('cylcap', (x + 0.08 * k * math.sin(seed), y, k * h / 7 + 0.3), (0.16 - k * 0.012, 0.16 - k * 0.012, h / 14), mat=T, ol=0.01, segs=10)
    tx = x + 0.56 * math.sin(seed)
    for k in range(7): make('sphere', (tx + 0.9 * math.cos(k * 0.9), y + 0.9 * math.sin(k * 0.9), h + 0.1), (0.95, 0.22, 0.05), rot=(0, -0.4, k * 0.9), mat=Fo, ol=0.01, segs=10)
for i, (x, y) in enumerate(((-3.8, 3.4), (3.6, 4.0), (-1.2, 5.0), (5.5, 2.5))): coqueiro(YP.o.x + x, YP.o.y + y, h=4.2 + i * 0.3, seed=i + 1)
SETA = make('cone', YP.p(-0.9, -0.2, 2.75), (0.14, 0.14, 0.22), rot=(math.pi, 0, 0), mat=toon('seta', '#ffd23a', flat=True), ol=0.01, segs=10, name='seta_dono')
# prisao: grades na frente da parede e latas de conserva na mesa
for k in range(9): make('cylcap', PR.p(-2.0 + k * 0.5, 2.7, 1.6), (0.035, 0.035, 1.6), mat=toon('grade', '#3a3d42', shade=0.5, spec=True), ol=0.006, segs=8)
P3.table(PR.o.x, PR.o.y + 0.9, w=1.2, d=0.7)
for k in range(6): make('cylcap', PR.p(-0.35 + (k % 3) * 0.17, 0.85 + (k // 3) * 0.17, 0.82), (0.07, 0.07, 0.06), mat=toon('lata', '#c9ced6', shade=0.55, spec=True), ol=0.006, segs=14)
# estudio: moeda gigante
MOE = L.big_coin(EX.p(0.0, 1.3, 3.0), 0.75, 'moeda_conf', '$')

# ---------------- elenco
VT = E.hero(); AM = E.person('amiga', 'AM'); PD1 = E.person('povo1', 'PA'); AV = E.person('avo', 'AV'); P2 = E.person('povo2', 'P2'); P3_ = E.person('povo3', 'P3')
E.hat(PD1, 'chef', '#ffffff')
E.hat(AV, 'palha', '#e0c07a', '#6b4a2a')
MOE_M = E.hand_prop(VT, 'coin', 'R')
GAL = E.hand_prop(VT, 'chicken', 'L')
PAO = E.hand_prop(PD1, 'bread', 'R')
vis(MOE_M, [(0, 1), (WT('some', 0) + 4, 0)])
vis(GAL, [(0, 0), (F[3][0], 1), (F[5][0], 0)])

# b0: "Todo o dinheiro do mundo some amanha de manha."   (rua: moedas e notas somem com um puf)
b = 0; a0, a1 = F[b]; fs = WT('some', b)
E.S(VT, b, 'present', RU.p(-0.2, 0.4, 0), expr=[(0, 'grin'), (fs - a0 + 4, 'shocked')], face='cam', off=-15, side='R', f1=fs + 4)
E.S(VT, b, 'shocked', RU.p(-0.2, 0.4, 0), expr='shocked', face='cam', f0=fs + 4)
E.cam(b, RU.p(0.3, -3.8, 1.4), RU.p(0.15, 0.4, 1.0), RU.p(0.2, -3.3, 1.5), RU.p(0.1, 0.4, 1.15), 24, 24, evk=0.05)
for o in PILE + NOTAS: vis(o, [(0, 1), (fs + 2, 0)])
for k in range(5): fx.puff(fs + k, RU.p(-0.4 + k * 0.25, 0.0, 0.25), n=3, size=0.2, spread=0.4, up=0.6, life=24, seed=k)
fx.flash_at(fs + 1, RU.p(0.1, 0.0, 0.4), R=1.4, life=8)
E.sfx += [(a0 + 2, 'chaching'), (fs + 1, 'boom_reveal')]; E.events.append(fs + 2)

# b1: "Em menos de um ano, a gente inventaria outro."   (a amiga aparece com uma moeda nova)
b = 1; a0, a1 = F[b]; fo = WT('inventaria', b)
E.S(VT, b, 'shocked', RU.p(-0.55, 0.3, 0), expr=[(0, 'worried'), (fo - a0, 'happy')], face=AM, tocam=0.55)
E.S(AM, b, 'present', RU.p(0.55, 0.3, 0), expr='grin', face='cam', off=-20, side='R')
NOVA = L.big_coin(RU.p(0.55, 0.6, 2.55), 0.36, 'moeda_nova', '?')
E.pop(NOVA, fo - 2, a1)
key(NOVA, 'rotation_euler', 2, [(fo, 0), (a1, 6.28)])
E.two(b, RU.p(-0.55, 0.3, 0), RU.p(0.55, 0.3, 0), d=3.4, h=1.45, z=1.6, l=26)
E.label('< 1 ANO', RU.p(-0.4, 0.6, 2.7), 0.26, '#ffd23a', f0=WT('ano', b), f1=a1)
E.sfx += [(fo, 'pop')]

# b2: "Na primeira manha, voce nao teria como pagar o cafe."   (padaria: bolsos vazios)
b = 2; a0, a1 = F[b]; fc = WT('café', b)
E.S(VT, b, 'arms_open', PD.p(-0.6, 0.35, 0), expr=[(0, 'happy'), (fc - a0 - 6, 'worried')], face='cam', off=-30)
E.S(PD1, b, 'cross', PD.p(0.7, 1.85, 0), expr='serious', face=VT, tocam=0.5)
E.cam(b, PD.p(0.2, -3.8, 1.55), PD.p(0.05, 1.0, 1.4), PD.p(0.1, -3.3, 1.55), PD.p(0.0, 1.0, 1.4), 24, 24)
E.sfx += [(a0 + 4, 'clink')]

# b3: "A saida seria a troca: uma galinha por comida."   (ele oferece a galinha; o padeiro segura o pao)
b = 3; a0, a1 = F[b]; fg = WT('galinha', b)
E.S(VT, b, 'hold_out', PD.p(-0.5, 0.5, 0), expr='grin', face=PD1, tocam=0.45)
E.S(PD1, b, 'present', PD.p(0.55, 1.85, 0), expr='curioso', face=VT, tocam=0.5, side='R')
E.cam(b, PD.p(0.0, -3.6, 1.5), PD.p(0.05, 1.0, 1.45), PD.p(0.05, -3.2, 1.55), PD.p(0.05, 1.0, 1.45), 24, 24)
E.label('TROCA', PD.p(0.05, 1.4, 2.75), 0.3, '#ffd23a', f0=WT('troca', b), f1=a1)
E.sfx += [(fg, 'pop')]

# b4: "Acontece que o padeiro pode nao querer galinha."   (o padeiro cruza os bracos e balanca a cabeca)
b = 4; a0, a1 = F[b]
E.S(PD1, b, 'cross', PD.p(0.55, 1.85, 0), expr='angry', face='cam', off=15)
E.S(VT, b, 'sad', PD.p(-0.5, 0.5, 0), expr='sad', face=PD1, tocam=0.5)
E.cam(b, PD.p(0.6, -3.0, 1.6), PD.p(0.4, 1.4, 1.6), PD.p(0.55, -2.7, 1.6), PD.p(0.45, 1.4, 1.65), 26, 27)
E.label('NÃO!', PD.p(0.85, 1.6, 2.55), 0.3, '#ff6b5b', f0=WT('não', b), f1=a1)
E.sfx += [(WT('não', b), 'whip')]

# b5: "Na ilha de Yap, o dinheiro eram pedras gigantes."   (praia com a pedra-moeda maior que ele)
b = 5; a0, a1 = F[b]; fp = WT('pedras', b)
E.S(VT, b, 'lookup', YP.p(-0.5, -0.3, 0), expr=[(0, 'curioso'), (fp - a0, 'shocked')], face=(YP.o.x + 0.9, YP.o.y + 1.2, 1.4), tocam=0.4)
E.S(AV, b, 'present', YP.p(2.3, 0.6, 0), expr='proud', face='cam', off=-20, side='R')
E.cam(b, YP.p(0.2, -6.2, 1.6), YP.p(0.6, 1.0, 1.7), YP.p(0.3, -5.6, 1.5), YP.p(0.6, 1.0, 1.8), 22, 22)
E.label('YAP', YP.p(0.9, 1.0, 3.15), 0.36, '#ffd23a', f0=WT('Yap', b), f1=a1)
E.sfx += [(fp, 'boom_reveal')]; E.events.append(fp)

# b6: "Algumas nem saiam do lugar. Todos lembravam quem era o dono."   (os vizinhos apontam a pedra e o dono)
b = 6; a0, a1 = F[b]; fd = WT('dono', b)
E.S(P2, b, 'point', YP.p(-1.6, -0.2, 0), expr='happy', face=(YP.o.x + 0.9, YP.o.y + 1.2, 1.2), tocam=0.4, side='R')
E.S(P3_, b, 'point', YP.p(2.0, 0.1, 0), expr='grin', face=(YP.o.x + 0.9, YP.o.y + 1.2, 1.2), tocam=0.4, side='L')
E.S(AV, b, 'proud', YP.p(-0.9, -0.5, 0), expr='proud', face='cam') if hasattr(M, 'A_proud') else E.S(AV, b, 'cross', YP.p(-0.9, -0.5, 0), expr='proud', face='cam')
E.cam(b, YP.p(0.1, -6.6, 1.8), YP.p(0.2, 0.8, 1.7), YP.p(0.0, -6.1, 1.8), YP.p(0.0, 0.6, 1.7), 22, 22)
vis(SETA, [(0, 0), (fd - 2, 1), (a1, 0)])
key(SETA, 'location', 2, [(f, 2.75 + 0.08 * math.sin(f * 0.4)) for f in range(fd - 2, a1, 2)])
E.label('DONO', YP.p(-0.9, -0.2, 3.15), 0.26, '#ffd23a', f0=fd, f1=a1)
E.sfx += [(fd, 'pop')]

# b7: "Em prisoes e guerras, quando o dinheiro some, inventam outro."   (prisao: latas viram moeda)
b = 7; a0, a1 = F[b]; fi = WT('inventam', b)
E.S(P2, b, 'hold_out', PR.p(-0.55, 0.35, 0), expr='grin', face=VT, tocam=0.4)
E.S(VT, b, 'present', PR.p(0.55, 0.35, 0), expr='happy', face=P2, tocam=0.4, side='L')
E.cam(b, PR.p(0.0, -3.6, 1.5), PR.p(0.0, 1.0, 1.4), PR.p(0.05, -3.1, 1.5), PR.p(0.0, 1.0, 1.35), 24, 24)
E.label('= $', PR.p(0.0, 1.0, 2.5), 0.32, '#ffd23a', f0=fi, f1=a1)
E.sfx += [(a0 + 3, 'impact_soft'), (fi, 'chaching')]

# b8: "Dinheiro nao e' papel. E' confianca."   (estudio: aperto de mao embaixo da moeda gigante)
b = 8; a0, a1 = F[b]; fcf = WT('confiança', b)
E.S(VT, b, 'hold_out', EX.p(-0.42, -0.1, 0), expr='happy', face=AM, tocam=0.25)
E.S(AM, b, 'hold_out', EX.p(0.42, -0.1, 0), expr='happy', face=VT, tocam=0.25)
E.cam(b, EX.p(0.0, -5.2, 2.0), EX.p(0.0, 0.8, 2.0), EX.p(0.0, -4.6, 1.9), EX.p(0.0, 0.8, 2.05), 24, 24)
key(MOE, 'rotation_euler', 2, [(0, 0), (a0, 0), (a1, 6.28)])
vis(MOE, [(0, 0), (a0, 1), (a1, 0)])
E.label('CONFIANÇA', EX.p(0.0, 0.4, 1.95), 0.26, '#ffffff', f0=fcf, f1=a1)
E.sfx += [(fcf, 'chaching')]; E.events.append(fcf)

# b9: "Teste mental para hoje: imagina que..."   (rua: ele pensa olhando para a moeda)
b = 9; a0, a1 = F[b]
E.S(VT, b, 'think', RU.p(-0.2, 0.4, 0), expr='curioso', face='cam', off=-15)
vis(MOE_M, [(0, 1), (WT('some', 0) + 4, 0), (a0, 1)])
E.cam(b, RU.p(0.3, -3.6, 1.6), RU.p(0.0, 0.4, 1.7), RU.p(0.15, -2.6, 1.75), RU.p(-0.1, 0.4, 1.85), 24, 26)

E.finish(argv[0] if argv else 'export', {0: 'day', 1: 'day', 2: 'interior', 3: 'interior', 4: 'interior', 5: 'day', 6: 'day', 7: 'interior', 8: 'explica', 9: 'day'})

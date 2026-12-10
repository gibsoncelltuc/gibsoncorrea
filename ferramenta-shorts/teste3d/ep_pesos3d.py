"""E SE #01 em 3D: 'E se voce usasse meia tonelada de ferro no corpo por 10 anos?'
blender -b -P ep_pesos3d.py -- still 100,500   |   -- render   (env: SAMPLES, PCT, OUT, FS, FE)"""
import bpy, sys, os, json, math, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import motor3d as M
import props3d as P3
import time as _t
_T0 = _t.time()
def MARK(s): print('MARK %6.1f %s' % (_t.time() - _T0, s), flush=True)
from motor3d import ss, lerp, lerpv, make, empty, toon, text3d, vis, key, Ator, FX, Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = argv[0] if argv else 'still'
ST = os.path.join(HERE, '..', 'stories', 'whatif_pesos')
WORDS = json.load(open(os.path.join(ST, 'work', 'words.json')))
NF = 4380
sc = M.reset(NF)
random.seed(7)
BT = {0: (0, 133), 1: (144, 267), 2: (278, 369), 3: (380, 448), 4: (459, 564), 5: (575, 666), 6: (677, 742), 7: (753, 851), 8: (863, 938), 9: (949, 1029),
      10: (1040, 1181), 11: (1192, 1301), 12: (1312, 1409), 13: (1421, 1514), 14: (1525, 1621), 15: (1632, 1725), 16: (1736, 1830), 17: (1842, 1929), 18: (1940, 2027),
      19: (2038, 2109), 20: (2121, 2169), 21: (2180, 2257), 22: (2268, 2362), 23: (2374, 2461), 24: (2473, 2570), 25: (2581, 2661), 26: (2672, 2740), 27: (2751, 2861),
      28: (2873, 2957), 29: (2968, 3012), 30: (3023, 3100), 31: (3111, 3230), 32: (3241, 3314), 33: (3325, 3409), 34: (3420, 3496), 35: (3507, 3591), 36: (3602, 3714),
      37: (3726, 3812), 38: (3823, 3948), 39: (3959, 4006), 40: (4017, 4128), 41: (4139, 4246), 42: (4257, 4362)}
def B0(b): return 0 if b == 0 else (BT[b - 1][1] + BT[b][0]) // 2      # corte no meio da pausa
def B1(b): return NF if b == 42 else B0(b + 1)
def WT(word, b):
    a, e = B0(b), B1(b)
    for w in WORDS:
        f = int(round(w['s'] * 30))
        if a <= f < e and re.sub(r'[^a-zà-ú]', '', w['w'].lower()) == word: return f
    raise KeyError((word, b))

# ================================================================== personagens
SKIN = '#f6cfa8'
HERO_T = dict(shirt='#2f6fd6', pants='#1d2b4d', skin=SKIN, hair='#2b2330', iris='#7a4a26', shoe='#e8443a', argolas=True, hairstyle='spiky', numero='7', sleeves='long', legs='long', stripe='#ffffff')
HERO_B = dict(shirt='#f08a24', pants='#2a3550', skin=SKIN, hair='#2b2330', iris='#7a4a26', shoe='#e8443a', argolas=True, hairstyle='spiky')
RAFA = dict(shirt='#e2382f', pants='#7a1b22', skin='#eec08f', hair='#f2b93b', iris='#2f8f55', shoe='#1f1f24', hairstyle='topete', numero='1', stripe='#ffd23a')
AVO = dict(shirt='#8a7a62', pants='#4a3d30', skin='#e6b48c', hair='#ece8e0', brow='#f4f1ea', iris='#5a4632', shoe='#3a2a1e', hairstyle='avo', mustache='#f1eee8', bushy=True, apron='#6b4a2e', belly=1.12, blush=True)
PITCH = dict(shirt='#f4f4f4', pants='#9aa0a8', skin='#c99067', hair='#1a1a1a', iris='#3a2a1e', shoe='#1f1f24', hairstyle='short', cap='#c0392b', numero='9', stripe='#c0392b')
if os.environ.get('PALITO'):   # versao boneco palito 3D (estilo do modelo antigo): so' os personagens mudam
    for _c in (HERO_T, HERO_B, RAFA, AVO, PITCH): _c['palito'] = True
    HERO_T['exmap'] = HERO_B['exmap'] = M.HERO_EXMAP
    RAFA['exmap'] = AVO['exmap'] = PITCH['exmap'] = M.OTHER_EXMAP
    AVO.update(hair='#b8b2aa', brow='#bdb7af', mustache='#c4beb6')   # rosto branco: cabelo/bigode cinza para ler
    M.palito_contato()
VT = Ator('VT', HERO_T); VB = Ator('VB', HERO_B); KID = Ator('KD', HERO_B); RF = Ator('RF', RAFA); AV = Ator('AV', AVO); PT = Ator('PT', PITCH)

# ================================================================== cenario: ESTADIO (origem)
def plane(x0, x1, y0, y1, z, mat):
    return make('plane', ((x0 + x1) / 2, (y0 + y1) / 2, z), ((x1 - x0) / 2, (y1 - y0) / 2, 1), mat=mat, smooth=False, segs=4)
TRK = toon('track', '#c9503a', shade=0.7, tex='track'); WL = toon('line', '#f5f2ea', shade=0.8)
GR1 = toon('grass1', '#5aa83c', shade=0.7, tex='grass'); GR2 = toon('grass2', '#4f9a35', shade=0.7, tex='grass')
CONC = toon('conc', '#c7c3bb', shade=0.72, tex='concrete'); CONC2 = toon('conc2', '#a9a59e', shade=0.72, tex='concrete')
SX0, SX1 = -100, 60
plane(SX0, SX1, -4.2, 4.2, 0, TRK)
for k in range(8): plane(SX0, SX1, -4.2 + k * 1.2 - 0.03, -4.2 + k * 1.2 + 0.03, 0.002, WL)
for x in (-80.0, 20.0): plane(x - 0.05, x + 0.05, -4.2, 4.2, 0.003, WL)
for sd in (1, -1): make('cube', ((SX0 + SX1) / 2, 4.25 * sd, 0.04), ((SX1 - SX0) / 2, 0.06, 0.04), mat=toon('curb', '#e8e6e0', shade=0.75, tex='concrete'), ol=0.01, smooth=False, bevel=0.01)   # meio-fio
for k in range(7):   # numeros pintados nas raias (largada e chegada) + blocos de partida
    for nx in (-81.2, 21.6): text3d(str(k + 1), (nx, -3.6 + k * 1.2, 0.006), 0.55, '#ffffff', rot=(0, 0, -math.pi / 2), extrude=0.0)
    P3.starting_block(-80.55, -3.6 + k * 1.2)
CHK = toon('chk', '#222222', shade=0.8)
for k in range(14):
    for j in range(2):
        if (k + j) % 2 == 0: plane(20.1 + j * 0.15, 20.25 + j * 0.15, -4.2 + k * 0.6, -3.6 + k * 0.6, 0.003, CHK)
for side in (1, -1):
    y0 = 4.2 if side > 0 else -14
    for i, gx in enumerate(range(SX0, SX1, 8)):
        plane(gx, gx + 8, min(y0, y0 + 9.8 * side), max(y0, y0 + 9.8 * side), -0.01, GR1 if i % 2 else GR2)
    make('cube', ((SX0 + SX1) / 2, 14.2 * side, 0.5), ((SX1 - SX0) / 2, 0.15, 0.5), mat=toon('wall', '#2c5fa8', shade=0.7, tex='plaster'), smooth=False, ol=0.03)
    for t in range(6):
        y = (15 + t * 1.6) * side; z = 1.0 + t * 0.9
        make('cube', ((SX0 + SX1) / 2, y + 0.8 * side, z / 2), ((SX1 - SX0) / 2, 0.8, z / 2), mat=CONC if t % 2 else CONC2, smooth=False)
    make('cube', ((SX0 + SX1) / 2, 21.5 * side, 9.0), ((SX1 - SX0) / 2, 4.5, 0.15), rot=(-0.12 * side, 0, 0), mat=toon('roof', '#e9e6df', shade=0.6), smooth=False, ol=0.05)
    for px in range(SX0, SX1, 14): make('cylcap', (px, 25.5 * side, 4.5), (0.15, 0.15, 4.5), mat=toon('pole', '#8a8f99', shade=0.6), segs=10)
    for t in range(6):   # fileiras de cadeiras coloridas na quina de cada degrau
        y = (15 + t * 1.6) * side; z = 1.0 + t * 0.9
        make('cube', ((SX0 + SX1) / 2, y + 0.25 * side, z + 0.12), ((SX1 - SX0) / 2, 0.22, 0.12), mat=toon('seat%d' % (t % 2), ['#2c5fa8', '#f2c230'][t % 2], shade=0.65), ol=0.01, smooth=False, bevel=0.02)
    for px in range(SX0, SX1, 3): make('cylcap', (px + 0.5, 14.75 * side, 1.5), (0.03, 0.03, 0.5), mat=toon('rail', '#c9ced6', shade=0.55, spec=True), segs=6)   # guarda-corpo
    make('cylcap', ((SX0 + SX1) / 2, 14.75 * side, 2.0), (0.045, 0.045, (SX1 - SX0) / 2), rot=(0, math.pi / 2, 0), mat=toon('rail', '#c9ced6', shade=0.55, spec=True), segs=8, ol=0.008)
    make('cube', ((SX0 + SX1) / 2, 17.1 * side, 9.55), ((SX1 - SX0) / 2, 0.08, 0.35), mat=toon('fascia', '#c0392b', shade=0.65), smooth=False, ol=0.03)   # faixa na borda da cobertura
    for i, fx_ in enumerate(range(SX0 + 10, SX1, 20)): P3.flag(fx_, 17.3 * side, 9.6, h=3.5, col=['#c0392b', '#2c5fa8', '#27ae60'][i % 3], nf=NF, seed=i + (0 if side > 0 else 50))
    ADW = ['CORRA', '125 KG', 'FORCA', 'VAI!', 'RECORDE', 'ESPORTE', 'TREINO', 'SUPERA']
    for i, bx in enumerate(range(SX0 + 5, SX1 - 4, 10)):   # placas de publicidade na beira do campo
        P3.ad_board(bx, 13.85 * side, 0, 9.4, 0.9, ['#c0392b', '#2c5fa8', '#f2c230', '#27ae60'][i % 4], ADW[i % len(ADW)] if i % 2 == 0 else '', '#1f2733' if i % 4 == 2 else '#ffffff', rz=0 if side > 0 else math.pi)
# muro do fundo (o heroi pula) + portao
make('cube', (58, 0, 0.6), (0.2, 14.2, 0.6), mat=toon('wall2', '#2c5fa8', shade=0.7, tex='plaster'), smooth=False, ol=0.03)
make('cube', (58, 0, 1.25), (0.25, 14.3, 0.06), mat=toon('wallcap', '#f2c230', shade=0.7), smooth=False)
# banco na lateral da pista
BENCH = toon('bench', '#3a7bd5', shade=0.65)
make('cube', (14, -5.6, 0.42), (1.4, 0.25, 0.04), mat=BENCH, ol=0.012, smooth=False)
for bx in (12.9, 15.1): make('cube', (bx, -5.6, 0.2), (0.05, 0.2, 0.2), mat=toon('benchleg', '#555a63', shade=0.6), smooth=False)
# torres de luz, placar, predios de fundo
for side in (1, -1):
    for tx in (-60, -10, 40): P3.light_tower(tx, 29 * side, h=24.0, face=side)   # torres de trelica com grade de refletores
P3.scoreboard(30, 29, 17, w=16, h=8, face=-1)
BOARD = text3d('DIA DA PROVA', (30, 28.3, 17.4), 1.7, '#ffd23a')
_rt = random.Random(77)
for i in range(9):   # predios de apartamentos com janelas no fundo (nao caixa crua)
    bx = 72 + i * 9; h = _rt.uniform(10, 24)
    P3.tower_block(bx, _rt.uniform(-28, 28), 7.0, 8.0, h, ['#9fb4c9', '#c9b79f', '#b7c9a8', '#d4a5a5'][i % 4], face=-1, seed=i)
for side in (1, -1):   # arvores em volta do estadio
    for i, tx in enumerate(range(-96, 60, 11)): P3.tree(tx + _rt.uniform(-2, 2), (32 + _rt.uniform(0, 4)) * side, h=_rt.uniform(5.5, 8.0), seed=i + (0 if side > 0 else 40))
for i, ty in enumerate(range(-24, 26, 6)): P3.tree(63 + _rt.uniform(0, 3), ty + _rt.uniform(-1, 1), h=_rt.uniform(5, 7), seed=90 + i)
sky_st, _ = M.sky_dome((0, 0, 0), 140, '#4a9be8', '#cfeaff', 'sky_st')
CLOUD = toon('cloud', '#ffffff', shade=0.86)
for i in range(12):
    a = random.uniform(0, 2 * math.pi); r = random.uniform(90, 120); cx, cy, cz = math.cos(a) * r, math.sin(a) * r, random.uniform(35, 60)
    for j in range(5):
        o = make('sphere', (cx + j * 5 - 10, cy, cz + random.uniform(-2, 3)), (random.uniform(4, 7),) * 3, mat=CLOUD, segs=12)
        key(o, 'location', 0, [(0, o.location.x), (NF, o.location.x + NF * 0.012)], 'LINEAR')   # nuvens andam devagar

MARK('# torcida modelada')
# torcida modelada (mini personagens com rosto, bracos que sobem, cabeca que vira)
def cheer_list():
    return [(B0(0), B1(4), 0.25), (B0(14), B1(17), 0.3), (B0(27) + 20, B1(28), 1.0), (WT('pula', 33) - 10, B1(34), 0.6), (B0(41), NF, 0.3)]
EXIT = WT('pula', 33)
tp = [(0, 0.0), (EXIT - 5, 0.0), (EXIT + 10, 0.4), (B0(34) + 10, 0.95), (B1(34), 1.0), (B1(34) + 1, 0.0)]
def inten(f):
    v = 0.0
    for a_, b_, k_ in cheer_list(): v = max(v, k_ * ss(a_, a_ + 10, f) * (1 - ss(b_ - 10, b_, f)))
    return v
for sd, sdd in ((1, 11), (-1, 12)):
    M.animate_crowd(M.build_crowd_merged(-99, 59.5, 15.35, 1.6, 0.9, 6, side=sd, spacing=0.72, seed=sdd, ngroups=8, rows_per=2, fill=0.97, z0=1.0), inten, tp, NF, seed=sdd, floor=0.6)


MARK('# ======================================')
# ================================================================== cenario: FORJA (300, 0)
FX0 = 300
WOOD = toon('wood', '#8a5a35', shade=0.6, tex='wood'); WOOD2 = toon('wood2', '#6e4528', shade=0.6, tex='wood')
STONE = toon('stone', '#7d7a76', shade=0.65, tex='stone'); BRICK = toon('brick', '#9c4f36', shade=0.6, tex='brick')
IRON = toon('iron', '#3d4048', shade=0.5, spec=True, tex='metal'); GLOW = toon('glow', '#ff7a1a', flat=True, emit=2.5); GLOW2 = toon('glow2', '#ffd060', flat=True, emit=3.0)
plane(FX0 - 5, FX0 + 5, -3, 3.2, 0, toon('floorF', '#5e4a3a', shade=0.7, tex='wood'))
for i in range(10): plane(FX0 - 5 + i, FX0 - 5 + i + 0.02, -3, 3.2, 0.002, WOOD2)
make('cube', (FX0, 3.3, 1.7), (5, 0.12, 1.7), mat=BRICK, smooth=False, ol=0.02)
for i in range(7):
    for j in range(10): make('cube', (FX0 - 4.5 + j + (0.5 if i % 2 else 0), 3.17, 0.25 + i * 0.48), (0.46, 0.02, 0.2), mat=toon('brick2', '#b0603f', shade=0.6), smooth=False)
for X in (-1, 1): make('cube', (FX0 + 5.1 * X, 0.1, 1.7), (0.12, 3.2, 1.7), mat=BRICK, smooth=False, ol=0.02)
make('cube', (FX0, 0.1, 3.45), (5.2, 3.3, 0.1), mat=WOOD2, smooth=False)
for i in range(5): make('cube', (FX0 - 4 + i * 2, 0.1, 3.3), (0.12, 3.3, 0.12), mat=WOOD, smooth=False, ol=0.01)
# janela (noite) na parede do fundo
make('cube', (FX0 - 3.0, 3.18, 1.9), (0.7, 0.04, 0.55), mat=toon('winN', '#1d2f5c', flat=True), smooth=False)
for X in (-1, 0, 1): make('cube', (FX0 - 3.0 + 0.7 * X, 3.15, 1.9), (0.04, 0.05, 0.6), mat=WOOD, smooth=False)
make('sphere', (FX0 - 2.8, 3.16, 2.15), (0.14, 0.01, 0.14), mat=toon('moonw', '#f6f2d4', flat=True), segs=16)
# forja: base de pedra, brasas, coifa
make('cube', (FX0 + 1.6, 2.4, 0.5), (1.0, 0.7, 0.5), mat=STONE, smooth=False, ol=0.02)
for i in range(26):
    make('sphere', (FX0 + 1.6 + random.uniform(-0.7, 0.7), 2.4 + random.uniform(-0.45, 0.45), 1.02 + random.uniform(0, 0.05)), (random.uniform(0.07, 0.13),) * 3, mat=GLOW if i % 3 else GLOW2, segs=8)
make('cone', (FX0 + 1.6, 2.5, 2.4), (1.1, 0.8, 0.9), mat=STONE, ol=0.02, segs=4, rot=(0, 0, math.pi / 4))
make('cube', (FX0 + 1.6, 2.6, 3.0), (0.3, 0.3, 0.5), mat=STONE, smooth=False)
# bigorna
P3.anvil(FX0 + 0.2, 0.6, 0.015)   # bigorna modelada (toco, pe, cintura, mesa, chifre, calcanhar)
HOTRING = make('torus:0.42', (FX0 + 0.2, 0.6, 0.745), (0.1, 0.1, 0.1), mat=GLOW, ol=0.006, segs=24, name='hotring')
# monte de ferro velho + cadinho + molde
for i in range(14):
    make('cube', (FX0 - 3.2 + random.uniform(-0.6, 0.6), 1.9 + random.uniform(-0.5, 0.5), 0.15 + random.uniform(0, 0.25)), (random.uniform(0.08, 0.25), random.uniform(0.03, 0.12), random.uniform(0.03, 0.1)),
         rot=(random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)), mat=toon('rust%d' % (i % 3), ['#7a4a2e', '#5d5d62', '#8c6239'][i % 3], shade=0.6), ol=0.008, smooth=False)
for i in range(4): make('cylcap', (FX0 - 3.0 + random.uniform(-0.5, 0.5), 1.5 + random.uniform(-0.3, 0.3), 0.06), (0.15, 0.15, 0.06), rot=(random.uniform(0, 1.2), 0, 0), mat=IRON, ol=0.008, segs=12)
PIT = (FX0 - 1.3, -0.35); AVG = (FX0 - 0.55, 1.35)   # fogareiro do cadinho; onde o avo despeja
# mesa com prato e garfo, cama
P3.table(FX0 - 2.6, -0.8, 0, 0, w=1.4, d=0.9, h=0.76, cloth='#d8c9a8')
P3.plate(FX0 - 2.6, -0.55, 0.766, r=0.17)
P3.chair(FX0 - 1.55, -0.85, 0, -math.pi / 2)
for i in range(4): make('sphere', (FX0 - 2.6 + random.uniform(-0.08, 0.08), -0.55 + random.uniform(-0.08, 0.08), 0.79), (0.035,) * 3, mat=toon('pea', '#6fb144', shade=0.7), segs=8)
FORK = empty('fork', (FX0 - 2.38, -0.6, 0.78))
make('cube', (FX0 - 2.38, -0.6, 0.78), (0.11, 0.012, 0.006), mat=toon('silver', '#c9ced6', shade=0.6, spec=True), parent=FORK, smooth=False)
make('cube', (FX0 - 2.24, -0.6, 0.78), (0.035, 0.022, 0.005), mat=toon('silver', '#c9ced6', shade=0.6, spec=True), parent=FORK, smooth=False)
P3.bed(FX0 + 3.2, -1.15, 0, 0, length=2.5, width=1.4)   # cama de madeira modelada (cabeceira para -y)
# ferramentas na parede
P3.tool_rack(FX0 - 1.0, 3.13, 1.55, 0, w=1.8)   # painel com tenazes, martelos, grosa e ferraduras
P3.barrel(FX0 + 2.95, 2.55)                     # barril de tempera
P3.bellows(FX0 + 0.1, 2.65, 0.6)                # fole apontado para a forja
# QUARTO do menino no canto da oficina: parede rebocada com lambri, janela com cortina, criado-mudo com abajur,
# prateleira de livros, quadro, tapete e bau no pe da cama
make('cube', (FX0 + 4.96, 0.1, 1.7), (0.02, 3.1, 1.7), mat=toon('bedwall', '#efe2c0', shade=0.72, tex='plaster'), smooth=False)
make('cube', (FX0 + 4.93, 0.1, 0.5), (0.03, 3.1, 0.5), mat=toon('wains', '#9a6a40', shade=0.62, tex='wood'), ol=0.008, smooth=False, bevel=0.008)
make('cube', (FX0 + 4.9, 0.1, 1.02), (0.04, 3.1, 0.03), mat=toon('wains2', '#6e4528', shade=0.6, tex='wood'), ol=0.006, smooth=False, bevel=0.008)
for k in range(12): make('cube', (FX0 + 4.895, -2.9 + k * 0.52, 0.5), (0.006, 0.01, 0.42), mat=toon('wains2', '#6e4528', shade=0.6, tex='wood'), smooth=False)
P3.window(FX0 + 4.92, -0.75, 1.75, rz=-math.pi / 2, w=1.0, h=1.1, night=True, curtain='#c44a3a')
P3.shelf(FX0 + 4.94, 1.45, 1.65, rz=-math.pi / 2, w=1.3)
P3.picture(FX0 + 4.93, -2.2, 1.7, rz=-math.pi / 2, w=0.55, h=0.42)
P3.nightstand(FX0 + 4.45, -2.1, 0, rz=-math.pi / 2)
P3.rug(FX0 + 3.2, -1.0, 2.4, 3.2, col='#b0452f')
P3.chest(FX0 + 3.2, 0.55, 0, 0, w=1.1, d=0.45, h=0.42)
HAMMER = empty('hammer', (0, 0, 0))
make('cylcap', (0, 0, 0), (0.018, 0.018, 0.2), rot=(math.pi / 2, 0, 0), mat=WOOD, parent=HAMMER, segs=8)
make('cube', (0, -0.2, 0), (0.05, 0.03, 0.09), mat=IRON, ol=0.006, parent=HAMMER, smooth=False)
FL = bpy.data.lights.new('forgeL', 'POINT'); FL.energy = 900; FL.color = (1.0, 0.55, 0.22); FL.shadow_soft_size = 0.4
FLo = bpy.data.objects.new('forgeL', FL); M.COL.objects.link(FLo); FLo.location = (FX0 + 1.2, 1.6, 1.6)
FL2 = bpy.data.lights.new('fill', 'POINT'); FL2.energy = 250; FL2.color = (0.7, 0.8, 1.0)
FL2o = bpy.data.objects.new('fill', FL2); M.COL.objects.link(FL2o); FL2o.location = (FX0 - 2, -2.5, 2.6)
M.sky_dome((FX0, 0, 0), 60, '#0e1a3a', '#24345e', 'sky_fo', stars=True)

MARK('# ======================================')
# ================================================================== cenario: PRAIA/PORTO (0, 400)
HY = 400
SAND = toon('sand', '#e8cf98', shade=0.7, tex='sand'); SEA = toon('sea', '#2b6f9e', shade=0.62, spec=True)
plane(-60, 60, HY - 30, HY + 8, 0, SAND)
for i in range(40):
    make('sphere', (random.uniform(-40, 40), HY + random.uniform(-25, 6), 0), (random.uniform(0.3, 1.2), random.uniform(0.3, 1.2), 0.06), mat=toon('sand2', '#d9bd85', shade=0.7, tex='sand'), segs=10)
sea = make('grid:200', (0, HY + 48, -0.1), (70, 42, 1), mat=SEA, name='sea', smooth=True)
wv = sea.modifiers.new('wave', 'WAVE'); wv.height = 0.18; wv.width = 3.5; wv.speed = 0.08; wv.narrowness = 1.2
wv2 = sea.modifiers.new('wave2', 'WAVE'); wv2.height = 0.1; wv2.width = 2.2; wv2.speed = 0.06; wv2.start_position_x = 30; wv2.start_position_y = 12
FOAM = toon('foam', '#f2f8ff', shade=0.85)
for i in range(18): make('sphere', (random.uniform(-40, 40), HY + 6.3 + random.uniform(-0.3, 0.3), 0.02), (random.uniform(0.6, 1.8), 0.12, 0.03), mat=FOAM, segs=10)
# pier de madeira com poste de ferro (cabeco)
PX = 8.0
make('cube', (PX, HY + 15, 1.2), (1.2, 13, 0.08), mat=WOOD, ol=0.02, smooth=False)
for j in range(26): plane(PX - 1.2, PX + 1.2, HY + 2.2 + j - 0.015, HY + 2.2 + j + 0.015, 1.283, WOOD2)
for j in range(0, 27, 3):
    for X in (-1, 1): make('cylcap', (PX + 1.1 * X, HY + 2.5 + j, 0.4), (0.12, 0.12, 1.0), mat=WOOD2, ol=0.012, segs=10)
BOL = (PX + 0.7, HY + 26.6, 1.28)
P3.bollard(BOL[0], BOL[1], BOL[2])
for X in (-1, 1): make('cylcap', (PX + 0.9 * X, HY + 3, 1.9), (0.05, 0.05, 0.6), mat=IRON, segs=8)
ROPE_M = toon('rope', '#c9a46a', shade=0.6, tex='fabric')
TURNS = [make('torus:0.22', (BOL[0], BOL[1], BOL[2] + 0.2 + 0.11 * k), (0.2, 0.2, 0.2), mat=ROPE_M, ol=0.008, segs=24, name='turn%d' % k) for k in range(3)]
# pedras
ROCKS = (PX + 10, HY + 36)
for i in range(9):
    make('sphere', (ROCKS[0] + random.uniform(-4, 4), ROCKS[1] + random.uniform(-1.5, 3), random.uniform(-0.2, 0.5)), (random.uniform(0.9, 2.0), random.uniform(0.8, 1.6), random.uniform(0.8, 1.7)),
         rot=(random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, 3)), mat=toon('rock%d' % (i % 2), ['#5d5a57', '#6f6b66'][i % 2], shade=0.55, tex='stone'), ol=0.03, segs=10, smooth=False)
# barco de pesca
BOAT = empty('boat', (0, 0, 0))
HULL = toon('hull', '#e9e4da', shade=0.65, tex='wood'); HULL2 = toon('hull2', '#c0392b', shade=0.65)
make('sphere', (0, 0, 0.35), (1.1, 2.8, 0.75), mat=HULL, ol=0.03, parent=BOAT, segs=24, cut=lambda c: c.z > 0.42)
make('sphere', (0, 0, 0.33), (1.12, 2.82, 0.4), mat=HULL2, parent=BOAT, segs=24, cut=lambda c: c.z > 0.0 or c.z < -0.5)
make('cylcap', (0, 0, 0.66), (1.0, 2.6, 0.02), mat=WOOD, parent=BOAT, segs=24)
make('cube', (0, 0.6, 1.15), (0.6, 0.6, 0.5), mat=toon('cabin', '#3a7bd5', shade=0.65), ol=0.02, parent=BOAT, smooth=False)
make('cube', (0, 0.6, 1.7), (0.7, 0.7, 0.06), mat=HULL2, ol=0.015, parent=BOAT, smooth=False)
make('cube', (0, 0.0, 1.25), (0.42, 0.02, 0.18), mat=toon('glass', '#bfe3f5', flat=True), parent=BOAT, smooth=False)
make('cylcap', (0, -0.6, 2.0), (0.05, 0.05, 1.4), mat=WOOD2, parent=BOAT, segs=8)
for i in range(6): make('sphere', (random.uniform(-0.5, 0.5), -1.6 + random.uniform(-0.3, 0.3), 0.75), (0.12, 0.12, 0.05), mat=toon('net', '#2f8f55', shade=0.6), parent=BOAT, segs=8)
text3d('MARIA', (0, -2.6, 0.55), 0.22, '#1f2a44', rot=(math.pi / 2, 0, math.pi), parent=BOAT)
# vila ao fundo (janelas acendem a noite)
WIN = toon('winlit', '#ffd46b', flat=True, emit=1.6)
for i in range(10):
    hx = -36 + i * 7.5 + random.uniform(-1, 1); hy = HY - 24 + random.uniform(-2, 2); hw = random.uniform(2.2, 3.2); hh = random.uniform(2.2, 3.6)
    P3.house(hx, hy, hw + 1.2, hh, ['#f2e3c6', '#d98b6a', '#9fc4c9', '#f0c75e', '#e7e2da'][i % 5], rz=math.pi, roof=['#a8432c', '#8a3b2a', '#b5553a'][i % 3])
MOON = make('sphere', (-30, HY + 110, 38), (4, 4, 4), mat=toon('moon', '#fbf6dc', flat=True, emit=1.4), segs=24)
sky_h, sky_h_em = M.sky_dome((0, HY, 0), 140, '#0d1a3d', '#2a3d6e', 'sky_h', stars=True)
DAYSKY = M.sky_dome((0, HY, 0), 139, '#5fa8e8', '#dff0ff', 'sky_hd')[0]
STORMSKY = M.sky_dome((0, HY, 0), 138, '#1f2329', '#4a525c', 'sky_hs')[0]
STC = toon('stormcloud', '#3a3f47', shade=0.7)
STORMCL = []
for i in range(14):
    a = random.uniform(0.6, 2.6); r = random.uniform(60, 110)
    for j in range(4):
        o = make('sphere', (math.cos(a) * r + j * 6 - 9, HY + math.sin(a) * r, random.uniform(22, 34)), (random.uniform(6, 10),) * 3, mat=STC, segs=12)
        key(o, 'location', 0, [(0, o.location.x), (NF, o.location.x + NF * 0.04)], 'LINEAR'); STORMCL.append(o)   # tempestade corre mais rapido

# ================================================================== cenario: RUA (0, -300)
RY = -300
plane(-60, 120, RY - 4, RY + 4, 0, toon('asphalt', '#4b4f57', shade=0.7, tex='asphalt'))
for i in range(-60, 120, 6): plane(i, i + 3, RY - 0.08, RY + 0.08, 0.003, toon('dash', '#f2e3a0', flat=True))
for Y in (-1, 1):
    plane(-60, 120, RY + 4 * Y if Y > 0 else RY - 7, RY + 7 if Y > 0 else RY - 4, 0.12, toon('sidewalk', '#c9c4ba', shade=0.7, tex='concrete'))
    for i in range(22):
        hx = -55 + i * 8 + random.uniform(-1, 1); hh = random.uniform(4, 9)
        P3.shop(hx, RY + 10 * Y, 6.8, max(5.0, hh + 1.5), ['#f2e3c6', '#d98b6a', '#9fc4c9', '#f0c75e', '#b9d98a'][i % 5], rz=0 if Y > 0 else math.pi, d=6.0,
                awn=(['#e2382f', '#2f6fd6', '#3cae5a'][i % 3], '#ffffff'))
    for i in range(0, 180, 15): make('cylcap', (-60 + i, RY + 4.6 * Y, 2.2), (0.07, 0.07, 2.2), mat=toon('pole', '#8a8f99', shade=0.6), segs=8)
M.sky_dome((0, RY, 0), 140, '#4a9be8', '#cfeaff', 'sky_rua')

# ================================================================== cenario: EXPLICA (-300, 0)
EX = -300
plane(EX - 30, EX + 30, -30, 30, 0, toon('gridF', '#14325e', shade=0.75))
for i in range(-15, 16): plane(EX - 30, EX + 30, i * 2 - 0.02, i * 2 + 0.02, 0.003, toon('gridL', '#2d5d9c', flat=True)); plane(EX + i * 2 - 0.02, EX + i * 2 + 0.02, -30, 30, 0.003, toon('gridL', '#2d5d9c', flat=True))
M.sky_dome((EX, 0, 0), 40, '#0d1e3d', '#2a5596', 'sky_ex')
BONE = toon('bone', '#f3ead2', shade=0.75)
def bone(name, pos, L=1.0, rot=(0, 0, 0)):
    e = empty(name, pos)
    make('cylcap', pos, (0.08, 0.08, L / 2), mat=BONE, ol=0.012, parent=e, segs=16)
    for Z in (-1, 1):
        for X in (-1, 1): make('sphere', (pos[0] + 0.06 * X, pos[1], pos[2] + Z * L / 2), (0.1, 0.09, 0.09), mat=BONE, ol=0.012, parent=e, segs=14)
    e.rotation_euler = rot
    return e
BONE1 = bone('bone1', (EX, 0, 1.4), 1.6)
ARROWS = []
RED = toon('red', '#e2382f', shade=0.7)
for X in (-0.5, 0.5):
    a = empty('arr%s' % X, (EX + X, 0, 3.0))
    make('cylcap', (EX + X, 0, 3.25), (0.05, 0.05, 0.3), mat=RED, ol=0.01, parent=a, segs=10)
    make('cone', (EX + X, 0, 2.85), (0.13, 0.13, 0.15), rot=(math.pi, 0, 0), mat=RED, ol=0.01, parent=a, segs=12)
    ARROWS.append(a)
LOADW = make('cube', (EX, 0, 2.38), (0.55, 0.3, 0.12), mat=IRON, ol=0.015, smooth=False, name='loadw')
T_CARGA = text3d('CARGA', (EX, -0.3, 3.5), 0.32, '#ffd23a')
T_DENSO = text3d('MAIS DENSO', (EX, -0.3, 0.42), 0.28, '#7ee08a')
# beisebol: bracos (ossos) comparados
BONE_T = bone('boneT', (EX + 8.0, 0, 1.4), 0.9, rot=(0, 0, 0)); BONE_N = bone('boneN', (EX + 6.9, 0, 1.4), 0.9)
T_ARR = text3d('ARREMESSO', (EX + 8.15, -0.3, 2.25), 0.22, '#ffd23a'); T_OUT = text3d('OUTRO', (EX + 6.75, -0.3, 2.25), 0.22, '#ffffff')
BALL = make('sphere', (0, 0, 0), (0.06, 0.06, 0.06), mat=toon('ball', '#ffffff', shade=0.8), ol=0.006, segs=14, name='ball')
# mola (sobrecarga)
def spring_obj():
    cu = bpy.data.curves.new('spring', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.035; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); n = 160; sp.points.add(n - 1)
    for i in range(n):
        t = i / (n - 1); a = t * 2 * math.pi * 7; sp.points[i].co = (0.35 * math.cos(a), 0.35 * math.sin(a), t * 1.4, 1)
    o = bpy.data.objects.new('spring', cu); M.COL.objects.link(o); cu.materials.append(toon('springm', '#c9ced6', shade=0.55, spec=True)); return o
SPRING = spring_obj(); SPRING.location = (EX - 8, 0, 0.02)
SPW = make('cube', (0, 0, 0), (0.6, 0.45, 0.3), mat=IRON, ol=0.015, smooth=False, name='spw')
T_SPW = text3d('PESO', (0, -0.46, 0), 0.22, '#ffd23a', parent=None)
# cabeco com voltas (atrito)
EB = (EX + 16, 0, 0)
make('cylcap', (EB[0], 0, 0.6), (0.35, 0.35, 0.6), mat=IRON, ol=0.02, segs=20)
make('cylcap', (EB[0], 0, 1.25), (0.5, 0.5, 0.08), mat=IRON, ol=0.02, segs=20)
ETURNS = [make('torus:0.2', (EB[0], 0, 0.35 + 0.22 * k), (0.4, 0.4, 0.4), mat=ROPE_M, ol=0.01, segs=28, name='eturn%d' % k) for k in range(3)]
T_10T = text3d('10 TONELADAS', (EB[0] + 1.45, -0.5, 1.05), 0.2, '#ff6b5b'); T_100 = text3d('= 100 KG', (EB[0] - 1.6, -0.3, 2.1), 0.26, '#7ee08a')
T_X = [text3d(s, (EB[0], -0.6, 1.7), 0.32, '#ffd23a') for s in ('1 VOLTA', '2 VOLTAS', '3 VOLTAS')]

# ================================================================== ropes (cilindros orientados por frame)
def rope_obj(name, r=0.03):
    o = make('cylcap', (0, 0, 0), (r, r, 0.5), mat=ROPE_M, ol=0.006, segs=8, name=name)
    o.data.transform(M.Matrix.Translation((0, 0, 0.5))); return o
NRS = 18   # corda = corrente de 12 pedacos: faz curva, apoia e desvia (nunca reta atravessando objeto)
def rope_chain(name, r=0.03):
    return [rope_obj('%s_%02d' % (name, k), r) for k in range(NRS)]
ROPE1 = rope_chain('rope1'); ROPE2 = rope_chain('rope2'); EROPE1 = rope_chain('erope1', 0.05); EROPE2 = rope_chain('erope2', 0.05)
ROPES = {id(c): [] for c in (ROPE1, ROPE2, EROPE1, EROPE2)}

# ================================================================== efeitos
fx = FX()
CRACKS = [M.crack_mesh('crk%d' % i, i + 3, R=1.0) for i in range(12)]
FREE = [M.cuff(M.HIDE, *((0.056, 0.098, 0.13) if i < 2 else (0.07, 0.122, 0.15)), toon('ironcuff', '#4a4e57', shade=0.48, spec=True, tex='metal'), name='free%d' % i, ol=0.01) for i in range(4)]   # mesma argola modelada do corpo
LABELS = [text3d('125 KG', M.HIDE, 0.12, '#ffd23a') for i in range(4)]
SPEED = [make('cylcap', M.HIDE, (0.012, 0.012, 1.0), rot=(0, math.pi / 2, 0), mat=toon('speed', '#ffffff', flat=True), segs=6, name='spd%d' % i) for i in range(18)]
STAR = make('sphere', M.HIDE, (0.2, 0.2, 0.2), mat=toon('star', '#fff27a', flat=True, emit=1.5), segs=6, smooth=False, name='star')

MARK('# ======================================')
# ================================================================== ATUACAO (segmentos por personagem)
A = M
F = {b: (B0(b), B1(b)) for b in BT}
def S(actor, b, act, at, rz=0.0, expr='neutral', f0=None, f1=None, **kw):
    a0, a1 = F[b]; return actor.seg(f0 if f0 is not None else a0, f1 if f1 is not None else a1, act, at, rz, expr, **kw)
def walk_to(p0, p1, g0, g1):
    def at(f): t = ss(g0, g1, f); return lerpv(p0, p1, t)
    return at
def act_walkstop(t0, t1, per=24):
    def a(g, f, d):
        if g < t1 - t0 and g >= 0: return M.walk_pose(g, per)
        return M.A_idle(g, f, d)
    return a
deg = math.radians
# --- b0: o heroi anda e cada passo racha a pista; Rafa desconfia
b = 0; a0, a1 = F[b]
VT.seg(a0, a1, lambda g, f, d: M.walk_pose(d.get('_gs', g), 30) if g < 100 else M.A_idle(g, f, d), at=lambda f, a0=a0: lerpv((-3.2, -0.4, 0), (0.0, -0.4, 0), ss(a0, a0 + 100, f)),
       rz=deg(90), expr=[(0, 'smug')], look=(0.0, 0), face='cam', off=-55, per=30, autostep=(30, 1.15))
RF.seg(a0, a1, M.A_cross, at=(1.6, 1.4, 0), expr='serious', face=lambda f: rootp(VT, f), look=(0.0, 0))
STEPS0 = [a0 + 15 + 15 * k for k in range(6)]
# --- b1: argolas aparecem (raio-x) com 125 KG
b = 1; a0, a1 = F[b]
def heavy_show(g, f, d):
    p = M.base(); lift = ss(30, 72, g); drop = min(1.0, max(0.0, (g - 100) / 7.0)) ** 2; up = lift * (1 - drop)
    tr = 0.03 * math.sin(g * 0.6) * up + 0.012 * math.sin(g * 0.97 + 0.5) * up   # tremem com o peso
    for sd in ('L', 'R'): p['sh' + sd][0] = -1.15 * up + tr; p['el' + sd][0] = -0.35 * up - 0.1; p['wr' + sd][0] = 0.2 * up
    bo = math.exp(-(g - 107) / 5.0) * (1 if g > 107 else 0)
    p['knL'][0] = p['knR'][0] = 0.28 * up + 0.45 * bo; p['hipL'][0] = p['hipR'][0] = -0.18 * up - 0.3 * bo
    p['dz'] = -0.05 * up - 0.09 * bo; p['spine'][0] = -0.06 * up + 0.25 * bo; p['head'][0] = -0.1 * up + 0.15 * bo
    return M.idle(p, f, 0.5)
DROP1 = a0 + 107
VT.seg(a0, a1, heavy_show, at=(0.0, -0.4, 0), rz=deg(0), expr=[(0, 'proud'), (28, 'strain'), (104, 'grin')])
# --- b2: corrida: Rafa na frente, heroi ultimo
b = 2; a0, a1 = F[b]
def runner(x0, vx, y):
    return lambda f: (x0 + vx * (f - F[2][0]) / 30.0, y, 0)
VT.seg(a0, a1, M.A_run, at=runner(-4, 5.0, -0.6), rz=deg(90), expr='panting', per=16, amp=0.6, lean=0.22, autostep=(16, 2.66))
RF.seg(a0, a1, M.A_run, at=runner(-4, 6.6, 1.0), rz=deg(90), expr='grin', per=11, amp=1.0, lean=0.35, autostep=(11, 3.96))
# --- b3: heroi sentado no banco, Rafa aponta
b = 3; a0, a1 = F[b]
VT.seg(a0, a1, M.A_sit, at=(14.0, -5.75, 0.02), rz=deg(180), expr='sad', look=(0.0, -0.008))
RF.seg(a0, a1, M.A_point, at=(15.1, -4.75, 0), expr='smug', side='R', yaw=0.0, face=(14.0, -5.6), tocam=0.3)
# --- b4: Rafa pisa no pe e quebra o dedo dele
b = 4; a0, a1 = F[b]; HIT4 = WT('pisou', 4) + 4
VT.seg(a0, a1, M.A_idle, at=(14.0, -4.4, 0), expr=[(0, 'neutral'), (HIT4 - a0, 'shocked')], face='cam', off=40)
RF.seg(a0, a1, M.A_rafa_stomp, at=(14.85, -4.2, 0), face=(14.0, -4.5), tocam=0.25, expr=[(0, 'smug'), (HIT4 - a0 + 2, 'pain')], hit=HIT4 - a0)
# --- b5: forja, avo derrete ferro velho (cadinho -> molde), menino espia
b = 5; a0, a1 = F[b]; CUT5 = B0(5) + 44
AV.seg(a0, CUT5, M.A_idle, at=(PIT[0] + 1.15, PIT[1] + 0.55, 0), expr='serious', face=(PIT[0], PIT[1]), tocam=0.2)   # fora do close do cadinho (antes: so' as pernas dele cortadas no quadro)
AV.seg(CUT5, a1, M.A_pour, at=(AVG[0], AVG[1], 0), expr=[(0, 'serious'), (14, 'determined')], face=(AVG[0], AVG[1] - 2), tocam=0.15)
KID.seg(a0, CUT5, M.A_idle, at=(PIT[0] - 1.3, PIT[1] + 0.9, 0), expr='listen', scale=0.72, face=(PIT[0], PIT[1]), tocam=0.3)   # fora do close do cadinho
KID.seg(CUT5, a1, M.A_idle, at=(AVG[0] - 0.95, AVG[1] - 0.55, 0), expr=[(0, 'listen'), (22, 'shocked')], scale=0.72, face=(AVG[0] + 0.3, AVG[1] - 1.1), tocam=0.3)
# --- b6: avo martela a argola em brasa
b = 6; a0, a1 = F[b]
AV.seg(a0, a1, M.A_hammer, at=(FX0 + 0.12, 1.12, 0), rz=deg(0), expr='angry', per=20)
KID.seg(a0, a1, M.A_idle, at=(FX0 - 0.9, -0.2, 0), expr='shocked', scale=0.72, face=(FX0 + 0.2, 0.6), tocam=0.4)
HITS6 = [a0 + 13 + 20 * k for k in range(4) if a0 + 13 + 20 * k < a1]
# --- b7: avo coloca as argolas no menino e diz a regra
b = 7; a0, a1 = F[b]
AV.seg(a0, a1, lambda g, f, d: M.A_kneel(g, f, d) if g < 50 else M.A_rule(g - 50, f, d), at=(FX0 + 0.35, -0.35, 0), face=(FX0 - 0.55, -0.6), tocam=0.45, expr=[(0, 'kind'), (50, 'serious')],
       give=lambda g: ss(5, 25, g) * (1 - ss(40, 50, g)), flap=lambda g: 0.45 * abs(math.sin(g / 3.1)) * ss(50, 56, g))
KID.seg(a0, a1, M.A_show_wrists, at=(FX0 - 0.55, -0.6, 0), face=(FX0 + 0.35, -0.35), tocam=0.5, expr=[(0, 'listen'), (40, 'worried')], scale=0.72)
# --- b8: nao levanta o garfo
b = 8; a0, a1 = F[b]
KID.seg(a0, a1, M.A_fork, at=(FX0 - 2.55, -0.05, 0), rz=deg(0), expr='strain', scale=0.72)
AV.seg(a0, a1, M.A_cross, at=(FX0 - 3.7, 0.2, 0), expr='kind', face=(FX0 - 2.55, -0.05), tocam=0.4)
# --- b9: dorme de brucos
b = 9; a0, a1 = F[b]
KID.seg(a0, a1, M.A_prone, at=(FX0 + 3.2, -0.55, 0.505 if os.environ.get('PALITO') else 0.555), rz=deg(0), expr='sleep', scale=0.72)
# --- b10: odio das argolas
b = 10; a0, a1 = F[b]
KID.seg(a0, a1, lambda g, f, d: M.A_shocked(g, f, d) if g < 60 else M.A_show_wrists(g - 60, f, d), at=(FX0 - 1.2, 0.2, 0), face='cam', off=0, expr=[(0, 'angry'), (75, 'determined')], scale=0.72)
# --- b11/b12 explica
b = 12; a0, a1 = F[b]; REL12 = a0 + 34
PT.seg(a0, a1, M.A_throw, at=(EX + 5.3, 0.3, 0), face=(EX + 9, -2.5), expr=[(0, 'determined'), (34, 'grin')], rel=34)
# --- b13: treino (flexoes) com o avo orgulhoso
b = 13; a0, a1 = F[b]
KID.seg(a0, a1, M.A_push, at=(FX0 - 1.6, -1.6, 0), rz=deg(70), expr='grit', scale=0.85)
AV.seg(a0, a1, M.A_cross, at=(FX0 - 0.2, -1.0, 0), expr='proud', face=(FX0 - 1.4, -1.6), tocam=0.4)
# --- b14: corrida de 19 s (pesado)
b = 14; a0, a1 = F[b]
def run14(f): t = (f - F[14][0]) / 30.0; return (2 + 3.2 * t, -0.6, 0)
VT.seg(a0, a1, M.A_run, at=run14, rz=deg(90), expr='strain', per=18, amp=0.55, lean=0.18, autostep=(18, 2.46))
RF.seg(a0, a1, M.A_cross, at=(21.5, 1.6, 0), expr='grin', face=lambda f: rootp(VT, f), tocam=0.35)
# --- b15: chega cansado, Rafa ri apontando
b = 15; a0, a1 = F[b]
VT.seg(a0, a1, lambda g, f, d: M.mixp(M.A_run(g, f, d), M.A_tired(g, f, d), ss(22, 38, g)), at=lambda f: (lerp(16.0, 20.39, ss(F[15][0], F[15][0] + 30, f)), lerp(-0.6, -0.24, ss(F[15][0], F[15][0] + 30, f)), 0), rz=deg(90), expr='panting', per=18, amp=0.55, lean=0.2)
RF.seg(a0, a1, M.A_laugh_point, at=(22.3, 0.6, 0), expr='laugh', dirp=-1, face=(20.39, -0.24), tocam=0.4)
# --- b16: Rafa puxa a manga e ve a argola
b = 16; a0, a1 = F[b]; PULL16 = WT('puxou', 16)
VT.seg(a0, a1, M.A_hold_out, at=(20.39, -0.24, 0), face=(21.31, -0.66), tocam=0.55, expr=[(0, 'worried')], side='L', yaw=0.0)
if os.environ.get('PALITO'): B16 = (a0, a1)
else: RF.seg(a0, a1, M.A_grab_wrist, at=(21.31, -0.66, 0), face=(20.39, -0.24), tocam=0.3, expr=[(0, 'serious'), (PULL16 - a0 + 10, 'listen')], look=(0.0, -0.01))
# --- b17: tenta arrancar, nao levanta o braco
b = 17; a0, a1 = F[b]
if os.environ.get('PALITO'):
    # PUXAO DE VERDADE: ciclos de ~1 s (prepara, arranca para tras, segura tremendo, solta e reagarra), forca diferente a cada vez;
    # as duas maozinhas pretas agarram a argola do heroi (IK no ponto real da argola) e o braco dele quase nao cede
    T17 = a0
    def tug17(f, t0=None):
        g = f - (T17 if t0 is None else t0); per = 30.0; k = int(g // per); u = (g % per) / per; amp = (0.75, 1.0, 0.85, 1.15, 0.95, 1.2, 1.0, 1.1)[k % 8]
        if u < 0.2: v = -0.25 * ss(0, 0.2, u)                       # antecipa: chega para a frente
        elif u < 0.34: v = -0.25 + 1.25 * ss(0.2, 0.34, u)          # arranca para tras
        elif u < 0.72: v = 1.0 + 0.04 * math.sin(g * 0.7) * (1 - ss(0.6, 0.72, u))   # segura tremendo de forca
        else: v = 1.0 - ss(0.72, 1.0, u)                             # solta o corpo e reagarra
        return v * amp * ss(0, 12, g)
    RZ17 = math.atan2(20.39 - 21.31, -(-0.24 + 0.66)) + math.radians(18)
    def cuff_center(f):
        sc.frame_set(f); E = VT.J['elL'].matrix_world; W = VT.J['wrL'].matrix_world.translation
        c = E @ (Vector((0.245, 0, 0.855)) - M.REST['VTelL']); return c, (W - E.translation).normalized()
    def rafa_tug(g, f, d):
        v = tug17(f, d.get('t0')) * d.get('amp', 1.0); p = M.base()
        p['spine'][0] = -0.12 - 0.3 * v; p['head'][0] = 0.1 + 0.18 * v; p['neck'][0] = 0.05 * v     # inclina para tras, cabeca para frente (forca)
        p['hipL'][0] = -0.35 - 0.25 * v; p['knL'][0] = 0.35 + 0.35 * v; p['anL'][0] = -0.05       # perna da frente firma
        p['hipR'][0] = 0.25 + 0.15 * v; p['knR'][0] = 0.45 + 0.25 * v; p['anR'][0] = 0.15         # perna de tras empurra
        p['spine'][2] = 0.12 * math.sin(f / 13.0); p['hips'][2] = -0.06 * math.sin(f / 13.0)
        p['dx'] = 0.0; p['dy'] = 0.0
        c, ax = cuff_center(f); up = Vector((0, 0, 1)); sd = ax.cross(up).normalized()
        Rm = M.Euler((0, 0, -RZ17)).to_matrix(); low = M.contact_low({j: tuple(p[j]) for j in M.JOINTS})
        base_ = Vector((21.31, -0.66, -low))
        hands = d.get('hands', ('L', 'R')); w = d['reach'](f) if 'reach' in d else 1.0
        if w < 1.0:
            q = M.A_talk(g, f, d) if hasattr(M, 'A_talk') else M.idle(M.base(), f)
            for j in M.JOINTS: q[j] = list(q[j])
        for s_, off in (('L', 0.055), ('R', -0.055)):   # uma mao de cada lado da argola, um pouco para o lado do Rafa
            if s_ not in hands: continue
            tg = c + ax * off + Vector((0.0, 0.0, 0.03 if s_ == 'L' else -0.03))
            tg += (Vector((21.31, -0.66, c.z)) - c).normalized() * 0.07
            M.ik_arm(p, s_, Rm @ (tg - base_), iters=40)
            p['wr' + s_][0] = -0.3
        if w < 1.0: p = M.mixp(q, p, w)
        return p
    def hero_held(g, f, d):
        p = M.A_hold_out(g, f, d); v = tug17(f)
        p['shL'][2] += -0.1 * v; p['shL'][0] += 0.06 * v; p['spine'][2] += 0.05 * v; p['spine'][0] += 0.03 * v   # o braco cede so' um pouco
        p['head'][1] += 0.05 * math.sin(f / 9.0) * min(1.0, g / 20.0)   # balanca a cabeca rindo
        return p
    VT.seg(a0, a1, hero_held, at=(20.39, -0.24, 0), face=(21.31, -0.66), tocam=0.55, expr=[(0, 'smug'), (40, 'laugh'), (75, 'smug')], side='L')
    RF.seg(a0, a1, rafa_tug, at=(21.31, -0.66, 0), rz=RZ17, expr=[(0, 'strain'), (50, 'shocked')], life=False)
    # b16: o Rafa conversa, estica a mao, agarra a manga/argola com uma mao e da' puxadinhas curiosas
    RF.seg(B16[0], B16[1], rafa_tug, at=(21.31, -0.66, 0), rz=RZ17, expr=[(0, 'grin'), (PULL16 - B16[0] + 10, 'listen')], life=False,
           t0=PULL16 - 6, amp=0.3, hands=('R',), reach=lambda f: ss(PULL16 - 16, PULL16 - 2, f))
else:
    VT.seg(a0, a1, M.A_hold_out, at=(20.39, -0.24, 0), face=(21.31, -0.66), tocam=0.55, expr='smug', side='L')
    RF.seg(a0, a1, M.A_grab_wrist, at=(21.31, -0.66, 0), face=(20.39, -0.24), tocam=0.3, expr=[(0, 'strain'), (50, 'shocked')], tug=1)
# --- b18..b23 praia a noite
b = 18; a0, a1 = F[b]
VB.seg(a0, a1, M.A_take_ring, at=(-2, HY + 2, 0), rz=deg(10), expr='worried')
b = 19; a0, a1 = F[b]; CHIN = WT('queixo', 19)
VB.seg(a0, a1, M.A_chin_hit, at=(-2, HY + 2, 0), rz=deg(10), expr=[(0, 'neutral'), (CHIN - a0 - 6, 'pain')], hit=CHIN - a0 - 6)
b = 20; a0, a1 = F[b]; JMP = WT('pulou', 20)
VB.seg(a0, a1, M.A_jump, at=(-2, HY + 2, 0), rz=deg(10), expr=[(0, 'shocked')], t0=JMP - a0 - 4, tf=JMP - a0 - 4 + 36, H=2.0)
b = 21; a0, a1 = F[b]
VB.seg(a0, a1, lambda g, f, d: M.A_fall_back(g, f, d) if g < 30 else M.A_lie_back(g, f, d), at=(-2, HY + 2, 0), rz=deg(10), expr='scared')
b = 23; a0, a1 = F[b]
VB.seg(a0, a1, M.A_put_ring_back, at=(-2, HY + 2, 0), rz=deg(10), expr=[(0, 'neutral'), (40, 'serious')])
b = 24; a0, a1 = F[b]
VB.seg(a0, a1, M.A_idle, at=(PX, HY + 8, 1.28), face=(PX + 2.4, HY + 22), off=0, expr='worried', look=(0.0, 0.01))
b = 25; a0, a1 = F[b]
VB.seg(a0, a1, M.A_idle, at=(PX - 0.4, HY + 10, 1.28), rz=deg(170), expr='worried', look=(0, 0.012))
AV.seg(a0, a1, M.A_idle, at=(PX + 0.5, HY + 10.4, 1.28), rz=deg(160), expr='serious', look=(0, 0.012))
b = 26; a0, a1 = F[b]
def boatpos(f):
    a0_, a1_ = F[26]
    if f < F[26][0]: return (PX + 2.4, HY + 22, 0.1)
    if f < F[26][1]:   # sai pela lateral do pier, passa da ponta e so' entao vira para o largo (nunca atravessa o pier)
        t = ss(a0_ + 10, a1_ + 60, f); return (PX + 2.4 - 6 * ss(0.5, 1.0, t), HY + 22 + 18 * t, 0.1)
    if f < F[30][0]: return (PX - 3.6, HY + 40, 0.1)
    if f < F[37][1]:   # a deriva para as pedras, amarrado a partir de b35
        t = ss(F[30][0], F[36][1], f); return (lerp(PX + 1.0, ROCKS[0] - 4.3, t), lerp(HY + 31.6, ROCKS[1] - 3.2, t), 0.1)
    return (ROCKS[0] - 4.6, ROCKS[1] - 3.6, 0.1)
STORMB = {25, 26, 30, 35, 36, 37, 39}   # cenas de temporal (mar alto)
def wave_amp(f):
    b = max((bb for bb in BT if B0(bb) <= f), default=0); return 0.75 * (0.65 if b in STORMB else 0.16)
def wvh(x, y, t):   # MESMA onda do mar desenhado (player.js wvh): o barco sobe e desce na onda de verdade
    h = (0.42 * math.sin(0.9 * x + 0.15 * y + t * 0.08) + 0.28 * math.sin(-0.35 * x + 1.25 * y - t * 0.065) + 0.17 * math.sin(1.7 * x - 0.9 * y + t * 0.11 + 1.3)
         + 0.1 * math.sin(-2.6 * x - 1.9 * y + t * 0.15 + 2.1) + 0.05 * math.sin(4.1 * x + 2.7 * y + t * 0.21))
    return h + 0.3 * max(h, 0.0) ** 2
_BTF = {}
def boat_tf(f):
    """posicao e giro do barco no quadro f: flutua na onda (altura media do casco), arfa (proa/popa) e joga (bordo a bordo)"""
    if f in _BTF: return _BTF[f]
    p = boatpos(f); A = wave_amp(f); yaw = math.radians(-15) if f >= B0(30) else 0.0
    Rz = M.Euler((0, 0, yaw)).to_matrix(); pt = lambda lx, ly: Vector(p) + Rz @ Vector((lx, ly, 0))
    hb = [A * wvh(q.x, q.y, f) for q in (pt(0, -2.4), pt(0, 2.4), pt(-0.9, 0), pt(0.9, 0), pt(0, 0))]
    heave = 0.85 * (0.4 * hb[4] + 0.15 * sum(hb[:4]))
    pitch = math.atan2(hb[0] - hb[1], 4.8) * 0.8; roll = math.atan2(hb[3] - hb[2], 1.8) * 0.7
    R = M.Euler((-pitch, roll, yaw)).to_matrix(); loc = Vector((p[0], p[1], p[2] + heave))
    _BTF[f] = (loc, R, pitch, roll); return _BTF[f]
def deck(f, q=(0.15, -0.95, 0.68)):
    """ponto do convés do barco no quadro f (mesmo balanco do barco): a avo fica EM CIMA do convés, perto do mastro"""
    loc, R, _, _ = boat_tf(f); return loc + R @ Vector(q)
def on_boat(act, hand='R'):
    """avo no barco: segura no mastro com uma mao e equilibra o corpo contra o balanco (o barco joga, ela compensa)"""
    def A(g, f, d):
        p = act(g, f, d); loc, R, pitch, roll = boat_tf(f)
        p['hips'][1] -= 0.5 * roll; p['spine'][1] -= 0.4 * roll; p['head'][1] -= 0.3 * roll; p['hips'][0] += 0.3 * pitch; p['spine'][0] += 0.25 * pitch
        p['knL'][0] += 0.15 + 0.6 * max(0.0, roll); p['knR'][0] += 0.15 + 0.6 * max(0.0, -roll)   # joelhos soltos, amortecem
        rzz = d['rz'](f) if callable(d['rz']) else d['rz']
        mast = deck(f, (0.0, -0.6, 1.45 + 0.05 * math.sin(f / 7.0))) - deck(f)
        tg = M.Euler((0, 0, -rzz)).to_matrix() @ mast
        q = {k: list(v) for k, v in p.items() if isinstance(v, list)}; M.ik_arm(q, hand, tg, iters=30)
        for j in ('sh' + hand, 'el' + hand): p[j] = q[j]
        return p
    A.__name__ = 'boat_' + getattr(act, '__name__', 'act'); return A
AV.seg(a0, a1, on_boat(M.A_idle), at=deck, rz=deg(150), expr='serious')
VB.seg(a0, a1, M.A_idle, at=(PX - 0.3, HY + 18, 1.28), rz=deg(10), expr='worried', look=(0, 0.01))
# --- b27: dia da prova
b = 27; a0, a1 = F[b]; GO27 = WT('corre', 27)
def run27(f):
    t = max(0, (f - GO27)) / 30.0; return (-80 + 3.4 * t, -0.6, 0)
VT.seg(a0, a1, lambda g, f, d: M.A_crouch_start(g, f, d) if f < GO27 else M.A_run(g, f, d), at=run27, rz=deg(90), expr=[(0, 'determined'), (GO27 - a0, 'strain')], per=16, amp=0.6, lean=0.25)
RF.seg(a0, a1, lambda g, f, d: M.A_crouch_start(g, f, d) if f < GO27 else M.A_run(g, f, d), at=lambda f: (-80 + 9.0 * max(0, f - GO27) / 30.0, 1.8, 0), rz=deg(90), expr='smug', per=11, amp=1.0, lean=0.35)
# --- b28: ultimo de novo; Rafa abre os bracos para a arquibancada
b = 28; a0, a1 = F[b]
VT.seg(a0, a1, M.A_tired, at=(21.0, -0.8, 0), rz=deg(70), expr='sad')
RF.seg(a0, a1, M.A_arms_open, at=(24.0, 1.6, 0), rz=deg(150), expr='laugh')
# --- b29: sirene: os dois viram
b = 29; a0, a1 = F[b]
VT.seg(a0, a1, M.A_listen, at=(21.0, -0.8, 0), rz=deg(70), expr='listen', dir=1, look=(0.015, 0.005))
RF.seg(a0, a1, M.A_listen, at=(23.0, 1.0, 0), rz=deg(160), expr='listen', dir=-1)
# --- b30: avo no barco a deriva
b = 30; a0, a1 = F[b]
AV.seg(a0, a1, on_boat(M.A_shocked), at=deck, rz=deg(190), expr='scared')
# --- b31: tira as quatro argolas
b = 31; a0, a1 = F[b]
R1, R2, R3, R4 = WT('primeira', 31), WT('segunda', 31), WT('terceira', 31), WT('quarta', 31)
def _arm_to(p, s, tg, w):   # mao do lado s vai ate tg (peso w): cinematica do braco, misturada com a pose atual
    if w <= 0.001: return
    q = {k: list(v) for k, v in p.items() if isinstance(v, list)}; M.ik_arm(q, s, tg)
    for j in ('sh' + s, 'el' + s):
        for i in range(3): p[j][i] = lerp(p[j][i], q[j][i], w)
def take4(g, f, d):   # tira as 4 argolas DE VERDADE: a mao vai na argola, abre, puxa para fora e joga no chao
    p = M.base(); fr = f
    def wrist(tr, s):   # braco s levanta na frente do peito; a outra mao agarra a argola e puxa por cima da mao
        o = 'R' if s == 'L' else 'L'; X = 1 if s == 'L' else -1
        up = ss(tr - 18, tr - 9, fr) * (1 - ss(tr + 4, tr + 12, fr))
        p['sh' + s][0] = -1.05 * up; p['el' + s][0] = -0.75 * up; p['sh' + s][1] = 0.38 * X * up; p['sh' + s][2] = -0.25 * X * up
        p['spine'][0] = 0.1 * up; p['head'][0] = 0.32 * up; p['head'][2] = 0.18 * X * up
        a = M.fk_pt(p, 'cuffw' + s); tip = M.fk_pt(p, 'tipw' + s); dv = (tip - a).normalized()
        pull = ss(tr - 2, tr + 4, fr); tg = a.lerp(tip + dv * 0.1, pull) + Vector((0, -0.035, 0))
        _arm_to(p, o, tg, ss(tr - 15, tr - 6, fr) * (1 - ss(tr + 4, tr + 12, fr)))
    def ankle(tr, s):   # levanta o joelho (fica num pe so'), curva e as duas maos puxam a argola pelo pe
        o = 'R' if s == 'L' else 'L'; X = 1 if s == 'L' else -1
        lift = ss(tr - 16, tr - 8, fr) * (1 - ss(tr + 2, tr + 12, fr)); a = 0.35 * lift
        p['hips'][0] = a; p['spine'][0] = 0.85 * lift; p['neck'][0] = -0.05 * lift; p['head'][0] = 0.15 * lift
        p['hip' + o][0] = -a - 0.1 * lift; p['kn' + o][0] = 0.2 * lift; p['an' + o][0] = -0.1 * lift; p['hip' + o][1] = -0.05 * X * lift
        p['hip' + s][0] = (-1.3) * lift - a; p['kn' + s][0] = 1.95 * lift; p['an' + s][0] = 0.35 * lift; p['hip' + s][1] = 0.08 * X * lift
        c = M.fk_pt(p, 'cuffa' + s); sole = M.fk_pt(p, 'sole' + s); pull = ss(tr - 4, tr + 2, fr)
        grab = ss(tr - 12, tr - 5, fr) * (1 - ss(tr + 2, tr + 10, fr))
        for h, sx in (('L', 1), ('R', -1)):
            tg = c.lerp(sole + Vector((0, 0, -0.12)), pull) + Vector((0.075 * sx, -0.03, 0))
            _arm_to(p, h, tg, grab)
        p['dz'] = -M.fk_lowz({k: tuple(v) for k, v in p.items() if isinstance(v, list)})
    if fr < R1 + 13: wrist(R1, 'L')
    elif fr < R2 + 13: wrist(R2, 'R')
    elif fr < R3 + 12: ankle(R3, 'L')
    else: ankle(R4, 'R')
    return p
CARRY = {'wL': (R1 - 2, R1 + 4, ('R',), 'elL'), 'wR': (R2 - 2, R2 + 4, ('L',), 'elR'), 'aL': (R3 - 4, R3 + 2, ('L', 'R'), 'knL'), 'aR': (R4 - 4, R4 + 2, ('L', 'R'), 'knR')}
def tri_(x): return max(0.0, 1 - abs(x))
VT.seg(a0, a1, take4, at=(21.0, -0.8, 0), rz=deg(-20), expr=[(0, 'determined'), (R1 - a0 - 4, 'grit'), (R4 - a0 + 6, 'determined')], lag=False, life=False, noheavy=True)
RF.seg(a0, a1, M.A_idle, at=(24.6, 1.5, 0), rz=deg(-140), expr='listen')
# --- b32: meia tonelada cai e racha o concreto
b = 32; a0, a1 = F[b]; CRK = WT('racha', 32)
VT.seg(a0, a1, M.A_idle, at=(21.0, -0.8, 0), rz=deg(-20), expr='determined', k=0.4)
RF.seg(a0, a1, M.A_shocked, at=(24.8, 1.6, 0), rz=deg(-140), expr='shocked')
# --- b33: pula o muro e dispara pela rua
b = 33; a0, a1 = F[b]; JW = WT('muro', 33); STREET = WT('dispara', 33) - 2
def run33(f):
    t = (f - F[33][0]) / 30.0; x = 21 + 14 * t
    return (min(x, 58.6), -0.8, 0)
VT.seg(a0, JW - 8, M.A_run, at=run33, rz=deg(90), expr='grit', per=9, amp=1.15, lean=0.5)
VT.seg(JW - 8, STREET, M.A_jump, at=lambda f: (lerp(run33(JW - 8)[0], 61.0, ss(JW - 8, JW + 12, f)), -0.8, 0), rz=deg(90), expr='grit', t0=4, tf=22, H=1.6)
VT.seg(STREET, a1, M.A_run, at=lambda f: (-20 + 20 * (f - STREET) / 30.0, RY - 1.0, 0), rz=deg(90), expr='grit', per=8, amp=1.2, lean=0.55)
# --- b34: arquibancada vira; Rafa em choque
b = 34; a0, a1 = F[b]
RF.seg(a0, a1, M.A_shocked, at=(23.4, 1.2, 0), rz=deg(-110), expr='shocked', look=(0.02, 0))
# --- b35: chega no pier, agarra a corda que chicoteia
b = 35; a0, a1 = F[b]; GRAB = WT('agarra', 35)
def run35(f): return (PX - 0.3, lerp(HY + 12, HY + 24.4, ss(F[35][0], GRAB - 4, f)), 1.28)
VT.seg(a0, GRAB - 4, M.A_run, at=run35, rz=deg(180), expr='grit', per=9, amp=1.1, lean=0.45)
VT.seg(GRAB - 4, a1, M.A_pull_rope, at=(PX - 0.3, HY + 24.4, 1.28), rz=deg(150), expr='grit')
AV.seg(a0, a1, on_boat(M.A_shocked), at=deck, rz=deg(190), expr='scared')
# --- b36: dez toneladas puxando
b = 36; a0, a1 = F[b]
VT.seg(a0, a1, M.A_pull_rope, at=lambda f: (PX - 0.3 + 0.0, lerp(HY + 24.4, HY + 25.6, ss(F[36][0], F[36][1], f)), 1.28), rz=deg(150), expr='strain')
AV.seg(a0, a1, on_boat(M.A_shocked), at=deck, rz=deg(190), expr='scared')
# --- b37: tres voltas no cabeco
b = 37; a0, a1 = F[b]; WR = [B0(37) + 14 + 24 * k for k in range(3)]
VT.seg(a0, a1, M.A_wrap, at=(BOL[0] - 0.75, BOL[1] - 0.2, 1.28), rz=deg(-80), expr='grit')
AV.seg(a0, a1, on_boat(M.A_shocked), at=deck, rz=deg(190), expr='scared')
# --- b38 explica: o heroi segura facil
b = 38; a0, a1 = F[b]
VT.seg(a0, a1, M.A_hold_out, at=(EB[0] - 1.7, 0.0, 0), rz=deg(70), expr='smug', side='R', yaw=0.0)
# --- b39: barco para a um metro
b = 39; a0, a1 = F[b]
VT.seg(a0, a1, M.A_pull_rope, at=(BOL[0] - 0.75, BOL[1] - 0.7, 1.28), rz=deg(170), expr=[(0, 'strain'), (25, 'happy')])
AV.seg(a0, a1, on_boat(M.A_idle), at=deck, rz=deg(190), expr=[(0, 'scared'), (30, 'happy')])
# --- b40: avo olha os pulsos vazios e sorri
b = 40; a0, a1 = F[b]
VT.seg(a0, a1, M.A_show_wrists, at=(PX - 0.2, HY + 20.0, 1.28), rz=deg(-30), expr=[(0, 'happy')])
AV40 = (PX + 0.47, HY + 19.78, 1.28); RZ40 = deg(-75)
def hand_on_shoulder40(g, f, d):   # mao da avo POUSA no ombro do heroi (IK ate o ombro de verdade, sem atravessar)
    p = M.A_idle(g, f, d); k = ss(4, 18, g)
    sh = Vector((PX - 0.2, HY + 20.0, 1.28)) + M.Euler((0, 0, deg(-30))).to_matrix() @ Vector((0.2, 0.0, 1.30 + 0.1))
    tg = M.Euler((0, 0, -RZ40)).to_matrix() @ (sh - Vector(AV40))
    q = {kk: list(v) for kk, v in p.items() if isinstance(v, list)}; M.ik_arm(q, 'R', tg, iters=30)
    for j in ('shR', 'elR'): p[j] = [a * (1 - k) + b * k for a, b in zip(p[j], q[j])]
    return p
AV.seg(a0, a1, hand_on_shoulder40, at=AV40, rz=RZ40, expr=[(0, 'listen'), (40, 'proud')],   # AO LADO do heroi (camera ve os dois)
       flap=lambda g: 0.45 * abs(math.sin(g / 3.0)) * ss(50, 56, g) * (1 - ss(100, 108, g)), look=(0, -0.012))
# --- b41: Rafa tenta levantar a argola e cai sentado
b = 41; a0, a1 = F[b]; FALL41 = WT('consegue', 41) - a0
RF.seg(a0, a1, M.A_lift_fail, at=(20.09, -0.52, 0), rz=deg(0), expr=[(0, 'strain'), (FALL41, 'shocked')], fall=FALL41, grab=-0.43)   # argola wR pousou em (20.09, -0.95)
# --- b42: final no pier, olhando para a camera
b = 42; a0, a1 = F[b]
VT.seg(a0, a1, M.A_idle, at=(PX - 0.4, HY + 18.0, 1.28), face='cam', off=-10, expr=[(0, 'neutral'), (40, 'smug')], look=(0, 0))
AV.seg(a0, a1, M.A_hand_shoulder, at=(PX + 0.5, HY + 18.4, 1.28), face='cam', off=35, expr='kind', side='R', yaw=0.5)

cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); M.COL.objects.link(cam); sc.camera = cam
cam_d.clip_start = 0.05; cam_d.clip_end = 600; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24
tgt = bpy.data.objects.new('tgt', None); M.COL.objects.link(tgt)
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
def rootp(ac, f):
    st = ac.state(f, nofaces=True)
    if not st: return Vector((0, 0, 0))
    p, at, rz, ev, flap, look, d = st; return Vector((at[0] + p.get('dx', 0), at[1] + p.get('dy', 0), at[2]))
def mv(c0, t0, c1, t1, l0=30, l1=None, e=(0, 1)):
    def fn(g, f, n):
        t = ss(e[0] * n, e[1] * n, g); return lerpv(c0, c1, t), lerpv(t0, t1, t), lerp(l0, l1 or l0, t)
    return fn
def follow(ac, off_c, off_t, l0=30, l1=None, drift=(0, 0, 0)):
    def fn(g, f, n):
        r = rootp(ac, f); t = g / max(1, n)
        return tuple(r + Vector(off_c) + Vector(drift) * t), tuple(r + Vector(off_t)), lerp(l0, l1 or l0, ss(0, n, g))
    return fn
CAMS = {}
CAMS[0] = mv((2.6, -4.6, 0.45), (-1.6, -0.2, 0.75), (2.0, -3.9, 1.05), (0.4, 0.2, 1.0), 24, 28)
def cam1(g, f, n):   # mostra o tamanho das argolas: tornozelo, sobe ate o pulso, abre no corpo inteiro
    k0 = ss(0, 28, g); k1 = ss(30, 56, g); k2 = ss(84, 110, g)
    c = lerpv(lerpv(lerpv((0.95, -2.05, 0.38), (0.75, -1.8, 0.33), k0), (0.95, -2.2, 1.2), k1), (0.25, -3.9, 1.1), k2)
    t = lerpv(lerpv((0.05, -0.42, 0.22), (0.1, -0.8, 1.05), k1), (0.0, -0.4, 0.92), k2)
    return c, t, lerp(32, 27, k2)
CAMS[1] = cam1
CAMS[2] = lambda g, f, n: (tuple((rootp(VT, f) + rootp(RF, f)) / 2 + Vector((5.5, -6.5, 1.3))), tuple((rootp(VT, f) + rootp(RF, f)) / 2 + Vector((0, 0, 0.8))), 22)
CAMS[3] = mv((14.0, -1.4, 1.25), (14.6, -5.2, 0.8), (14.2, -1.9, 1.2), (14.6, -5.2, 0.8), 24, 26)
CAMS[4] = mv((13.4, -7.3, 0.8), (14.4, -4.3, 0.7), (13.2, -7.6, 0.95), (14.4, -4.3, 0.85), 26, 26)
def cam5(g, f, n):
    if f < CUT5:   # close no cadinho no fogo: o ferro velho virando liquido
        t = ss(0, CUT5 - B0(5), g); return lerpv((PIT[0] + 0.45, PIT[1] - 1.25, 1.45), (PIT[0] + 0.32, PIT[1] - 1.0, 1.3), t), (PIT[0], PIT[1] + 0.05, 0.45), 30
    t = (g - (CUT5 - B0(5))) / max(1, n - (CUT5 - B0(5)))   # o avo despeja: a camera gira em volta (rosto dele, filete e molde)
    a = math.radians(lerp(-22, -78, t)); cx, cy = AVG[0] + 0.15, AVG[1] - 0.8; R = lerp(3.3, 2.9, t)
    return (cx + R * math.cos(a), cy + R * math.sin(a), lerp(1.25, 1.05, t)), (cx, cy, 0.68), lerp(26, 29, t)
CAMS[5] = cam5
CAMS[6] = mv((FX0 + 1.2, -2.2, 1.2), (FX0 + 0.0, 0.7, 0.95), (FX0 + 0.9, -1.8, 1.05), (FX0 + 0.1, 0.7, 0.9), 26, 30)
CAMS[7] = mv((FX0 - 0.4, -3.4, 1.0), (FX0 - 0.1, -0.4, 0.75), (FX0 - 0.2, -3.0, 0.95), (FX0 - 0.1, -0.45, 0.8), 24, 27)
CAMS[8] = mv((FX0 - 2.3, -3.0, 1.25), (FX0 - 2.9, -0.3, 0.7), (FX0 - 2.4, -2.6, 1.15), (FX0 - 2.7, -0.4, 0.72), 24, 28)
CAMS[9] = mv((FX0 + 0.6, -2.95, 2.05), (FX0 + 3.7, -0.8, 0.9), (FX0 + 1.6, -2.95, 1.65), (FX0 + 3.4, -1.4, 0.7), 15, 21)   # abre no quarto (janela, criado-mudo, prateleira) e chega no menino
CAMS[10] = mv((FX0 + 0.7, -2.1, 0.95), (FX0 - 1.2, 0.25, 0.7), (FX0 + 0.5, -1.7, 0.9), (FX0 - 1.2, 0.25, 0.68), 24, 28)   # de lado: o fogareiro/cadinho nao tapa o menino
CAMS[11] = mv((EX + 0.6, -6.6, 2.0), (EX, 0, 1.95), (EX - 0.3, -6.0, 2.0), (EX, 0, 1.95), 30, 30)
CAMS[12] = mv((EX + 6.3, -5.4, 1.45), (EX + 6.6, 0, 1.35), (EX + 6.9, -5.0, 1.55), (EX + 6.9, 0, 1.4), 26, 26)
CAMS[13] = mv((FX0 - 0.6, -4.2, 0.9), (FX0 - 1.0, -1.3, 0.5), (FX0 - 0.3, -4.0, 1.0), (FX0 - 0.9, -1.3, 0.55), 24, 24)
CAMS[14] = follow(VT, (4.2, -4.0, 1.0), (0.6, 0.2, 0.85), 24)
CAMS[15] = mv((19.6, -4.0, 1.1), (21.2, 0.0, 0.95), (19.9, -3.7, 1.1), (21.4, 0.0, 0.95), 24, 26)
CAMS[16] = mv((19.6, -3.6, 1.25), (20.85, -0.45, 0.95), (19.9, -3.1, 1.2), (20.85, -0.45, 0.95), 30, 34)
CAMS[17] = mv((19.8, -3.4, 1.0), (20.85, -0.45, 0.95), (19.5, -3.6, 0.9), (20.85, -0.45, 0.95), 30, 30)
CAMS[18] = mv((-2.4, HY - 1.4, 1.0), (-2, HY + 2, 0.8), (-2.2, HY - 0.8, 0.95), (-2, HY + 2, 0.85), 30, 36)
CAMS[19] = mv((-1.2, HY - 0.2, 1.5), (-2, HY + 2, 1.35), (-1.3, HY - 0.1, 1.5), (-2, HY + 2, 1.4), 30, 32)
CAMS[20] = mv((-2.8, HY - 2.2, 0.35), (-2, HY + 2, 1.6), (-2.9, HY - 2.5, 0.35), (-2, HY + 2, 2.6), 24, 22)
CAMS[21] = mv((0.4, HY + 0.2, 1.4), (-2, HY + 2.8, 0.3), (0.2, HY + 0.4, 1.6), (-2, HY + 2.8, 0.3), 26, 30)
CAMS[22] = mv((EX - 7.7, -3.4, 1.2), (EX - 8, 0, 1.0), (EX - 7.8, -4.4, 1.9), (EX - 8, 0, 1.7), 26, 24)
CAMS[23] = mv((-2.8, HY - 1.0, 0.9), (-2, HY + 2, 0.55), (-2.6, HY - 0.6, 0.8), (-2, HY + 2, 0.55), 30, 34)
CAMS[24] = mv((PX + 2.2, HY + 12.6, 2.4), (PX + 0.2, HY + 8.0, 2.3), (PX + 2.6, HY + 13.4, 2.6), (PX + 0.6, HY + 9.0, 2.0), 26, 24)
CAMS[25] = mv((PX + 0.2, HY + 13.6, 1.9), (PX, HY + 10.2, 2.4), (PX + 0.1, HY + 13.2, 1.8), (PX, HY + 10.2, 2.6), 30, 30)
CAMS[26] = mv((PX - 3.0, HY + 9.0, 2.8), (PX - 0.4, HY + 23.8, 1.4), (PX - 3.2, HY + 9.6, 2.7), (PX - 0.6, HY + 23.8, 1.4), 24, 25)
CAMS[27] = follow(VT, (3.6, -3.6, 0.9), (0.0, 0.6, 0.8), 24)
CAMS[28] = mv((19.0, -4.4, 0.9), (23.4, 3.0, 2.0), (19.6, -4.8, 0.9), (24.0, 6.0, 2.8), 24, 22)
CAMS[29] = mv((21.6, -5.5, 1.3), (22.2, 0.2, 1.1), (21.7, -5.7, 1.3), (22.2, 0.2, 1.1), 22, 22)
CAMS[30] = lambda g, f, n: (tuple(Vector(boatpos(f)) + Vector((-6.5, -5.5, 3.0))), tuple(Vector(boatpos(f)) + Vector((2.0, 2.0, 0.8))), 26)
def orbit31(g, f, n):
    """plano-sequencia: a camera passeia pela frente dele (de um lado ao outro) enquanto as argolas caem e o chao racha"""
    O0, O1 = B0(31), B1(32); u = (f - O0) / (O1 - O0); hx, hy = 21.0, -0.8
    a = -1.92 + lerp(-1.15, 1.15, 0.35 * u + 0.65 * ss(0, 1, u))   # meia volta PELA FRENTE: sempre ve o rosto, as maos e a argola (nunca de costas)
    low = ss(R3 - 16, R3 - 4, f) * (1 - ss(CRK - 8, CRK - 2, f))   # desce no agachamento (argolas do tornozelo)
    imp = ss(CRK - 6, CRK, f)                                    # no impacto: rente ao chao, ve a rachadura
    R = 3.4 + 0.5 * imp; h = lerp(lerp(1.2, 0.7, low), lerp(0.45, 1.6, ss(CRK + 4, O1, f)), imp)
    tz = lerp(lerp(0.9, 0.45, low), lerp(0.2, 0.7, ss(CRK + 4, O1, f)), imp)
    return (hx + R * math.cos(a), hy + R * math.sin(a), h), (hx, hy, tz), 24
CAMS[31] = orbit31; CAMS[32] = orbit31
def cam33(g, f, n):
    if f < STREET:
        r = rootp(VT, f); st = VT.state(f, nofaces=True); jz = max(0.0, st[0].get('dz', 0)) * 0.75 if st else 0.0   # camera sobe junto no pulo
        return tuple(r + Vector((-1.6, -5.8, 1.3 + jz * 0.6))), tuple(r + Vector((0.7, 0, 1.0 + jz))), 24
    r = rootp(VT, f); bs = STREET + 5
    if f < bs + 26:   # estouro: plano aberto de lado (ve o cone de vapor e o anel de choque) e vai fechando
        k = ss(bs + 8, bs + 26, f); return tuple(r + Vector(lerpv((0.6, -6.0, 1.3), (2.2, -2.8, 0.6), k))), tuple(r + Vector(lerpv((-0.8, 0, 0.9), (-0.6, 0, 1.0), k))), lerp(22, 24, k)
    return tuple(r + Vector((2.2, -2.8, 0.6))), tuple(r + Vector((-0.6, 0, 1.0))), 24
CAMS[33] = cam33
CAMS[34] = mv((20.8, 3.8, 1.6), (24.2, 0.4, 1.4), (20.2, 4.6, 2.0), (25.6, -1.6, 1.9), 26, 22)   # Rafa em choque de 3/4, arquibancada virando ao fundo (antes: camera olhava so a arquibancada, Rafa ficava atras)
def cam35(g, f, n):
    if f < GRAB - 10: r = rootp(VT, f); return tuple(r + Vector((1.6, 2.6, 0.8))), tuple(r + Vector((0, 0, 1.0))), 26
    k = ss(GRAB - 10, GRAB + 40, f)   # 3/4 de frente: rosto e maos na corda, corpo inteiro
    return lerpv((PX + 0.8, HY + 27.7, 1.28 + 1.4), (PX + 0.6, HY + 27.2, 1.28 + 1.2), k), (PX - 0.3, HY + 24.4, 1.28 + 0.95), 26
CAMS[35] = cam35
CAMS[36] = mv((PX + 3.0, HY + 24.3, 2.3), (PX - 0.3, HY + 24.9, 2.0), (PX + 3.3, HY + 25.4, 2.4), (PX - 0.3, HY + 25.9, 2.0), 22, 22)   # de lado: heroi inteiro puxando a corda para o barco (antes: nuca tapava a tela)
CAMS[37] = mv((BOL[0] - 2.2, BOL[1] - 3.2, 2.5), (BOL[0] - 0.3, BOL[1] - 0.1, 1.75), (BOL[0] - 2.4, BOL[1] - 3.0, 2.5), (BOL[0] - 0.3, BOL[1] - 0.1, 1.75), 24, 26)
CAMS[38] = mv((EB[0] + 0.3, -7.2, 1.5), (EB[0] + 0.2, 0, 1.1), (EB[0] + 0.1, -6.8, 1.5), (EB[0] + 0.1, 0, 1.1), 20, 20)
CAMS[39] = mv((PX + 3.0, HY + 25.0, 4.5), (ROCKS[0] - 2.0, ROCKS[1] - 1.8, 0.5), (PX + 4.0, HY + 26.0, 4.0), (ROCKS[0] - 2.2, ROCKS[1] - 2.0, 0.5), 30, 34)
CAMS[40] = mv((PX - 1.5, HY + 17.4, 1.75 + 1.28), (PX + 0.2, HY + 19.9, 1.1 + 1.28), (PX - 1.2, HY + 17.8, 1.7 + 1.28), (PX + 0.2, HY + 19.9, 1.2 + 1.28), 30, 34)   # avo ao lado do heroi: ninguem tapa ninguem
CAMS[41] = mv((19.1, -3.6, 1.1), (20.1, -0.75, 0.5), (19.3, -3.2, 1.0), (20.1, -0.6, 0.45), 24, 26)
CAMS[42] = mv((PX + 0.2, HY + 14.8, 1.5 + 1.28), (PX + 0.05, HY + 18.2, 1.0 + 1.28), (PX + 0.1, HY + 15.6, 1.45 + 1.28), (PX + 0.05, HY + 18.2, 1.05 + 1.28), 26, 30)
def CAMPOS(f):
    b = [bb for bb in BT if B0(bb) <= f < B1(bb)][0]; return CAMS[b](f - B0(b), f, B1(b) - B0(b))[0]
M.CAMPOS = CAMPOS
def peso_vt(f):
    if f < B0(31): return 1.0
    return sum(1 for r in (R1, R2, R3, R4) if f < r) / 4.0
VT.peso = peso_vt
VB.peso = lambda f: 0.0 if WT('tirou', 18) + 6 <= f < B0(23) + 14 else 1.0
KID.peso = lambda f: 1.0
M.CUTS = set(B0(bb) for bb in BT) | {CUT5}
MARK('for i, ac in enumerate((VT, VB')
for i, ac in enumerate((VT, VB, KID, RF, AV, PT)): ac.bake(seed=i + 1)
sc.frame_set(0)

# ---------------------------------------------- argolas presas: visiveis so' quando a historia mostra
RV = {'wL': [(0, 0), (B0(1), 1), (B1(1), 0), (PULL16 + 6, 1), (B1(17), 0), (B0(31), 1), (CARRY['wL'][0], 0)],
      'wR': [(0, 0), (B0(1), 1), (B1(1), 0), (B0(31), 1), (CARRY['wR'][0], 0)],
      'aL': [(0, 0), (B0(1), 1), (B1(1), 0), (B0(31), 1), (CARRY['aL'][0], 0)],
      'aR': [(0, 0), (B0(1), 1), (B1(1), 0), (B0(31), 1), (CARRY['aR'][0], 0)]}
if os.environ.get('PALITO'):   # palito nao tem agasalho: as argolas aparecem o video todo, ate' ele tirar (b31)
    RV = {k: [(0, 1), (CARRY[k][0], 0)] for k in RV}
for k, pairs in RV.items(): vis(VT.rings[k], pairs)
vis(VB.rings['wL'], [(0, 1), (WT('tirou', 18) + 6, 0), (B0(23) + 14, 1)])
# manga puxada (b16-17) e mangas/calcas sobem ao tirar as argolas (b31)
for s in ('L', 'R'):
    J = VT.J['slv' + s]
    pr = [(0, 1.0)]
    if s == 'L': pr += [(PULL16, 1.0), (PULL16 + 8, 0.25), (B1(17), 0.25), (B1(17) + 1, 1.0)]
    rr = R1 if s == 'L' else R2
    pr += [(rr - 10, 1.0), (rr - 4, 0.2), (NF - 1, 0.2)]
    key(J, 'scale', 2, pr)
    key(J, 'location', 2, [(f, J.location.z + (1 - v) * 0.12) for f, v in pr])

# argola solta na mao (praia) = FREE[0] na mao direita
MARK('# --------------------------------------')
# ---------------------------------------------- argolas soltas: queda balistica e pouso (b31) / mao na praia (b18-23)
def wpos(obj, f):
    sc.frame_set(f); return obj.matrix_world.translation.copy()
LAND = []
def handpt(h, f):
    sc.frame_set(f); mw = VT.J['wr' + h].matrix_world; return mw @ Vector((0, -0.01, -0.08))
RING_T = {'wL': (0.8, -0.45), 'wR': (-0.8, -0.45), 'aL': (0.55, 0.45), 'aR': (-0.55, 0.45)}   # pouso (local do heroi): afastadas 0,8 m
REL = [('wL', (0.4, -0.5, 0.6)), ('wR', (-0.4, -0.5, 0.6)), ('aL', (0.5, -0.3, 0.3)), ('aR', (-0.5, -0.3, 0.3))]
for i, (rk, vel) in enumerate(REL):
    c0, c1, hands, limb = CARRY[rk]
    L = [[], [], []]; RR = [[], [], []]; landed = None; rot = 0.0; prev = None
    for j in range(3): L[j].append((c0 - 1, M.HIDE[j]))
    for f in range(c0, c1 + 1):   # argola na mao: segue a mao (ou o meio das duas) com o giro do membro de onde saiu
        hp = [handpt(h, f) for h in hands]; p = sum(hp, Vector()) / len(hp)
        sc.frame_set(f); e = VT.J[limb].matrix_world.to_euler()
        if f == c0: off = VT.rings[rk].matrix_world.translation - p   # sem salto na troca presa -> solta
        p = p + off * (1 - ss(c0, c0 + 3, f))
        for j in range(3): L[j].append((f, p[j])); RR[j].append((f, e[j]))
        if prev is not None: vcur = (p - prev) * 30
        prev = p.copy()
    # voo ate um ponto proprio do chao (para fora do corpo, longe das outras): nunca cai uma argola em cima da outra
    tl = RING_T[rk]; T = Vector((21.0, -0.8, 0.075)) + M.Euler((0, 0, deg(-20))).to_matrix() @ Vector((tl[0], tl[1], 0))
    p0 = p.copy(); NFL = 15; tt = NFL / 30.0; v0 = (T - p0) / tt + Vector((0, 0, 0.5 * 9.8 * tt)); eu = list(e)
    exT = 2 * math.pi * round((eu[0] + 3 * math.pi) / (2 * math.pi))
    for f in range(c1 + 1, NF, 1):
        k = f - c1
        if k <= NFL:
            t = k / 30.0; p = p0 + v0 * t - Vector((0, 0, 0.5 * 9.8 * t * t)); u = k / NFL
            if k == NFL: p = T.copy(); landed = f; LAND.append((f, p.copy()))
        sink = -0.02 * ss(CRK, CRK + 8, f)
        if landed is not None and f > landed + 6 and f % 6 and f < NF - 1 and not (B0(41) - 2 < f < B1(41) + 2): continue
        for j in range(3): L[j].append((f, (p.x, p.y, p.z + (sink if landed else 0))[j]))
        uu = min(1.0, k / NFL)   # gira no ar e chega deitada (furo para cima)
        RR[0].append((f, lerp(eu[0], exT, uu))); RR[1].append((f, lerp(eu[1], 0.0, uu))); RR[2].append((f, eu[2]))
    for j in range(3): key(FREE[i], 'location', j, L[j]); key(FREE[i], 'rotation_euler', j, RR[j])
    # Rafa (b41) mexe na argola 0
    lf_, lp_ = LAND[-1]   # cada argola que cai: pancada seca, poeira, lascas do concreto, onda no chao
    fx.puff(lf_, (lp_.x, lp_.y, 0.04), n=5, size=0.07, spread=0.5, up=0.16, life=20, seed=i)
    fx.puff(lf_ + 2, (lp_.x, lp_.y, 0.04), n=2, size=0.09, spread=0.3, up=0.35, life=26, seed=i + 40, drift=(0.05, 0.15, 0.15))
    fx.debris_burst(lf_, (lp_.x, lp_.y, 0.05), n=12, speed=2.6, seed=i, size=0.05)
    fx.shockwave(lf_, (lp_.x, lp_.y, 0.02), R=1.0, life=11)
# argola na mao na praia (b18-b23)
TAKE = WT('tirou', 18) + 6
hand_pairs = [[], [], []]
for f in range(TAKE, B0(23) + 14, 2):
    p = wpos(VB.J['wrR'], f) + Vector((0, 0, -0.07)) if f < B0(21) or f >= B0(23) else Vector((-2.6, HY + 1.6, 0.11))
    if os.environ.get('PALITO') and (f < B0(21) or f >= B0(23)):   # cabeca do palito e' maior: argola na mao nunca encosta nela
        sc.frame_set(f); hc = VB.J['head'].matrix_world @ Vector((0, 0, 0.23))
        dv = p - hc; rr = 0.245 * M.PAL_HEAD + 0.13
        if dv.length < rr: p = hc + dv.normalized() * rr
    for j in range(3): hand_pairs[j].append((f, p[j]))
HOLD = M.cuff(M.HIDE, 0.056, 0.098, 0.13, toon('ironcuff', '#4a4e57', shade=0.48, spec=True, tex='metal'), name='holdring', ol=0.01, axis='x')
for j in range(3): key(HOLD, 'location', j, [(TAKE - 1, M.HIDE[j])] + hand_pairs[j] + [(B0(23) + 15, M.HIDE[j])])

MARK('# --------------------------------------')
# ---------------------------------------------- rachaduras
def crack_at(o, f, pos, s0, s1=None, f1=None, rz=0.0):
    o.location = (pos[0], pos[1], pos[2] + 0.004); o.rotation_euler = (0, 0, rz)
    pr = [(0, 0.0), (f - 1, 0.0), (f + 3, s0)]
    if s1: pr += [(f1, s0), (f1 + 14, s1)]
    for i in range(2): key(o, 'scale', i, pr)
ci = 0
for k, sf in enumerate(STEPS0):    # b0: cada passo racha a pista
    sc.frame_set(sf); foot = VT.J['anL' if k % 2 == 0 else 'anR'].matrix_world.translation
    crack_at(CRACKS[ci], sf, (foot.x, foot.y, 0.0), 0.22, rz=k * 1.7); ci += 1
    fx.puff(sf, (foot.x, foot.y, 0.04), n=3, size=0.09, spread=0.25, up=0.12, life=18, seed=40 + k)
for i, (lf, lp) in enumerate(LAND):   # b31/32: argolas
    crack_at(CRACKS[ci], lf, (lp.x, lp.y, 0.0), 0.55, s1=2.6, f1=CRK, rz=i * 1.3); ci += 1
# b4: estrela no pe
STAR_P = (14.25, -4.45, 0.2)
key(STAR, 'location', 0, [(HIT4 - 1, M.HIDE[0]), (HIT4, STAR_P[0]), (HIT4 + 10, M.HIDE[0])], 'CONSTANT')
key(STAR, 'location', 1, [(HIT4 - 1, M.HIDE[1]), (HIT4, STAR_P[1]), (HIT4 + 10, M.HIDE[1])], 'CONSTANT')
key(STAR, 'location', 2, [(HIT4 - 1, M.HIDE[2]), (HIT4, STAR_P[2]), (HIT4 + 10, M.HIDE[2])], 'CONSTANT')
for i in range(3): key(STAR, 'scale', i, [(HIT4, 0.05), (HIT4 + 3, 0.25), (HIT4 + 10, 0.0)])
fx.puff(HIT4, (14.2, -4.4, 0.05), n=3, size=0.1, spread=0.3, up=0.15, life=16, seed=4)
# b32: o grande impacto
CTR = Vector((sum(p.x for _, p in LAND) / 4, sum(p.y for _, p in LAND) / 4, 0.03))
fx.shockwave(CRK, (CTR.x, CTR.y, 0.02), R=3.5, life=16); fx.shockwave(CRK + 4, (CTR.x, CTR.y, 0.02), R=2.2, life=14)
pass
for i, (lf, lp) in enumerate(LAND):   # meia tonelada: o concreto estoura, nuvem grossa de poeira que sobe e fica pairando
    fx.puff(CRK + i, (lp.x, lp.y, 0.05), n=8, size=0.28, spread=1.9, up=0.8, life=46, seed=60 + i)
    fx.puff(CRK + 4 + i, (lp.x, lp.y, 0.1), n=2, size=0.42, spread=0.8, up=1.5, life=55, seed=80 + i, drift=(0.2, 0.5, 0.6))
    fx.debris_burst(CRK + i, (lp.x, lp.y, 0.05), n=18, speed=4.4, seed=70 + i, size=0.075)
fx.flash_at(CRK, (CTR.x, CTR.y, 0.2), R=1.2, life=5)
fx.puff(CRK + 6, (CTR.x, CTR.y, 0.05), n=12, size=0.35, spread=3.4, up=0.3, life=48, seed=99)   # anel de poeira rasteira
SLABS = []
for i, (lf, lp) in enumerate(LAND): SLABS += M.slabs((lp.x, lp.y), 90 + i, n=7, R=0.62)
for s in SLABS:
    z = s.location.z; rx = s.rotation_euler.copy()
    key(s, 'location', 2, [(CRK - 1, -0.3), (CRK + 4, z), (NF - 1, z)])
# b0 passos / b2 b14 poeira de passo pesado
# passos: cada pisada levanta poeira; com as argolas a pisada e' pesada (poeira grossa, lascas, onda no chao, tranco na camera)
STEPSHAKE = []
def passos(ac, nome):
    for d in ac.segs:
        if d['f0'] < F[1][0] and ac is VT: continue   # b0 tem passos proprios (rachaduras)
        nm = getattr(d['act'], '__name__', '')
        if not ('run' in nm or 'walk' in nm or 'per' in d): continue
        per = d.get('per', 12 if 'run' in nm else 26); ph0 = d.get('ph', 0); k = 0
        gust_on = False
        for f in range(d['f0'], d['f1']):
            at0 = d['at'](f) if callable(d['at']) else d['at']; at1 = d['at'](f + 1) if callable(d['at']) else d['at']
            vel = ((at1[0] - at0[0]) * 30.0, (at1[1] - at0[1]) * 30.0); sp = math.hypot(*vel)
            if sp < 0.6: continue
            w = ac.peso(f) if ac.peso else 0.0
            if sp > 5.5 and w < 0.3 and f % 2 == 0: fx.gust(f, (at0[0], at0[1], at0[2]), vel, seed=sum(map(ord, nome)), n=2)   # vento passando
            g = f - d['f0'] + ph0; phase = (g / per) % 0.5
            if not (0.25 <= phase < 0.25 + 1.0 / per): continue
            sc.frame_set(f); k += 1
            a = ac.J['anL' if k % 2 else 'anR'].matrix_world.translation; z0 = max(0.04, at0[2] + 0.04)
            back = (-vel[0] * 0.25, -vel[1] * 0.25, 0.2)
            fx.puff(f, (a.x, a.y, z0), n=2 + int(3 * w), size=0.08 + 0.12 * w, spread=0.25 + 0.4 * w, up=0.1 + 0.15 * w, life=16 + int(14 * w), seed=f + k, drift=back)
            if w > 0.5:
                fx.debris_burst(f, (a.x, a.y, z0), n=3, speed=1.4, seed=f + 7, size=0.025)
                fx.shockwave(f, (a.x, a.y, z0 - 0.02), R=0.45 + 0.35 * w, life=9)
                STEPSHAKE.append((f, 5, 0.012 * w))
for nome, ac in (('vt', VT), ('vb', VB), ('kid', KID), ('rf', RF), ('pt', PT)): passos(ac, nome)
for f in range(F[14][0], F[14][1], 9):
    sc.frame_set(f); a = VT.J['anL' if (f // 9) % 2 else 'anR'].matrix_world.translation
    crack_at(CRACKS[ci % len(CRACKS)], f, (a.x, a.y, 0), 0.14) if ci < len(CRACKS) else None; ci += 1
if os.environ.get('PALITO'):   # efeitos a mais: cada puxao do Rafa arrasta o pe (poeira), estala a argola (faisca) e espirra suor
    a17, e17 = F[17]
    for f in range(a17 + 6, e17 - 4):
        g = f - a17; u = (g % 30) / 30.0
        if abs(u - 0.27) < 1 / 60.0:   # instante do arranque
            sc.frame_set(f); fp = RF.J['anR'].matrix_world.translation; hd = RF.J['head'].matrix_world @ Vector((0, 0, 0.23))
            fx.puff(f, (fp.x, fp.y, 0.04), n=4, size=0.1, spread=0.35, up=0.12, life=18, seed=f, drift=(0.3, -0.2, 0.1))
            c_ = VT.J['elL'].matrix_world @ (Vector((0.245, 0, 0.855)) - M.REST['VTelL'])
            fx.sparks(f + 1, tuple(c_), n=6, speed=1.2, seed=f + 3, up=0.4)
            fx.splash(f + 2, (hd.x, hd.y, hd.z + 0.1), n=5, speed=1.1, seed=f + 5, size=0.022)
            STEPSHAKE.append((f, 5, 0.01))
    # suor de esforco nas cenas de forca (garfo, flexao, corda)
    for ac, bb in ((KID, 8), (KID, 10), (VT, 35), (VT, 36), (VT, 37), (RF, 41)):
        a_, e_ = F[bb]
        for f in range(a_ + 10, e_ - 6, 22):
            sc.frame_set(f); hd = ac.J['head'].matrix_world @ Vector((0, 0, 0.23))
            if (ac.J['root'].matrix_world.translation - Vector(M.HIDE)).length < 5: continue
            fx.splash(f, (hd.x, hd.y, hd.z + 0.12), n=3, speed=0.9, seed=f + bb, size=0.02)
# b1: os bracos caem com o peso e o chao sente
fx.puff(DROP1, (0.0, -0.4, 0.04), n=7, size=0.2, spread=0.8, up=0.2, life=26, seed=101); fx.shockwave(DROP1, (0.0, -0.4, 0.02), R=1.3, life=12)
STEPSHAKE.append((DROP1, 8, 0.03))
# b5/b6 forja: fagulhas
# ===================== FORJA (b5-b10): fogo vivo, ferro velho derretendo, ferro liquido escorrendo do cadinho para o molde
from mathutils import Matrix as _Mx, Euler as _Eu
FA, FB = B0(5), B1(10)
GLOW3 = toon('glow3', '#fff6c8', flat=True, emit=3.4); DARKI = toon('darkiron', '#2c2a2e', shade=0.5, spec=True)
FLAME = toon('flame', '#ff8200', flat=True, emit=1.15); FLAME2 = toon('flame2', '#ffd21e', flat=True, emit=1.6)
FLR = toon('flamer', '#ff2800', flat=True, alpha=True, emit=1.05); FLC = toon('flamec', '#fff0a8', flat=True, emit=1.6)
FLH = toon('flameh', '#ff6a14', flat=True, alpha=True, emit=1.6)
def _tongue(x, y, z, w, h, mat, par, al=None):   # lingua de fogo em gota: bulbo redondo embaixo + ponta fina em cima
    for o in (make('sphere', (x, y, z + w), (w, w, w * 1.1), mat=mat, parent=par, segs=12),
              make('cone', (x, y, z + w * 1.4 + h * 0.5), (w * 0.98, w * 0.98, h * 0.5), mat=mat, parent=par, segs=12)):
        if al is not None: key(o, 'color', 3, [(FA - 2, al), (FB + 2, al)])
def flames(cx, cy, z0, R, n, h, seed, fade=None):
    """fogo em 3 camadas (vermelho por fora, laranja no meio, miolo amarelo-branco), gotas que tremem e balancam,
    halo de brilho e labaredas que se soltam e sobem apagando"""
    r = random.Random(seed)
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-0.3, 0.3); rr = R * r.uniform(0.78, 1.08); hh = h * r.uniform(0.6, 1.25)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a); w = 0.07 * hh / 0.4
        E = empty('fl%d_%d' % (seed, i), (x, y, z0))
        _tongue(x, y, z0, w * 1.15, hh * 1.1, FLR, E, 0.35)
        _tongue(x, y, z0 + 0.01, w * 0.78, hh * 0.8, FLAME, E)
        _tongue(x, y, z0 + 0.02, w * 0.6, hh * 0.62, FLAME2, E)
        ph = r.uniform(0, 6.28); sp = r.uniform(0.45, 0.85)
        fd = fade or (lambda f: 1.0)
        sz = [(f, fd(f) * max(0.3, 0.78 + 0.3 * math.sin(f * sp + ph) + 0.18 * math.sin(f * 1.9 * sp + 2 * ph) + 0.08 * math.sin(f * 3.1 * sp + ph))) for f in range(FA - 2, FB + 2)]
        key(E, 'scale', 2, sz); key(E, 'scale', 0, [(f, 0.85 + 0.2 * v) for f, v in sz]); key(E, 'scale', 1, [(f, 0.85 + 0.2 * v) for f, v in sz])
        key(E, 'rotation_euler', 0, [(f, 0.16 * math.sin(f * 0.31 + ph) + 0.05 * math.sin(f * 0.9 + ph)) for f in range(FA - 2, FB + 2, 2)])
        key(E, 'rotation_euler', 1, [(f, 0.14 * math.sin(f * 0.27 + 2 * ph)) for f in range(FA - 2, FB + 2, 2)])
    make('cylcap', (cx, cy, z0 + 0.01), (R * 1.05, R * 1.05, 0.012), mat=FLAME2, segs=20)   # brasa viva na base do fogo
    hal = make('sphere', (cx, cy, z0 + h * 0.5), (R * 1.5, R * 1.5, h * 0.9), mat=FLH, segs=16)   # halo de brilho
    key(hal, 'color', 3, [(f, (fade or (lambda f: 1.0))(f) * (0.22 + 0.06 * math.sin(f * 0.5 + seed))) for f in range(FA - 2, FB + 2, 2)])
    P = M.Pool(lambda i: make('sphere', (0, 0, -50), (0.04, 0.04, 0.07), mat=(FLAME, FLR, FLAME2)[i % 3], segs=8), 3 * n)
    t = FA
    while t < FB:   # labaredas soltas: gotinhas que sobem, encolhem e somem
        d = r.randint(12, 20); a = r.uniform(0, 6.28); rr = R * r.uniform(0, 0.7); x0, y0 = cx + rr * math.cos(a), cy + rr * math.sin(a); sv = r.uniform(0.7, 1.3); wob = r.uniform(0, 6)
        if fade is None or fade(t) > 0.4: P.spawn(t, t + d, lambda g, ff, x0=x0, y0=y0, d=d, sv=sv, wob=wob: ((x0 + 0.04 * math.sin(ff * 0.5 + wob), y0, z0 + h * 0.6 + h * 1.3 * g / d), sv * max(0.05, 1 - g / d)))
        t += r.randint(1, 3)
    P.bake()
_rf = random.Random(55)
# fogareiro do cadinho (pedras + grelha + fogo) e mais fogo na forja do fundo
for i in range(9):
    a = 2 * math.pi * i / 9; make('sphere', (PIT[0] + 0.33 * math.cos(a), PIT[1] + 0.33 * math.sin(a), 0.08), (0.11, 0.1, 0.09), mat=STONE, ol=0.008, segs=8)
for i in range(7): make('sphere', (PIT[0] + _rf.uniform(-0.2, 0.2), PIT[1] + _rf.uniform(-0.2, 0.2), 0.04), (0.06,) * 3, mat=GLOW if i % 2 else GLOW2, segs=8)
for k in range(4): make('cylcap', (PIT[0] - 0.18 + 0.12 * k, PIT[1], 0.17), (0.012, 0.012, 0.3), rot=(math.pi / 2, 0, 0), mat=DARKI, segs=6)
flames(PIT[0], PIT[1], 0.05, 0.3, 14, 0.44, 3, fade=lambda f: 1 - 0.85 * ss(B1(7), B1(7) + 40, f))   # fogareiro apaga em brasa depois do despejo (b8+): nao fica fogo na frente do menino
flames(FX0 + 1.6, 2.4, 1.0, 0.6, 12, 0.4, 4)
# cadinho com cabo (o avo segura pelo cabo e gira para derramar)
CRUC = empty('cruc', (0, 0, 0))
make('cyl', (0, 0, -0.07), (0.2, 0.2, 0.25), mat=toon('cruc', '#4a3a33', shade=0.55), ol=0.012, parent=CRUC, segs=18)   # boca aberta: ve o ferro dentro
make('cylcap', (0, 0, -0.31), (0.2, 0.2, 0.012), mat=toon('cruc', '#4a3a33', shade=0.55), parent=CRUC, segs=18)
make('torus:0.25', (0, 0, 0.18), (0.2, 0.2, 0.2), mat=toon('crucr', '#5c4a40', shade=0.55), ol=0.008, parent=CRUC, segs=18)
make('cone', (0.21, 0, 0.17), (0.05, 0.06, 0.03), rot=(0, math.pi / 2, 0), mat=toon('cruc', '#4a3a33', shade=0.55), parent=CRUC, segs=8)   # bico
make('torus:0.12', (0, 0, -0.02), (0.215, 0.215, 0.215), mat=DARKI, parent=CRUC, segs=18)   # anel do cabo
make('cylcap', (0, 0.4, -0.02), (0.016, 0.016, 0.2), rot=(math.pi / 2, 0, 0), mat=DARKI, ol=0.005, parent=CRUC, segs=8)
make('cylcap', (0, 0.6, -0.02), (0.022, 0.022, 0.07), rot=(math.pi / 2, 0, 0), mat=WOOD, ol=0.005, parent=CRUC, segs=8)
SURF = empty('crsurf', (0, 0, 0), CRUC)
make('cylcap', (0, 0, 0), (0.17, 0.17, 0.008), mat=GLOW2, parent=SURF, segs=18)
for k in range(5): make('sphere', (_rf.uniform(-0.1, 0.1), _rf.uniform(-0.1, 0.1), 0.01), (0.022, 0.022, 0.008), mat=GLOW3, parent=SURF, segs=8)
SCRAP = []
for k in range(7):
    o = make('cube', (_rf.uniform(-0.09, 0.09), _rf.uniform(-0.09, 0.09), 0.12 + _rf.uniform(0, 0.08)), (_rf.uniform(0.03, 0.07), _rf.uniform(0.015, 0.03), _rf.uniform(0.02, 0.04)),
             rot=(_rf.uniform(0, 1), _rf.uniform(0, 1), _rf.uniform(0, 3)), mat=GLOW if k % 2 else DARKI, ol=0.004, parent=CRUC, smooth=False)
    SCRAP.append(o)
BUB = [make('sphere', (0, 0, 0), (0.025,) * 3, mat=GLOW3, parent=SURF, segs=8) for _ in range(5)]
# caminho do cadinho: no fogo ate o corte; depois nas maos do avo
TILT = lambda g: 1.3 * ss(6, 20, g) * (1 - 0.55 * ss(48, 58, g))
PATH = {}
for f in range(FA, FB + 1):
    if f < CUT5 or f > B1(5): PATH[f] = (Vector((PIT[0], PIT[1], 0.5)), 0.0); continue
    sc.frame_set(f); h = (AV.J['wrL'].matrix_world.translation + AV.J['wrR'].matrix_world.translation) / 2
    PATH[f] = (Vector((h.x, h.y - 0.66, h.z - 0.02)), TILT(f - CUT5))
for j in range(3): key(CRUC, 'location', j, [(f, PATH[f][0][j]) for f in range(FA, FB + 1)])
key(CRUC, 'rotation_euler', 1, [(f, PATH[f][1]) for f in range(FA, FB + 1)])
def lip_at(f):
    o, th = PATH[f]; return o + _Mx.Rotation(th, 4, 'Y') @ Vector((0.25, 0, 0.17))
# o ferro velho afunda e some; o liquido sobe e borbulha
WD = WT('derreteu', 5)
for o in SCRAP:
    z0 = o.location.z; key(o, 'location', 2, [(FA, z0), (WD + 6, z0 - 0.05), (CUT5, z0 - 0.16)])
    for i in range(3): key(o, 'scale', i, [(FA, 1.0), (WD - 4, 1.0), (CUT5 - 4, 0.0)])
key(SURF, 'location', 2, [(FA, 0.02), (WD, 0.06), (CUT5 - 2, 0.13), (CUT5 + 20, 0.13), (CUT5 + 50, 0.0)])
for i, o in enumerate(BUB):
    bx, by = _rf.uniform(-0.11, 0.11), _rf.uniform(-0.11, 0.11); o.location = (bx, by, 0.0)
    pr = []
    for f in range(FA, CUT5 + 30):
        t = ((f + 7 * i) % 13) / 13.0; pr.append((f, 0.02 + 1.4 * t if t < 0.75 else 0.0))
    for j in range(3): key(o, 'scale', j, pr)
for f in range(FA + 6, CUT5, 6): fx.sparks(f, (PIT[0] + _rf.uniform(-0.08, 0.08), PIT[1] + _rf.uniform(-0.08, 0.08), 0.66), n=2, speed=0.9, seed=f + 500, up=1.8)
# molde da argola: bloco escuro com canal em anel que se enche de ferro brilhante
PF = CUT5 + 22; L0 = lip_at(PF); FALL = math.sqrt(2 * max(0.2, L0.z - 0.14) / 9.8); VH = 0.35
D5 = Vector((L0.x + VH * FALL, L0.y, 0.14))
make('cube', (D5.x - 0.02, D5.y - 0.12, 0.065), (0.24, 0.27, 0.065), mat=DARKI, ol=0.01, smooth=False)
make('torus:0.3', (D5.x - 0.02, D5.y - 0.2, 0.13), (0.13, 0.13, 0.07), mat=toon('groove', '#141215', shade=0.8), segs=28)
make('cylcap', (D5.x, D5.y, 0.13), (0.05, 0.05, 0.01), mat=toon('groove', '#141215', shade=0.8), segs=14)
FILL = make('torus:0.3', (D5.x - 0.02, D5.y - 0.2, 0.135), (0.13, 0.13, 0.06), mat=GLOW2, segs=28, name='ringfill')
SPRUE = make('cylcap', (D5.x, D5.y, 0.136), (0.045, 0.045, 0.012), mat=GLOW3, segs=14, name='sprue')
P0, P1 = CUT5 + 18, CUT5 + 52   # filete de ferro liquido
for j in range(2): key(FILL, 'scale', j, [(0, 0.0), (P0 + 3, 0.0), (P0 + 4, 1.0), (P1, 1.0), (B1(10), 1.0)])
key(FILL, 'scale', 2, [(0, 0.0), (P0 + 3, 0.0), (P0 + 4, 0.15), (P1, 1.0), (P1 + 1, 1.0)])
for j in range(3): key(SPRUE, 'scale', j, [(0, 0.0), (P0 + 2, 0.0), (P0 + 4, 1.0)] + [(f, 1.0 + 0.18 * math.sin(f * 1.3)) for f in range(P0 + 5, P1, 2)] + [(P1 + 6, 1.0)])
# glints cintilando no metal liquido
for i in range(8):
    a = 2 * math.pi * i / 8; o = make('sphere', (D5.x - 0.02 + 0.13 * math.cos(a), D5.y - 0.2 + 0.13 * math.sin(a), 0.155), (0.012,) * 3, mat=GLOW3, segs=6)
    for j in range(3): key(o, 'scale', j, [(f, (1.0 if ((f // 3 + i * 5) % 7) < 2 else 0.0) if f > P0 + 4 + 3 * i else 0.0) for f in range(P0, FB, 1)], 'CONSTANT')
# filete continuo (8 gomos) + gotas correndo por dentro (fluxo) -> parece liquido descendo
SEG = [make('cylcap', M.HIDE, (1, 1, 1), mat=GLOW2, segs=10, name='stream%d' % i) for i in range(8)]
BL = M.Pool(lambda i: make('sphere', M.HIDE, (1, 1, 1), mat=GLOW3 if i % 3 == 0 else GLOW2, segs=8, name='blob%d' % i), 48)
def strm(f, tau):
    L = lip_at(f); T = math.sqrt(2 * max(0.05, L.z - D5.z) / 9.8); u = min(tau, T)
    return Vector((lerp(L.x, D5.x, u / T), lerp(L.y, D5.y, u / T), L.z - 4.9 * u * u)), T
SK = {i: ([[], [], []], [[], [], []], [[], [], []]) for i in range(8)}
for f in range(FA, FB + 1):
    on = P0 <= f <= P1; w = ss(P0, P0 + 3, f) * (1 - ss(P1 - 5, P1, f))
    for i in range(8):
        if not on:
            for j in range(3): SK[i][0][j].append((f, M.HIDE[j])); SK[i][1][j].append((f, 0.0)); SK[i][2][j].append((f, 0.0))
            continue
        T = strm(f, 0)[1]; a, _ = strm(f, T * i / 8); b, _ = strm(f, T * (i + 1) / 8); c = (a + b) / 2; v = b - a
        rot = v.normalized().to_track_quat('Z', 'Y').to_euler()
        rr = (0.022 + 0.008 * i / 8) * w * (1 + 0.15 * math.sin(f * 1.7 + i * 2.1))   # afina e alarga, treme
        for j in range(3): SK[i][0][j].append((f, c[j])); SK[i][2][j].append((f, rot[j]))
        SK[i][1][0].append((f, rr)); SK[i][1][1].append((f, rr)); SK[i][1][2].append((f, v.length * 0.62))
for i, o in enumerate(SEG):
    for j in range(3): key(o, 'location', j, SK[i][0][j], 'CONSTANT'); key(o, 'scale', j, SK[i][1][j], 'CONSTANT'); key(o, 'rotation_euler', j, SK[i][2][j], 'CONSTANT')
for f in range(P0, P1 - 4):
    for q in range(3):
        off = q / 3.0; lf = 12
        def fn(g, ff, f0=f, off=off):
            tau = (g + off) / 30.0; p, T = strm(ff, tau); sp = 1 + 9.8 * tau
            if tau > T: return tuple(M.HIDE), (0, 0, 0), 1.0, (0, 0, 0)
            r = 0.026 * (1 + 0.3 * math.sin(ff * 2.1 + off * 9)); return tuple(p), (r, r, r * min(2.5, sp)), 1.0, (0, 0, 0)
        BL.spawn(f, f + lf, fn)
BL.bake(rot=True)
for f in range(P0, P1, 2): fx.sparks(f, (D5.x, D5.y, 0.16), n=3, speed=1.5, seed=f + 900, up=1.4)
for f in range(P0, B1(5), 9): fx.puff(f, (D5.x - 0.02, D5.y + 0.05, 0.2), n=1, size=0.04, spread=0.08, up=0.5, life=26, seed=f + 77, drift=(0.03, 0.12, 0.2))
# brasas subindo pelo ar da forja (o tempo todo)
EMB = M.Pool(lambda i: make('sphere', M.HIDE, (0.012, 0.012, 0.012), mat=GLOW2 if i % 2 else GLOW, segs=6, name='ember%d' % i), 60)
for f in range(FA, FB, 2):
    for src in ((PIT[0], PIT[1], 0.4), (FX0 + 1.6, 2.4, 1.2)):
        r = random.Random(f * 7 + int(src[0] * 10)); x0 = src[0] + r.uniform(-0.25, 0.25); y0 = src[1] + r.uniform(-0.2, 0.2); lf = r.randint(36, 60); ph = r.uniform(0, 6)
        def fe(g, ff, x0=x0, y0=y0, z0=src[2], ph=ph, lf=lf):
            t = g / 30.0; s = 0.9 * (1 - g / lf); return (x0 + 0.08 * math.sin(t * 3 + ph), y0 + 0.06 * math.cos(t * 2.3 + ph), z0 + 0.55 * t), (s, s, s)
        EMB.spawn(f, f + lf, fe)
EMB.bake()
POURK = lambda f: 1.0 + 1.6 * ss(P0, P0 + 4, f) * (1 - ss(P1, P1 + 10, f))
for hf in HITS6:   # cada martelada: chuva de faiscas, clarao, a argola amassa e volta
    fx.sparks(hf, (FX0 + 0.2, 0.6, 0.78), n=26, speed=3.3, seed=hf, up=1.3); fx.flash_at(hf, (FX0 + 0.2, 0.6, 0.78), R=0.22, life=5)
key(HOTRING, 'scale', 2, [(B0(6), 1.0)] + [q for hf in HITS6 for q in ((hf - 1, 1.0), (hf + 1, 0.62), (min(hf + 7, B1(6) - 2), 1.0))])
for i in (0, 1): key(HOTRING, 'scale', i, [(B0(6), 1.0)] + [q for hf in HITS6 for q in ((hf - 1, 1.0), (hf + 1, 1.12), (min(hf + 7, B1(6) - 2), 1.0))])
make('cube', (FX0 - 0.45, 0.62, 0.27), (0.25, 0.22, 0.27), mat=WOOD, ol=0.01, smooth=False)   # banco das argolas
# as quatro argolas prontas aparecem uma a uma ao lado da bigorna (ainda em brasa, soltando vapor)
for k in range(4):
    o = make('torus:0.42', (FX0 - 0.56 + 0.22 * (k % 2), 0.52 + 0.2 * (k // 2), 0.575), (0.09, 0.09, 0.09), mat=GLOW, ol=0.006, segs=24, name='ring4_%d' % k)
    t0 = HITS6[k] + 5 if k < len(HITS6) else B1(6) - 8
    for j in range(3): key(o, 'scale', j, [(0, 0.0), (t0, 0.0), (t0 + 3, 1.15), (t0 + 6, 1.0)])
    fx.puff(t0 + 2, (FX0 - 0.56 + 0.22 * (k % 2), 0.52 + 0.2 * (k // 2), 0.62), n=1, size=0.04, spread=0.06, up=0.4, life=22, seed=k + 333)
for f in range(F[6][0], F[6][1], 11): fx.sparks(f, (FX0 + 1.6, 2.4, 1.1), n=3, speed=1.0, seed=f + 3, up=1.6)
# b19/b20/b21 areia
fx.puff(CHIN, (-2, HY + 1.75, 1.55), n=3, size=0.06, spread=0.12, up=0.05, life=10, seed=19)
fx.puff(JMP - 2, (-2, HY + 2, 0.05), n=10, size=0.22, spread=1.1, up=0.35, life=30, seed=20)
fx.shockwave(JMP - 2, (-2, HY + 2, 0.03), R=1.6, life=12)
fx.debris_burst(JMP - 2, (-2, HY + 2, 0.05), n=8, speed=2.4, seed=21, size=0.03)
fx.puff(B0(21) + 14, (-2, HY + 2.8, 0.05), n=9, size=0.22, spread=1.0, up=0.3, life=30, seed=22)
# mar: respingos na corda, ondas nas pedras, no barco
for f in range(F[35][0], GRAB + 4, 6):
    sc.frame_set(f); fx.splash(f, (PX + 1.6 + random.uniform(-1, 1), HY + 27 + random.uniform(-1, 1), 0.0), n=5, speed=2.5, seed=f)
fx.splash(GRAB, (PX + 0.4, HY + 25.6, 0.2), n=16, speed=3.5, seed=355)
for f in list(range(F[30][0], F[30][1], 12)) + list(range(F[39][0], F[39][1], 10)):
    fx.splash(f, (ROCKS[0] + random.uniform(-3, 3), ROCKS[1] - 2.0, 0.0), n=10, speed=4.0, seed=f, size=0.12)
for f in range(F[36][0], F[36][1], 14):
    bp = boatpos(f); fx.splash(f, (bp[0], bp[1] - 2.8, 0.1), n=8, speed=2.6, seed=f + 1, size=0.09)
# b33: poeira do salto e da largada na rua
fx.puff(JW - 4, (58.6, -0.8, 0.05), n=6, size=0.18, spread=0.6, up=0.3, life=24, seed=33)
for f in range(STREET, F[33][1], 3): fx.puff(f, (-20 + 20 * (f - STREET) / 30.0 - 0.6, RY - 1.0, 0.05), n=1, size=0.16, spread=0.3, up=0.2, life=16, seed=f, drift=(-1.0, 0, 0))
# ================= PARTICULAS (padrao 09/12): a cena sempre tem algo vivo no ar onde faz sentido
_rp = random.Random(909)
# FORJA: brasas flutuando no ar (subindo, balancando e piscando) + a forja estalando e cuspindo faiscas
EMB_M = (toon('embA', '#ffb43a', flat=True, emit=1.9), toon('embB', '#ff7a1e', flat=True, emit=1.7), toon('embC', '#ffe68a', flat=True, emit=2.2))
EMBP = M.Pool(lambda i: make('sphere', M.HIDE, (0.02, 0.02, 0.02), mat=EMB_M[i % 3], segs=6), 170)
FIRES = [((PIT[0], PIT[1], 0.25), 0.3), ((FX0 + 1.6, 2.4, 1.1), 0.6)]
for fr0, fr1 in ((B0(5), B1(10)), (B0(13), B1(13))):
    for f in range(fr0, fr1):
        for _ in range(2):
            if _rp.random() < 0.55:   # sai do fogo e sobe alto
                (fx_, fy_, fz_), rr = FIRES[_rp.randrange(2)]; a = _rp.uniform(0, 6.28); rr *= _rp.uniform(0, 1)
                p0 = (fx_ + rr * math.cos(a), fy_ + rr * math.sin(a), fz_ + 0.2); rise = _rp.uniform(1.0, 2.2)
            else:                     # ja' solta no ar da oficina
                p0 = (FX0 + _rp.uniform(-3.2, 2.6), _rp.uniform(-2.4, 2.6), _rp.uniform(0.3, 1.6)); rise = _rp.uniform(0.4, 1.0)
            lf = _rp.randint(55, 110); sw = _rp.uniform(0.08, 0.22); ph = _rp.uniform(0, 6.28); bl = _rp.uniform(0.25, 0.5); sz = _rp.uniform(0.6, 1.5)
            EMBP.spawn(f, min(fr1 - 1, f + lf), lambda g, ff, p0=p0, rise=rise, lf=lf, sw=sw, ph=ph, bl=bl, sz=sz: (
                (p0[0] + sw * math.sin(g * 0.07 + ph), p0[1] + sw * 0.6 * math.cos(g * 0.05 + ph), p0[2] + rise * (1 - (1 - g / lf) ** 1.5)),
                sz * max(0.0, 1 - g / lf) ** 0.5 * (0.65 + 0.35 * math.sin(g * bl + ph))))
        if _rp.random() < 0.09:   # estalo: punhado de faiscas pulando do fogo
            (fx_, fy_, fz_), rr = FIRES[_rp.randrange(2)]
            fx.sparks(f, (fx_ + _rp.uniform(-rr, rr) * 0.5, fy_ + _rp.uniform(-rr, rr) * 0.5, fz_ + 0.15), n=_rp.randint(4, 9), speed=_rp.uniform(1.4, 2.4), seed=f, up=1.8)
EMBP.bake()
# CORRIDA DE 600 m: estouro da barreira do som na largada (cone de vapor + anel de choque + clarao + poeira) e rastro de vento
VAP = make('cone', M.HIDE, (0.7, 0.7, 1.2), rot=(0, math.pi / 2, 0), mat=toon('vapor', '#ffffff', flat=True, alpha=True, rim=False), segs=28)
VAP.color = (1, 1, 1, 0)
RNG = make('torus:0.06', M.HIDE, (1, 1, 1), rot=(0, math.pi / 2, 0), mat=toon('shockv', '#fff4dc', flat=True, alpha=True), segs=40); RNG.color = (1, 1, 1, 0)
BST = STREET + 5; rpos = lambda f: (-20 + 20 * (f - STREET) / 30.0, RY - 1.0, 0)
L = [[], [], []]; S = []; A = []; L2 = [[], [], []]; S2 = []; A2 = []
for f in range(BST - 1, BST + 20):
    on = BST <= f < BST + 18; g = f - BST; x, y, z = rpos(f)
    for j, v in enumerate((x - 0.9, y, 1.0) if on else M.HIDE): L[j].append((f, v))
    S.append((f, (0.6 + 0.6 * ss(0, 6, g)) if on else 0)); A.append((f, 0.75 * (1 - ss(4, 17, g)) if on else 0))
    bx = rpos(BST)[0] - 0.4
    for j, v in enumerate((bx, y, 1.0) if on else M.HIDE): L2[j].append((f, v))
    S2.append((f, (0.4 + 3.6 * (1 - (1 - g / 17) ** 2)) if on else 0)); A2.append((f, 0.85 * (1 - g / 17) if on else 0))
for j in range(3): key(VAP, 'location', j, L[j]); key(RNG, 'location', j, L2[j])
for j in range(3): key(VAP, 'scale', j, [(f, v) for f, v in S]); key(RNG, 'scale', j, [(f, v * (0.35 if j == 0 else 1.0)) for f, v in S2])
key(VAP, 'color', 3, A); key(RNG, 'color', 3, A2)
fx.flash_at(BST, (rpos(BST)[0], RY - 1.0, 1.0), R=1.6, life=6)
fx.puff(BST, (rpos(BST)[0], RY - 1.0, 0.1), n=12, size=0.3, spread=1.6, up=0.5, life=34, seed=611)
fx.debris_burst(BST, (rpos(BST)[0], RY - 1.0, 0.05), n=10, speed=3.2, seed=612, size=0.03)
for f in range(STREET, F[33][1], 1):   # riscos de vento grossos dos dois lados (velocidade)
    fx.gust(f, rpos(f), (20.0, 0.0), seed=33, n=2)
# ESTADIO: chuva de papel picado quando o Rafa abre os bracos para a arquibancada (b28) e no fim (b41)
CONF_M = [toon('cf%d' % k, c, flat=True) for k, c in enumerate(('#ff4d6d', '#ffd23f', '#3ec1ff', '#7bdc4a', '#ffffff', '#c77dff'))]
CONF = M.Pool(lambda i: make('cube', M.HIDE, (0.025, 0.016, 0.002), mat=CONF_M[i % 6], segs=4, smooth=False), 160)
for bb, cx_, cy_ in ((28, 22.0, 0.5), (41, 21.0, -0.5)):
    for f in range(B0(bb), B1(bb)):
        for _ in range(2):
            p0 = (cx_ + _rp.uniform(-4, 4), cy_ + _rp.uniform(-3, 4), _rp.uniform(3.0, 4.5)); lf = _rp.randint(70, 110); ph = _rp.uniform(0, 6.28); sp = _rp.uniform(0.15, 0.3)
            CONF.spawn(f, min(B1(bb) - 1, f + lf), lambda g, ff, p0=p0, lf=lf, ph=ph, sp=sp: (
                (p0[0] + 0.25 * math.sin(g * 0.12 + ph), p0[1] + 0.2 * math.cos(g * 0.09 + ph), max(0.01, p0[2] - 0.045 * g)), 1.0 if p0[2] - 0.045 * g > 0.01 else 0.6, 1.0,
                (g * sp + ph, g * sp * 0.7, ph)))
CONF.bake(rot=True)
# b22 mola
MARK('fx.bake()')
fx.bake()

# ---------------------------------------------- linhas de velocidade (b33)
for i, o in enumerate(SPEED):
    r = random.Random(i); oy = r.uniform(-0.8, 0.8); oz = r.uniform(0.3, 1.9); ln = r.uniform(0.7, 1.8); ph = r.uniform(0, 1)
    L = [[], [], []]; Sc = []
    for f in range(NF):
        on = (B0(33) + 4 <= f < JW - 10) or (STREET <= f < B1(33))
        if not on:
            if f in (0, B0(33) + 3, JW - 10, STREET - 1, B1(33)):
                for j in range(3): L[j].append((f, M.HIDE[j]))
                Sc.append((f, 0))
            continue
        st = VT.state(f); at = st[1] if not callable(st[1]) else st[1]
        sf = ((f * 0.13 + ph) % 1.0)
        L[0].append((f, at[0] - 1.0 - ln * 0.5 - sf * 2.6)); L[1].append((f, at[1] + oy)); L[2].append((f, oz)); Sc.append((f, ln))
    for j in range(3): key(o, 'location', j, L[j])
    key(o, 'scale', 2, Sc)

# ---------------------------------------------- explica: osso, beisebol, mola, cabeco
b = 11; a0, a1 = F[b]
for ar in ARROWS:
    key(ar, 'location', 2, [(f, ar.location.z - 0.25 * abs(math.sin((f - a0) / 7.0))) for f in range(a0, a1, 2)])
key(LOADW, 'location', 2, [(f, 2.38 - 0.12 * abs(math.sin((f - a0) / 7.0))) for f in range(a0, a1, 2)])
for i in (0, 1): key(BONE1, 'scale', i, [(a0, 0.8), (a0 + 20, 0.8), (a1 - 20, 1.7)])
vis(T_DENSO, [(0, 0), (a0 + 55, 1)])
# beisebol
b = 12; a0, a1 = F[b]
sc.frame_set(REL12); hp = PT.J['wrR'].matrix_world.translation.copy()
pb = [[], [], []]
for f in range(REL12, REL12 + 22):
    t = (f - REL12) / 30.0; p = hp + Vector((14 * t, -2.0 * t, 1.5 * t - 4.9 * t * t))
    for j in range(3): pb[j].append((f, p[j]))
for j in range(3): key(BALL, 'location', j, [(REL12 - 1, M.HIDE[j])] + pb[j] + [(REL12 + 22, M.HIDE[j])])
for o in (BONE_T, BONE_N, T_ARR, T_OUT): vis(o, [(0, 0), (REL12 + 14, 1)])
for i in (0, 1): key(BONE_T, 'scale', i, [(REL12 + 14, 1.0), (REL12 + 40, 1.8)])
# mola
b = 22; a0, a1 = F[b]; BOOM = WT('explode', 22)
key(SPRING, 'scale', 2, [(a0, 0.35), (BOOM - 6, 0.35), (BOOM, 1.35), (BOOM + 6, 0.85), (BOOM + 12, 1.1), (BOOM + 18, 1.0)])
key(SPRING, 'location', 2, [(BOOM - 1, 0.02), (BOOM + 4, 0.9), (BOOM + 14, 0.02)])
SPWZ = lambda f: 0.02 + 1.4 * 0.35 + 0.3 if f < BOOM - 10 else 0.02 + 1.4 * 0.35 + 0.3 + 6 * ss(BOOM - 10, BOOM - 2, f)
for j, v in enumerate((EX - 8, 0)): key(SPW, 'location', j, [(a0, v)])
key(SPW, 'location', 2, [(f, SPWZ(f)) for f in range(a0, a1, 2)])
for j, v in enumerate((EX - 8, -0.46)): key(T_SPW, 'location', j, [(a0, v)])
key(T_SPW, 'location', 2, [(f, SPWZ(f)) for f in range(a0, a1, 2)])
fx_boom = BOOM
# cabeco
b = 38; a0, a1 = F[b]; t3 = [a0 + 20, a0 + 45, a0 + 70]
for k, o in enumerate(ETURNS): vis(o, [(0, 0), (t3[k], 1)])
for k, o in enumerate(T_X): vis(o, [(0, 0), (t3[k], 1), ((t3[k + 1] if k < 2 else NF), 0)])
vis(T_10T, [(0, 0), (a0 + 5, 1)]); vis(T_100, [(0, 0), (t3[2] + 10, 1)])

# ---------------------------------------------- argolas: 125 KG (b1)
for i, k in enumerate(('wL', 'wR', 'aL', 'aR')):
    o = LABELS[i]; o['bill'] = 1; pr = [[], [], []]
    for f in range(B0(1), B1(1), 3):
        p = wpos(VT.rings[k], f) + Vector((0.24 if k[1] == 'L' else -0.24, -0.15, 0.08))
        for j in range(3): pr[j].append((f, p[j]))
    for j in range(3): key(o, 'location', j, [(B0(1) - 1, M.HIDE[j])] + pr[j] + [(B1(1), M.HIDE[j])])
    for j in range(3): key(o, 'scale', j, [(B0(1) + 10 + 8 * i, 0.0), (B0(1) + 16 + 8 * i, 1.0)])

# ---------------------------------------------- forja: argola em brasa, cadinho, molde
vis(HOTRING, [(0, 0), (B0(6), 1), (B1(6), 0)])
# martelo na mao do avo (b6)
hp = [[], [], []]; hr = [[], [], []]
for f in range(B0(6), B1(6)):
    sc.frame_set(f); mw = AV.J['wrR'].matrix_world
    p = mw @ Vector((0.0, -0.03, -0.07)); e = mw.to_euler()
    for j in range(3): hp[j].append((f, p[j])); hr[j].append((f, e[j]))
for j in range(3):
    key(HAMMER, 'location', j, [(B0(6) - 1, M.HIDE[j])] + hp[j] + [(B1(6), M.HIDE[j])]); key(HAMMER, 'rotation_euler', j, hr[j])
# garfo tremendo (b8)
key(FORK, 'location', 2, [(f, FORK.location.z + 0.012 * abs(math.sin(f * 0.45))) for f in range(B0(8), B1(8), 2)])

MARK('# --------------------------------------')
# ---------------------------------------------- barco e cordas
bx, by, bz = [], [], []; brz = []; brx = []; bry = []
for f in range(0, NF, 1):
    loc, R, pitch, roll = boat_tf(f); e = R.to_euler('XYZ')
    bx.append((f, loc[0])); by.append((f, loc[1])); bz.append((f, loc[2])); brx.append((f, e[0])); bry.append((f, e[1])); brz.append((f, e[2]))
key(BOAT, 'location', 0, bx); key(BOAT, 'location', 1, by); key(BOAT, 'location', 2, bz)
key(BOAT, 'rotation_euler', 0, brx); key(BOAT, 'rotation_euler', 1, bry); key(BOAT, 'rotation_euler', 2, brz)
def rope_push(q, f, r):
    """empurra um ponto da corda para fora dos objetos: piso do pier, cabeco, postes, casco/cabine do barco, agua (boia)"""
    q = Vector(q)
    if PX - 1.25 - r < q.x < PX + 1.25 + r and HY + 2.0 < q.y < HY + 28.0 + r and 1.12 - r < q.z < 1.28 + r:   # tabuado do pier: sai pela face mais perto (cima, lados, ponta)
        opts = [(1.28 + r - q.z, 'z'), (q.x - (PX - 1.25 - r), 'x-'), ((PX + 1.25 + r) - q.x, 'x+'), ((HY + 28.0 + r) - q.y, 'y+')]
        m, k = min(opts)
        if k == 'z': q.z = 1.28 + r
        elif k == 'zb': q.z = 1.12 - r
        elif k == 'x-': q.x = PX - 1.25 - r
        elif k == 'x+': q.x = PX + 1.25 + r
        else: q.y = HY + 28.0 + r
    for X in (-1, 1):   # estacas do pier
        for j in range(0, 26, 3):
            c = Vector((PX + 1.1 * X, HY + 2.5 + j, 0)); dv = Vector((q.x - c.x, q.y - c.y, 0))
            if q.z < 1.4 + r and dv.length < 0.12 + r: q = q + (dv.normalized() if dv.length > 1e-4 else Vector((X, 0, 0))) * (0.12 + r - dv.length)
    d = Vector((q.x - BOL[0], q.y - BOL[1], 0))
    rb = 0.17 if q.z < BOL[2] + 0.47 else 0.28   # fuste e chapeu (cogumelo) do cabeco
    if d.length < rb + r and q.z < BOL[2] + 0.74: q = q + d.normalized() * (rb + r - d.length) if d.length > 1e-4 else q
    d = Vector((q.x - EB[0], q.y - EB[1], 0))
    if d.length < 0.45 + r and q.z < 1.35 and abs(q.x - EB[0]) < 3: q = q + d.normalized() * (0.45 + r - d.length) if d.length > 1e-4 else q
    loc, R, _, _ = boat_tf(f); lq = R.transposed() @ (q - loc)
    if (lq.x / 1.12) ** 2 + (lq.y / 2.85) ** 2 < 1.0 and lq.z < 0.7 + r: lq.z = 0.7 + r
    if abs(lq.x) < 0.62 + r and -0.02 < lq.y < 1.22 + r and lq.z < 1.78:   # cabine: sai pelo lado mais perto
        dx = 0.62 + r - abs(lq.x); dy1 = lq.y + 0.02; dy2 = 1.22 + r - lq.y; dz = 1.78 - lq.z; m = min(dx, dy1, dy2, dz)
        if m == dx: lq.x = math.copysign(0.62 + r, lq.x)
        elif m == dy1: lq.y = -0.02
        elif m == dy2: lq.y = 1.22 + r
        else: lq.z = 1.78
    q = loc + R @ lq
    wz = -0.1 + wave_amp(f) * wvh(q.x, q.y, f) + r * 0.6
    if q.z < wz and not (PX - 1.25 - r < q.x < PX + 1.25 + r and HY + 2.0 < q.y < HY + 28.0 + r and q.z > 1.0): q.z = wz
    return q
def rope_seg(ch, f, p0, p1, slack=0.04, wig=None, r=0.03):
    """corda de p0 a p1: curva de peso (catenaria simples) + desvio dos objetos + suavizacao; wig(t) -> deslocamento (chicote)"""
    p0 = Vector(p0); p1 = Vector(p1); L = (p1 - p0).length; pts = []
    for k in range(NRS + 1):
        t = k / NRS; q = p0.lerp(p1, t) - Vector((0, 0, 4 * slack * L * t * (1 - t)))
        if wig is not None and 0 < k < NRS: q = q + wig(t)
        pts.append(q)
    for it in range(6):
        for k in range(1, NRS): pts[k] = rope_push(pts[k], f, r)
        if it < 5: pts = [pts[0]] + [pts[k] * 0.5 + (pts[k - 1] + pts[k + 1]) * 0.25 for k in range(1, NRS)] + [pts[-1]]
    for it in range(4):   # trava: o MEIO de cada pedaco tambem fica fora dos objetos (pedaco reto nao corta quina)
        for k in range(NRS):
            mid = (pts[k] + pts[k + 1]) * 0.5; dm = rope_push(mid, f, r) - mid
            if dm.length > 1e-4:
                if 0 < k: pts[k] = pts[k] + dm
                if k + 1 < NRS: pts[k + 1] = pts[k + 1] + dm
    ROPES[id(ch)].append((f, [tuple(q) for q in pts]))
def bow(f):
    return deck(f, (0, -2.6, 0.7))
for f in range(B0(30), B1(39)):
    bp = bow(f)
    if f < GRAB:   # corda solta chicoteando na agua
        # corda solta chicoteia NA AGUA, rente a lateral do pier (lado do barco), indo na direcao do heroi; nunca em cima do tabuado
        tip = Vector((max(PX + 1.25 + 0.35, bp.x + 0.25 + 0.25 * math.sin(f / 4.0)), bp.y - 5.0 + math.cos(f / 3.0), -0.1 + wave_amp(f) * wvh(bp.x, bp.y - 5, f) + 0.15 * abs(math.sin(f / 5.0))))
        for _ in range(3): tip = rope_push(tip, f, 0.03)   # ponta solta tambem nunca entra no pier
        rope_seg(ROPE1, f, bp, tip, slack=0.02, wig=lambda t, f=f: Vector((0.3 * abs(math.sin(t * 7.0 + f / 3.0)), 0.35 * math.cos(t * 5.0 + f / 4.0), 0)) * t)
    else:
        if f < B0(37) + 10 or f < WR[0]:
            sc.frame_set(f); h = VT.J['wrR'].matrix_world.translation.copy(); rope_seg(ROPE1, f, bp, h, slack=0.015)
        else:
            # a corda chega TANGENTE na volta de fora do cabeco (nunca entra no ferro) e sai da volta de cima para a mao
            sc.frame_set(f); h = VT.J['wrR'].matrix_world.translation.copy()
            def _rim(tg, z, R_=0.215):
                dv = Vector((tg[0] - BOL[0], tg[1] - BOL[1], 0)); dv = dv.normalized() if dv.length > 1e-4 else Vector((0, -1, 0))
                return Vector((BOL[0], BOL[1], BOL[2] + z)) + dv * R_
            rope_seg(ROPE1, f, bp, _rim(bp, 0.2), slack=0.01)
            rope_seg(ROPE2, f, _rim(h, 0.42), h, slack=0.08)
EA = Vector((EB[0] + 6, 0, 0.6)); EB_ = Vector((EB[0], 0, 0.6))
for f in range(B0(38), B1(38)):
    rope_seg(EROPE1, f, EA, EB_ + Vector((0.08, -0.44, -0.03)), slack=0.01, r=0.05)   # chega tangente na frente das voltas
    sc.frame_set(f); h = VT.J['wrR'].matrix_world.translation.copy(); rope_seg(EROPE2, f, EB_ + Vector((-0.08, -0.44, 0.19)), h, slack=0.05, r=0.05)
for ch in (ROPE1, ROPE2, EROPE1, EROPE2):
    tr = sorted(ROPES[id(ch)], key=lambda t: t[0])
    for ki, o in enumerate(ch):
        if not tr:
            for j in range(3): key(o, 'location', j, [(0, M.HIDE[j])])
            continue
        fs = [t[0] for t in tr]; L = [[], [], []]; R = [[], [], []]; Sz = []
        for j in range(3): L[j].append((fs[0] - 1, M.HIDE[j]))
        prev = None
        for f, pts in tr:
            a_, b_ = Vector(pts[ki]), Vector(pts[ki + 1]); dv = b_ - a_; ln = max(0.005, dv.length) * 1.06   # pedacos se sobrepoem um pouco: sem fresta
            q = dv.normalized().to_track_quat('Z', 'Y').to_euler() if dv.length > 1e-5 else M.Euler((0, 0, 0))
            if prev is not None and f != prev + 1:
                for j in range(3): L[j].append((prev + 1, M.HIDE[j]))
                for j in range(3): L[j].append((f - 1, M.HIDE[j]))
            for j in range(3): L[j].append((f, a_[j])); R[j].append((f, q[j]))
            Sz.append((f, ln)); prev = f
        for j in range(3): L[j].append((prev + 1, M.HIDE[j]))
        for j in range(3): key(o, 'location', j, L[j]); key(o, 'rotation_euler', j, R[j])
        key(o, 'scale', 2, Sz)
for k, o in enumerate(TURNS): vis(o, [(0, 0), (WR[k], 1), (B1(39) + 1, 1)])

# ---------------------------------------------- ceu/mar/clima por cena
def mood(b):
    if b in (5, 6, 7, 8, 9, 10, 13): return 'forge'
    if b in (11, 12, 22, 38): return 'explica'
    if b in (18, 19, 20, 21, 23): return 'night'
    if b == 24: return 'dawn'
    if b in (25, 26, 30, 35, 36, 37, 39): return 'storm'
    if b in (40, 42): return 'clear'
    return 'day'
MOODS = [(B0(b), mood(b)) for b in sorted(BT)]
def vis_mood(o, ms):
    vis(o, [(f, 1 if m in ms else 0) for f, m in MOODS])
vis_mood(sky_h, ('night', 'dawn')); vis_mood(DAYSKY, ('clear',)); vis_mood(STORMSKY, ('storm',)); vis_mood(MOON, ('night',))
for o in STORMCL: vis_mood(o, ('storm', 'dawn'))
wv_pairs = [(f, 0.65 if m == 'storm' else 0.16) for f, m in MOODS]
sea_ad = sea.animation_data_create(); sea_ad.action = sea_ad.action or bpy.data.actions.new('seaA')
for path, pairs in (('modifiers["wave"].height', wv_pairs), ('modifiers["wave2"].height', [(f, v * 0.6) for f, v in wv_pairs])):
    fcv = sea_ad.action.fcurves.new(path); fcv.keyframe_points.add(len(pairs)); fcv.keyframe_points.foreach_set('co', [c for p in pairs for c in p])
    fcv.keyframe_points.foreach_set('interpolation', [0] * len(pairs)); fcv.update()
# sol + correcao de cor (compositor) por clima
bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); sun = bpy.context.object
sun.rotation_euler = (math.radians(52), 0, math.radians(-68)); sun.data.angle = math.radians(2)
SUNE = {'day': 3.2, 'clear': 3.0, 'night': 2.2, 'dawn': 2.4, 'storm': 2.0, 'forge': 0.0, 'explica': 3.0}
key(sun.data, 'energy', 0, [(f, SUNE[m]) for f, m in MOODS], 'CONSTANT')
sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.32, 0.38, 0.48, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.5
sc.use_nodes = True; nt = sc.node_tree; N = nt.nodes; N.clear()
rl = N.new('CompositorNodeRLayers'); cb = N.new('CompositorNodeColorBalance'); cb.name = 'CB'; cb.correction_method = 'LIFT_GAMMA_GAIN'
hs = N.new('CompositorNodeHueSat'); hs.name = 'HS'; comp = N.new('CompositorNodeComposite')
nt.links.new(rl.outputs['Image'], cb.inputs['Image']); nt.links.new(cb.outputs[0], hs.inputs['Image']); nt.links.new(hs.outputs[0], comp.inputs[0])
GRADE = {'day': ((1, 1, 1), 1.0, 1.0), 'clear': ((1.02, 1.0, 0.96), 1.0, 1.0), 'night': ((0.62, 0.7, 1.0), 0.8, 1.0), 'dawn': ((0.95, 0.82, 0.8), 0.85, 1.0),
         'storm': ((0.72, 0.78, 0.88), 0.6, 1.0), 'forge': ((1.0, 0.82, 0.62), 0.95, 1.0), 'explica': ((1, 1, 1), 1.0, 1.0)}
gain_pairs = {0: [], 1: [], 2: []}; sat_pairs = []
flashes = []
for f in range(B0(25), B1(39)):
    if mood([b for b in BT if B0(b) <= f < B1(b)][0]) == 'storm' and random.Random(f).random() < 0.012: flashes.append(f)
for f, m in MOODS:
    g, s, v = GRADE[m]
    for j in range(3): gain_pairs[j].append((f, g[j]))
    sat_pairs.append((f, s))
for fl in flashes:
    m = mood([b for b in BT if B0(b) <= fl < B1(b)][0]); g, _, _ = GRADE[m]
    for j in range(3): gain_pairs[j] += [(fl, 1.6), (fl + 2, g[j] * 1.2), (fl + 3, 1.4), (fl + 6, g[j])]
for j in range(3): gain_pairs[j].sort()
nt_ad = nt.animation_data_create(); nt_ad.action = bpy.data.actions.new('gradeA')
for j in range(3):
    fcv = nt_ad.action.fcurves.new('nodes["CB"].gain', index=j); pr = gain_pairs[j]
    fcv.keyframe_points.add(len(pr)); fcv.keyframe_points.foreach_set('co', [c for p in pr for c in p]); fcv.keyframe_points.foreach_set('interpolation', [0] * len(pr)); fcv.update()
fcv = nt_ad.action.fcurves.new('nodes["HS"].inputs[2].default_value'); fcv.keyframe_points.add(len(sat_pairs)); fcv.keyframe_points.foreach_set('co', [c for p in sat_pairs for c in p]); fcv.keyframe_points.foreach_set('interpolation', [0] * len(sat_pairs)); fcv.update()
# luz da forja: pisca
key(FL, 'energy', 0, [(f, POURK(f) * (900 + 180 * math.sin(f * 0.9) + 120 * math.sin(f * 2.3)) if mood([b for b in BT if B0(b) <= f < B1(b)][0]) == 'forge' else 0) for f in range(0, NF, 1)])
key(FL2, 'energy', 0, [(f, 250 if m == 'forge' else 0) for f, m in MOODS], 'CONSTANT')
for hf in HITS6: key(FL, 'energy', 0, [(hf, 2200), (hf + 3, 900)])

MARK('# ======================================')
# ================================================================== camera
SHAKE = STEPSHAKE + [(HIT4, 8, 0.03), (CRK - 1, 26, 0.09), (JMP - 2, 10, 0.05)] + [(hf, 5, 0.015) for hf in HITS6] + [(lf, 6, 0.03) for lf, _ in LAND] + [(BOOM, 8, 0.05)]
EVT = sorted(set([HIT4, CRK, JMP, BOOM, CUT5 + 16, GRAB, HITS6[0]] + [lf for lf, _ in LAND]))   # eventos que ganham close
CX = [[], [], []]; TX = [[], [], []]; LN = []; pc = pt = None; pb = None
for f in range(NF):
    b = [bb for bb in BT if B0(bb) <= f < B1(bb)][0]; a0, a1 = B0(b), B1(b)
    c, t, l = CAMS[b](f - a0, f, a1 - a0)
    if b != pb or math.dist(c, pc) > 1.5 or math.dist(t, pt) > 3.0: pc, pt = c, t   # corte (ou troca de cenario no meio da cena): comeca no lugar exato
    pc, pt, pb = c, t, b
    if b not in (31, 32):   # DIRECAO: arco lateral (alterna lado a cada cena), dolly lento e CLOSE no evento (aproxima, segura, abre de novo)
        T = (f - a0) / max(1, a1 - a0); sg = 1 if b % 2 else -1
        ang = sg * math.radians(11) * (2 * ss(0, 1, T) - 1)
        d = Vector(c) - Vector(t); d = Vector((d.x * math.cos(ang) - d.y * math.sin(ang), d.x * math.sin(ang) + d.y * math.cos(ang), d.z))
        k = lerp(1.07, 0.92, ss(0, 1, T)) if b % 3 else lerp(0.93, 1.06, ss(0, 1, T))
        for e in EVT:
            if a0 <= e < a1 and -12 <= f - e < 44:
                gg = f - e; w = ss(-12, -2, gg) * (1 - ss(16, 44, gg)); k *= 1 - 0.32 * w
        if d.length * k < min(1.6, d.length): k = min(1.6, d.length) / max(0.01, d.length)
        c = tuple(Vector(t) + d * k)
    hh = 0.012   # respiracao de camera na mao
    c = (c[0] + hh * (math.sin(f / 31.0) + 0.6 * math.sin(f / 13.0 + 1.3)), c[1] + hh * 0.5 * math.sin(f / 41.0 + 2.0), c[2] + hh * (math.sin(f / 37.0 + 0.7) + 0.5 * math.sin(f / 17.0)))
    sh = [0.0, 0.0, 0.0]
    for sf, dur, amp in SHAKE:   # tremor suave que decai (sem pulos de quadro a quadro)
        if sf <= f < sf + dur + 8:
            g = f - sf; e = amp * math.exp(-g / (dur * 0.45))
            sh = [sh[0] + e * math.sin(g * 1.9 + 0.3), sh[1] + e * 0.5 * math.sin(g * 2.3 + 1.1), sh[2] + e * math.sin(g * 2.7 + 2.0)]
    c = (c[0] + sh[0], c[1] + sh[1], c[2] + sh[2])
    for j in range(3): CX[j].append((f, c[j])); TX[j].append((f, t[j]))
    LN.append((f, l))
# ENQUADRAMENTO AUTOMATICO: cabeca que esta no quadro nunca sai cortada (topo/lados); a camera sobe, anda de lado ou recua,
# suave e dentro da mesma cena (corte continua seco). Mede a cabeca real de cada personagem (palito = cabeca maior).
if os.environ.get('JITDUMP'):   # trajetoria de juntas: "VT:hips:3315-3345;RF:hips:270-300"
    AC_ = {ac.P: ac for ac in M.ATORES}
    for it in os.environ['JITDUMP'].split(';'):
        an, jn, rg = it.split(':'); f0_, f1_ = map(int, rg.split('-'))
        for f in range(f0_, f1_):
            sc.frame_set(f); ac = AC_[an]; w = ac.J[jn].matrix_world.translation; r = ac.J['root'].matrix_world.translation
            print('JD %s %s %d  w=(%.3f %.3f %.3f) root=(%.3f %.3f %.3f)' % (an, jn, f, w.x, w.y, w.z, r.x, r.y, r.z))
    raise SystemExit
if os.environ.get('JITDBG'):   # medidor de tremor: residuo de alta frequencia (posicao - media de 7 quadros) de cabeca, maos e pes
    _t0 = _t.time(); PTS = {}
    for f in range(NF):
        sc.frame_set(f)
        for ac in M.ATORES:
            R_ = ac.J['root']
            if R_.matrix_world.to_scale()[0] < 0.01 or (R_.matrix_world.translation - Vector(M.HIDE)).length < 5: continue
            for jn in ('head', 'wrL', 'wrR', 'anL', 'anR', 'hips'):
                PTS.setdefault((ac.P, jn), {})[f] = ac.J[jn].matrix_world.translation.copy()
    rep = {}
    for (an, jn), d in PTS.items():
        for f in d:
            nb = [d.get(f + k) for k in range(-3, 4)]
            if any(q is None for q in nb): continue
            av = sum(nb, Vector()) / 7.0; acc = (nb[4] - 2 * nb[3] + nb[2]).length
            r = (d[f] - av).length
            # tremor = muda de direcao em 1-2 quadros: 2a diferenca grande comparada com o movimento suave
            sm = ((nb[6] - nb[0]) / 6.0 - (nb[4] - nb[2]) / 2.0).length
            if acc > 0.012 and acc > 2.5 * sm:
                b_ = [bb for bb in BT if B0(bb) <= f < B1(bb)][0]
                rep.setdefault((b_, an, jn), []).append((f, round(acc, 3)))
    for k in sorted(rep, key=lambda k: -len(rep[k]))[:60]:
        print('JIT b%d %s %s n=%d ex=%s' % (k[0], k[1], k[2], len(rep[k]), rep[k][:4]))
    print('JITDBG %.0fs grupos %d' % (_t.time() - _t0, len(rep)))
    raise SystemExit
if os.environ.get('PALITO') or os.environ.get('AUTOFRAME'):
    _t0 = _t.time(); STF = 2; UPV = Vector((0, 0, 1)); OFF = {}
    HD_ = [(ac, bpy.data.objects.get(ac.P + 'hdS')) for ac in M.ATORES]
    _AFO = [int(x) for x in os.environ.get('AFONLY', '').split(',') if x]
    for f in (_AFO or range(0, NF, STF)):
        sc.frame_set(f)
        c = Vector([CX[j][f][1] for j in range(3)]); t = Vector([TX[j][f][1] for j in range(3)]); tv = 12.0 / LN[f][1]; th = tv * 9 / 16
        fw = (t - c).normalized(); rt = fw.cross(UPV).normalized(); up = rt.cross(fw)
        heads = []
        for ac, hs in HD_:
            R_ = ac.J['root']
            if R_.matrix_world.to_scale()[0] < 0.01 or (R_.matrix_world.translation - Vector(M.HIDE)).length < 5: continue
            o = hs or ac.J['head']; hc = o.matrix_world @ Vector((0, 0, 0.23)); rad = 0.255 * o.matrix_world.to_scale()[0] + 0.07   # + cabelo
            heads.append((hc, rad))
        hv = []
        for hc, rad in heads:
            v = hc - c; z = v.dot(fw)
            if z < 0.4 or z > 14: continue
            x = v.dot(rt) / (z * th); y = v.dot(up) / (z * tv)
            if abs(x) - rad / (z * th) > 1.0 or abs(y) > 1.1: continue     # cabeca fora de proposito
            hv.append((v.dot(rt), v.dot(up), z, rad))
        upw = side = back = 0.0
        for bk in [0.25 * k for k in range(14)]:
            lo, hi = -1e9, 1e9; un = 0.0
            for vx, vy, z, rad in hv:
                zz = z + bk; lo = max(lo, vx + rad - 0.92 * zz * th); hi = min(hi, vx - rad + 0.92 * zz * th)
                un = max(un, vy + rad + 0.1 - 0.88 * zz * tv)
            if lo <= hi or bk >= 3.25:
                side = min(max(0.0, lo), hi) if lo <= hi else (lo + hi) / 2; back = bk; upw = max(0.0, un); break
        if _AFO: print('AFDBG', f, [round(q,2) for q in c], [(round(h[0]/(h[2]*th),2), round(h[1]/(h[2]*tv),2)) for h in hv], 'fix', round(upw,2), round(side,2), round(back,2))
        OFF[f] = (upw, side, back, rt.copy(), fw.copy())
    # suaviza dentro de cada cena: pega o maximo numa janela (antecipa) e alisa
    segs_ = sorted(set([B0(b) for b in BT] + [NF]))
    for i in range(len(segs_) - 1):
        a, e = segs_[i], segs_[i + 1]; ks = [f for f in range(a - a % STF, e, STF) if a <= f < e and f in OFF]
        if not ks: continue
        def win(f, idx):
            vals = [OFF[k][idx] for k in ks if abs(k - f) <= 18]
            return max(vals, key=abs) if vals else 0.0
        sm = {k: [win(k, 0), win(k, 1), win(k, 2)] for k in ks}
        for f in range(a, e):
            ws = [(k, max(0.0, 1 - abs(k - f) / 14.0)) for k in ks if abs(k - f) < 14]
            tw = sum(w for _, w in ws) or 1.0
            o = [sum(sm[k][q] * w for k, w in ws) / tw for q in range(3)]
            if max(abs(x) for x in o) < 1e-4: continue
            k0 = min(ks, key=lambda k: abs(k - f)); rt, fw = OFF[k0][3], OFF[k0][4]
            dc = UPV * o[0] + rt * o[1] - fw * o[2]; dt = UPV * o[0] + rt * o[1]
            for j in range(3):
                CX[j][f] = (f, CX[j][f][1] + dc[j]); TX[j][f] = (f, TX[j][f][1] + dt[j])
    if _AFO:
        for f in _AFO: print('AFCAM', f, [round(CX[j][f][1],2) for j in range(3)], [round(TX[j][f][1],2) for j in range(3)], round(LN[f][1],1))
        raise SystemExit
    print('AUTOFRAME %.0fs quadros corrigidos %d' % (_t.time() - _t0, sum(1 for v in OFF.values() if max(abs(v[0]), abs(v[1]), abs(v[2])) > 0.005)))
for j in range(3): key(cam, 'location', j, CX[j]); key(tgt, 'location', j, TX[j])
key(cam_d, 'lens', 0, LN)
# chuva presa a camera nas cenas de tempestade
M.rain(cam, [f for f in range(NF) if mood([bb for bb in BT if B0(bb) <= f < B1(bb)][0]) == 'storm'], n=110)

MARK('# ======================================')
# ================================================================== render
sc.render.engine = 'BLENDER_EEVEE'
sc.eevee.taa_render_samples = int(os.environ.get('SAMPLES', '8'))
sc.eevee.use_gtao = True; sc.eevee.gtao_distance = 0.4
sc.eevee.use_bloom = True; sc.eevee.bloom_threshold = 1.15; sc.eevee.bloom_intensity = 0.06
sc.eevee.use_soft_shadows = True; sc.eevee.shadow_cascade_size = '2048'
cam_d.dof.use_dof = True; cam_d.dof.focus_object = tgt; cam_d.dof.aperture_fstop = 2.2
sc.eevee.bokeh_max_size = 40

sun.data.shadow_cascade_max_distance = 40; sun.data.shadow_cascade_count = 4
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = int(os.environ.get('PCT', '67'))
sc.render.fps = 30; sc.frame_start = int(os.environ.get('FS', '0')); sc.frame_end = int(os.environ.get('FE', str(NF - 1)))
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 90
sc.render.filter_size = 1.2
OUT = os.environ.get('OUT', os.path.join(HERE, 'frames_ep'))
os.makedirs(OUT, exist_ok=True)
print('BUILD_OK', len(bpy.data.objects))
if 'save' in argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'ep_pesos3d.blend'), compress=True)
if MODE == 'check':
    sys.path.insert(0, HERE); import fisica_check
    fisica_check.run([('VT', VT), ('VB', VB), ('KD', KID), ('RF', RF), ('AV', AV), ('PT', PT)], NF, {b: (B0(b), B1(b)) for b in BT}, os.environ.get('COUT', '/tmp/fisica.json'), step=int(os.environ.get('CSTEP', '3')), HIDE=M.HIDE)
    fisica_check.colisao([('VT', VT), ('VB', VB), ('KD', KID), ('RF', RF), ('AV', AV), ('PT', PT)], NF, {b: (B0(b), B1(b)) for b in BT}, os.environ.get('COUT', '/tmp/fisica.json') + '.col.json', step=int(os.environ.get('CSTEP2', '6')), HIDE=M.HIDE)
    raise SystemExit
if MODE == 'export':
    sys.path.insert(0, HERE); import exp3d
    exp3d.run(os.environ.get('XOUT', os.path.join(HERE, 'web3d', 'data')), NF, cam, tgt)
    raise SystemExit
if MODE == 'render':
    sc.render.filepath = os.path.join(OUT, 'f_'); sc.render.use_overwrite = False; sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
else:
    fs = [int(x) for x in (argv[1] if len(argv) > 1 else '60').split(',')]
    for f in fs:
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, 'still_%04d.jpg' % f)
        bpy.ops.render.render(write_still=True)

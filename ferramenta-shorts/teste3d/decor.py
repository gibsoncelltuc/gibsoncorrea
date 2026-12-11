"""CENARIO RICO (ordem do Gibson 11/12: 'cenario cru nao pode; encher de detalhe').
Decoracao modelada que entra SOZINHA nos cenarios da serie E SE...:
  estudio(origin)  -> sala de ciencia redonda: parede com estantes cheias, janelas para o espaco, lousas
                      com desenhos de giz, quadros; mesas de laboratorio, telescopio, plantas, globo, foguete,
                      luminarias, caixas, mobile de planetas girando no alto.
  espaco(origin)   -> nebulosas coloridas, galaxias espirais, aglomerados de estrelas, asteroides, cometa.
Pecas pequenas sao JUNTADAS num objeto por peca grande (render leve); contorno feito pelo player (o['ol'])."""
import bpy, math, random
import motor3d as M
from motor3d import make, toon, key, empty, lathe

def _rot(dx, dy, rz):
    c, s = math.cos(rz), math.sin(rz); return dx * c - dy * s, dx * s + dy * c

class Pl:
    """referencial local: x direita, y frente (frente da peca = -y local), z cima; girado de rz"""
    def __init__(self, x, y, z, rz): self.x, self.y, self.z, self.rz = x, y, z, rz
    def p(self, dx, dy, dz): a, b = _rot(dx, dy, self.rz); return (self.x + a, self.y + b, self.z + dz)
    def r(self, rx=0.0, ry=0.0, rz=0.0): return (rx, ry, rz + self.rz)

class Junta:
    """with Junta('nome'): tudo criado dentro vira UM objeto (contorno pelo player)"""
    def __init__(self, name, ol=0.012): self.name, self.ol = name, ol
    def __enter__(self): self.snap = set(bpy.data.objects); return self
    def __exit__(self, *a):
        objs = [o for o in bpy.data.objects if o not in self.snap and o.type == 'MESH' and o.parent is None]
        if not objs: return
        for o in objs:
            for m in list(o.modifiers):
                if m.name == 'ol': o.modifiers.remove(m)
            if 'ol' in o.keys(): del o['ol']
        if len(objs) > 1:
            with bpy.context.temp_override(active_object=objs[0], object=objs[0], selected_objects=objs, selected_editable_objects=objs):
                bpy.ops.object.join()
        o = objs[0]; o.name = self.name
        if self.ol > 0: o['ol'] = self.ol; o['olc'] = '#1d1418'
        self.obj = o

BOOK = ['#7a2f2f', '#2f4f7a', '#3e6b3a', '#c49a3a', '#5a3a6e', '#b85c38', '#264653', '#d8c9a3', '#8e3b5e', '#1f6f78']
def W1(): return toon('dwood', '#8a5a35', shade=0.6, tex='wood')
def W2(): return toon('dwood2', '#5e3a22', shade=0.6, tex='wood')
def MET(): return toon('dmetal', '#9aa4b2', shade=0.6, spec=True)
def CHALK(): return toon('dchalk', '#f4f4ee', flat=True)

# ------------------------------------------------------------------ pecas de parede (frente -y local)
def estante(P, w=7.0, h=6.0, seed=1):
    r = random.Random(seed); fm = W1(); fd = W2()
    make('cube', P.p(0, 0.25, h / 2), (w / 2, 0.05, h / 2), rot=P.r(), mat=fd, smooth=False)                 # fundo
    for sx in (-1, 1): make('cube', P.p(sx * w / 2, 0, h / 2), (0.12, 0.32, h / 2 + 0.05), rot=P.r(), mat=fm, smooth=False, bevel=0.03)
    nsh = 5; dz = h / nsh
    for k in range(nsh + 1):
        make('cube', P.p(0, 0, k * dz), (w / 2, 0.32, 0.06), rot=P.r(), mat=fm, smooth=False, bevel=0.02)
    mats = [toon('dbk%d' % i, c, shade=0.65) for i, c in enumerate(BOOK)]
    for k in range(nsh):
        z0 = k * dz + 0.06; x = -w / 2 + 0.2
        enfeite = r.uniform(-w / 2 + 1.2, w / 2 - 1.2)
        while x < w / 2 - 0.25:
            if abs(x - enfeite) < 0.45:   # um objeto no meio dos livros
                tipo = r.randrange(4)
                if tipo == 0:   # globinho
                    make('cylinder', P.p(x + 0.25, -0.05, z0 + 0.05), (0.12, 0.12, 0.05), mat=fd, segs=12)
                    make('sphere', P.p(x + 0.25, -0.05, z0 + 0.42), (0.3, 0.3, 0.3), mat=toon('dglb', '#3a8fd6', shade=0.6), segs=16)
                    make('sphere', P.p(x + 0.18, -0.2, z0 + 0.5), (0.14, 0.14, 0.12), mat=toon('dglbg', '#5aa83c', shade=0.6), segs=10)
                elif tipo == 1:   # pote de vidro com liquido
                    make('cylinder', P.p(x + 0.25, -0.05, z0 + 0.3), (0.2, 0.2, 0.3), mat=toon('djar%d' % k, r.choice(['#6fd3a8', '#f2a65a', '#c77dff']), shade=0.7, spec=True), segs=14)
                    make('cylinder', P.p(x + 0.25, -0.05, z0 + 0.64), (0.21, 0.21, 0.05), mat=MET(), segs=14)
                elif tipo == 2:   # trofeu
                    lathe([(0, 0.16), (0.06, 0.16), (0.08, 0.05), (0.3, 0.04), (0.34, 0.2), (0.62, 0.24), (0.64, 0.0)], P.p(x + 0.25, -0.05, z0), toon('dgold', '#e8b830', shade=0.55, spec=True), segs=14)
                else:   # livros deitados empilhados
                    for j in range(4):
                        make('cube', P.p(x + 0.25, -0.05, z0 + 0.06 + j * 0.13), (0.3 - j * 0.03, 0.22, 0.06), rot=P.r(0, 0, r.uniform(-0.2, 0.2)), mat=r.choice(mats), smooth=False)
                x += 0.6; continue
            bw = r.uniform(0.07, 0.13); bh = r.uniform(0.55, 0.95) * dz * 0.95
            inc = r.uniform(-0.12, 0.12) if r.random() < 0.15 else 0.0
            make('cube', P.p(x + bw, -0.02, z0 + bh / 2), (bw, r.uniform(0.2, 0.27), bh / 2), rot=P.r(0, inc, 0), mat=r.choice(mats), smooth=False)
            x += bw * 2 + 0.01

def janela_espaco(P, R=2.6, zc=3.6, seed=1):
    r = random.Random(seed)
    make('torus:0.12', P.p(0, -0.05, zc), (R, R, R), rot=P.r(math.pi / 2, 0, 0), mat=MET(), segs=40)
    make('cylinder', P.p(0, 0.1, zc), (R, R, 0.04), rot=P.r(math.pi / 2, 0, 0), mat=toon('dglass', '#0b1633', flat=True), segs=40)
    for k in range(40):   # estrelas
        a = r.uniform(0, 2 * math.pi); d = R * math.sqrt(r.random()) * 0.92
        s = r.uniform(0.025, 0.06)
        make('sphere', P.p(math.cos(a) * d, 0.02, zc + math.sin(a) * d), (s, 0.01, s), mat=toon('dstar', '#fffbe0', flat=True), segs=6)
    px, pz = r.uniform(-0.8, 0.8), r.uniform(-0.6, 0.8); pr = r.uniform(0.45, 0.7)
    pc = r.choice([('#d9813a', '#f2c38a'), ('#c95b4a', '#f0a080'), ('#6aa8d8', '#c7e3f5')])
    make('sphere', P.p(px, 0.0, zc + pz), (pr, 0.05, pr), mat=toon('dpl' + pc[0], pc[0], flat=True), segs=20)
    make('torus:0.04', P.p(px, -0.01, zc + pz), (pr * 1.7, 0.02, pr * 0.5), rot=P.r(math.pi / 2, 0.3, 0), mat=toon('dpr' + pc[1], pc[1], flat=True), segs=28)
    for sx in (-1, 1):   # travessas
        make('cube', P.p(0, -0.06, zc), (R, 0.04, 0.05), rot=P.r(0, sx * 0.0, 0), mat=MET(), smooth=False)
    make('cube', P.p(0, -0.06, zc), (0.05, 0.04, R), rot=P.r(), mat=MET(), smooth=False)
    # parapeito com vasinhos
    make('cube', P.p(0, -0.3, zc - R - 0.1), (R * 0.9, 0.35, 0.08), rot=P.r(), mat=W1(), smooth=False, bevel=0.02)
    for k in range(3):
        x = -R * 0.6 + k * R * 0.6
        lathe([(0, 0.12), (0.25, 0.16), (0.27, 0.18)], P.p(x, -0.35, zc - R - 0.02), toon('dpot', '#c8643c', shade=0.6), segs=12)
        for j in range(4): make('sphere', P.p(x + r.uniform(-0.1, 0.1), -0.35 + r.uniform(-0.1, 0.1), zc - R + 0.32 + j * 0.06), (0.14, 0.14, 0.12), mat=toon('dleaf', '#4f9a35', shade=0.65, tex='grass'), segs=10)

def lousa(P, w=6.0, h=3.0, zc=3.4, seed=1):
    r = random.Random(seed); ch = CHALK()
    make('cube', P.p(0, 0, zc), (w / 2 + 0.15, 0.08, h / 2 + 0.15), rot=P.r(), mat=W1(), smooth=False, bevel=0.03)
    make('cube', P.p(0, -0.06, zc), (w / 2, 0.04, h / 2), rot=P.r(), mat=toon('dboard', '#2f5a45', flat=True), smooth=False)
    make('cube', P.p(0, -0.2, zc - h / 2 - 0.12), (w / 2, 0.14, 0.04), rot=P.r(), mat=W2(), smooth=False)   # aparador do giz
    for k in range(4): make('cube', P.p(-w / 3 + k * 0.3, -0.24, zc - h / 2 - 0.06), (0.1, 0.02, 0.02), rot=P.r(), mat=ch, smooth=False)
    y = -0.1
    # parabola
    x0 = -w / 2 + 0.4
    for i in range(22):
        t = i / 21; xx = x0 + t * w * 0.35; zz = zc - h * 0.35 + (1 - (2 * t - 1) ** 2) * h * 0.55
        make('cube', (P.p(xx, y, zz)), (0.06, 0.01, 0.018), rot=P.r(0, -math.atan(-(2 * t - 1) * 3.0), 0), mat=ch, smooth=False)
    # orbita com planeta
    cx = w * 0.12; cz = zc + h * 0.05
    make('torus:0.02', P.p(cx, y, cz), (0.85, 0.85, 0.5), rot=P.r(math.pi / 2, 0, 0), mat=ch, segs=32)
    make('sphere', P.p(cx, y, cz), (0.18, 0.01, 0.18), mat=toon('dchy', '#ffe27a', flat=True), segs=14)
    make('sphere', P.p(cx + 0.85, y, cz), (0.09, 0.01, 0.09), mat=toon('dchb', '#9fd3ff', flat=True), segs=12)
    # linhas de 'formula' (tracos de comprimentos variados)
    for row in range(5):
        x = w * 0.27; zz = zc + h * 0.38 - row * 0.32
        for k in range(r.randint(3, 6)):
            L = r.uniform(0.08, 0.22)
            if x + L > w / 2 - 0.1: break
            make('cube', P.p(x + L, y, zz), (L, 0.01, 0.022), rot=P.r(0, r.uniform(-0.05, 0.05), 0), mat=ch, smooth=False); x += 2 * L + 0.08
    # triangulo e seta
    tri = [(-w * 0.3, zc - h * 0.38), (-w * 0.1, zc - h * 0.38), (-w * 0.2, zc - h * 0.05)]
    for (ax, az), (bx, bz) in zip(tri, tri[1:] + tri[:1]):
        L = math.hypot(bx - ax, bz - az) / 2; ang = math.atan2(bz - az, bx - ax)
        make('cube', P.p((ax + bx) / 2 + w * 0.42, y, (az + bz) / 2), (L, 0.01, 0.02), rot=P.r(0, -ang, 0), mat=ch, smooth=False)

def quadro_ciencia(P, tipo=0, w=1.6, h=2.0, zc=3.6):
    make('cube', P.p(0, 0, zc), (w / 2 + 0.1, 0.05, h / 2 + 0.1), rot=P.r(), mat=toon('dfr', '#c9a24a', shade=0.55, spec=True), smooth=False, bevel=0.03)
    bg = ['#f3ead2', '#10223f', '#e8f1f7'][tipo % 3]
    make('cube', P.p(0, -0.05, zc), (w / 2, 0.02, h / 2), rot=P.r(), mat=toon('dpbg' + bg, bg, flat=True), smooth=False)
    y = -0.08
    if tipo % 3 == 0:   # atomo
        for k in range(3):
            make('torus:0.03', P.p(0, y, zc), (0.65, 0.65, 0.25), rot=P.r(math.pi / 2, k * math.pi / 3, 0), mat=toon('dato', '#2f6fd6', flat=True), segs=28)
        make('sphere', P.p(0, y, zc), (0.16, 0.02, 0.16), mat=toon('dnuc', '#e2382f', flat=True), segs=14)
    elif tipo % 3 == 1:   # sistema solar
        make('sphere', P.p(-w * 0.32, y, zc), (0.3, 0.02, 0.3), mat=toon('dsun', '#ffc83a', flat=True), segs=18)
        for k, (c, s) in enumerate([('#b8b2aa', 0.05), ('#e8b070', 0.08), ('#3a8fd6', 0.09), ('#c9573a', 0.07)]):
            make('sphere', P.p(-w * 0.1 + k * 0.22, y, zc + (k % 2) * 0.2 - 0.1), (s, 0.02, s), mat=toon('dps' + c, c, flat=True), segs=12)
    else:   # DNA
        for i in range(14):
            t = i / 13; z = zc - h * 0.4 + t * h * 0.8; a = t * math.pi * 3
            x1 = math.sin(a) * 0.4
            make('sphere', P.p(x1, y, z), (0.07, 0.02, 0.07), mat=toon('ddna1', '#e2382f', flat=True), segs=10)
            make('sphere', P.p(-x1, y, z), (0.07, 0.02, 0.07), mat=toon('ddna2', '#2f6fd6', flat=True), segs=10)
            make('cube', P.p(0, y + 0.01, z), (abs(x1), 0.01, 0.015), rot=P.r(), mat=toon('ddna3', '#9aa4b2', flat=True), smooth=False)

# ------------------------------------------------------------------ pecas soltas no chao (frente -y local)
def mesa_lab(P, seed=1):
    r = random.Random(seed); fm = W1()
    make('cube', P.p(0, 0, 0.95), (1.3, 0.55, 0.06), rot=P.r(), mat=toon('dtop', '#e9e4da', shade=0.65), smooth=False, bevel=0.02)
    for sx in (-1, 1):
        make('cube', P.p(sx * 1.05, 0, 0.45), (0.22, 0.5, 0.45), rot=P.r(), mat=fm, smooth=False, bevel=0.02)   # gaveteiros
        for k in range(3): make('cube', P.p(sx * 1.05, -0.51, 0.15 + k * 0.3), (0.06, 0.02, 0.02), rot=P.r(), mat=MET(), smooth=False)
    # microscopio
    mx = -0.6
    make('cube', P.p(mx, 0, 1.03), (0.18, 0.22, 0.03), rot=P.r(), mat=toon('dmic', '#2a2f3a', shade=0.6), smooth=False)
    make('cube', P.p(mx, 0.12, 1.3), (0.05, 0.05, 0.28), rot=P.r(), mat=toon('dmic', '#2a2f3a', shade=0.6), smooth=False)
    make('cylinder', P.p(mx, 0.0, 1.45), (0.06, 0.06, 0.2), rot=P.r(0.5, 0, 0), mat=toon('dmicw', '#f4f4f4', shade=0.65), segs=12)
    make('cube', P.p(mx, -0.02, 1.15), (0.12, 0.12, 0.015), rot=P.r(), mat=MET(), smooth=False)
    # vidraria colorida
    cores = ['#3ddc84', '#ff6b6b', '#4dabf7', '#ffd43b', '#c77dff']
    for k in range(4):
        x = -0.1 + k * 0.28; c = r.choice(cores)
        if k % 2 == 0:   # erlenmeyer
            lathe([(0, 0.1), (0.14, 0.09), (0.2, 0.04), (0.3, 0.035)], P.p(x, r.uniform(-0.2, 0.2), 0.98), toon('dliq' + c, c, shade=0.7, spec=True), segs=12)
        else:   # tubo de ensaio
            make('cylinder', P.p(x, r.uniform(-0.2, 0.2), 1.13), (0.035, 0.035, 0.15), mat=toon('dliq' + c, c, shade=0.7, spec=True), segs=10)
    # suporte de tubos
    make('cube', P.p(1.0, -0.1, 1.05), (0.25, 0.07, 0.04), rot=P.r(), mat=fm, smooth=False)
    for k in range(4): make('cylinder', P.p(0.82 + k * 0.12, -0.1, 1.17), (0.028, 0.028, 0.13), mat=toon('dliq' + cores[k], cores[k], shade=0.7, spec=True), segs=8)
    # luminaria de braco
    make('cylinder', P.p(0.6, 0.35, 1.0), (0.1, 0.1, 0.02), mat=MET(), segs=12)
    make('cube', P.p(0.6, 0.3, 1.35), (0.015, 0.015, 0.35), rot=P.r(-0.3, 0, 0), mat=MET(), smooth=False)
    make('cone', P.p(0.6, 0.12, 1.66), (0.13, 0.13, 0.12), rot=P.r(2.6, 0, 0), mat=toon('dlamp', '#e2382f', shade=0.6), segs=12)
    make('sphere', P.p(0.6, 0.08, 1.6), (0.05, 0.05, 0.05), mat=toon('dbulb', '#fff3b0', flat=True), segs=8)
    # papeis
    for k in range(3): make('cube', P.p(-1.0 + k * 0.08, -0.25 + k * 0.03, 1.02 + k * 0.004), (0.15, 0.2, 0.003), rot=P.r(0, 0, r.uniform(-0.3, 0.3)), mat=toon('dpaper', '#fbfaf5', flat=True), smooth=False)
    # banquinho
    make('cylinder', P.p(0.2, -0.9, 0.65), (0.22, 0.22, 0.04), mat=toon('dseat', '#2f6fd6', shade=0.6), segs=14)
    for k in range(3):
        a = k * 2 * math.pi / 3
        make('cube', P.p(0.2 + math.cos(a) * 0.14, -0.9 + math.sin(a) * 0.14, 0.32), (0.025, 0.025, 0.32), rot=P.r(), mat=MET(), smooth=False)

def telescopio(P):
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.3
        make('cube', P.p(math.cos(a) * 0.45, math.sin(a) * 0.45, 0.75), (0.035, 0.035, 0.8), rot=P.r(-math.sin(a) * 0.5, math.cos(a) * 0.5, 0), mat=W2(), smooth=False)
    make('sphere', P.p(0, 0, 1.5), (0.12, 0.12, 0.12), mat=MET(), segs=10)
    make('cylinder', P.p(0, -0.3, 1.85), (0.17, 0.17, 0.9), rot=P.r(-1.0, 0, 0), mat=toon('dtel', '#f4f4f4', shade=0.65, spec=True), segs=16)
    make('cylinder', P.p(0, -0.95, 2.3), (0.21, 0.21, 0.12), rot=P.r(-1.0, 0, 0), mat=toon('dtelb', '#2f6fd6', shade=0.6), segs=16)
    make('cylinder', P.p(0, 0.45, 1.36), (0.06, 0.06, 0.12), rot=P.r(-1.0, 0, 0), mat=toon('dmic', '#2a2f3a', shade=0.6), segs=10)

def planta(P, h=2.2, seed=1):
    r = random.Random(seed)
    lathe([(0, 0.32), (0.55, 0.42), (0.62, 0.46), (0.68, 0.46)], P.p(0, 0, 0), toon('dpot2', '#d96b3c', shade=0.6), segs=16)
    for k in range(9):
        a = r.uniform(0, 2 * math.pi); d = r.uniform(0.0, 0.35); z = 0.7 + r.uniform(0.2, h - 0.6)
        make('sphere', P.p(math.cos(a) * d, math.sin(a) * d, z), (r.uniform(0.35, 0.55),) * 2 + (r.uniform(0.3, 0.45),), mat=toon('dleaf%d' % (k % 2), ['#4f9a35', '#3f8a2c'][k % 2], shade=0.65, tex='grass'), segs=12)
    make('cylinder', P.p(0, 0, 0.9), (0.05, 0.05, 0.4), mat=W2(), segs=8)

def globo_pe(P):
    lathe([(0, 0.35), (0.06, 0.35), (0.1, 0.08), (0.9, 0.05), (1.0, 0.08)], P.p(0, 0, 0), W2(), segs=14)
    make('torus:0.04', P.p(0, 0, 1.5), (0.58, 0.58, 0.58), rot=P.r(math.pi / 2, 0.4, 0), mat=toon('dgold', '#e8b830', shade=0.55, spec=True), segs=28)
    make('sphere', P.p(0, 0, 1.5), (0.52, 0.52, 0.52), mat=toon('dglb', '#3a8fd6', shade=0.6), segs=20)
    for k, (a, z, s) in enumerate([(0.3, 0.2, 0.25), (2.2, -0.1, 0.3), (4.0, 0.25, 0.2), (5.2, -0.25, 0.18)]):
        make('sphere', P.p(math.cos(a) * 0.35, math.sin(a) * 0.35, 1.5 + z), (s, s, s * 0.8), mat=toon('dglbg', '#5aa83c', shade=0.6), segs=10)

def foguete(P, h=3.0):
    make('cylinder', P.p(0, 0, 0.1), (0.6, 0.6, 0.1), mat=toon('dbase', '#3a3f4a', shade=0.6), segs=16)
    make('cylinder', P.p(0, 0, 0.2 + h * 0.35), (0.3, 0.3, h * 0.35), mat=toon('dfog', '#f4f4f4', shade=0.65, spec=True), segs=16)
    make('cone', P.p(0, 0, 0.2 + h * 0.7 + 0.35), (0.3, 0.3, 0.45), mat=toon('dfogr', '#e2382f', shade=0.6), segs=16)
    make('sphere', P.p(0, -0.27, 0.2 + h * 0.5), (0.12, 0.05, 0.12), mat=toon('dvid', '#5fb6ff', flat=True), segs=12)
    for k in range(4):
        a = k * math.pi / 2
        make('cube', P.p(math.cos(a) * 0.38, math.sin(a) * 0.38, 0.45), (0.2, 0.03, 0.25), rot=P.r(0, 0, a), mat=toon('dfogr', '#e2382f', shade=0.6), smooth=False)
    make('cylinder', P.p(0, 0, 0.3), (0.2, 0.2, 0.12), mat=MET(), segs=12)

def caixas(P, seed=1):
    r = random.Random(seed); cb = toon('dbox', '#c99a5e', shade=0.62, tex='wood')
    z = 0
    for k, (dx, s) in enumerate([(0, 0.5), (0.95, 0.42), (0.35, 0.38)]):
        zz = 0 if k < 2 else 1.0
        make('cube', P.p(dx, 0, zz + s), (s, s, s), rot=P.r(0, 0, r.uniform(-0.2, 0.2)), mat=cb, smooth=False, bevel=0.03)
        make('cube', P.p(dx, -s - 0.01, zz + s), (s * 0.6, 0.01, 0.06), rot=P.r(), mat=toon('dtape', '#e8d6a8', flat=True), smooth=False)
    # pilha de livros no chao
    for j in range(5):
        make('cube', P.p(-1.0, 0.1, 0.07 + j * 0.14), (0.35, 0.25, 0.07), rot=P.r(0, 0, r.uniform(-0.3, 0.3)), mat=toon('dbk%d' % j, BOOK[j], shade=0.65), smooth=False)

def luminaria_pe(P):
    lathe([(0, 0.3), (0.05, 0.3), (0.08, 0.04), (2.2, 0.03)], P.p(0, 0, 0), MET(), segs=12)
    lathe([(0, 0.4), (0.45, 0.25), (0.46, 0.0)], P.p(0, 0, 2.15), toon('dshade', '#f2d98a', shade=0.8), segs=16)
    make('sphere', P.p(0, 0, 2.2), (0.12, 0.12, 0.12), mat=toon('dbulb', '#fff3b0', flat=True), segs=10)

def esqueleto_dino(P):
    """cranio + coluna + costelas de um fossil (museu)"""
    bone = toon('dbone', '#efe6cf', shade=0.65)
    make('cube', P.p(0, 0, 0.15), (1.6, 0.5, 0.15), rot=P.r(), mat=toon('dbase', '#3a3f4a', shade=0.6), smooth=False, bevel=0.03)
    pts = [(-1.4, 1.2), (-1.0, 1.7), (-0.4, 2.0), (0.2, 2.0), (0.8, 1.8), (1.3, 1.4), (1.8, 1.0), (2.2, 0.8)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, bz - az) / 2; ang = math.atan2(bz - az, bx - ax)
        make('cylinder', P.p((ax + bx) / 2, 0, (az + bz) / 2), (0.07, 0.07, L), rot=P.r(0, math.pi / 2 - ang, 0), mat=bone, segs=8)
    for x in (-0.6, -0.3, 0.0, 0.3, 0.6):
        make('torus:0.12', P.p(x, 0, 1.6), (0.38, 0.38, 0.38), rot=P.r(0, math.pi / 2, 0), mat=bone, segs=16, cut=lambda c: c.z > 0.35)
    make('sphere', P.p(-1.65, 0, 1.15), (0.4, 0.22, 0.25), mat=bone, segs=12)
    for x in (-0.6, 0.7):
        make('cylinder', P.p(x, 0, 0.95), (0.08, 0.08, 0.7), mat=bone, segs=8)

# ------------------------------------------------------------------ montagens
def estudio(origin, seed=7, R_wall=29.0, R_item=24.0, nseg=20, pular=(-2.35, -0.8), nf=12000):
    """sala de ciencia redonda em volta do estudio quadriculado (origem = centro).
    pular = faixa de angulos (rad) sem pecas soltas (lado das cameras, -y)."""
    ox, oy = origin; r = random.Random(seed)
    WALL = toon('dwall', '#1b3a6b', shade=0.7, tex='plaster'); TRIM = toon('dtrim', '#2d5d9c', shade=0.65)
    tipos = ['estante', 'janela', 'estante', 'lousa', 'estante', 'quadros']
    Lseg = 2 * math.pi * R_wall / nseg
    for i in range(nseg):
        a = i * 2 * math.pi / nseg; rz = a - math.pi / 2
        P = Pl(ox + math.cos(a) * R_wall, oy + math.sin(a) * R_wall, 0, rz)
        with Junta('dec_parede%d_%d' % (int(ox), i)):
            make('cube', P.p(0, 0.6, 4.5), (Lseg / 2 + 0.05, 0.3, 4.5), rot=P.r(), mat=WALL, smooth=False)
            make('cube', P.p(0, 0.25, 0.25), (Lseg / 2 + 0.05, 0.1, 0.25), rot=P.r(), mat=TRIM, smooth=False)        # rodape
            make('cube', P.p(0, 0.25, 8.6), (Lseg / 2 + 0.05, 0.2, 0.2), rot=P.r(), mat=TRIM, smooth=False)         # cornija
            make('cylinder', P.p(Lseg / 2, 0.1, 4.5), (0.4, 0.4, 4.5), mat=TRIM, segs=14)                          # coluna
            for z in (0.3, 8.7): make('cube', P.p(Lseg / 2, 0.1, z), (0.55, 0.55, 0.3), rot=P.r(), mat=TRIM, smooth=False, bevel=0.05)
            t = tipos[i % len(tipos)]
            if t == 'estante': estante(Pl(*P.p(0, 0.05, 0), rz), w=Lseg - 1.6, h=6.4, seed=seed + i)
            elif t == 'janela': janela_espaco(Pl(*P.p(0, 0.25, 0), rz), R=2.8, zc=4.4, seed=seed + i)
            elif t == 'lousa': lousa(Pl(*P.p(0, 0.25, 0), rz), w=Lseg - 2.2, h=3.4, zc=4.0, seed=seed + i)
            else:
                for k in range(3): quadro_ciencia(Pl(*P.p(-2.4 + k * 2.4, 0.25, 0), rz), tipo=k + i, zc=4.2)
    # pecas soltas
    pecas = [mesa_lab, telescopio, planta, globo_pe, foguete, caixas, luminaria_pe, esqueleto_dino, planta, mesa_lab, luminaria_pe, planta]
    n = 0
    for i in range(16):
        a = i * 2 * math.pi / 16 + 0.1
        aa = math.atan2(math.sin(a), math.cos(a))
        if pular[0] <= aa <= pular[1]: continue
        rz = a - math.pi / 2; f = pecas[n % len(pecas)]; n += 1
        P = Pl(ox + math.cos(a) * R_item, oy + math.sin(a) * R_item, 0, rz)
        with Junta('dec_peca%d_%d' % (int(ox), i)):
            if f in (planta, mesa_lab, caixas): f(P, seed=seed + i)
            else: f(P)
    # mobile de planetas girando no alto
    mob = empty('dec_mobile%d' % int(ox), (ox, oy, 0))
    with Junta('dec_mobile_g%d' % int(ox), ol=0.02):
        for k, (c, s, d) in enumerate([('#ffc83a', 1.0, 0), ('#b8b2aa', 0.3, 5), ('#e8b070', 0.45, 8), ('#3a8fd6', 0.5, 11), ('#c9573a', 0.4, 14), ('#d9a066', 0.9, 17)]):
            a = k * 1.3
            x, y = ox + math.cos(a) * d, oy + math.sin(a) * d
            make('sphere', (x, y, 13.5 - k * 0.2), (s, s, s), mat=toon('dmb' + c, c, shade=0.6, emit=1.4 if k == 0 else 1.0), segs=16)
            make('cylinder', (x, y, 13.5 - k * 0.2 + s + 3), (0.02, 0.02, 3), mat=MET(), segs=6)
    g = bpy.data.objects['dec_mobile_g%d' % int(ox)]
    l0 = g.location.copy(); g.parent = mob; g.location = (l0.x - ox, l0.y - oy, l0.z)
    key(mob, 'rotation_euler', 2, [(0, 0.0), (nf, nf * 0.0015)], 'LINEAR')

def espaco(origin, seed=11, R=130.0):
    """enfeita o fundo do espaco: nebulosas, galaxias, aglomerados, asteroides, cometa"""
    ox, oy = origin; r = random.Random(seed)
    def dirp(a, e, d): return (ox + math.cos(a) * math.cos(e) * d, oy + math.sin(a) * math.cos(e) * d, math.sin(e) * d)
    with Junta('dec_nebulosas%d' % int(ox), ol=0):
        for k in range(5):
            a = r.uniform(0, 2 * math.pi); e = r.uniform(-0.2, 0.6)
            c, c2 = r.choice([('#4b2f7a', '#8a5ac8'), ('#2c5a8c', '#5fa0d8'), ('#6a2f6a', '#b45ab4'), ('#2f6a6a', '#5ab4b0')])
            cx, cy, cz = dirp(a, e, R)
            for j in range(5):
                make('sphere', (cx + r.uniform(-9, 9), cy + r.uniform(-9, 9), cz + r.uniform(-5, 5)), (r.uniform(5, 10), r.uniform(5, 10), r.uniform(3, 6)),
                     mat=toon('dneb' + c, c, flat=True), segs=12)
            for j in range(3):
                make('sphere', (cx + r.uniform(-4, 4), cy + r.uniform(-4, 4), cz + r.uniform(-2, 2)), (r.uniform(2.5, 4.5),) * 2 + (r.uniform(2, 3),),
                     mat=toon('dneb' + c2, c2, flat=True), segs=10)
    with Junta('dec_galaxias%d' % int(ox), ol=0):
        for k in range(6):
            a = r.uniform(0, 2 * math.pi); e = r.uniform(-0.3, 0.7); cx, cy, cz = dirp(a, e, R * 0.95)
            s = r.uniform(3, 6); tilt = r.uniform(0.3, 1.2)
            make('sphere', (cx, cy, cz), (s * 0.35, s * 0.35, s * 0.25), mat=toon('dgalc', '#fff1c4', flat=True), segs=12)
            for arm in range(2):
                for j in range(10):
                    t = j / 9; ang = arm * math.pi + t * 3.2; d = s * (0.3 + t)
                    make('sphere', (cx + math.cos(ang) * d, cy + math.sin(ang) * d * math.cos(tilt), cz + math.sin(ang) * d * math.sin(tilt)), (s * 0.18 * (1 - t * 0.5),) * 3,
                         mat=toon('dgal%d' % (k % 3), ['#9fc4ff', '#e7b8ff', '#bfe8ff'][k % 3], flat=True), segs=8)
    with Junta('dec_estrelas%d' % int(ox), ol=0):
        for k in range(160):
            a = r.uniform(0, 2 * math.pi); e = r.uniform(-0.5, 1.2); cx, cy, cz = dirp(a, e, R * 0.9)
            s = r.uniform(0.25, 0.7)
            make('sphere', (cx, cy, cz), (s, s, s), mat=toon('dst%d' % (k % 4), ['#ffffff', '#fff1b0', '#bcd8ff', '#ffc9a8'][k % 4], flat=True), segs=6)
    with Junta('dec_asteroides%d' % int(ox), ol=0.03):
        for k in range(26):
            a = r.uniform(0, 2 * math.pi); e = r.uniform(-0.25, 0.35); cx, cy, cz = dirp(a, e, r.uniform(60, 90))
            s = r.uniform(0.6, 2.0)
            make('sphere', (cx, cy, cz), (s, s * r.uniform(0.6, 1.0), s * r.uniform(0.5, 0.9)), rot=(r.uniform(0, 3), r.uniform(0, 3), 0), mat=toon('dast', '#7a6e64', shade=0.55), segs=7, smooth=False)
    with Junta('dec_cometa%d' % int(ox), ol=0):
        a = r.uniform(0, 2 * math.pi); cx, cy, cz = dirp(a, 0.5, R * 0.85)
        make('sphere', (cx, cy, cz), (1.5, 1.5, 1.5), mat=toon('dcom', '#e9fbff', flat=True), segs=12)
        for j in range(8):
            make('sphere', (cx + (j + 1) * 2.2, cy + (j + 1) * 0.8, cz + (j + 1) * 0.9), (1.3 - j * 0.12,) * 3, mat=toon('dcomt', '#9fe3ff', flat=True), segs=10)

# ------------------------------------------------------------------ pecas de casa (frente -y local)
def escrivaninha(P, moderno=True, seed=1):
    r = random.Random(seed); fm = W1()
    make('cube', P.p(0, 0, 0.74), (0.6, 0.3, 0.03), rot=P.r(), mat=fm, smooth=False, bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): make('cube', P.p(sx * 0.55, sy * 0.25, 0.36), (0.025, 0.025, 0.36), rot=P.r(), mat=W2(), smooth=False)
    make('cube', P.p(0.35, 0, 0.55), (0.2, 0.27, 0.15), rot=P.r(), mat=fm, smooth=False, bevel=0.01)          # gaveta
    make('cube', P.p(0.35, -0.28, 0.55), (0.05, 0.01, 0.015), rot=P.r(), mat=MET(), smooth=False)
    # luminaria
    make('cylinder', P.p(-0.45, 0.12, 0.78), (0.07, 0.07, 0.015), mat=MET(), segs=10)
    make('cube', P.p(-0.45, 0.1, 0.95), (0.012, 0.012, 0.18), rot=P.r(-0.25, 0, 0), mat=MET(), smooth=False)
    make('cone', P.p(-0.45, 0.0, 1.12), (0.09, 0.09, 0.08), rot=P.r(2.6, 0, 0), mat=toon('dlampa', '#ffd23a', shade=0.6), segs=10)
    # livros empilhados e caderno aberto
    for j in range(3):
        make('cube', P.p(-0.2, 0.15, 0.79 + j * 0.05), (0.13, 0.09, 0.024), rot=P.r(0, 0, r.uniform(-0.3, 0.3)), mat=toon('dbk%d' % j, BOOK[j + 3], shade=0.65), smooth=False)
    make('cube', P.p(0.05, -0.1, 0.775), (0.14, 0.1, 0.004), rot=P.r(0, 0, 0.15), mat=toon('dpaper', '#fbfaf5', flat=True), smooth=False)
    make('cube', P.p(0.13, -0.08, 0.78), (0.004, 0.08, 0.004), rot=P.r(0, 0, 0.15), mat=toon('dlapis', '#f2b93b', shade=0.6), smooth=False)
    if moderno:   # notebook
        make('cube', P.p(0.3, 0.02, 0.765), (0.17, 0.12, 0.008), rot=P.r(), mat=toon('dnote', '#4a4f5a', shade=0.6, spec=True), smooth=False)
        make('cube', P.p(0.3, 0.14, 0.88), (0.17, 0.008, 0.11), rot=P.r(-0.2, 0, 0), mat=toon('dnote', '#4a4f5a', shade=0.6, spec=True), smooth=False)
        make('cube', P.p(0.3, 0.13, 0.88), (0.15, 0.004, 0.09), rot=P.r(-0.2, 0, 0), mat=toon('dtela', '#7fd0ff', flat=True), smooth=False)
    else:   # radio de valvula / maquina de escrever
        make('cube', P.p(0.3, 0.05, 0.85), (0.17, 0.1, 0.1), rot=P.r(), mat=toon('dradio', '#8a5a35', shade=0.6, tex='wood'), smooth=False, bevel=0.02)
        make('cylinder', P.p(0.24, -0.05, 0.86), (0.05, 0.05, 0.01), rot=P.r(math.pi / 2, 0, 0), mat=toon('dradf', '#e9dcc6', shade=0.7), segs=12)
        for k in range(2): make('cylinder', P.p(0.37 + k * 0.05, -0.055, 0.83), (0.015, 0.015, 0.01), rot=P.r(math.pi / 2, 0, 0), mat=MET(), segs=8)
    # cadeira
    make('cube', P.p(0, -0.55, 0.45), (0.22, 0.2, 0.03), rot=P.r(), mat=W2(), smooth=False, bevel=0.01)
    make('cube', P.p(0, -0.74, 0.75), (0.22, 0.02, 0.22), rot=P.r(), mat=W2(), smooth=False, bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): make('cube', P.p(sx * 0.19, -0.55 + sy * 0.17, 0.22), (0.018, 0.018, 0.22), rot=P.r(), mat=W2(), smooth=False)

def poster(P, w=0.6, h=0.85, zc=1.7, seed=1):
    r = random.Random(seed)
    bg, c1, c2 = r.choice([('#1f2a44', '#ffd23a', '#e2382f'), ('#e2382f', '#ffffff', '#1f2a44'), ('#3cae5a', '#ffffff', '#ffd23a'), ('#7a3fb0', '#7fe0ff', '#ffd23a'), ('#f2a65a', '#1f2a44', '#ffffff')])
    make('cube', P.p(0, 0, zc), (w / 2, 0.01, h / 2), rot=P.r(), mat=toon('dpst' + bg, bg, flat=True), smooth=False)
    t = r.randrange(3)
    if t == 0:   # estrela + faixa
        make('cone', P.p(0, -0.012, zc + h * 0.1), (w * 0.28, 0.004, w * 0.28), rot=P.r(math.pi / 2, 0, 0), mat=toon('dpc' + c1, c1, flat=True), segs=5)
    elif t == 1:   # planeta
        make('sphere', P.p(0, -0.012, zc + h * 0.1), (w * 0.25, 0.004, w * 0.25), mat=toon('dpc' + c1, c1, flat=True), segs=16)
        make('torus:0.08', P.p(0, -0.016, zc + h * 0.1), (w * 0.4, 0.004, w * 0.1), rot=P.r(math.pi / 2, 0.25, 0), mat=toon('dpc' + c2, c2, flat=True), segs=20)
    else:   # guitarra/raio estilizado
        for k in range(3): make('cube', P.p(-w * 0.15 + k * w * 0.15, -0.012, zc + h * 0.1 + (k % 2) * 0.08), (w * 0.08, 0.004, h * 0.18), rot=P.r(0, 0.4, 0), mat=toon('dpc' + c1, c1, flat=True), smooth=False)
    make('cube', P.p(0, -0.012, zc - h * 0.33), (w * 0.38, 0.004, h * 0.06), rot=P.r(), mat=toon('dpc' + c2, c2, flat=True), smooth=False)
    for k in range(2): make('sphere', P.p((k * 2 - 1) * w * 0.44, -0.014, zc + h * 0.45), (0.015, 0.004, 0.015), mat=toon('dpin', '#e2382f', flat=True), segs=6)

def guarda_roupa(P, w=1.4, h=2.1):
    fm = W1()
    make('cube', P.p(0, 0, h / 2), (w / 2, 0.3, h / 2), rot=P.r(), mat=fm, smooth=False, bevel=0.02)
    make('cube', P.p(0, -0.305, h / 2), (0.006, 0.005, h / 2 - 0.08), rot=P.r(), mat=W2(), smooth=False)
    for sx in (-1, 1):
        make('cube', P.p(sx * w / 4, -0.3, h * 0.55), (w / 4 - 0.07, 0.01, h * 0.38), rot=P.r(), mat=toon('dwrp', '#a87448', shade=0.6, tex='wood'), smooth=False)
        make('cylinder', P.p(sx * 0.07, -0.33, h * 0.55), (0.015, 0.015, 0.12), mat=MET(), segs=8)
    make('cube', P.p(0, 0, h + 0.15), (w * 0.3, 0.22, 0.15), rot=P.r(0, 0, 0.1), mat=toon('dbox', '#c99a5e', shade=0.62, tex='wood'), smooth=False, bevel=0.01)   # caixa em cima

def bagunca(P, seed=1, moderno=True):
    """coisas no chao: bola, tenis, mochila, carrinho, livro aberto"""
    r = random.Random(seed)
    make('sphere', P.p(r.uniform(-0.6, 0.6), r.uniform(-0.3, 0.3), 0.12), (0.12, 0.12, 0.12), mat=toon('dbola', '#e2382f', shade=0.65), segs=14)
    for k in range(2):
        make('sphere', P.p(0.8 + k * 0.18, 0.1, 0.05), (0.13, 0.06, 0.05), rot=P.r(0, 0, 0.3 * k), mat=toon('dtenis', '#f4f4f4' if moderno else '#5a3a22', shade=0.7), segs=10)
    make('cube', P.p(-0.9, 0.2, 0.22), (0.18, 0.1, 0.22), rot=P.r(0, 0, 0.4), mat=toon('dmoch', '#2f6fd6', shade=0.62, tex='fabric'), smooth=False, bevel=0.05)
    make('cube', P.p(-0.2, -0.4, 0.012), (0.16, 0.11, 0.012), rot=P.r(0, 0, -0.5), mat=toon('dpaper', '#fbfaf5', flat=True), smooth=False)
    make('cube', P.p(0.3, -0.3, 0.06), (0.1, 0.05, 0.04), rot=P.r(0, 0, 0.8), mat=toon('dcarr', '#ffd23a', shade=0.65), smooth=False, bevel=0.01)
    for sx in (-1, 1): make('cylinder', P.p(0.3 + sx * 0.05, -0.3, 0.03), (0.025, 0.025, 0.06), rot=P.r(math.pi / 2, 0, 0.8), mat=toon('dpneu', '#1d1418', shade=0.6), segs=8)

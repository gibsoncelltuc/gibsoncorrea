"""BIBLIOTECA DE OBJETOS MODELADOS NO BLENDER (padrao 09/12): cada objeto e' montado com pecas chanfradas,
torneadas e texturizadas (madeira, tecido, reboco, telha, pedra, metal). A animacao fica no player (Three.js).
Uso: import props3d as P; P.bed(x, y, z0, rz) ... (todas as medidas em metros, tamanho real)."""
import math, random
from mathutils import Vector
import motor3d as M
from motor3d import make, toon, lathe

def _rot(dx, dy, rz):
    c, s = math.cos(rz), math.sin(rz); return dx * c - dy * s, dx * s + dy * c

class _Place:
    """posiciona pecas num referencial local (x para a direita, y para frente, z para cima) girado de rz"""
    def __init__(self, x, y, z, rz): self.x, self.y, self.z, self.rz = x, y, z, rz
    def p(self, dx, dy, dz): a, b = _rot(dx, dy, self.rz); return (self.x + a, self.y + b, self.z + dz)
    def r(self, rx=0.0, ry=0.0, rz=0.0): return (rx, ry, rz + self.rz)

WOODM = lambda: toon('pwood', '#9a6a40', shade=0.6, tex='wood')
WOODD = lambda: toon('pwoodd', '#6e4528', shade=0.6, tex='wood')

def bed(x, y, z0=0.0, rz=0.0, blanket='#3c6fb0', sheet='#ece6d6', frame=None, length=2.0, width=1.0):
    """cama de solteiro de madeira: pes torneados, cabeceira com ripas, peseira, estrado, colchao chanfrado,
    lencol, cobertor caindo pelos lados com barra dobrada e travesseiro fofo (cabeceira para -y local)"""
    P = _Place(x, y, z0, rz); fm = frame or WOODM(); fd = WOODD()
    L, W = length, width; hl, hw = L / 2, W / 2
    for sx in (-1, 1):   # 4 pes torneados (os da cabeceira mais altos)
        for sy, hh in ((-1, 1.0), (1, 0.72)):
            lathe([(0, 0.035), (0.05, 0.04), (0.08, 0.03), (hh * 0.55, 0.032), (hh * 0.6, 0.04), (hh * 0.92, 0.034), (hh, 0.045), (hh + 0.04, 0.03), (hh + 0.06, 0.0)],
                  P.p(sx * (hw + 0.02), sy * (hl + 0.02), 0), fm, segs=14, ol=0.008)
    make('cube', P.p(0, -hl - 0.02, 0.68), (hw, 0.025, 0.2), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.012)   # cabeceira (painel)
    make('cube', P.p(0, -hl - 0.02, 0.92), (hw + 0.03, 0.035, 0.03), rot=P.r(), mat=fd, ol=0.008, smooth=False, bevel=0.01)
    for k in range(5): make('cube', P.p(-hw * 0.7 + k * hw * 0.35, -hl - 0.045, 0.68), (0.03, 0.006, 0.16), rot=P.r(), mat=fd, smooth=False, bevel=0.004)
    make('cube', P.p(0, hl + 0.02, 0.5), (hw, 0.025, 0.14), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.012)    # peseira
    make('cube', P.p(0, hl + 0.02, 0.66), (hw + 0.03, 0.035, 0.025), rot=P.r(), mat=fd, smooth=False, bevel=0.008)
    for sx in (-1, 1): make('cube', P.p(sx * (hw + 0.02), 0, 0.3), (0.025, hl, 0.07), rot=P.r(), mat=fm, ol=0.008, smooth=False, bevel=0.008)   # laterais
    make('cube', P.p(0, 0, 0.36), (hw - 0.01, hl - 0.01, 0.02), rot=P.r(), mat=fd, smooth=False)   # estrado
    shm = toon('psheet', sheet, shade=0.78, tex='fabric'); blm = toon('pblank', blanket, shade=0.66, tex='fabric')
    make('cube', P.p(0, 0, 0.47), (hw - 0.03, hl - 0.03, 0.09), rot=P.r(), mat=toon('pmatt', '#f4f0e6', shade=0.8, tex='fabric'), ol=0.008, smooth=True, bevel=0.035)   # colchao
    make('cube', P.p(0, 0, 0.565), (hw - 0.02, hl - 0.02, 0.012), rot=P.r(), mat=shm, smooth=True, bevel=0.008)   # lencol
    # cobertor: tampo + abas caindo dos lados e no pe, com barra dobrada (lencol aparecendo) perto do travesseiro
    by0 = -hl * 0.35
    make('cube', P.p(0, (by0 + hl) / 2 + 0.03, 0.59), (hw + 0.02, (hl - by0) / 2 + 0.02, 0.02), rot=P.r(), mat=blm, ol=0.008, smooth=True, bevel=0.015)
    for sx in (-1, 1): make('cube', P.p(sx * (hw + 0.035), (by0 + hl) / 2 + 0.03, 0.47), (0.012, (hl - by0) / 2, 0.13), rot=P.r(0, sx * 0.08, 0), mat=blm, smooth=True, bevel=0.008)
    make('cube', P.p(0, hl + 0.05, 0.47), (hw + 0.02, 0.012, 0.13), rot=P.r(-0.08, 0, 0), mat=blm, smooth=True, bevel=0.008)
    make('cube', P.p(0, by0 + 0.06, 0.615), (hw + 0.025, 0.07, 0.022), rot=P.r(), mat=shm, ol=0.006, smooth=True, bevel=0.012)   # barra do lencol dobrada
    for k in range(3): make('cube', P.p(0, by0 + 0.4 + k * 0.38, 0.612), (hw * 0.95, 0.012, 0.006), rot=P.r(0.3, 0, 0), mat=toon('pblank2', blanket, shade=0.55), smooth=True)   # dobrinhas
    # travesseiro fofo com afundado no meio
    make('cube', P.p(0, -hl + 0.24, 0.64), (hw * 0.72, 0.17, 0.065), rot=P.r(0.12, 0, 0), mat=toon('ppillow', '#ffffff', shade=0.8, tex='fabric'), ol=0.008, smooth=True, bevel=0.06)
    return P.p(0, 0, 0.6)

def table(x, y, z0=0.0, rz=0.0, w=1.4, d=0.9, h=0.76, cloth=None):
    """mesa de madeira: tampo grosso chanfrado, saia, pes torneados; toalha opcional"""
    P = _Place(x, y, z0, rz); fm = WOODM(); fd = WOODD()
    make('cube', P.p(0, 0, h - 0.025), (w / 2, d / 2, 0.025), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.012)
    for sx in (-1, 1): make('cube', P.p(sx * (w / 2 - 0.08), 0, h - 0.09), (0.018, d / 2 - 0.08, 0.045), rot=P.r(), mat=fd, smooth=False, bevel=0.005)
    for sy in (-1, 1): make('cube', P.p(0, sy * (d / 2 - 0.08), h - 0.09), (w / 2 - 0.08, 0.018, 0.045), rot=P.r(), mat=fd, smooth=False, bevel=0.005)
    for sx in (-1, 1):
        for sy in (-1, 1):
            lathe([(0, 0.022), (0.04, 0.03), (0.1, 0.024), (0.3, 0.03), (0.36, 0.042), (0.42, 0.03), (h - 0.15, 0.028), (h - 0.1, 0.035), (h - 0.05, 0.035)],
                  P.p(sx * (w / 2 - 0.08), sy * (d / 2 - 0.08), 0), fd, segs=12, ol=0.006)
    if cloth:
        cm = toon('pcloth', cloth, shade=0.75, tex='fabric')
        make('cube', P.p(0, 0, h + 0.003), (w * 0.36, d / 2 + 0.03, 0.006), rot=P.r(), mat=cm, smooth=True, bevel=0.004)
    return P.p(0, 0, h)

def chair(x, y, z0=0.0, rz=0.0):
    """cadeira de madeira com encosto de ripas (encosto para +y local)"""
    P = _Place(x, y, z0, rz); fm = WOODM(); fd = WOODD()
    make('cube', P.p(0, 0, 0.45), (0.21, 0.2, 0.022), rot=P.r(), mat=fm, ol=0.008, smooth=False, bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            hh = 0.95 if sy > 0 else 0.44
            make('cube', P.p(sx * 0.18, sy * 0.17, hh / 2), (0.018, 0.018, hh / 2), rot=P.r(), mat=fd, ol=0.005, smooth=False, bevel=0.005)
    make('cube', P.p(0, 0.17, 0.9), (0.2, 0.02, 0.05), rot=P.r(), mat=fm, ol=0.006, smooth=False, bevel=0.008)
    for k in range(3): make('cube', P.p(-0.09 + k * 0.09, 0.17, 0.68), (0.018, 0.01, 0.17), rot=P.r(), mat=fm, smooth=False, bevel=0.004)

def plate(x, y, z, r=0.13, food=None):
    pm = toon('pplate', '#f6f3ec', shade=0.8)
    lathe([(0, r * 0.5), (0.005, r * 0.62), (0.008, r * 0.62), (0.018, r), (0.022, r * 1.02)], (x, y, z), pm, segs=24, ol=0.004)
    if food:
        rr = random.Random(int(x * 100 + y * 10))
        for i in range(6): make('sphere', (x + rr.uniform(-0.05, 0.05), y + rr.uniform(-0.05, 0.05), z + 0.03), (0.025,) * 3, mat=toon('pfood', food, shade=0.7), segs=8)

def anvil(x, y, z0=0.0, rz=0.0):
    """bigorna classica sobre toco de madeira: pe largo, cintura, mesa, chifre conico e calcanhar"""
    P = _Place(x, y, z0, rz); im = toon('panvil', '#3d4048', shade=0.5, spec=True, tex='metal')
    lathe([(0, 0.28), (0.05, 0.29), (0.07, 0.27), (0.42, 0.25), (0.45, 0.2), (0.48, 0.0)], P.p(0, 0, 0), toon('pstump', '#7a5032', shade=0.6, tex='wood'), segs=18, ol=0.01)
    for k in range(4): make('torus:0.08', P.p(0, 0, 0.12 + k * 0.09), (0.255, 0.255, 0.2), mat=toon('pbark', '#5a3a22', shade=0.6), segs=18)
    make('cube', P.p(0, 0, 0.52), (0.17, 0.13, 0.04), rot=P.r(), mat=im, ol=0.01, smooth=False, bevel=0.01)       # pe
    make('cube', P.p(0, 0, 0.59), (0.09, 0.07, 0.04), rot=P.r(), mat=im, smooth=False, bevel=0.01)                # cintura
    make('cube', P.p(0, 0, 0.66), (0.24, 0.1, 0.04), rot=P.r(), mat=im, ol=0.01, smooth=False, bevel=0.012)       # mesa
    make('cone', P.p(0.36, 0, 0.665), (0.065, 0.12, 0.08), rot=P.r(0, math.pi / 2, 0), mat=im, ol=0.008, segs=16)  # chifre
    make('cube', P.p(-0.28, 0, 0.67), (0.05, 0.07, 0.025), rot=P.r(), mat=im, smooth=False, bevel=0.008)          # calcanhar
    make('cube', P.p(-0.2, 0, 0.705), (0.012, 0.012, 0.004), rot=P.r(), mat=toon('phole', '#141215', shade=0.8), smooth=False)
    return P.p(0, 0, 0.705)

def house(x, y, w, h, col, z0=0.0, rz=0.0, d=3.2, lit=True, roof='#a8432c'):
    """casinha de vila: parede rebocada, barrado de pedra, porta com batente e macaneta, janelas com moldura,
    peitoril e venezianas, telhado de duas aguas com telha e beiral, chamine (fachada para -y local)"""
    P = _Place(x, y, z0, rz); wm = toon('phw_' + col, col, shade=0.7, tex='plaster')
    make('cube', P.p(0, 0, h / 2), (w / 2, d / 2, h / 2), rot=P.r(), mat=wm, ol=0.025, smooth=False, bevel=0.03)
    make('cube', P.p(0, -d / 2 - 0.01, 0.25), (w / 2 + 0.01, 0.02, 0.25), rot=P.r(), mat=toon('phbase', '#8a837a', shade=0.65, tex='stone'), smooth=False)
    fr = toon('phframe', '#f4efe6', shade=0.75); dm = toon('phdoor', '#6b3f22', shade=0.6, tex='wood'); sh = toon('phshut', '#2f7a6a', shade=0.65, tex='wood')
    gl = toon('phwin', '#ffd46b', flat=True, emit=1.5) if lit else toon('phglass', '#9cc7dd', shade=0.8, spec=True)
    make('cube', P.p(0, -d / 2 - 0.03, 0.95), (0.42, 0.04, 0.95), rot=P.r(), mat=fr, smooth=False, bevel=0.01)
    make('cube', P.p(0, -d / 2 - 0.06, 0.92), (0.34, 0.03, 0.88), rot=P.r(), mat=dm, ol=0.008, smooth=False, bevel=0.01)
    make('sphere', P.p(0.24, -d / 2 - 0.1, 0.92), (0.03, 0.03, 0.03), mat=toon('phknob', '#d4b04a', shade=0.6, spec=True), segs=10)
    for X in (-1, 1):
        wx = X * w * 0.3; wz = h * 0.55
        if abs(wx) < 0.6: continue
        make('cube', P.p(wx, -d / 2 - 0.02, wz), (0.36, 0.03, 0.42), rot=P.r(), mat=fr, smooth=False, bevel=0.01)
        make('cube', P.p(wx, -d / 2 - 0.04, wz), (0.28, 0.02, 0.34), rot=P.r(), mat=gl, smooth=False)
        make('cube', P.p(wx, -d / 2 - 0.05, wz), (0.015, 0.02, 0.34), rot=P.r(), mat=fr, smooth=False)
        make('cube', P.p(wx, -d / 2 - 0.05, wz), (0.28, 0.02, 0.015), rot=P.r(), mat=fr, smooth=False)
        make('cube', P.p(wx, -d / 2 - 0.08, wz - 0.44), (0.42, 0.07, 0.025), rot=P.r(), mat=fr, ol=0.006, smooth=False, bevel=0.008)   # peitoril
        for sx in (-1, 1): make('cube', P.p(wx + sx * 0.5, -d / 2 - 0.04, wz), (0.14, 0.02, 0.42), rot=P.r(), mat=sh, ol=0.006, smooth=False, bevel=0.008)
    # telhado de duas aguas (cumeeira ao longo de x) com telha e beiral
    rh = 0.45 * d; rl = math.hypot(d / 2 + 0.35, rh); ang = math.atan2(rh, d / 2 + 0.35)
    tm = toon('phroof_' + roof, roof, shade=0.6, tex='tile')
    for sy in (-1, 1):
        make('cube', P.p(0, sy * (d / 4 + 0.17), h + rh / 2), (w / 2 + 0.3, rl / 2, 0.05), rot=P.r(-sy * ang, 0, 0), mat=tm, ol=0.02, smooth=False, bevel=0.015)
    prism([(-d / 2, 0.0), (d / 2, 0.0), (0.0, rh)], w - 0.02, P.p(0, 0, h), P.rz, wm)   # oitao: empena triangular fechando o telhado
    make('cube', P.p(w * 0.28, d * 0.15, h + rh * 0.75), (0.16, 0.16, rh * 0.55), rot=P.r(), mat=toon('phbrick', '#9c4f36', shade=0.6, tex='brick'), ol=0.01, smooth=False, bevel=0.01)

def shop(x, y, w, h, col, z0=0.0, rz=0.0, d=4.0, awn=('#e2382f', '#ffffff')):
    """predio de loja de rua: vitrine com caixilhos, porta de vidro, letreiro, toldo listrado, janelas de cima
    com moldura, cornija no topo (fachada para -y local)"""
    P = _Place(x, y, z0, rz); wm = toon('psw_' + col, col, shade=0.7, tex='plaster'); fr = toon('psfr', '#f4efe6', shade=0.75)
    gl = toon('psglass', '#a8d4ea', shade=0.85, spec=True)
    make('cube', P.p(0, 0, h / 2), (w / 2, d / 2, h / 2), rot=P.r(), mat=wm, ol=0.03, smooth=False, bevel=0.03)
    make('cube', P.p(0, -d / 2 - 0.02, h - 0.12), (w / 2 + 0.08, 0.1, 0.12), rot=P.r(), mat=fr, ol=0.01, smooth=False, bevel=0.02)   # cornija
    make('cube', P.p(0, -d / 2 - 0.02, 1.35), (w / 2 - 0.25, 0.04, 1.0), rot=P.r(), mat=toon('psdark', '#3a3f47', shade=0.7), smooth=False)
    make('cube', P.p(-w * 0.12, -d / 2 - 0.05, 1.3), (w / 2 - 0.25 - w * 0.12 - 0.1, 0.02, 0.85), rot=P.r(), mat=gl, smooth=False)
    for k in range(3): make('cube', P.p(-w / 2 + 0.25 + k * (w - 0.5 - w * 0.24) / 2, -d / 2 - 0.07, 1.3), (0.03, 0.03, 0.9), rot=P.r(), mat=fr, smooth=False)
    make('cube', P.p(w / 2 - 0.25 - w * 0.12, -d / 2 - 0.05, 1.15), (w * 0.11, 0.02, 1.0), rot=P.r(), mat=gl, smooth=False)   # porta
    make('cube', P.p(0, -d / 2 - 0.1, 2.55), (w / 2 - 0.3, 0.04, 0.22), rot=P.r(), mat=toon('pssign', '#1f2a44', shade=0.75), ol=0.008, smooth=False, bevel=0.015)   # letreiro
    for k in range(8):   # toldo listrado
        make('cube', P.p(-w / 2 + 0.3 + (k + 0.5) * (w - 0.6) / 8, -d / 2 - 0.45, 2.18), ((w - 0.6) / 16, 0.45, 0.02), rot=P.r(0.35, 0, 0), mat=toon('psawn%d' % (k % 2), awn[k % 2], shade=0.65, tex='fabric'), smooth=False)
    fl = int((h - 3.0) / 2.6)
    for i in range(max(0, fl)):
        for k in range(3):
            wx = -w / 2 + w * (k + 0.5) / 3; wz = 3.7 + i * 2.6
            make('cube', P.p(wx, -d / 2 - 0.02, wz), (0.42, 0.04, 0.62), rot=P.r(), mat=fr, smooth=False, bevel=0.01)
            make('cube', P.p(wx, -d / 2 - 0.05, wz), (0.34, 0.02, 0.54), rot=P.r(), mat=gl, smooth=False)
            make('cube', P.p(wx, -d / 2 - 0.07, wz), (0.02, 0.02, 0.54), rot=P.r(), mat=fr, smooth=False)
            make('cube', P.p(wx, -d / 2 - 0.1, wz - 0.65), (0.48, 0.07, 0.03), rot=P.r(), mat=fr, smooth=False, bevel=0.008)

def prism(tri, length, loc, rz, mat, ol=0.0):
    """prisma: secao [(y, z)] extrudada ao longo de x (centro em loc), girado de rz"""
    import bpy, bmesh
    bm = bmesh.new(); A = []; B = []
    for yy, zz in tri:
        for side, L_ in ((-1, A), (1, B)):
            a_, b_ = _rot(side * length / 2, yy, rz); L_.append(bm.verts.new((loc[0] + a_, loc[1] + b_, loc[2] + zz)))
    bm.faces.new(A); bm.faces.new(B[::-1]); n = len(tri)
    for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('prism'); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new('prism', me); M.COL.objects.link(o); return o

def bollard(x, y, z0, mat=None):
    """cabeco de amarracao de cais (ferro fundido em forma de cogumelo)"""
    m = mat or toon('pboll', '#2f3238', shade=0.5, spec=True, tex='metal')
    lathe([(0, 0.26), (0.06, 0.26), (0.08, 0.2), (0.12, 0.17), (0.4, 0.15), (0.48, 0.17), (0.56, 0.26), (0.62, 0.27), (0.66, 0.24), (0.7, 0.0)], (x, y, z0), m, segs=22, ol=0.012)

# ======================================================================== QUARTO (padrao 09/12, rodada 4)
def nightstand(x, y, z0=0.0, rz=0.0, lamp=True):
    """criado-mudo: caixa chanfrada com 2 gavetas e puxadores, pes curtos, abajur torneado com cupula e livro"""
    P = _Place(x, y, z0, rz); fm = WOODM(); fd = WOODD()
    make('cube', P.p(0, 0, 0.36), (0.24, 0.21, 0.26), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.012)
    make('cube', P.p(0, 0, 0.635), (0.26, 0.23, 0.018), rot=P.r(), mat=fd, ol=0.008, smooth=False, bevel=0.008)
    for k in range(2):
        make('cube', P.p(0, -0.215, 0.26 + k * 0.2), (0.2, 0.01, 0.075), rot=P.r(), mat=fd, smooth=False, bevel=0.006)
        make('sphere', P.p(0, -0.235, 0.26 + k * 0.2), (0.018, 0.014, 0.018), mat=toon('pknob', '#c9a24a', shade=0.6, spec=True), segs=10)
    for sx in (-1, 1):
        for sy in (-1, 1): make('cube', P.p(sx * 0.2, sy * 0.17, 0.05), (0.02, 0.02, 0.05), rot=P.r(), mat=fd, smooth=False, bevel=0.005)
    if lamp:
        lathe([(0, 0.07), (0.02, 0.07), (0.035, 0.05), (0.08, 0.035), (0.2, 0.05), (0.26, 0.03), (0.32, 0.012), (0.36, 0.0)], P.p(0.08, 0.04, 0.653), toon('plampb', '#c8603c', shade=0.65), segs=16, ol=0.006)
        lathe([(0, 0.15), (0.005, 0.15), (0.17, 0.09), (0.175, 0.0)], P.p(0.08, 0.04, 0.97), toon('pshade', '#f6e4b0', shade=0.85, emit=1.3, tex='fabric'), segs=20, ol=0.006)
    make('cube', P.p(-0.12, -0.04, 0.668), (0.08, 0.11, 0.016), rot=P.r(0, 0, 0.2), mat=toon('pbook1', '#7a2f2f', shade=0.65), ol=0.004, smooth=False, bevel=0.004)

def rug(x, y, w, d, col='#b0452f', border='#e8d6a8', z0=0.0, rz=0.0):
    """tapete: base de tecido chanfrada, barra de outra cor, losango no meio, franjas nas pontas"""
    P = _Place(x, y, z0, rz)
    make('cube', P.p(0, 0, 0.006), (w / 2, d / 2, 0.006), rot=P.r(), mat=toon('prugb', border, shade=0.72, tex='fabric'), smooth=False, bevel=0.004)
    make('cube', P.p(0, 0, 0.009), (w / 2 - 0.12, d / 2 - 0.12, 0.006), rot=P.r(), mat=toon('prug', col, shade=0.68, tex='fabric'), smooth=False, bevel=0.004)
    make('cube', P.p(0, 0, 0.012), (min(w, d) * 0.22, min(w, d) * 0.22, 0.005), rot=P.r(0, 0, math.pi / 4), mat=toon('prugb', border, shade=0.72, tex='fabric'), smooth=False)
    for sy in (-1, 1):
        for k in range(int(w / 0.06)):
            make('cube', P.p(-w / 2 + 0.03 + k * 0.06, sy * (d / 2 + 0.03), 0.004), (0.008, 0.03, 0.003), rot=P.r(), mat=toon('prugb', border, shade=0.72), smooth=False)

def window(x, y, zc, rz=0.0, w=1.1, h=1.2, night=True, curtain='#c44a3a'):
    """janela na parede (frente para -y local): batente, vidro com caixilho em cruz, peitoril, varao e
    cortinas franzidas (pregas) presas dos dois lados"""
    P = _Place(x, y, zc, rz); fr = WOODM()
    gl = toon('pwinn', '#1d2f5c', flat=True) if night else toon('pwind', '#9cd0ee', shade=0.85, spec=True)
    make('cube', P.p(0, 0, 0), (w / 2 + 0.07, 0.05, h / 2 + 0.07), rot=P.r(), mat=fr, ol=0.01, smooth=False, bevel=0.012)
    make('cube', P.p(0, -0.03, 0), (w / 2, 0.03, h / 2), rot=P.r(), mat=gl, smooth=False)
    make('cube', P.p(0, -0.06, 0), (0.022, 0.02, h / 2), rot=P.r(), mat=fr, smooth=False, bevel=0.004)
    make('cube', P.p(0, -0.06, 0), (w / 2, 0.02, 0.022), rot=P.r(), mat=fr, smooth=False, bevel=0.004)
    make('cube', P.p(0, -0.1, -h / 2 - 0.08), (w / 2 + 0.14, 0.1, 0.03), rot=P.r(), mat=fr, ol=0.006, smooth=False, bevel=0.01)
    if night: make('sphere', P.p(w * 0.22, -0.035, h * 0.22), (0.09, 0.01, 0.09), mat=toon('pmoon', '#f6f2d4', flat=True), segs=14)
    make('cylcap', P.p(0, -0.14, h / 2 + 0.16), (0.016, 0.016, w / 2 + 0.35), rot=P.r(0, math.pi / 2, 0), mat=toon('prod', '#6e4528', shade=0.6), ol=0.004, segs=8)
    cm = toon('pcurt', curtain, shade=0.66, tex='fabric')
    for sx in (-1, 1):   # cortina: 5 pregas (cilindros achatados) de cada lado
        for k in range(5):
            make('cylcap', P.p(sx * (w / 2 + 0.05 + k * 0.055), -0.15, 0.06), (0.04, 0.022, h / 2 + 0.2), rot=P.r(0, 0, 0.0), mat=cm, ol=0.004, segs=10)
        make('torus:0.3', P.p(sx * (w / 2 + 0.16), -0.15, -0.1), (0.15, 0.06, 0.04), rot=P.r(math.pi / 2, 0, 0), mat=toon('ptie', '#e8c84a', shade=0.65), segs=14)   # laco

def shelf(x, y, z, rz=0.0, w=1.2, seed=3):
    """prateleira de parede (frente -y local) com maos-francesas e livros de alturas e cores variadas, um vaso"""
    P = _Place(x, y, z, rz); fm = WOODM(); fd = WOODD(); rr = random.Random(seed)
    make('cube', P.p(0, -0.13, 0), (w / 2, 0.13, 0.02), rot=P.r(), mat=fm, ol=0.008, smooth=False, bevel=0.006)
    for sx in (-1, 1): make('cube', P.p(sx * (w / 2 - 0.12), -0.06, -0.1), (0.015, 0.06, 0.09), rot=P.r(), mat=fd, smooth=False, bevel=0.004)
    cx = -w / 2 + 0.06; cols = ['#7a2f2f', '#2f4f7a', '#3e6b3a', '#c49a3a', '#5a3a6e', '#b85c38', '#264653']
    while cx < w * 0.2:
        bw = rr.uniform(0.025, 0.045); bh = rr.uniform(0.16, 0.24)
        make('cube', P.p(cx + bw, -0.13, 0.02 + bh / 2), (bw, rr.uniform(0.07, 0.09), bh / 2), rot=P.r(0, rr.uniform(-0.06, 0.06), 0), mat=toon('pbk%d' % rr.randrange(7), rr.choice(cols), shade=0.65), ol=0.004, smooth=False, bevel=0.004)
        cx += bw * 2 + 0.004
    lathe([(0, 0.05), (0.04, 0.07), (0.12, 0.06), (0.16, 0.035), (0.2, 0.04)], P.p(w * 0.34, -0.13, 0.02), toon('pvase', '#3a7bd5', shade=0.6, spec=True), segs=14, ol=0.005)

def picture(x, y, zc, rz=0.0, w=0.6, h=0.45):
    """quadro na parede (frente -y local): moldura dourada chanfrada e paisagem (ceu, morro, sol)"""
    P = _Place(x, y, zc, rz)
    make('cube', P.p(0, 0, 0), (w / 2 + 0.05, 0.025, h / 2 + 0.05), rot=P.r(), mat=toon('pframe', '#b8892e', shade=0.6, spec=True), ol=0.006, smooth=False, bevel=0.015)
    make('cube', P.p(0, -0.02, h * 0.12), (w / 2, 0.01, h * 0.38), rot=P.r(), mat=toon('psky', '#8cc7e8', flat=True), smooth=False)
    make('cube', P.p(0, -0.021, -h * 0.3), (w / 2, 0.01, h * 0.2), rot=P.r(), mat=toon('pfield', '#5aa83c', flat=True), smooth=False)
    make('sphere', P.p(-w * 0.18, -0.03, -h * 0.08), (w * 0.3, 0.008, h * 0.22), mat=toon('phill', '#3f8a2c', flat=True), segs=16)
    make('sphere', P.p(w * 0.26, -0.03, h * 0.28), (0.04, 0.006, 0.04), mat=toon('psun', '#ffd23a', flat=True), segs=12)

def chest(x, y, z0=0.0, rz=0.0, w=1.0, d=0.5, h=0.45):
    """bau de madeira com tampa abaulada, cintas de ferro e fechadura"""
    P = _Place(x, y, z0, rz); fm = WOODM(); im = toon('pchir', '#3d4048', shade=0.5, spec=True, tex='metal')
    make('cube', P.p(0, 0, h / 2), (w / 2, d / 2, h / 2), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.015)
    make('cylcap', P.p(0, 0, h), (d / 2, d * 0.22, w / 2), rot=P.r(0, math.pi / 2, 0), mat=fm, ol=0.01, segs=18, cut=lambda c: c.y > 0.02)
    for sx in (-0.32, 0.32):
        make('cube', P.p(sx * w, 0, h / 2), (0.03, d / 2 + 0.006, h / 2 + 0.004), rot=P.r(), mat=im, smooth=False, bevel=0.004)
    make('cube', P.p(0, -d / 2 - 0.01, h - 0.05), (0.05, 0.012, 0.07), rot=P.r(), mat=toon('plock', '#c9a24a', shade=0.6, spec=True), ol=0.004, smooth=False, bevel=0.006)

# ======================================================================== OFICINA (ferramentas do ferreiro)
def tongs(x, y, z, rz=0.0, ry=0.0, L=0.7):
    """tenaz: dois bracos longos cruzados no pino, mandibulas curvas na ponta"""
    P = _Place(x, y, z, rz); im = toon('ptool', '#2f3238', shade=0.5, spec=True, tex='metal')
    for s in (-1, 1):
        make('cube', P.p(s * 0.02, 0, 0), (0.012, 0.01, L / 2), rot=P.r(0, s * 0.05 + ry, 0), mat=im, ol=0.004, smooth=False, bevel=0.003)
        make('cube', P.p(s * 0.03, 0, -L / 2 - 0.04), (0.012, 0.012, 0.05), rot=P.r(0, -s * 0.5, 0), mat=im, ol=0.004, smooth=False, bevel=0.003)
    make('cylcap', P.p(0, -0.01, -L / 2 + 0.06), (0.018, 0.018, 0.012), rot=P.r(math.pi / 2, 0, 0), mat=im, segs=10)

def hammer(x, y, z, rz=0.0, s=1.0, down=True):
    """martelo pendurado (cabo de madeira torneado + cabeca chanfrada com pena)"""
    P = _Place(x, y, z, rz); im = toon('ptool', '#2f3238', shade=0.5, spec=True, tex='metal')
    lathe([(0, 0.016 * s), (0.05, 0.02 * s), (0.3 * s, 0.014 * s), (0.36 * s, 0.017 * s)], P.p(0, 0, -0.36 * s if down else 0), WOODM(), segs=10, ol=0.004)
    make('cube', P.p(0, 0, (-0.38 if down else 0.38) * s), (0.06 * s, 0.025 * s, 0.03 * s), rot=P.r(), mat=im, ol=0.005, smooth=False, bevel=0.008 * s)

def tool_rack(x, y, z, rz=0.0, w=1.6):
    """painel de ferramentas na parede (frente -y local): tabua com pregos, tenazes, martelos, grosa, ferraduras"""
    P = _Place(x, y, z, rz); fm = WOODD(); im = toon('ptool', '#2f3238', shade=0.5, spec=True, tex='metal')
    make('cube', P.p(0, 0, 0), (w / 2, 0.025, 0.45), rot=P.r(), mat=fm, ol=0.01, smooth=False, bevel=0.01)
    make('cube', P.p(0, -0.03, 0.3), (w / 2 - 0.05, 0.015, 0.02), rot=P.r(), mat=WOODM(), smooth=False)
    xs = [-w / 2 + 0.15 + k * (w - 0.3) / 6 for k in range(7)]
    tongs(*P.p(xs[0], -0.06, 0.0), rz=P.rz, L=0.62); tongs(*P.p(xs[1], -0.06, -0.02), rz=P.rz, L=0.55, ry=0.08)
    hammer(*P.p(xs[2], -0.06, 0.3), rz=P.rz, s=1.0); hammer(*P.p(xs[3], -0.06, 0.3), rz=P.rz, s=0.8)
    make('cube', P.p(xs[4], -0.06, -0.02), (0.018, 0.008, 0.28), rot=P.r(), mat=im, ol=0.004, smooth=False, bevel=0.003)   # grosa
    lathe([(0, 0.015), (0.12, 0.018)], P.p(xs[4], -0.06, 0.26), WOODM(), segs=8, ol=0.003)
    for k, xx in enumerate(xs[5:]):   # ferraduras
        make('torus:0.25', P.p(xx, -0.05, 0.05), (0.07, 0.07, 0.03), rot=P.r(math.pi / 2, 0, 0), mat=im, ol=0.004, segs=18, cut=lambda c: c.z < -0.05)

def barrel(x, y, z0=0.0, r=0.3, h=0.7, water=True):
    """barril de tempera: aduelas abauladas, 3 aros de ferro, agua escura dentro"""
    lathe([(0, r * 0.88), (h * 0.5, r), (h, r * 0.88)], (x, y, z0), toon('pbarrel', '#8a5a35', shade=0.6, tex='wood'), segs=18, ol=0.01)
    for zz in (0.12, 0.5, 0.88):
        rr = r * (0.88 + 0.12 * (1 - abs(zz - 0.5) * 2)) + 0.006
        make('torus:0.12', (x, y, z0 + h * zz), (rr, rr, 0.18), mat=toon('phoop', '#3d4048', shade=0.5, spec=True), segs=20)
    if water: make('cylcap', (x, y, z0 + h - 0.06), (r * 0.84, r * 0.84, 0.01), mat=toon('pwater', '#2a4a5c', shade=0.85, spec=True), segs=18)

def bellows(x, y, z, rz=0.0):
    """fole de couro: duas tabuas em gota, sanfona de couro, bico de ferro"""
    P = _Place(x, y, z, rz)
    for dz, rx in ((0.08, 0.1), (-0.08, -0.1)):
        make('cylcap', P.p(0, 0, dz), (0.32, 0.22, 0.015), rot=P.r(rx, 0, 0), mat=WOODM(), ol=0.006, segs=16)
    make('cylcap', P.p(0, 0, 0), (0.3, 0.2, 0.07), mat=toon('pleather', '#6b3a22', shade=0.6, tex='fabric'), ol=0.006, segs=16)
    make('cone', P.p(0.4, 0, 0), (0.04, 0.04, 0.14), rot=P.r(0, math.pi / 2, 0), mat=toon('ptool', '#2f3238', shade=0.5, spec=True, tex='metal'), segs=10)
    make('cylcap', P.p(-0.42, 0, 0), (0.025, 0.025, 0.14), rot=P.r(0, math.pi / 2, 0), mat=WOODD(), segs=8)

# ======================================================================== ESTADIO / CENARIO ABERTO
def starting_block(x, y, z0=0.0):
    """bloco de partida de atletismo: trilho de metal, dois pedais inclinados com borracha"""
    m = toon('psb', '#9aa3ad', shade=0.55, spec=True, tex='metal'); r = toon('psbr', '#1f2328', shade=0.7)
    make('cube', (x, y, z0 + 0.02), (0.35, 0.04, 0.02), mat=m, ol=0.005, smooth=False, bevel=0.005)
    for dx, dy in ((-0.15, 0.1), (0.1, -0.1)):
        make('cube', (x + dx, y + dy, z0 + 0.09), (0.03, 0.08, 0.08), rot=(0, -0.7, 0), mat=m, ol=0.005, smooth=False, bevel=0.006)
        make('cube', (x + dx - 0.02, y + dy, z0 + 0.1), (0.008, 0.07, 0.07), rot=(0, -0.7, 0), mat=r, smooth=False)

def ad_board(x, y, z0, w, h, col, txt, txtcol='#ffffff', rz=0.0):
    """placa de publicidade da beira do campo: chapa chanfrada, faixa, texto, pezinhos"""
    from motor3d import text3d
    P = _Place(x, y, z0, rz)
    make('cube', P.p(0, 0, h / 2), (w / 2, 0.06, h / 2), rot=P.r(), mat=toon('pad_' + col, col, shade=0.72), ol=0.012, smooth=False, bevel=0.02)
    make('cube', P.p(0, -0.065, 0.06), (w / 2 - 0.02, 0.006, 0.035), rot=P.r(), mat=toon('padst', '#ffffff', shade=0.8), smooth=False)
    if txt: text3d(txt, P.p(0, -0.075, h * 0.56), h * 0.42, txtcol, rot=(math.pi / 2, 0, P.rz))
    for sx in (-1, 1): make('cube', P.p(sx * (w / 2 - 0.2), 0.12, h * 0.3), (0.025, 0.1, h * 0.3), rot=P.r(-0.4, 0, 0), mat=toon('padleg', '#555a63', shade=0.6), smooth=False)

def tree(x, y, z0=0.0, h=6.0, seed=1, col='#4f9a35'):
    """arvore: tronco torneado com raizes, copa em 5-7 bolas de tons diferentes"""
    rr = random.Random(seed)
    lathe([(0, h * 0.07), (0.15, h * 0.05), (h * 0.45, h * 0.035), (h * 0.6, h * 0.025)], (x, y, z0), toon('ptrunk', '#6b4a2e', shade=0.6, tex='wood'), segs=10, ol=0.02)
    tones = [col, '#5aa83c', '#3f8a2c', '#6bb84a']
    for k in range(rr.randint(5, 7)):
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0, h * 0.18); s = rr.uniform(h * 0.17, h * 0.26)
        make('sphere', (x + math.cos(a) * d, y + math.sin(a) * d, z0 + h * rr.uniform(0.62, 0.85)), (s, s, s * 0.9), mat=toon('pleaf%d' % (k % 4), tones[k % 4], shade=0.62, tex='grass'), ol=0.03, segs=12)

def flag(x, y, z0, h=5.0, col='#c0392b', col2='#ffffff', nf=0, seed=0):
    """mastro com bandeira de duas faixas que balanca (rotacao com chaves) -- devolve a bandeira"""
    lathe([(0, 0.06), (0.1, 0.05), (h, 0.035), (h + 0.05, 0.06), (h + 0.1, 0.0)], (x, y, z0), toon('ppole', '#c9ced6', shade=0.55, spec=True), segs=10, ol=0.01)
    piv = M.empty('flag%d' % seed, (x, y, z0 + h - 0.5))
    make('cube', (x + 0.7, y, z0 + h - 0.32), (0.7, 0.012, 0.22), mat=toon('pflag', col, shade=0.7, tex='fabric'), ol=0.008, parent=piv, smooth=False)
    make('cube', (x + 0.7, y, z0 + h - 0.68), (0.7, 0.012, 0.14), mat=toon('pflag2', col2, shade=0.7, tex='fabric'), ol=0.008, parent=piv, smooth=False)
    if nf:
        rr = random.Random(seed); ph = rr.uniform(0, 6)
        M.key(piv, 'rotation_euler', 2, [(f, 0.35 * math.sin(f * 0.12 + ph) + 0.12 * math.sin(f * 0.37 + ph)) for f in range(0, nf + 1, 6)])
    return piv

def light_tower(x, y, h=24.0, face=1):
    """torre de iluminacao: mastro de trelica (4 pernas + travessas), plataforma e grade 5x3 de refletores acesos"""
    m = toon('ptower', '#7d828c', shade=0.6, spec=True, tex='metal')
    for sx in (-1, 1):
        for sy in (-1, 1): make('cylcap', (x + sx * 0.5, y + sy * 0.5, h / 2), (0.08, 0.08, h / 2), mat=m, segs=8, ol=0.01)
    for k in range(1, int(h / 3)):
        for sx in (-1, 1):
            make('cube', (x + sx * 0.5, y, k * 3), (0.04, 0.5, 0.04), mat=m, smooth=False)
            make('cube', (x, y + sx * 0.5, k * 3), (0.5, 0.04, 0.04), mat=m, smooth=False)
    make('cube', (x, y, h + 0.1), (2.6, 0.8, 0.1), mat=m, ol=0.02, smooth=False, bevel=0.03)
    make('cube', (x, y + 0.15 * face, h + 1.5), (2.5, 0.12, 1.3), rot=(0.25 * face, 0, 0), mat=toon('ptframe', '#3a3f47', shade=0.6), ol=0.03, smooth=False, bevel=0.03)
    for i in range(5):
        for j in range(3):
            make('cylcap', (x - 2.0 + i, y - 0.05 * face, h + 0.7 + j * 0.8), (0.34, 0.34, 0.06), rot=(math.pi / 2 + 0.25 * face, 0, 0), mat=toon('plamp', '#fff6d8', flat=True, emit=1.6), segs=12)

def scoreboard(x, y, z, w=16, h=8, face=-1):
    """placar: moldura grossa chanfrada, painel escuro, faixa de luzes, duas pernas de trelica"""
    m = toon('ptower', '#7d828c', shade=0.6, spec=True, tex='metal')
    make('cube', (x, y, z), (w / 2 + 0.5, 0.5, h / 2 + 0.5), mat=toon('psbfr', '#2c5fa8', shade=0.7), ol=0.08, smooth=False, bevel=0.1)
    make('cube', (x, y + 0.25 * face, z), (w / 2, 0.3, h / 2), mat=toon('board', '#1f2733', shade=0.8), smooth=False)
    for k in range(int(w)):
        make('sphere', (x - w / 2 + 0.5 + k, y + 0.56 * face, z + h / 2 + 0.2), (0.14, 0.05, 0.14), mat=toon('pbulb%d' % (k % 2), ['#ffd23a', '#ff6a3a'][k % 2], flat=True, emit=1.5), segs=8)
    for sx in (-1, 1):
        for sy in (-1, 1): make('cylcap', (x + sx * w * 0.3 + sy * 0.6, y, (z - h / 2) / 2), (0.15, 0.15, (z - h / 2) / 2), mat=m, segs=8)

def tower_block(x, y, w, d, h, col, face=-1, seed=0, axis='x'):
    """predio de apartamentos de fundo: corpo rebocado, base escura, grade de janelas com moldura na fachada
    virada para o estadio (face -1 = -x), cornija, caixa d'agua e antena no teto"""
    rr = random.Random(seed); wm = toon('ptb_' + col, col, shade=0.7, tex='plaster'); fr = toon('ptbfr', '#f4efe6', shade=0.75)
    make('cube', (x, y, h / 2), (w / 2, d / 2, h / 2), mat=wm, ol=0.05, smooth=False, bevel=0.05)
    make('cube', (x, y, 1.6), (w / 2 + 0.05, d / 2 + 0.05, 1.6), mat=toon('ptbbase', '#5d5a57', shade=0.65, tex='stone'), smooth=False, bevel=0.03)
    make('cube', (x, y, h + 0.2), (w / 2 + 0.2, d / 2 + 0.2, 0.2), mat=fr, ol=0.02, smooth=False, bevel=0.04)
    fx = x + face * (w / 2 + 0.03); nfl = int((h - 4.0) / 3.0); ncol = max(2, int(d / 2.6))
    for i in range(nfl):
        for k in range(ncol):
            yy = y - d / 2 + d * (k + 0.5) / ncol; zz = 4.6 + i * 3.0
            lit = rr.random() < 0.25
            make('cube', (fx, yy, zz), (0.06, 0.55, 0.75), mat=fr, smooth=False)
            make('cube', (fx + face * 0.03, yy, zz), (0.04, 0.45, 0.65), mat=toon('ptbwl', '#ffe39a', flat=True) if lit else toon('ptbgl', '#8fb6cf', shade=0.85, spec=True), smooth=False)
    lathe([(0, 0.9), (1.4, 0.9), (1.6, 0.0)], (x + rr.uniform(-w / 4, w / 4), y + rr.uniform(-d / 4, d / 4), h + 0.4), toon('ptank', '#8a8f99', shade=0.6, tex='metal'), segs=12, ol=0.02)
    make('cylcap', (x, y + d * 0.3, h + 2.5), (0.04, 0.04, 2.1), mat=toon('pant', '#3a3f47', shade=0.6), segs=6)

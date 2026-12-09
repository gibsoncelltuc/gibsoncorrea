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

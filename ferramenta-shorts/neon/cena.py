# Cena 3D (Blender 4.0, Eevee) do short "ATE ONDE VOCE VAI?" - boneco neon, obstaculos e cenario procedurais.
# Uso: blender -b -P cena.py -- <saida.blend> <saida.json>
import bpy, math, json, sys, random
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; OUT_BLEND, OUT_JSON = A[0], A[1]
FPS = 24; DUR = 46.0; NF = int(DUR * FPS)
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.engine = 'BLENDER_EEVEE'; S.render.fps = FPS; S.frame_start = 1; S.frame_end = NF
S.render.resolution_x, S.render.resolution_y = 1080, 1920
E = S.eevee; E.use_bloom = True; E.bloom_intensity = 0.06; E.bloom_radius = 5.5; E.bloom_threshold = 0.9
E.use_ssr = True; E.ssr_quality = 0.5; E.use_gtao = True; E.taa_render_samples = 10; E.use_soft_shadows = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
sm = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
lerp = lambda a, b, u: a + (b - a) * u

def mat(nome, cor, em=0.0, rough=0.5, metal=0.0, ecor=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Emission Color'].default_value = (*(ecor or cor), 1); b.inputs['Emission Strength'].default_value = em
    return m
def obj_add(o, m):
    o.data.materials.append(m); return o

# ---------------- mundo: ceu estrelado, horizonte quente, chao espelhado, montanhas ----------------
W = bpy.data.worlds.new('ceu'); S.world = W; W.use_nodes = True; nt = W.node_tree; N = nt.nodes; L = nt.links
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sep.inputs[0])
ramp = N.new('ShaderNodeValToRGB'); L.new(sep.outputs['Z'], ramp.inputs[0])
cr = ramp.color_ramp; cr.elements[0].position = 0.0; cr.elements[0].color = (0.35, 0.12, 0.05, 1); cr.elements[1].position = 0.22; cr.elements[1].color = (0.004, 0.006, 0.02, 1)
e2 = cr.elements.new(0.06); e2.color = (0.09, 0.035, 0.03, 1)
vor = N.new('ShaderNodeTexVoronoi'); vor.inputs['Scale'].default_value = 260; L.new(tc.outputs['Generated'], vor.inputs['Vector'])
st = N.new('ShaderNodeMapRange'); L.new(vor.outputs['Distance'], st.inputs[0]); st.inputs[1].default_value = 0.0; st.inputs[2].default_value = 0.06; st.inputs[3].default_value = 2.5; st.inputs[4].default_value = 0.0
mz = N.new('ShaderNodeMath'); mz.operation = 'GREATER_THAN'; L.new(sep.outputs['Z'], mz.inputs[0]); mz.inputs[1].default_value = 0.08
mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; L.new(st.outputs[0], mm.inputs[0]); L.new(mz.outputs[0], mm.inputs[1])
add = N.new('ShaderNodeMix'); add.data_type = 'RGBA'; add.blend_type = 'ADD'; add.inputs['Factor'].default_value = 1
L.new(ramp.outputs['Color'], add.inputs[6]); L.new(mm.outputs[0], add.inputs[7])
L.new(add.outputs[2], N['Background'].inputs['Color']); N['Background'].inputs['Strength'].default_value = 1.0

M_CHAO = mat('chao', (0.012, 0.012, 0.016), rough=0.08, metal=0.3)
PIT_X0, PIT_X1 = 62.0, 64.0     # vala do FRACASSO
for (x0, x1) in ((-60, PIT_X0), (PIT_X1, 260)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=((x0 + x1) / 2, 0, 0)); o = bpy.context.object; o.scale = (x1 - x0, 120, 1); obj_add(o, M_CHAO)
# tampa da vala (cai em pedacos)
TAMPA = []
for k in range(4):
    for j in range(3):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(PIT_X0 + 0.25 + k * 0.5, -1.5 + j * 1.0, -0.05)); o = bpy.context.object; o.scale = (0.49, 0.99, 0.1); obj_add(o, M_CHAO); TAMPA.append(o)
bpy.ops.mesh.primitive_plane_add(size=1, location=((PIT_X0 + PIT_X1) / 2, 30.5, -0.05)); o = bpy.context.object; o.scale = (2, 59, 1); obj_add(o, M_CHAO)
bpy.ops.mesh.primitive_plane_add(size=1, location=((PIT_X0 + PIT_X1) / 2, -30, -0.05)); o = bpy.context.object; o.scale = (2, 57, 1); obj_add(o, M_CHAO)
M_MONTE = mat('monte', (0.01, 0.008, 0.012), rough=0.9)
for k in range(26):
    x = -40 + k * 11 + random.uniform(-3, 3); h = random.uniform(5, 13)
    bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=random.uniform(7, 12), depth=h, location=(x, random.uniform(45, 60), h / 2 - 0.3)); o = bpy.context.object
    o.rotation_euler.z = random.uniform(0, 1); obj_add(o, M_MONTE)
M_FAIXA = mat('faixa', (0.6, 0.25, 0.08), em=0.6, rough=0.4)      # linhas finas da pista (dao sensacao de velocidade)
FAIXAS = []
for k in range(110):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-20 + k * 2.6, -1.35, 0.005)); o = bpy.context.object; o.scale = (1.1, 0.04, 0.01); obj_add(o, M_FAIXA); FAIXAS.append(o)

# ---------------- boneco (hierarquia de juntas) ----------------
def boneco(nome, m, escala=1.0):
    J = {}
    def junta(n, pai, loc):
        e = bpy.data.objects.new(f'{nome}_{n}', None); S.collection.objects.link(e); e.parent = pai; e.location = loc; e.rotation_mode = 'XYZ'; J[n] = e; return e
    def osso(j, comp, r=0.055, cima=False):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=comp, vertices=14, location=(0, 0, comp / 2 if cima else -comp / 2)); c = bpy.context.object; c.parent = j; obj_add(c, m)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * 1.02, segments=14, ring_count=8, location=(0, 0, comp if cima else -comp)); s = bpy.context.object; s.parent = j; obj_add(s, m)
    raiz = junta('raiz', None, (0, 0, 0.92)); raiz.scale = (escala,) * 3
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, segments=14, ring_count=8); p = bpy.context.object; p.parent = raiz; obj_add(p, m)
    tr = junta('tronco', raiz, (0, 0, 0)); osso(tr, 0.56, 0.06, cima=True)
    pe = junta('pescoco', tr, (0, 0, 0.56)); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, segments=24, ring_count=14, location=(0, 0, 0.24)); h = bpy.context.object; h.parent = pe; obj_add(h, m); J['cabeca_obj'] = h
    for lado, y in (('E', 0.06), ('D', -0.06)):
        o_ = junta('ombro' + lado, tr, (0, y, 0.5)); osso(o_, 0.31)
        c_ = junta('cotovelo' + lado, o_, (0, 0, -0.31)); osso(c_, 0.29)
        q_ = junta('quadril' + lado, raiz, (0, y * 1.3, 0)); osso(q_, 0.45, 0.06)
        j_ = junta('joelho' + lado, q_, (0, 0, -0.45)); osso(j_, 0.43, 0.06)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0.06, 0, -0.45)); f_ = bpy.context.object; f_.scale = (0.2, 0.08, 0.06); f_.parent = j_; obj_add(f_, m)
    return J

M_HEROI = mat('heroi', (1, 1, 1), em=5.0, rough=0.3)
H = boneco('heroi', M_HEROI)

# ---------------- poses ----------------
def P(**k):
    b = dict(tr=0.0, pe=0.0, oE=0.0, oD=0.0, cE=0.0, cD=0.0, qE=0.0, qD=0.0, jE=0.0, jD=0.0, z=0.92, rot=0.0, yaw=0.0); b.update(k); return b
def corrida(t, f=1.6, amp=0.75, incl=0.28):
    p = 2 * math.pi * f * t; s = math.sin(p)
    return P(tr=incl, oE=-0.75 * s * amp / 0.75 + 0.1, oD=0.75 * s * amp / 0.75 + 0.1, cE=-1.4, cD=-1.4, qE=amp * s, qD=-amp * s,
             jE=0.25 + 0.9 * max(0, math.sin(p + 1.6)), jD=0.25 + 0.9 * max(0, math.sin(p + 1.6 + math.pi)), z=0.9 + 0.05 * abs(math.cos(p)))
def arrasta(t):
    p = 2 * math.pi * 0.55 * t; s = math.sin(p)
    return P(tr=0.55, pe=-0.25, oE=-0.5 * s - 0.2, oD=0.3, cE=-1.0, cD=-0.6, qE=0.45 * s + 0.15, qD=-0.55, jE=0.3 + 0.4 * max(0, -s), jD=0.15, z=0.84 + 0.03 * abs(s))
def parado(t, incl=0.05):
    b = 0.015 * math.sin(t * 3); return P(tr=incl + b, oE=0.08, oD=0.08, cE=-0.2, cD=-0.2, qE=0.08, qD=-0.08, jE=0.05, jD=0.05)
def firme(t): return P(tr=-0.05, pe=0.12, oE=0.05, oD=0.05, cE=-0.15, cD=-0.15, qE=0.15, qD=-0.12, jE=0.03, jD=0.03)
def puxa(t): return P(tr=-0.2, pe=0.25, oE=-0.6, oD=0.9, cE=-1.2, cD=-0.4, qE=0.55, qD=-0.9, jE=0.4, jD=0.6, z=0.86)
def guarda(t): return P(tr=-0.12, oE=0.6, oD=-0.9, cE=-1.9, cD=-1.6, qE=0.4, qD=-0.4, jE=0.35, jD=0.35, z=0.86)
def soco(t): return P(tr=0.35, oE=-0.3, oD=1.62, cE=-1.6, cD=0.0, qE=0.6, qD=-0.6, jE=0.45, jD=0.2, z=0.85)
def queda(t): w = math.sin(t * 22) * 0.4; return P(tr=-0.1, oE=2.6 + w, oD=2.4 - w, cE=-0.3, cD=-0.3, qE=0.5, qD=-0.2, jE=0.8, jD=0.6)
def no_buraco(t): b = 0.02 * math.sin(t * 2); return P(tr=0.15 + b, pe=-0.35, oE=0.3, oD=0.25, cE=-0.5, cD=-0.4, qE=0.1, qD=0.1, jE=0.2, jD=0.2)
def escala(t):
    s = math.sin(t * 7); return P(tr=0.3, pe=0.2, oE=2.7 + 0.3 * s, oD=2.7 - 0.3 * s, cE=-0.4, cD=-0.4, qE=0.9 + 0.4 * s, qD=0.9 - 0.4 * s, jE=1.4, jD=1.4)
def deitado(t): return P(rot=1.48, tr=0.0, pe=0.3, oE=2.9, oD=2.6, cE=-0.3, cD=-0.3, qE=0.05, qD=-0.05, jE=0.1, jD=0.3, z=0.2)
def rasteja(t):
    p = 2 * math.pi * 0.9 * t; s = math.sin(p)
    return P(rot=1.42, pe=0.45, oE=2.4 + 0.6 * s, oD=2.4 - 0.6 * s, cE=-0.9 - 0.5 * max(0, s), cD=-0.9 - 0.5 * max(0, -s), qE=-0.15 + 0.35 * s, qD=-0.15 - 0.35 * s, jE=0.9 + 0.4 * s, jD=0.9 - 0.4 * s, z=0.22 + 0.02 * abs(s))
def ajoelha(t): return P(tr=0.15, pe=0.3, oE=0.4, oD=0.3, cE=-0.5, cD=-0.5, qE=1.4, qD=-0.1, jE=1.5, jD=1.75, z=0.55)
def vitoria(t):
    b = 0.08 * math.sin(t * 6); return P(tr=-0.12, pe=0.3, oE=2.75 + b, oD=2.75 - b, cE=-0.1, cD=-0.1, qE=0.12, qD=-0.12, jE=0.02, jD=0.02, z=0.93 + 0.02 * math.sin(t * 6))

# linha do tempo do heroi: (inicio, fim, pose, velocidade m/s)
T_BOLA, T_QUEBRA = 1.6, 6.1
T_MURO, T_SOCO = 8.2, 14.2
T_SOMBRAS, T_SUMIR = 16.0, 22.6
T_VALA, T_SAI = 24.4, 30.0
T_NUVEM, T_RAIO, T_ARCO, T_PASSA = 32.2, 34.0, 35.0, 41.2
ACT = [(0.0, 1.9, corrida, 3.2), (1.9, 5.0, arrasta, 0.55), (5.0, 5.8, firme, 0.0), (5.8, 6.25, puxa, 0.0), (6.25, 8.9, corrida, 3.2),
       (8.9, 9.4, parado, 0.0), (9.4, 12.6, parado, 0.0), (12.6, 13.6, firme, 0.0), (13.6, 14.15, guarda, 0.0), (14.15, 14.9, soco, 0.6), (14.9, 16.4, corrida, 3.0),
       (16.4, 21.2, lambda t: corrida(t, 1.1, 0.5, 0.18), 1.35), (21.2, 22.4, firme, 0.0), (22.4, 24.45, corrida, 3.1),
       (24.45, 25.4, queda, 0.6), (25.4, 28.6, no_buraco, 0.0), (28.6, 30.0, escala, 0.75), (30.0, 32.3, corrida, 3.1),
       (32.3, 34.05, lambda t: corrida(t, 1.1, 0.45, 0.1), 1.1), (34.05, 35.3, deitado, 0.0), (35.3, 41.0, rasteja, 0.55),
       (41.0, 42.1, ajoelha, 1.1), (42.1, 46.1, vitoria, 0.0)]
def pose_em(t):
    for i, (a, b, fn, v) in enumerate(ACT):
        if a <= t < b:
            p = fn(t)
            if i > 0 and t - a < 0.22:
                q = ACT[i - 1][2](t); u = sm((t - a) / 0.22); p = {k: lerp(q[k], p[k], u) for k in p}
            return p
    return ACT[-1][2](t)
def vel(t):
    for a, b, fn, v in ACT:
        if a <= t < b: return v
    return 0
XS = [0.0]; dt = 1 / FPS
for f in range(1, NF + 2): XS.append(XS[-1] + vel((f - 1) * dt) * dt)
heroi_x = lambda f: XS[max(0, min(f, len(XS) - 1))]
def z_extra(t):   # queda na vala e saida
    if T_VALA + 0.05 <= t < T_VALA + 1.0: u = (t - T_VALA - 0.05) / 0.95; return -1.25 * sm(min(1, u * 1.3))
    if T_VALA + 1.0 <= t < 28.6: return -1.25
    if 28.6 <= t < 30.0: return lerp(-1.25, 0, sm((t - 28.6) / 1.4))
    return 0
X_VALA = None
for f in range(NF):
    if f * dt >= T_VALA: X_VALA = heroi_x(f); break
PIT_SHIFT = X_VALA + 0.6 - (PIT_X0 + PIT_X1) / 2   # move a vala para debaixo do heroi

def aplica(J, p, x, y=0.0, f=1, z_add=0.0):
    r = J['raiz']; r.location = (x, y, p['z'] + z_add); r.rotation_euler = (0, p['rot'], p['yaw'])
    J['tronco'].rotation_euler.y = p['tr']; J['pescoco'].rotation_euler.y = p['pe']
    for lado in 'ED':
        J['ombro' + lado].rotation_euler.y = -p['o' + lado]; J['cotovelo' + lado].rotation_euler.y = p['c' + lado]
        J['quadril' + lado].rotation_euler.y = -p['q' + lado]; J['joelho' + lado].rotation_euler.y = p['j' + lado]
    for n, e in J.items():
        if n == 'cabeca_obj': continue
        e.keyframe_insert('rotation_euler', frame=f)
        if n == 'raiz': e.keyframe_insert('location', frame=f)

for f in range(1, NF + 1):
    t = (f - 1) * dt; aplica(H, pose_em(t), heroi_x(f - 1), 0.0, f, z_extra(t))

# brilho: heroi fica dourado ao passar pelo arco
bsdf = M_HEROI.node_tree.nodes['Principled BSDF']
for t, cor, em in ((0, (1, 1, 1), 5), (33.9, (1, 1, 1), 5), (34.05, (1, 0.25, 0.15), 10), (34.6, (1, 0.55, 0.45), 5), (35.4, (1, 1, 1), 4.0), (41.1, (1, 1, 1), 5), (41.5, (1, 0.72, 0.18), 14), (46, (1, 0.72, 0.18), 12)):
    bsdf.inputs['Emission Color'].default_value = (*cor, 1); bsdf.inputs['Emission Strength'].default_value = em; bsdf.inputs['Base Color'].default_value = (*cor, 1)
    for nm in ('Emission Color', 'Emission Strength', 'Base Color'): bsdf.inputs[nm].keyframe_insert('default_value', frame=int(t * FPS) + 1)
LUZ_H = bpy.data.lights.new('luzh', 'POINT'); LUZ_H.energy = 120; LUZ_H.color = (1, 1, 1); LUZ_H.shadow_soft_size = 0.5; LUZ_H.specular_factor = 0.0
lh = bpy.data.objects.new('luzh', LUZ_H); S.collection.objects.link(lh); lh.parent = H['tronco']; lh.location = (0.3, 0, 0.4)
for t, c in ((0, (1, 1, 1)), (41.1, (1, 1, 1)), (41.5, (1, 0.72, 0.2))):
    LUZ_H.color = c; LUZ_H.keyframe_insert('color', frame=int(t * FPS) + 1)

def esconde(o, f_on, f_off):
    for ff, v in ((1, True), (f_on - 1, True), (f_on, False), (f_off, False), (f_off + 1, True)):
        if ff < 1: continue
        o.hide_render = v; o.keyframe_insert('hide_render', frame=ff); o.hide_viewport = v; o.keyframe_insert('hide_viewport', frame=ff)
def kf_loc(o, f): o.keyframe_insert('location', frame=f)
def estilhaco(m, centro, n, t0, vmax, tam=0.12, vida=1.6, cima=3.0, frente=1.5):
    for k in range(n):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=tam * random.uniform(0.5, 1.2)); o = bpy.context.object; obj_add(o, m)
        v = Vector((random.uniform(-0.6, 1) * vmax + frente, random.uniform(-1, 1) * vmax, random.uniform(0.2, 1) * cima)); w = Vector([random.uniform(-9, 9) for _ in range(3)])
        f0 = int(t0 * FPS) + 1; f1 = f0 + int(vida * FPS); esconde(o, f0, f1)
        for f in range(f0, f1 + 1, 2):
            u = (f - f0) / FPS; p = Vector(centro) + v * u + Vector((0, 0, -4.9 * u * u)); p.z = max(p.z, tam * 0.5) if p.x < PIT_X0 + PIT_SHIFT or p.x > PIT_X1 + PIT_SHIFT else p.z
            o.location = p; o.rotation_euler = w * u; o.scale = (max(0.01, 1 - max(0, u - vida * 0.6) / (vida * 0.4)),) * 3
            kf_loc(o, f); o.keyframe_insert('rotation_euler', frame=f); o.keyframe_insert('scale', frame=f)

# ---------------- 1) CANSACO: bola de ferro com corrente ----------------
M_FERRO = mat('ferro', (0.05, 0.05, 0.06), rough=0.35, metal=0.9)
M_FERRO_V = mat('ferro_v', (0.25, 0.02, 0.02), em=2.5, ecor=(1, 0.08, 0.05))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42, segments=32, ring_count=16); BOLA = bpy.context.object; obj_add(BOLA, M_FERRO)
bpy.ops.mesh.primitive_torus_add(major_radius=0.43, minor_radius=0.03); an = bpy.context.object; an.parent = BOLA; obj_add(an, M_FERRO_V)
bpy.ops.mesh.primitive_torus_add(major_radius=0.43, minor_radius=0.03, rotation=(1.57, 0, 0)); an = bpy.context.object; an.parent = BOLA; obj_add(an, M_FERRO_V)
ELOS = []
for k in range(9):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.018, rotation=(0, 0, 0)); o = bpy.context.object; o.rotation_mode = 'XYZ'; obj_add(o, M_FERRO); ELOS.append(o)
f_b0, f_b1 = int(T_BOLA * FPS) + 1, int(T_QUEBRA * FPS) + 1
esconde(BOLA, f_b0, f_b1)
for o in ELOS: esconde(o, f_b0 + 10, f_b1)

# ---------------- 2) MEDO: muro de tijolos ----------------
M_TIJ = mat('tijolo', (0.05, 0.035, 0.035), em=0.06, rough=0.7, ecor=(0.8, 0.05, 0.03))
X_MURO = None
for f in range(NF):
    if f * dt >= 8.95: X_MURO = heroi_x(f) + 1.15; break
TIJ = []
for r in range(11):
    for c in range(7):
        y = -1.95 + c * 0.6 + (0.3 if r % 2 else 0); bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = (0.4, 0.58, 0.27); obj_add(o, M_TIJ); TIJ.append((o, y, 0.14 + r * 0.28))
f_m0, f_m1, f_soco = int(T_MURO * FPS) + 1, int((T_MURO + 1.0) * FPS) + 1, int(T_SOCO * FPS) + 1
for o, y, z in TIJ:
    esconde(o, f_m0, f_soco + int(1.8 * FPS))
    d = random.uniform(0, 0.12)
    for f in range(f_m0, f_soco + 1, 2):
        u = sm(((f - f_m0) / FPS - d) / 0.8); o.location = (X_MURO, y, z - 3.3 * (1 - u)); kf_loc(o, f)
    v = Vector((random.uniform(3, 9) * (1.2 - abs(y) / 3), y * random.uniform(1.5, 3), random.uniform(0.5, 4) + (1.6 - abs(z - 1.4)) * 2)); w = Vector([random.uniform(-10, 10) for _ in range(3)])
    for f in range(f_soco + 1, f_soco + int(1.8 * FPS) + 1, 2):
        u = (f - f_soco) / FPS; p = Vector((X_MURO, y, z)) + v * u + Vector((0, 0, -9.8 * u * u * 0.5)); p.z = max(p.z, 0.14)
        o.location = p; o.rotation_euler = w * u * (1 if p.z > 0.15 else 0.3); kf_loc(o, f); o.keyframe_insert('rotation_euler', frame=f)
OLHOS = []
for y in (-0.45, 0.45):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13); o = bpy.context.object; o.scale = (0.3, 1.4, 0.5); obj_add(o, mat('olho', (1, 0, 0), em=25, ecor=(1, 0.05, 0.02))); OLHOS.append((o, y))
for o, y in OLHOS:
    esconde(o, f_m1, f_soco - 1)
    o.location = (X_MURO - 0.22, y, 2.3); kf_loc(o, f_m1)

# ---------------- 3) COMPARACAO: sombras cinzas na esteira ----------------
M_SOMBRA = mat('sombra', (0.18, 0.18, 0.2), em=0.4, rough=0.6, ecor=(0.6, 0.6, 0.65))
SOMB = [boneco(f's{k}', M_SOMBRA, 0.97 + 0.05 * k) for k in range(3)]
M_ESTEIRA = mat('esteira', (0.03, 0.03, 0.04), em=0.0, rough=0.3, metal=0.5)
M_ESTEIRA_L = mat('esteira_l', (0.5, 0.5, 0.55), em=1.2)
f_s0, f_s1 = int(T_SOMBRAS * FPS) + 1, int(T_SUMIR * FPS) + 1
x16 = heroi_x(f_s0)
bpy.ops.mesh.primitive_cube_add(size=1, location=(x16 + 6, 1.9, 0.06)); EST = bpy.context.object; EST.scale = (34, 1.4, 0.12); obj_add(EST, M_ESTEIRA)
for yy in (1.2, 2.6):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x16 + 6, yy, 0.13)); o = bpy.context.object; o.scale = (34, 0.04, 0.03); obj_add(o, M_ESTEIRA_L)
for k, J in enumerate(SOMB):
    def pose_s(t, k=k):
        b = math.sin(t * 13 + k) * 0.12   # rindo (sacudindo)
        return P(tr=-0.1 + b, pe=-0.2 + b, oE=1.5, oD=0.2, cE=-0.1, cD=-0.6, qE=0.1, qD=-0.1, yaw=math.pi, z=1.04)
    for f in range(1, NF + 1):
        t = (f - 1) * dt
        if t < T_SOMBRAS - 0.1 or t > T_SUMIR + 0.6:
            aplica(J, pose_s(t), -500, 0, f); continue
        x = heroi_x(f) - 3.5 + (t - T_SOMBRAS) * 1.25 + k * 1.15; aplica(J, pose_s(t), x, 1.9 - 0.15 * k, f)
        sc = 1.0 if t < T_SUMIR else max(0.0, 1 - (t - T_SUMIR) / 0.45); J['raiz'].scale = (sc * (0.97 + 0.05 * k),) * 3; J['raiz'].keyframe_insert('scale', frame=f)
esconde(EST, f_s0 - 12, f_s1 + int(1.2 * FPS))

# ---------------- 4) FRACASSO: a vala ----------------
for o in bpy.data.objects:
    if o.name.startswith('Plane') or o.name.startswith('Cube'):
        pass
for o in TAMPA:
    o.location.x += PIT_SHIFT
f_v = int(T_VALA * FPS) + 1
for o in TAMPA:
    o.keyframe_insert('location', frame=f_v); d = random.uniform(0, 0.15); w = Vector([random.uniform(-3, 3) for _ in range(3)])
    for f in range(f_v + 1, f_v + int(1.6 * FPS), 2):
        u = max(0, (f - f_v) / FPS - d); o.location.z = -0.05 - 4.9 * u * u; o.rotation_euler = w * u; kf_loc(o, f); o.keyframe_insert('rotation_euler', frame=f)
    esconde(o, 1, f_v + int(1.6 * FPS))
for o in bpy.data.objects:   # os planos do chao e das bordas da vala acompanham o deslocamento
    if o.type == 'MESH' and o.data.materials and o.data.materials[0] == M_CHAO and o not in TAMPA:
        x0 = o.location.x - o.scale.x / 2; x1 = o.location.x + o.scale.x / 2
        if abs(x1 - PIT_X0) < 0.01: x1 += PIT_SHIFT
        elif abs(x0 - PIT_X1) < 0.01: x0 += PIT_SHIFT
        elif abs(o.scale.x - 2) < 0.01: o.location.x += PIT_SHIFT; continue
        else: continue
        o.location.x = (x0 + x1) / 2; o.scale.x = x1 - x0
M_FUNDO = mat('fundo', (0.0, 0.0, 0.0), em=0)
import bmesh
bpy.ops.mesh.primitive_cube_add(size=1, location=((PIT_X0 + PIT_X1) / 2 + PIT_SHIFT, -0.5, -1.3)); o = bpy.context.object; o.scale = (1.98, 2.98, 2.5); obj_add(o, M_FUNDO)
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if fc.normal.z > 0.5], context='FACES'); bm.to_mesh(o.data); bm.free()
for o in FAIXAS:
    if PIT_X0 + PIT_SHIFT - 1 < o.location.x < PIT_X1 + PIT_SHIFT + 1: o.hide_render = True
M_RACHA = mat('racha', (1, 0.1, 0.05), em=12, ecor=(1, 0.12, 0.04))
for k in range(5):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((PIT_X0 + PIT_X1) / 2 + PIT_SHIFT + random.uniform(-0.8, 0.8), -1.2 + k * 0.6, 0.004)); o = bpy.context.object
    o.scale = (random.uniform(0.6, 1.6), 0.025, 0.006); o.rotation_euler.z = random.uniform(-1.2, 1.2); obj_add(o, M_RACHA); esconde(o, f_v - int(0.5 * FPS), f_v)

# ---------------- 5) O MUNDO (nuvem + raio) e CONQUISTA (arco dourado) ----------------
M_NUVEM = mat('nuvem', (0.015, 0.012, 0.015), em=0.15, rough=1, ecor=(0.5, 0.03, 0.02))
f_n, f_r, f_a, f_p = int(T_NUVEM * FPS) + 1, int(T_RAIO * FPS) + 1, int(T_ARCO * FPS) + 1, int(T_PASSA * FPS) + 1
XN = heroi_x(f_r)
NUV = []
for k in range(16):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=random.uniform(1.0, 2.0)); o = bpy.context.object; obj_add(o, M_NUVEM); NUV.append((o, Vector((XN + random.uniform(-2, 4.5), random.uniform(0.5, 3.5), random.uniform(6.2, 8.0)))))
for o, p in NUV:
    esconde(o, f_n, f_p)
    for f, dz in ((f_n, 6), (f_n + int(0.9 * FPS), 0), (f_a + int(2.0 * FPS), 0), (f_p, 9)):
        o.location = p + Vector((0, 0, dz)); kf_loc(o, f)
LN = bpy.data.lights.new('luzn', 'POINT'); LN.color = (1, 0.1, 0.05); LN.specular_factor = 0.0; ln = bpy.data.objects.new('luzn', LN); S.collection.objects.link(ln); ln.location = (XN + 1, 1.5, 5)
for f, e in ((1, 0), (f_n, 0), (f_n + 20, 500), (f_r - 1, 500), (f_r, 30000), (f_r + 6, 1500), (f_r + 9, 20000), (f_r + 14, 500), (f_p, 0)):
    LN.energy = e; LN.keyframe_insert('energy', frame=f)
pts = [Vector((XN + 0.2, 1.5, 6.4))]
while pts[-1].z > 1.2: q = pts[-1]; pts.append(Vector((q.x + random.uniform(-0.6, 0.4), q.y + random.uniform(-0.45, 0.15), q.z - random.uniform(0.5, 0.9))))
pts[-1] = Vector((XN, 0, 1.2))
cu = bpy.data.curves.new('raio', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.07; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
for i, q in enumerate(pts): sp.points[i].co = (*q, 1)
RAIO = bpy.data.objects.new('raio', cu); S.collection.objects.link(RAIO); obj_add(RAIO, mat('raio', (1, 0.5, 0.4), em=60, ecor=(1, 0.25, 0.15)))
for f, v in ((1, True), (f_r - 1, True), (f_r, False), (f_r + 4, True), (f_r + 8, False), (f_r + 12, True)):
    RAIO.hide_render = v; RAIO.keyframe_insert('hide_render', frame=f)
estilhaco(mat('faisca', (1, 0.3, 0.1), em=40), (XN, 0, 0.3), 26, T_RAIO, 3.0, tam=0.035, vida=0.9, cima=4.0, frente=0)
XA = heroi_x(f_p) + 0.4
M_OURO = mat('ouro', (1, 0.7, 0.2), em=3.5, rough=0.2, metal=1, ecor=(1, 0.62, 0.15))
bpy.ops.mesh.primitive_torus_add(major_radius=2.0, minor_radius=0.11, major_segments=64, location=(XA, 0, 0), rotation=(math.pi / 2, 0, math.pi / 2)); ARCO = bpy.context.object; obj_add(ARCO, M_OURO)
for k in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.3, location=(XA, k * 2.0, 0.15)); o = bpy.context.object; o.parent = None; obj_add(o, M_OURO); esconde(o, f_a, NF + 5)
for f, s in ((1, 0.001), (f_a, 0.001), (f_a + 14, 1.08), (f_a + 20, 1.0)):
    ARCO.scale = (s,) * 3; ARCO.keyframe_insert('scale', frame=f)
LA = bpy.data.lights.new('luza', 'POINT'); LA.color = (1, 0.7, 0.25); LA.specular_factor = 0.0; la = bpy.data.objects.new('luza', LA); S.collection.objects.link(la); la.location = (XA + 0.5, -1, 2)
for f, e in ((1, 0), (f_a, 0), (f_a + 14, 800), (f_p, 800), (f_p + 8, 12000), (f_p + 30, 2500)):
    LA.energy = e; LA.keyframe_insert('energy', frame=f)
estilhaco(mat('faisca_o', (1, 0.75, 0.25), em=50), (XA, 0, 1.2), 40, T_PASSA + 0.2, 4.0, tam=0.04, vida=1.8, cima=5, frente=0)

# ---------------- luz geral ----------------
SOL = bpy.data.lights.new('sol', 'SUN'); SOL.energy = 0.6; SOL.color = (0.6, 0.65, 1.0); so = bpy.data.objects.new('sol', SOL); S.collection.objects.link(so); so.rotation_euler = (0.9, 0.3, 2.2)

# ---------------- camera (acompanha o heroi, planos por etapa) ----------------
CAM = bpy.data.cameras.new('cam'); CAM.lens = 30; cam = bpy.data.objects.new('cam', CAM); S.collection.objects.link(cam); S.camera = cam
ALVO = bpy.data.objects.new('alvo', None); S.collection.objects.link(ALVO)
c = cam.constraints.new('TRACK_TO'); c.target = ALVO; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
# (t, dx, dy, dz da camera relativo ao heroi, alvo dx, alvo dz)
CAMK = [(0, 3.2, -6.8, 1.6, 0.6, 1.1), (1.5, 2.4, -6.0, 1.3, 0.0, 1.0), (4.5, 1.0, -5.2, 1.1, -0.4, 0.8), (6.4, 3.0, -6.5, 1.6, 0.6, 1.1),
        (8.9, -3.6, -4.2, 1.5, 2.2, 1.6), (11.5, -2.9, -3.4, 1.2, 2.0, 1.8), (14.0, -2.6, -3.2, 1.3, 2.2, 1.5), (15.2, 1.0, -6.6, 1.7, 1.4, 1.2),
        (16.4, 2.4, -7.6, 2.0, 1.0, 1.2), (21.0, 1.2, -5.8, 1.5, 0.3, 1.2), (22.6, 3.0, -6.8, 1.7, 0.6, 1.1),
        (24.4, 2.2, -5.5, 2.6, 0.4, 0.4), (26.0, 1.4, -4.6, 2.2, 0.3, 0.0), (28.6, 1.6, -5.0, 1.8, 0.4, 0.3), (30.2, 3.0, -6.8, 1.6, 0.6, 1.1),
        (32.3, 3.6, -9.0, 2.4, 1.6, 3.2), (33.9, 3.2, -8.0, 1.6, 1.2, 2.0), (35.3, 2.6, -5.8, 1.0, 1.2, 0.6), (38.5, 3.2, -6.2, 1.0, 1.6, 0.8),
        (41.0, 2.4, -6.6, 1.2, 0.8, 1.3), (42.5, 2.2, -5.2, 1.0, 0.2, 1.5), (46.0, 1.8, -4.4, 0.9, 0.2, 1.55)]
def camk(t):
    for i in range(len(CAMK) - 1):
        a, b = CAMK[i], CAMK[i + 1]
        if a[0] <= t < b[0]: u = sm((t - a[0]) / (b[0] - a[0])); return [lerp(a[j], b[j], u) for j in range(1, 6)]
    return list(CAMK[-1][1:])
SX = [heroi_x(0)]
for f in range(1, NF + 1): SX.append(SX[-1] + (heroi_x(f) - SX[-1]) * 0.22)
for f in range(1, NF + 1):
    t = (f - 1) * dt; dx, dy, dz, ax, az = camk(t); xs = SX[f]
    sh = 0.0
    for t0, amp in ((T_SOCO, 0.25), (T_QUEBRA + 0.1, 0.12), (T_VALA + 0.9, 0.18), (T_RAIO, 0.3), (T_PASSA + 0.3, 0.15)):
        if 0 <= t - t0 < 0.5: sh += amp * (1 - (t - t0) / 0.5) * math.sin(t * 90)
    cam.location = (xs + dx, dy, dz + sh); ALVO.location = (xs + ax, 0, az + sh * 0.5)
    cam.keyframe_insert('location', frame=f); ALVO.keyframe_insert('location', frame=f)

# ---------------- bola/corrente: segue o tornozelo (2a passada, posicoes reais) ----------------
from bpy_extras.object_utils import world_to_camera_view
info = {'fps': FPS, 'nf': NF, 'cabeca': [], 'eventos': dict(bola=T_BOLA, quebra=T_QUEBRA, muro=T_MURO, soco=T_SOCO, sombras=T_SOMBRAS, sumir=T_SUMIR, vala=T_VALA, sai=T_SAI, nuvem=T_NUVEM, raio=T_RAIO, arco=T_ARCO, passa=T_PASSA)}
pe_d = [o for o in H['joelhoD'].children if o.type == 'MESH' and abs(o.scale.x - 0.2) < 0.01][0]
bola_x = None
for f in range(1, NF + 1):
    S.frame_set(f); t = (f - 1) * dt
    hp = H['cabeca_obj'].matrix_world.translation; v = world_to_camera_view(S, cam, hp)
    v2 = world_to_camera_view(S, cam, hp + Vector((0, 0, 0.17))); info['cabeca'].append([round(v.x, 4), round(1 - v.y, 4), round(abs(v2.y - v.y), 4)])
    if f_b0 <= f <= f_b1:
        tz = pe_d.matrix_world.translation.copy()
        if t < T_BOLA + 0.45: u = (t - T_BOLA) / 0.45; bx = tz.x - 1.3; bz = 0.42 + 6 * (1 - u * u)
        else:
            bz = 0.42; bx = max(bola_x, tz.x - 1.05)
            if t > 5.8: bx = bola_x + (tz.x - 0.8 - bola_x) * 0.25; bz = 0.42 + 0.3 * math.sin(min(1, (t - 5.8) / 0.3) * math.pi)
        bola_x = bx
        BOLA.location = (bx, -0.06, bz); BOLA.rotation_euler.y = bx / 0.42; kf_loc(BOLA, f); BOLA.keyframe_insert('rotation_euler', frame=f)
        a = tz + Vector((0, 0, 0.0)); b = Vector((bx + 0.35, -0.06, bz - 0.05))
        for k, o in enumerate(ELOS):
            u = (k + 0.5) / len(ELOS); p = a.lerp(b, u); p.z -= 0.18 * math.sin(u * math.pi) * (0.3 if t < T_BOLA + 0.45 else 1)
            p.z = max(p.z, 0.02); o.location = p; d = b - a; o.rotation_euler = (math.pi / 2 * (k % 2), -math.atan2(d.z, d.x), 0); kf_loc(o, f); o.keyframe_insert('rotation_euler', frame=f)
        if f == f_b1: info['bola_fim'] = [bx, bz]
# estilhaco da bola e da corrente
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere') and o.location.length < 0.01 and not o.animation_data: bpy.data.objects.remove(o)
bx, bz = info['bola_fim']
estilhaco(M_FERRO, (bx, 0, bz), 22, T_QUEBRA, 2.6, tam=0.11, vida=1.6, cima=3.5, frente=0.8)
estilhaco(M_FERRO_V, (bx, 0, bz), 16, T_QUEBRA, 3.2, tam=0.04, vida=1.0, cima=4, frente=0.5)
estilhaco(mat('poeira_t', (0.5, 0.06, 0.04), em=4), (X_MURO, 0, 1.4), 30, T_SOCO, 3.5, tam=0.05, vida=1.0, cima=3, frente=2)
estilhaco(M_SOMBRA, (heroi_x(f_s1) + 5.8, 1.9, 1.2), 30, T_SUMIR, 1.5, tam=0.06, vida=1.2, cima=2.5, frente=1.0)
for f in range(1, NF + 1, 1): pass
json.dump(info, open(OUT_JSON, 'w'))
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print('OK cena', NF, 'quadros; vala em', X_VALA, 'muro em', X_MURO)

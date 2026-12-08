"""TESTE 3D (E SE piloto, 30 s): personagens 3D toon modelados e animados por codigo no Blender.
Uso: EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 blender -b --python teste3d/cena3d.py -- [render|still F1,F2,...]
Saida: teste3d/frames/f_####.jpg
"""
import bpy, bmesh, math, random, json, sys, os
from mathutils import Matrix, Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = argv[0] if argv else 'still'
FPS, NF = 30, 900
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
COL = sc.collection

# ---------------------------------------------------------------- materiais toon
def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def srgb2lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

MATS = {}
def toon(name, col, shade=0.62, cool=True, spec=False, flat=False):
    key = (name, col, shade, spec, flat)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial')
    em = N.new('ShaderNodeEmission')
    base = srgb2lin(hexc(col))
    if flat:
        em.inputs['Color'].default_value = (*base, 1)
    else:
        dif = N.new('ShaderNodeBsdfDiffuse')
        s2r = N.new('ShaderNodeShaderToRGB')
        bw = N.new('ShaderNodeRGBToBW')
        ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
        sh = tuple(c * shade * (0.9 if cool else 1) for c in base)
        sh = (sh[0] * 0.92, sh[1] * 0.95, min(1, sh[2] * 1.12 + 0.02)) if cool else sh
        e = ramp.color_ramp.elements
        e[0].position = 0.0; e[0].color = (*sh, 1)
        e[1].position = 0.42; e[1].color = (*base, 1)
        if spec:
            hi = ramp.color_ramp.elements.new(1.9 / 2.2); hi.color = (*[min(1, c * 1.5 + 0.18) for c in base], 1)
        L.new(dif.outputs[0], s2r.inputs[0]); L.new(s2r.outputs['Color'], bw.inputs[0])
        L.new(bw.outputs[0], ramp.inputs[0])
        # rim de luz (borda clara): da vida ao volume
        lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.18
        rr = N.new('ShaderNodeValToRGB'); rr.color_ramp.interpolation = 'CONSTANT'
        rr.color_ramp.elements[0].color = (0, 0, 0, 1); rr.color_ramp.elements[1].position = 0.72
        rr.color_ramp.elements[1].color = (0.10, 0.10, 0.12, 1)
        L.new(lw.outputs['Facing'], rr.inputs[0])
        add = N.new('ShaderNodeMix'); add.data_type = 'RGBA'; add.blend_type = 'ADD'
        add.inputs['Factor'].default_value = 1.0
        L.new(ramp.outputs[0], add.inputs[6]); L.new(rr.outputs[0], add.inputs[7])
        L.new(add.outputs[2], em.inputs['Color'])
    L.new(em.outputs[0], out.inputs[0])
    MATS[key] = m
    return m

OL = bpy.data.materials.new('outline'); OL.use_nodes = True
_n = OL.node_tree.nodes; _n.clear()
_e = _n.new('ShaderNodeEmission'); _e.inputs['Color'].default_value = (*srgb2lin(hexc('#1d1418')), 1)
_o = _n.new('ShaderNodeOutputMaterial'); OL.node_tree.links.new(_e.outputs[0], _o.inputs[0])
OL.use_backface_culling = True

# ---------------------------------------------------------------- geometria
def _prim(kind, segs):
    if kind == 'sphere': bpy.ops.mesh.primitive_uv_sphere_add(segments=segs, ring_count=max(8, segs // 2), radius=1)
    elif kind == 'cyl': bpy.ops.mesh.primitive_cylinder_add(vertices=segs, radius=1, depth=2, end_fill_type='NOTHING')
    elif kind == 'cylcap': bpy.ops.mesh.primitive_cylinder_add(vertices=segs, radius=1, depth=2)
    elif kind == 'cone': bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=1, radius2=0, depth=2)
    elif kind == 'cube': bpy.ops.mesh.primitive_cube_add(size=2)
    elif kind.startswith('torus'):
        minor = float(kind.split(':')[1]); bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=minor, major_segments=segs, minor_segments=10)
    elif kind == 'plane': bpy.ops.mesh.primitive_plane_add(size=2)
    return bpy.context.object

REST = {}   # empty -> posicao de repouso no mundo

def make(kind, loc, scale=(1, 1, 1), rot=(0, 0, 0), mat=None, ol=0.0, parent=None, smooth=True, segs=24, name=None, cut=None, subsurf=0):
    o = _prim(kind, segs)
    if name: o.name = name
    me = o.data
    me.transform(Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*scale, 1)))
    o.location = (0, 0, 0)
    if cut:
        bm = bmesh.new(); bm.from_mesh(me)
        vs = [v for v in bm.verts if cut(v.co)]
        bmesh.ops.delete(bm, geom=vs, context='VERTS'); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if mat: me.materials.append(mat)
    if subsurf:
        m = o.modifiers.new('ss', 'SUBSURF'); m.levels = subsurf; m.render_levels = subsurf
    if ol > 0:
        if not me.materials: me.materials.append(toon('x', '#ffffff'))
        me.materials.append(OL)
        m = o.modifiers.new('ol', 'SOLIDIFY'); m.thickness = ol; m.offset = 1; m.use_flip_normals = True
        m.material_offset = len(me.materials) - 1; m.use_rim = False
    if parent is not None:
        o.parent = parent
        pr = REST[parent.name]
        o.location = Vector(loc) - pr
    else:
        o.location = loc
    return o

def empty(name, pos, parent=None):
    o = bpy.data.objects.new(name, None); COL.objects.link(o)
    o.empty_display_size = 0.04; o.rotation_mode = 'XYZ'
    REST[name] = Vector(pos)
    if parent is not None:
        o.parent = parent; o.location = Vector(pos) - REST[parent.name]
    else:
        o.location = pos
    return o

# ---------------------------------------------------------------- personagem
def personagem(P, cfg):
    """cfg: shirt, shorts, skin, hair, iris, shoe, argolas, hairstyle"""
    sk = toon(P + 'skin', cfg['skin']); sh = toon(P + 'shirt', cfg['shirt']); st = toon(P + 'shorts', cfg['shorts'])
    hr = toon(P + 'hair', cfg['hair'], shade=0.55, spec=True); shoe = toon(P + 'shoe', cfg['shoe'], spec=True)
    white = toon('white', '#fbfbf8', shade=0.82); sock = white
    dark = toon('dark', '#2a1c20', shade=0.9); iris = toon(P + 'iris', cfg['iris'], shade=0.8)
    mouthm = toon('mouth', '#6e1d2a', shade=0.8); tong = toon('tongue', '#e2737e', shade=0.8)
    hi = toon('hi', '#ffffff', flat=True); blush = toon('blush', '#f4a3a0', flat=True)
    metal = toon('metal', '#565a63', shade=0.5, spec=True); rivet = toon('rivet', '#9aa0aa', shade=0.6, spec=True)
    sk_d = toon(P + 'skin_d', cfg['skin'], shade=0.75)
    J = {}
    J['root'] = empty(P + 'root', (0, 0, 0))
    J['hips'] = empty(P + 'hips', (0, 0, 0.92), J['root'])
    J['spine'] = empty(P + 'spine', (0, 0, 0.98), J['hips'])
    J['neck'] = empty(P + 'neck', (0, 0, 1.36), J['spine'])
    J['head'] = empty(P + 'head', (0, 0, 1.43), J['neck'])
    for s, X in (('L', 1), ('R', -1)):
        J['sh' + s] = empty(P + 'sh' + s, (0.235 * X, 0, 1.30), J['spine'])
        J['el' + s] = empty(P + 'el' + s, (0.245 * X, 0, 1.05), J['sh' + s])
        J['wr' + s] = empty(P + 'wr' + s, (0.245 * X, 0, 0.81), J['el' + s])
        J['hip' + s] = empty(P + 'hip' + s, (0.1 * X, 0, 0.86), J['hips'])
        J['kn' + s] = empty(P + 'kn' + s, (0.1 * X, 0, 0.48), J['hip' + s])
        J['an' + s] = empty(P + 'an' + s, (0.1 * X, 0, 0.09), J['kn' + s])
        J['eye' + s] = empty(P + 'eye' + s, (0.088 * X, -0.205, 1.685), J['head'])
        J['pup' + s] = empty(P + 'pup' + s, (0.088 * X, -0.205, 1.685), J['eye' + s])
        J['brow' + s] = empty(P + 'brow' + s, (0.09 * X, -0.192, 1.79), J['head'])
    J['mouth'] = empty(P + 'mouth', (0, -0.214, 1.555), J['head'])
    for k in ('smile', 'frown', 'open', 'o'):
        J['m_' + k] = empty(P + 'm_' + k, (0, -0.214, 1.555), J['mouth'])
    OLT = 0.011
    # tronco / quadril
    make('sphere', (0, 0.005, 0.9), (0.19, 0.145, 0.13), mat=st, ol=OLT, parent=J['hips'])
    make('cone', (0, 0, 1.16), (0.2, 0.15, 0.22), rot=(math.pi, 0, 0), mat=sh, ol=0, parent=J['spine'], segs=20, subsurf=2)
    tor = make('cylcap', (0, 0, 1.15), (0.2, 0.148, 0.2), mat=sh, ol=OLT, parent=J['spine'], segs=20, subsurf=2)
    if cfg.get('numero'):
        make('cylcap', (0, -0.145, 1.17), (0.075, 0.075, 0.006), rot=(math.pi / 2, 0, 0), mat=white, parent=J['spine'], segs=20)
        bpy.ops.object.text_add(location=(0, 0, 0)); t = bpy.context.object; t.data.body = cfg['numero']
        t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.size = 0.1; t.data.extrude = 0.002
        t.rotation_euler = (math.pi / 2, 0, 0); t.data.materials.append(toon(P + 'num', cfg['shirt'], shade=0.8))
        t.parent = J['spine']; t.location = Vector((0, -0.153, 1.17)) - REST[J['spine'].name]
    make('cylcap', (0, 0, 1.40), (0.052, 0.052, 0.06), mat=sk, ol=OLT, parent=J['neck'], segs=14)
    # cabeca
    make('sphere', (0, 0, 1.66), (0.25, 0.24, 0.245), mat=sk, ol=0.012, parent=J['head'], segs=32)
    for X in (1, -1):
        make('sphere', (0.246 * X, 0.005, 1.645), (0.025, 0.04, 0.055), mat=sk, ol=0.008, parent=J['head'], segs=12)
        make('sphere', (0.148 * X, -0.192, 1.6), (0.038, 0.012, 0.022), mat=blush, parent=J['head'], segs=12)
    make('sphere', (0, -0.243, 1.62), (0.022, 0.018, 0.02), mat=sk_d, ol=0.006, parent=J['head'], segs=12)
    # cabelo: calota + mechas
    hz = 1.665
    make('sphere', (0, 0.012, hz), (0.268, 0.262, 0.27), mat=hr, ol=0.012, parent=J['head'], segs=32,
         cut=lambda c: (c.z < 0.135 and c.y < -0.05) or c.z < -0.12 or (c.y < -0.2 and c.z < 0.06))
    sty = cfg.get('hairstyle', 'spiky')
    if sty == 'spiky':
        for a, el, ln in ((-0.5, 0.55, 0.12), (-0.2, 0.7, 0.14), (0.15, 0.62, 0.13), (0.45, 0.5, 0.11),
                          (-0.75, 0.3, 0.1), (0.75, 0.3, 0.1), (0, 1.05, 0.13), (-0.3, 1.1, 0.12), (0.35, 1.05, 0.12)):
            d = Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el)))
            base = Vector((0, 0.01, hz)) + d * 0.24
            rot = d.to_track_quat('Z', 'Y').to_euler()
            make('cone', tuple(base + d * ln * 0.5), (0.065, 0.05, ln * 0.75), rot=tuple(rot), mat=hr, ol=0.009, parent=J['head'], segs=10)
    else:  # topete loiro arrepiado para tras
        for a, el, ln in ((-0.35, 0.95, 0.2), (0.0, 1.0, 0.22), (0.35, 0.95, 0.2), (-0.6, 0.6, 0.14), (0.6, 0.6, 0.14), (0, 1.35, 0.16)):
            d = Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el) + 0.35, math.sin(el))).normalized()
            base = Vector((0, 0.01, hz)) + d * 0.24
            rot = d.to_track_quat('Z', 'Y').to_euler()
            make('cone', tuple(base + d * ln * 0.45), (0.08, 0.06, ln * 0.8), rot=tuple(rot), mat=hr, ol=0.009, parent=J['head'], segs=10)
    # olhos (branco, iris, pupila, brilho), cilio e sobrancelha
    for s, X in (('L', 1), ('R', -1)):
        e = J['eye' + s]; p = J['pup' + s]; ex = 0.088 * X
        make('sphere', (ex, -0.205, 1.685), (0.06, 0.03, 0.078), mat=white, ol=0.006, parent=e, segs=20)
        make('sphere', (ex, -0.226, 1.68), (0.041, 0.02, 0.056), mat=iris, parent=p, segs=20)
        make('sphere', (ex, -0.236, 1.678), (0.022, 0.014, 0.031), mat=dark, parent=p, segs=16)
        make('sphere', (ex + 0.016 * X * -1 + 0.0, -0.248, 1.7), (0.013, 0.006, 0.016), mat=hi, parent=p, segs=10)
        make('sphere', (ex - 0.012 * X, -0.246, 1.662), (0.007, 0.004, 0.007), mat=hi, parent=p, segs=8)
        make('sphere', (ex, -0.214, 1.755), (0.062, 0.012, 0.008), rot=(0, 0.12 * X, 0), mat=dark, parent=e, segs=14)
        make('sphere', (0.09 * X, -0.198, 1.79), (0.046, 0.011, 0.009), mat=toon(P + 'brow', cfg['hair'], shade=0.7), ol=0.005, parent=J['brow' + s], segs=14)
    # bocas
    def arco(lower):
        return lambda c: (c.y > 0.15) if lower else (c.y < -0.15)
    make('torus:0.2', (0, -0.218, 1.565), (0.042, 0.042, 0.042), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_smile'], segs=24, cut=lambda c: c.z > 0.004)
    make('torus:0.2', (0, -0.218, 1.535), (0.035, 0.035, 0.035), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_frown'], segs=24, cut=lambda c: c.z < -0.004)
    make('sphere', (0, -0.212, 1.555), (0.056, 0.02, 0.04), mat=mouthm, parent=J['m_open'], segs=20)
    make('sphere', (0, -0.222, 1.534), (0.032, 0.012, 0.015), mat=tong, parent=J['m_open'], segs=14)
    make('sphere', (0, -0.224, 1.585), (0.042, 0.01, 0.009), mat=white, parent=J['m_open'], segs=14)
    make('sphere', (0, -0.214, 1.553), (0.024, 0.016, 0.03), mat=mouthm, parent=J['m_o'], segs=16)
    make('torus:0.3', (0, -0.222, 1.553), (0.026, 0.026, 0.034), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_o'], segs=18)
    # bracos
    for s, X in (('L', 1), ('R', -1)):
        make('sphere', (0.235 * X, 0, 1.30), (0.068, 0.068, 0.068), mat=sh, ol=OLT, parent=J['sh' + s], segs=16)
        make('cylcap', (0.24 * X, 0, 1.235), (0.066, 0.066, 0.06), mat=sh, ol=OLT, parent=J['sh' + s], segs=16, subsurf=1)
        make('cyl', (0.244 * X, 0, 1.13), (0.047, 0.047, 0.09), mat=sk, ol=OLT, parent=J['sh' + s], segs=14)
        make('sphere', (0.245 * X, 0, 1.05), (0.047, 0.047, 0.047), mat=sk, ol=OLT, parent=J['sh' + s], segs=14)
        make('cyl', (0.245 * X, 0, 0.93), (0.044, 0.044, 0.12), mat=sk, ol=OLT, parent=J['el' + s], segs=14)
        make('sphere', (0.245 * X, -0.005, 0.745), (0.05, 0.042, 0.066), mat=sk, ol=OLT, parent=J['wr' + s], segs=16)
        make('sphere', (0.245 * X - 0.03 * X, -0.035, 0.775), (0.02, 0.02, 0.03), rot=(0.3, 0, 0), mat=sk, ol=0.006, parent=J['wr' + s], segs=10)
        # pernas
        make('cylcap', (0.1 * X, 0.005, 0.79), (0.085, 0.085, 0.085), mat=st, ol=OLT, parent=J['hip' + s], segs=16, subsurf=1)
        make('cyl', (0.1 * X, 0, 0.62), (0.07, 0.07, 0.13), mat=sk, ol=OLT, parent=J['hip' + s], segs=14)
        make('sphere', (0.1 * X, 0, 0.48), (0.066, 0.066, 0.066), mat=sk, ol=OLT, parent=J['hip' + s], segs=14)
        make('cyl', (0.1 * X, 0, 0.31), (0.06, 0.06, 0.17), mat=sk, ol=OLT, parent=J['kn' + s], segs=14)
        make('cylcap', (0.1 * X, 0, 0.13), (0.059, 0.059, 0.05), mat=sock, ol=OLT, parent=J['kn' + s], segs=14)
        make('sphere', (0.1 * X, -0.045, 0.055), (0.075, 0.13, 0.062), mat=shoe, ol=0.01, parent=J['an' + s], segs=18)
        make('sphere', (0.1 * X, -0.045, 0.015), (0.078, 0.134, 0.022), mat=white, ol=0.006, parent=J['an' + s], segs=18)
    rings = {}
    if cfg.get('argolas'):
        for s, X in (('L', 1), ('R', -1)):
            rings['w' + s] = make('torus:0.42', (0.245 * X, 0, 0.855), (0.07, 0.07, 0.07), mat=metal, ol=0.008, parent=J['el' + s], segs=24)
            rings['a' + s] = make('torus:0.42', (0.1 * X, 0, 0.215), (0.08, 0.08, 0.08), mat=metal, ol=0.008, parent=J['kn' + s], segs=24)
    return J, rings

HERO = dict(shirt='#2f6fd6', shorts='#1d2b4d', skin='#f6cfa8', hair='#2b2330', iris='#7a4a26', shoe='#e8443a', argolas=True, hairstyle='spiky', numero='7')
RAFA = dict(shirt='#e2382f', shorts='#7a1b22', skin='#eec08f', hair='#f2b93b', iris='#2f8f55', shoe='#1f1f24', argolas=False, hairstyle='topete', numero='1')
V, VR = personagem('V_', HERO)
R, _ = personagem('R_', RAFA)
R['root'].scale = (1.06, 1.06, 1.06)

# argolas soltas (caem) e rachaduras
def ring_free(i):
    return make('torus:0.42', (0, 0, -50), (0.07 if i < 2 else 0.08,) * 3, mat=toon('metal', '#565a63', shade=0.5, spec=True), ol=0.008, segs=24, name='free%d' % i)
FREE = [ring_free(i) for i in range(4)]

def crack_mesh(name, seed):
    rnd = random.Random(seed)
    bm = bmesh.new()
    for k in range(7):
        a = k / 7 * 2 * math.pi + rnd.uniform(-0.3, 0.3)
        pts = [Vector((0, 0, 0))]; ang = a
        for j in range(4):
            ang += rnd.uniform(-0.5, 0.5); ln = rnd.uniform(0.12, 0.25)
            pts.append(pts[-1] + Vector((math.cos(ang), math.sin(ang), 0)) * ln)
        for j in range(len(pts) - 1):
            p0, p1 = pts[j], pts[j + 1]; d = (p1 - p0).normalized(); n = Vector((-d.y, d.x, 0))
            w0 = 0.035 * (1 - j / 4) + 0.006; w1 = 0.035 * (1 - (j + 1) / 4) + 0.004
            vs = [bm.verts.new(p0 + n * w0), bm.verts.new(p1 + n * w1), bm.verts.new(p1 - n * w1), bm.verts.new(p0 - n * w0)]
            bm.faces.new(vs)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    me.materials.append(toon('crack', '#2b1210', flat=True))
    return o
CRACK = [crack_mesh('crack%d' % i, i + 3) for i in range(4)]

# poeira
DUST = []
dustm = toon('dust', '#e9d3b8', shade=0.82)
for i in range(40):
    DUST.append(make('sphere', (0, 0, -50), (1, 1, 1), mat=dustm, ol=0.0, segs=12, name='dust%d' % i))

# linhas de velocidade
SPEED = []
spm = toon('speed', '#ffffff', flat=True)
for i in range(14):
    SPEED.append(make('cyl', (0, 0, -50), (0.012, 0.012, 1.0), rot=(0, math.pi / 2, 0), mat=spm, segs=6, name='speed%d' % i))

# ---------------------------------------------------------------- cenario: estadio
def plane(x0, x1, y0, y1, z, mat):
    o = make('plane', ((x0 + x1) / 2, (y0 + y1) / 2, z), ((x1 - x0) / 2, (y1 - y0) / 2, 1), mat=mat, smooth=False, segs=4)
    return o

TRK = toon('track', '#c9503a', shade=0.7); WL = toon('line', '#f5f2ea', shade=0.8)
GR1 = toon('grass1', '#5aa83c', shade=0.7); GR2 = toon('grass2', '#4f9a35', shade=0.7)
CONC = toon('conc', '#c7c3bb', shade=0.72); CONC2 = toon('conc2', '#a9a59e', shade=0.72)
X0, X1 = -60, 190
plane(X0, X1, -4.2, 4.2, 0, TRK)
for k in range(8):
    y = -4.2 + k * 1.2
    plane(X0, X1, y - 0.03, y + 0.03, 0.002, WL)
for x in (0.0, 20.0):
    plane(x - 0.05, x + 0.05, -4.2, 4.2, 0.003, WL)
# xadrez na chegada
for k in range(14):
    for j in range(2):
        if (k + j) % 2 == 0: plane(20.1 + j * 0.15, 20.25 + j * 0.15, -4.2 + k * 0.6, -3.6 + k * 0.6, 0.003, toon('chk', '#222222', shade=0.8))
for side in (1, -1):
    y0 = 4.2 if side > 0 else -14
    for i, gx in enumerate(range(X0, X1, 6)):
        plane(gx, gx + 6, min(y0, y0 + 9.8 * side), max(y0, y0 + 9.8 * side), -0.01, GR1 if i % 2 else GR2)
    # muro baixo
    yw = 14.2 * side
    make('cube', ((X0 + X1) / 2, yw, 0.5), ((X1 - X0) / 2, 0.15, 0.5), mat=toon('wall', '#2c5fa8', shade=0.7), smooth=False, ol=0.03)
    # arquibancada em degraus
    for t in range(7):
        y = (15 + t * 1.6) * side; z = 1.0 + t * 0.9
        make('cube', ((X0 + X1) / 2, y + 0.8 * side, z / 2), ((X1 - X0) / 2, 0.8, z / 2), mat=CONC if t % 2 else CONC2, smooth=False)
    # cobertura
    make('cube', ((X0 + X1) / 2, 23 * side, 10.2), ((X1 - X0) / 2, 5.5, 0.15), rot=(-0.12 * side, 0, 0), mat=toon('roof', '#e9e6df', shade=0.6), smooth=False, ol=0.05)
    for px in range(X0, X1, 14):
        make('cylcap', (px, 26.5 * side, 5), (0.15, 0.15, 5), mat=toon('pole', '#8a8f99', shade=0.6), segs=10)

# torcida: 1 malha por lado e por fase (bmesh), cores variadas
CROWD_COLS = ['#e2382f', '#2f6fd6', '#f2c230', '#ffffff', '#3cae5a', '#f07f2a', '#9b4fd0', '#1f2a44', '#ff7fb0']
CROWD = []
def _tmpl():
    bm = bmesh.new()
    r = bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.26)
    for v in r['verts']: v.co = Vector((v.co.x, v.co.y * 0.8, v.co.z * 1.25 + 0.32))
    nb = len(bm.verts)
    r = bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.15)
    for v in r['verts']: v.co = Vector((v.co.x, v.co.y, v.co.z + 0.78))
    bm.verts.index_update()
    tv = [v.co.copy() for v in bm.verts]
    tf = [([v.index for v in f.verts], f.verts[0].index >= nb) for f in bm.faces]
    bm.free(); return tv, tf
TV, TF = _tmpl()
for side in (1, -1):
    for ph in range(3):
        verts = []; faces = []; mids = []
        me = bpy.data.meshes.new('crowd')
        mats = [toon('cr%d' % i, c, shade=0.7) for i, c in enumerate(CROWD_COLS)] + [toon('crskin', '#efc49a', shade=0.75)]
        for m in mats: me.materials.append(m)
        for t in range(7):
            y = (15 + t * 1.6 + 0.8) * side; zb = 1.0 + t * 0.9
            x = X0 + 1 + ph * 1.2
            while x < X1 - 1:
                if random.random() < 0.88:
                    ci = random.randrange(len(CROWD_COLS)); n0 = len(verts)
                    verts += [(v.x + x, v.y + y, v.z + zb) for v in TV]
                    for idx, head in TF:
                        faces.append([n0 + i for i in idx]); mids.append(len(CROWD_COLS) if head else ci)
                x += 3.6 + random.uniform(-0.3, 0.6)
        me.from_pydata(verts, [], faces)
        me.polygons.foreach_set('material_index', mids); me.polygons.foreach_set('use_smooth', [True] * len(faces))
        me.update()
        o = bpy.data.objects.new('crowd', me); COL.objects.link(o); CROWD.append((o, ph))

# torres de luz
for side in (1, -1):
    for tx in (-20, 40, 100, 160):
        make('cylcap', (tx, 30 * side, 12), (0.35, 0.35, 12), mat=toon('tower', '#7d828c', shade=0.6), segs=10)
        make('cube', (tx, 30 * side, 24.5), (2.2, 0.3, 1.2), mat=toon('lamp', '#fff6d8', flat=True), smooth=False, ol=0.06)

# placar
make('cube', (30, 30, 17), (8, 0.4, 4), mat=toon('board', '#1f2733', shade=0.8), smooth=False, ol=0.08)
bpy.ops.object.text_add(location=(30, 29.5, 17.4)); t = bpy.context.object
t.data.body = 'FINAL 100 M'; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'; t.data.size = 1.9
t.rotation_euler = (math.pi / 2, 0, 0); t.data.materials.append(toon('boardtxt', '#ffd23a', flat=True))

# ceu (cupula com gradiente) + nuvens
sky = make('sphere', (40, 0, 0), (400, 400, 400), mat=None, segs=32, name='sky')
ms = bpy.data.materials.new('sky'); ms.use_nodes = True; N = ms.node_tree.nodes; Lk = ms.node_tree.links; N.clear()
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); rp = N.new('ShaderNodeValToRGB')
rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*srgb2lin(hexc('#cfeaff')), 1)
rp.color_ramp.elements[1].position = 0.35; rp.color_ramp.elements[1].color = (*srgb2lin(hexc('#4a9be8')), 1)
em = N.new('ShaderNodeEmission'); ou = N.new('ShaderNodeOutputMaterial')
Lk.new(tc.outputs['Normal'], sep.inputs[0]); Lk.new(sep.outputs['Z'], rp.inputs[0]); Lk.new(rp.outputs[0], em.inputs[0]); Lk.new(em.outputs[0], ou.inputs[0])
sky.data.materials.append(ms)
for p in sky.data.polygons: p.use_smooth = True
sky.data.flip_normals()
cloud = toon('cloud', '#ffffff', shade=0.86, cool=True)
for i in range(16):
    cx = random.uniform(-80, 200); cy = random.choice((1, -1)) * random.uniform(90, 180); cz = random.uniform(40, 80)
    for j in range(5):
        make('sphere', (cx + j * 6 - 12 + random.uniform(-2, 2), cy, cz + random.uniform(-2, 3)), (random.uniform(5, 8),) * 3, mat=cloud, segs=14)

# luz
bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); sun = bpy.context.object
sun.rotation_euler = (math.radians(52), 0, math.radians(-68)); sun.data.energy = 3.2; sun.data.angle = math.radians(2)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.32, 0.38, 0.48, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 0.55

# camera
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); COL.objects.link(cam); sc.camera = cam
cam_d.clip_start = 0.05; cam_d.clip_end = 1200; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24
tgt = bpy.data.objects.new('tgt', None); COL.objects.link(tgt)
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'

# ---------------------------------------------------------------- animacao
def ss(a, b, x):
    if b == a: return 1.0 if x >= b else 0.0
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def tri(x):  # 0..1..0
    return max(0.0, 1 - abs(x))

JOINTS = ['hips', 'spine', 'neck', 'head', 'shL', 'elL', 'wrL', 'shR', 'elR', 'wrR', 'hipL', 'knL', 'anL', 'hipR', 'knR', 'anR']
def base_pose():
    p = {j: [0.0, 0.0, 0.0] for j in JOINTS}
    p['shL'][1] = -0.1; p['shR'][1] = 0.1; p['elL'][0] = -0.15; p['elR'][0] = -0.15
    return p
def mixp(a, b, t):
    return {j: [lerp(a[j][i], b[j][i], t) for i in range(3)] for j in JOINTS}

EXP = {  # brow tilt, brow h, eye open, pupil z, smile, frown, open, o
    'neutral': (0.0, 0.0, 1.0, 0.0, 0.55, 0, 0, 0),
    'worried': (0.38, 0.012, 1.05, 0.0, 0, 0.9, 0, 0),
    'sad': (0.45, -0.004, 0.72, -0.012, 0, 1.0, 0, 0),
    'smug': (-0.25, 0.0, 0.6, 0.0, 1.0, 0, 0, 0),
    'laugh': (0.12, 0.014, 0.12, 0.0, 0, 0, 1.0, 0),
    'strain': (0.32, -0.006, 0.35, 0.0, 0, 0, 0.45, 0),
    'determined': (-0.42, -0.012, 0.82, 0.0, 0, 0.5, 0.0, 0),
    'grit': (-0.45, -0.014, 0.75, 0.0, 0, 0, 0.32, 0),
    'shocked': (0.18, 0.032, 1.3, 0.0, 0, 0, 0, 1.0),
    'grin': (-0.1, 0.006, 0.85, 0.0, 0.0, 0, 0.62, 0),
    'panting': (0.3, 0.0, 0.62, -0.006, 0, 0, 0.5, 0),
    'happy': (0.0, 0.01, 0.9, 0.0, 1.0, 0, 0, 0),
}
def expm(a, b, t):
    return tuple(lerp(x, y, t) for x, y in zip(EXP[a], EXP[b]))

def run_pose(f, period, amp, lean, pump=1.0):
    p = base_pose(); ph = 2 * math.pi * f / period; s = math.sin(ph); c = math.cos(ph)
    p['hipL'][0] = -amp * s; p['hipR'][0] = amp * s
    p['knL'][0] = amp * 1.3 * max(0, -c) + 0.25 + amp * 0.4 * max(0, s)
    p['knR'][0] = amp * 1.3 * max(0, c) + 0.25 + amp * 0.4 * max(0, -s)
    p['shL'][0] = amp * 0.9 * pump * s; p['shR'][0] = -amp * 0.9 * pump * s
    p['elL'][0] = -1.3; p['elR'][0] = -1.3
    p['spine'][0] = lean; p['head'][0] = -lean * 0.6; p['spine'][2] = 0.12 * s * amp
    p['anL'][0] = -0.2 * s; p['anR'][0] = 0.2 * s
    bob = abs(math.sin(ph)) * 0.06 * amp
    return p, bob

def idle(p, f, k=1.0):
    p['spine'][0] += 0.02 * math.sin(f / 22) * k
    p['shL'][1] -= 0.03 * math.sin(f / 22) * k; p['shR'][1] += 0.03 * math.sin(f / 22) * k
    p['head'][2] += 0.04 * math.sin(f / 37) * k; p['head'][1] += 0.03 * math.sin(f / 29) * k
    return p

def blink(f, seed):
    r = random.Random(seed); t = 0; bl = []
    while t < NF: t += r.randint(55, 110); bl.append(t)
    v = 1.0
    for b in bl:
        if abs(f - b) <= 3: v = min(v, abs(f - b) / 3.0)
    return v

HIDE = (0, -300, 0)

# --- tempos (frames) das frases
T = dict(s2=127, num=171, s3=240, laugh=319, s4=384, go=410, perde=471, s5=506, r1=542, r2=582, r3=617, r4=652,
         s6=672, s7=752, s7b=800, end=900)

def pose_V(f):
    """heroi: retorna (pose, root_loc, root_rotz, exp, look(x,z), mouth_flap)"""
    p = base_pose(); loc = [0, 0, 0]; rz = 0.0; ex = expm('worried', 'worried', 0); look = (0, 0)
    if f < T['s2']:  # olha as argolas nos pulsos, depois encara a camera
        up = ss(70, 92, f)
        for s, X in (('L', 1), ('R', -1)):
            p['sh' + s][0] = lerp(-0.85, -0.25, up); p['sh' + s][1] = lerp(0.2 * X, -0.1 * X, up)
            p['el' + s][0] = lerp(-1.25, -0.35, up); p['wr' + s][0] = lerp(-0.3, 0, up)
        p['head'][0] = lerp(0.42, -0.05, up); p['spine'][0] = lerp(0.12, 0.0, up)
        p['knL'][0] = p['knR'][0] = 0.06
        p = idle(p, f)
        ex = expm('neutral', 'worried', ss(20, 50, f)); look = (0, lerp(-0.012, 0.0, up))
    elif f < T['s3']:  # ergue o braco direito com a argola, treme, deixa cair
        g = f - T['s2']; drop = ss(T['num'] - T['s2'] + 6, T['num'] - T['s2'] + 12, g)
        tr = 0.03 * math.sin(f * 2.3) * (1 - drop)
        p['shR'][0] = lerp(lerp(-0.2, -1.45, ss(0, 18, g)) + tr, -0.05, drop); p['elR'][0] = lerp(-0.25, -0.1, drop)
        p['shR'][1] = lerp(0.05, 0.12, drop)
        p['shL'][0] = 0.05; p['spine'][2] = 0.12 * (1 - drop); p['spine'][1] = lerp(0.04, -0.1, drop * tri((g - 60) / 25) + 0)
        p['spine'][0] = lerp(0.05, 0.2, drop) + 0.04 * math.sin(f * 2.3) * (1 - drop)
        p['head'][0] = lerp(0.1, 0.25, drop); p['head'][2] = lerp(-0.35, 0, drop)
        p['knL'][0] = p['knR'][0] = lerp(0.12, 0.35, drop); p['hipL'][0] = p['hipR'][0] = -lerp(0.06, 0.18, drop)
        loc[2] = -lerp(0.0, 0.035, drop)
        ex = expm('strain', 'panting', drop); look = (-0.012 * (1 - drop), 0)
    elif f < T['s4']:  # triste; rafa ri
        loc = [-0.62, 0, 0]; rz = -0.25
        p['spine'][0] = 0.16; p['head'][0] = lerp(0.2, 0.4, ss(T['laugh'], T['laugh'] + 15, f)); p['head'][2] = 0.15
        p['shL'][1] = 0.0; p['shR'][1] = 0.0; p['shL'][0] = 0.1; p['shR'][0] = 0.1
        p = idle(p, f, 0.6)
        ex = expm('sad', 'sad', 0); look = (0.01, -0.01)
    elif f < T['s5']:  # corrida pesada e derrota
        x0 = 0.0; v = 0.105
        if f < T['go']:
            p['spine'][0] = 0.35; p['hipL'][0] = -0.5; p['knL'][0] = 0.7; p['knR'][0] = 0.35; p['hipR'][0] = 0.15
            p['shL'][0] = 0.4; p['shR'][0] = -0.4; p['elL'][0] = p['elR'][0] = -0.6
            loc = [x0, -0.6, -0.08]; ex = expm('determined', 'determined', 0)
        else:
            g = f - T['go']; stop = T['perde'] + 6
            if f < stop:
                q, bob = run_pose(g, 20, 0.55, 0.25, pump=0.7); p = q
                loc = [x0 + g * v, -0.6, bob - 0.02]
                ex = expm('strain', 'strain', 0)
            else:
                xs = x0 + (stop - T['go']) * v
                q, bob = run_pose(stop - T['go'], 20, 0.55, 0.25, pump=0.7)
                tired = base_pose(); tired['spine'][0] = 0.75; tired['head'][0] = -0.5
                tired['hipL'][0] = tired['hipR'][0] = -0.25; tired['knL'][0] = tired['knR'][0] = 0.45
                tired['shL'][0] = tired['shR'][0] = -0.75; tired['elL'][0] = tired['elR'][0] = -0.15
                tired['spine'][0] += 0.05 * math.sin(f * 0.5)
                k = ss(stop, stop + 10, f); p = mixp(q, tired, k)
                loc = [xs + 0.4 * k, -0.6, -0.1 * k + bob * (1 - k)]
                ex = expm('panting', 'panting', 0)
        rz = math.pi / 2
    elif f < T['s6'] + 1 or f < T['s7']:  # tira as argolas (S5) e fica pronto (S6)
        loc = [8.0, -0.6, 0]; rz = 0.0
        p = idle(base_pose(), f)
        p['knL'][0] = p['knR'][0] = 0.1
        ex = expm('determined', 'determined', 0)
        def fling(s, X, rel):  # junta as maos, arranca e arremessa o braco para fora
            g = f - rel
            prep = ss(-30, -12, g) * (1 - ss(-6, 0, g)); sw = ss(-6, 2, g) * (1 - ss(14, 30, g))
            o = 'R' if s == 'L' else 'L'
            p['sh' + s][0] += -0.9 * prep - 0.3 * sw; p['sh' + s][1] += 0.45 * X * prep - 1.25 * X * sw
            p['el' + s][0] += -0.9 * prep
            p['sh' + o][0] += -1.0 * prep; p['sh' + o][1] += 0.75 * -X * prep * -1 * -1
            p['sh' + o][1] += (0.65 * X) * prep; p['el' + o][0] += -1.1 * prep
            p['spine'][2] += 0.25 * X * prep - 0.3 * X * sw; p['head'][0] += 0.25 * prep
        def kick(s, X, rel):
            g = f - rel
            prep = ss(-26, -10, g) * (1 - ss(-4, 1, g)); kk = ss(-4, 1, g) * (1 - ss(10, 24, g))
            p['hip' + s][0] += -1.15 * prep - 1.3 * kk; p['kn' + s][0] += 1.6 * prep + 0.05 * kk
            p['hip' + s][1] += -0.1 * X * kk
            p['spine'][0] += -0.12 * (prep + kk); p['head'][0] += 0.2 * prep
            o = 'R' if s == 'L' else 'L'
            p['kn' + o][0] += 0.18 * (prep + kk); p['hip' + o][0] += -0.1 * (prep + kk)
            p['shL'][1] += -0.5 * (prep + kk); p['shR'][1] += 0.5 * (prep + kk)
        fling('L', 1, T['r1']); fling('R', -1, T['r2']); kick('L', 1, T['r3']); kick('R', -1, T['r4'])
        lift = sum(tri((f - r) / 8) for r in (T['r1'], T['r2'], T['r3'], T['r4']))
        ex = expm('determined', 'grit', min(1, lift))
        if f > T['r4'] + 12:  # leve: quica na ponta dos pes
            b = abs(math.sin((f - T['r4']) / 5.0)); loc[2] = 0.06 * b
            p['knL'][0] += 0.18 * (1 - b); p['knR'][0] += 0.18 * (1 - b)
            p['shL'][0] += 0.25; p['shR'][0] += 0.25; p['elL'][0] += -0.9; p['elR'][0] += -0.9
            ex = expm('grit', 'grin', ss(T['r4'] + 12, T['r4'] + 30, f))
    else:  # S7 sprint
        g = f - T['s7']
        if f < T['s7b']:
            x0 = 10.0; v = lerp(0.0, 0.6, ss(0, 14, g))
            dist = sum(lerp(0.0, 0.6, ss(0, 14, k)) for k in range(int(g)))
            q, bob = run_pose(g, 11, 0.95, 0.42, pump=1.3); start = base_pose()
            start['spine'][0] = 0.6; start['hipL'][0] = -0.8; start['knL'][0] = 1.2; start['knR'][0] = 0.6
            start['shL'][0] = 0.6; start['shR'][0] = -0.8; start['elL'][0] = start['elR'][0] = -0.8
            k = ss(2, 8, g); p = mixp(start, q, k)
            loc = [x0 + dist, -0.6, bob * k - 0.1 * (1 - k)]
        else:
            h = f - T['s7b']
            q, bob = run_pose(f, 11, 0.95, 0.42, pump=1.3); p = q
            loc = [60 + h * 0.6, -0.6, bob]
        rz = math.pi / 2
        ex = expm('grit', 'grin', ss(T['s7b'], T['s7b'] + 12, f))
    return p, loc, rz, ex, look

def pose_R(f):
    p = base_pose(); loc = list(HIDE); rz = 0.0; ex = expm('smug', 'smug', 0); look = (0, 0); flap = 0.0
    if T['s3'] <= f < T['s4']:
        loc = [0.72, 0.45, 0]; rz = -0.95
        lg = ss(T['laugh'] - 6, T['laugh'] + 4, f)
        # bracos cruzados -> aponta e ri
        cross = base_pose()
        for s, X in (('L', 1), ('R', -1)):
            cross['sh' + s][0] = -0.55; cross['sh' + s][1] = 0.55 * X; cross['el' + s][0] = -1.55; cross['el' + s][2] = 0.6 * X * -1
        cross['spine'][0] = -0.06; cross['head'][0] = -0.12; cross['head'][2] = -0.25
        laugh = base_pose(); r = math.sin(f * 1.3)
        laugh['shL'][0] = -1.45; laugh['shL'][1] = 0.0; laugh['shL'][2] = -0.3; laugh['elL'][0] = -0.1; laugh['wrL'][0] = 0.0
        laugh['shR'][0] = -0.5; laugh['shR'][1] = 0.4; laugh['elR'][0] = -1.6
        laugh['spine'][0] = -0.2 + 0.06 * r; laugh['head'][0] = -0.3 + 0.08 * r; laugh['head'][2] = -0.3
        p = mixp(cross, laugh, lg); p = idle(p, f, 0.8)
        loc[2] = 0.015 * abs(r) * lg
        ex = expm('smug', 'laugh', lg); flap = lg * (0.55 + 0.45 * abs(r))
        look = (0.012, 0)
    elif T['s4'] <= f < T['s5']:
        x0 = 0.0; v = 0.3; rz = math.pi / 2
        if f < T['go']:
            p['spine'][0] = 0.4; p['hipL'][0] = -0.5; p['knL'][0] = 0.7; p['knR'][0] = 0.35; p['hipR'][0] = 0.15
            p['shL'][0] = 0.4; p['shR'][0] = -0.4; p['elL'][0] = p['elR'][0] = -0.6
            loc = [x0, 0.6, -0.08]; ex = expm('smug', 'smug', 0)
        else:
            g = f - T['go']; fin = (20.0 - x0) / v
            if g < fin + 14:
                q, bob = run_pose(g, 12, 0.9, 0.35); p = q; loc = [x0 + g * v * (1 - 0.5 * ss(fin, fin + 14, g)), 0.6, bob]
                ex = expm('grin', 'grin', 0)
            else:
                xs = x0 + fin * v + 14 * v * 0.75
                win = base_pose(); r = math.sin(f * 0.6)
                win['shL'][0] = -2.6; win['shR'][0] = -2.6; win['shL'][1] = -0.3; win['shR'][1] = 0.3
                win['elL'][0] = -0.2; win['elR'][0] = -0.2; win['spine'][0] = -0.15; win['head'][0] = -0.25
                p = win; loc = [xs, 0.6, 0.12 * abs(r)]; rz = math.pi / 2 - 1.2
                ex = expm('laugh', 'laugh', 0); flap = 0.6 + 0.4 * abs(r)
    elif f >= T['s7']:
        g = f - T['s7']; rz = math.pi / 2
        if f < T['s7b']:
            v = 0.32; q, bob = run_pose(g, 12, 0.9, 0.35); p = q
            loc = [14.0 + g * v, 0.6, bob]
            look_back = ss(20, 30, g)
            p['head'][2] = -0.9 * look_back; ex = expm('grin', 'shocked', ss(18, 28, g))
        else:
            h = f - T['s7b']
            q, bob = run_pose(f, 13, lerp(0.85, 0.5, ss(0, 40, h)), 0.3); p = q
            loc = [60 - 9 + h * 0.3, 0.6, bob]
            ex = expm('shocked', 'panting', ss(10, 40, h))
    return p, loc, rz, ex, look, flap

# --- argolas soltas: trajetoria balistica a partir do pulso/tornozelo no instante de soltar
REL = [('wL', T['r1'], (1.3, -0.5, 1.4)), ('wR', T['r2'], (-1.3, -0.5, 1.4)), ('aL', T['r3'], (0.4, -1.3, 1.6)), ('aR', T['r4'], (-0.5, -1.2, 1.6))]

def key(obj, path, idx, vals, interp=1):
    ad = obj.animation_data or obj.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(obj.name + 'A')
    fc = ad.action.fcurves.find(path, index=idx) or ad.action.fcurves.new(path, index=idx)
    n = len(vals); fc.keyframe_points.add(n)
    co = []
    for i, v in enumerate(vals): co += [i, v]
    fc.keyframe_points.foreach_set('co', co)
    fc.keyframe_points.foreach_set('interpolation', [interp] * n)
    fc.update()

def animate_char(J, fn, has_flap):
    rec = {j: [[], [], []] for j in JOINTS}; RL = [[], [], []]; RZ = []
    EYE = [[], []]; PUP = [[], []]; BR = [[], []]; MO = {k: [] for k in ('smile', 'frown', 'open', 'o')}
    seed = hash(J['root'].name) % 1000
    for f in range(NF):
        out = fn(f)
        if has_flap: p, loc, rz, ex, look, flap = out
        else: p, loc, rz, ex, look = out; flap = 0.0
        for j in JOINTS:
            for i in range(3): rec[j][i].append(p[j][i])
        for i in range(3): RL[i].append(loc[i])
        RZ.append(rz)
        bt, bh, eo, pz, sm, fr, op, oo = ex
        b = blink(f, seed)
        EYE[0].append(max(0.06, eo * b)); EYE[1].append(1.0)
        PUP[0].append(look[0]); PUP[1].append(look[1] + pz)
        BR[0].append(bt); BR[1].append(bh)
        op2 = max(op, flap)
        MO['smile'].append(sm * (1 - min(1, op2 * 1.5))); MO['frown'].append(fr * (1 - min(1, op2 * 1.5)))
        MO['open'].append(op2); MO['o'].append(oo)
    for j in JOINTS:
        for i in range(3): key(J[j], 'rotation_euler', i, rec[j][i])
    for i in range(3):
        key(J['root'], 'location', i, RL[i])
    key(J['root'], 'rotation_euler', 2, RZ)
    for s, X in (('L', 1), ('R', -1)):
        key(J['eye' + s], 'scale', 2, EYE[0])
        base = J['pup' + s].location.copy()
        key(J['pup' + s], 'location', 0, [base.x + v for v in PUP[0]])
        key(J['pup' + s], 'location', 2, [base.z + v for v in PUP[1]])
        bb = J['brow' + s].location.copy()
        key(J['brow' + s], 'rotation_euler', 1, [v * X for v in BR[0]])
        key(J['brow' + s], 'location', 2, [bb.z + v for v in BR[1]])
    for k, arr in MO.items():
        e = J['m_' + k]
        if k == 'open':
            key(e, 'scale', 0, [min(1, v * 3) for v in arr]); key(e, 'scale', 1, [min(1, v * 3) for v in arr]); key(e, 'scale', 2, [max(0.0, v) for v in arr])
            base = e.location.copy(); key(e, 'location', 2, [base.z - 0.012 * v for v in arr])
        else:
            for i in range(3): key(e, 'scale', i, arr)

animate_char(V, pose_V, False)
animate_char(R, pose_R, True)
bpy.context.view_layer.update()

# argolas presas somem no instante em que soltam
for name, fr, vel in REL:
    key(VR[name], 'scale', 0, [1.0 if f < fr else 0.0 for f in range(NF)], 0)
    key(VR[name], 'scale', 1, [1.0 if f < fr else 0.0 for f in range(NF)], 0)
    key(VR[name], 'scale', 2, [1.0 if f < fr else 0.0 for f in range(NF)], 0)

LAND = []
for i, (name, fr, vel) in enumerate(REL):
    sc.frame_set(fr); bpy.context.view_layer.update()
    p0 = VR[name].matrix_world.translation.copy()
    X, Y, Z, RX = [], [], [], []
    pos = p0.copy(); v = Vector(vel); landed = None; rot = 0.0; zr = 0.028 if i < 2 else 0.032
    for f in range(NF):
        if f < fr:
            X.append(0); Y.append(-300); Z.append(0); RX.append(0); continue
        if landed is None:
            dt = 1 / FPS; v.z -= 9.8 * dt; pos += v * dt; rot += 0.45
            if pos.z <= zr:
                pos.z = zr; landed = f; LAND.append((f, pos.copy()))
        sink = 0.0
        if landed is not None:
            hb = f - landed; bounce = max(0, 0.08 * math.sin(min(math.pi, hb / 4 * math.pi))) if hb < 4 else 0
            sink = -0.015 * ss(T['s6'] + 4, T['s6'] + 30, f)
            X.append(pos.x); Y.append(pos.y); Z.append(zr + bounce + sink); RX.append(0.0)
        else:
            X.append(pos.x); Y.append(pos.y); Z.append(pos.z); RX.append(rot)
    o = FREE[i]
    key(o, 'location', 0, X); key(o, 'location', 1, Y); key(o, 'location', 2, Z); key(o, 'rotation_euler', 0, RX)

# rachaduras: pequenas no pouso, crescem na frase "racha o chao"
for i, (lf, lp) in enumerate(LAND):
    o = CRACK[i]; o.location = (lp.x, lp.y, 0.004); o.rotation_euler = (0, 0, i * 1.3)
    s = [0.0 if f < lf else (0.45 * ss(lf, lf + 3, f) + 1.4 * ss(T['s6'] + 3, T['s6'] + 22 + i * 3, f)) for f in range(NF)]
    key(o, 'scale', 0, s); key(o, 'scale', 1, s); key(o, 'scale', 2, [1.0] * NF)

# poeira: no pouso de cada argola, no "racha o chao" e nos passos do sprint
puffs = []
for lf, lp in LAND: puffs += [(lf, lp, 4, 0.18)]
for lf, lp in LAND: puffs += [(T['s6'] + 4, lp, 4, 0.32)]
for k in range(6): puffs += [(T['s7'] + 2 + k * 6, None, 2, 0.22)]
dust_tracks = [[[], [], [], []] for _ in DUST]
assign = []
di = 0
for (pf, pp, n, sz) in puffs:
    for j in range(n):
        assign.append((di % len(DUST), pf, pp, sz, j)); di += 1
for d in range(len(DUST)):
    X, Y, Z, S = [0.0] * NF, [-300.0] * NF, [0.0] * NF, [0.0] * NF
    for (k, pf, pp, sz, j) in assign:
        if k != d: continue
        rnd = random.Random(pf * 31 + j)
        ang = rnd.uniform(0, 2 * math.pi); spd = rnd.uniform(0.6, 1.3)
        for f in range(pf, min(NF, pf + 24)):
            t = (f - pf) / 24
            if pp is None:
                sc.frame_set(f) if False else None
                hx = None
            if pp is None:
                gx = 10.0 + sum(lerp(0.0, 0.6, ss(0, 14, kk)) for kk in range(pf - T['s7'])) - 0.3
                base = Vector((gx, -0.6, 0.05))
            else:
                base = pp
            X[f] = base.x + math.cos(ang) * spd * t * (0.6 if pp is not None else 0.3) - (0.6 * t if pp is None else 0)
            Y[f] = base.y + math.sin(ang) * spd * t * 0.6
            Z[f] = base.z + 0.05 + 0.35 * t
            S[f] = sz * (0.5 + 1.2 * t) * (1 - ss(0.55, 1.0, t))
    o = DUST[d]
    key(o, 'location', 0, X); key(o, 'location', 1, Y); key(o, 'location', 2, Z)
    for i in range(3): key(o, 'scale', i, S)

# linhas de velocidade presas ao heroi no sprint
for i, o in enumerate(SPEED):
    rnd = random.Random(i)
    oy = rnd.uniform(-0.9, 0.5); oz = rnd.uniform(0.2, 1.9); ln = rnd.uniform(0.6, 1.6); ph = rnd.uniform(0, 1)
    X, Y, Z, S = [], [], [], []
    for f in range(NF):
        on = f >= T['s7'] + 8
        if not on: X.append(0); Y.append(-300); Z.append(0); S.append(0); continue
        sc_f = (f - T['s7']) % 9 / 9
        p, loc, rz, ex, look = pose_V(f)
        X.append(loc[0] - 1.2 - ln - sc_f * 2.5 - ph); Y.append(loc[1] + oy); Z.append(oz); S.append(ln)
    key(o, 'location', 0, X); key(o, 'location', 1, Y); key(o, 'location', 2, Z); key(o, 'scale', 2, S)

# torcida balanca
for o, ph in CROWD:
    key(o, 'location', 2, [0.06 * abs(math.sin(f / 7 + ph * 2.1)) * (2.5 if T['s7'] <= f else 1.0) for f in range(NF)])

# ---------------------------------------------------------------- camera por plano
def cam_at(f):
    shake = 0.0
    if f < T['s2']:
        t = ss(0, T['s2'], f)
        c = (lerp(0.5, 0.12, t), lerp(-3.6, -2.0, t), lerp(1.05, 1.42, t)); g = (0, 0, lerp(1.05, 1.32, t)); lens = 35
    elif f < T['s3']:
        g_ = f - T['s2']; t = ss(T['num'] - T['s2'] + 8, T['num'] - T['s2'] + 28, g_)
        c = (lerp(-0.8, 0.2, t), lerp(-1.9, -3.4, t), lerp(1.45, 1.15, t)); g = (lerp(-0.2, 0, t), lerp(-0.35, 0, t), lerp(1.3, 0.95, t)); lens = lerp(30, 35, t)
        if T['num'] + 6 <= f < T['num'] + 16: shake = 0.03 * (1 - (f - T['num'] - 6) / 10)
    elif f < T['s4']:
        t = ss(T['s3'], T['s4'], f); push = ss(T['laugh'], T['laugh'] + 40, f)
        c = (lerp(-0.05, 0.15, t) + 0.1 * push, lerp(-4.6, -4.2, t) + 0.3 * push, 1.25); g = (0.05 + 0.1 * push, 0.1, 1.05); lens = 32
    elif f < T['perde']:
        pv, lv, _, _, _ = pose_V(f); pr, lr, _, _, _, _ = pose_R(f)
        x = lv[0] + 0.15
        c = (x - 0.2, -6.4, 1.2); g = (x + 0.1, 0.0, 0.95); lens = 30
    elif f < T['s5']:
        pv, lv, _, _, _ = pose_V(f)
        c = (lv[0] - 3.0, -1.45, 1.35); g = (lv[0] + 8.0, 0.4, 0.9); lens = 30
    elif f < T['s6']:
        t = ss(T['s5'], T['s6'], f)
        c = (8 + lerp(-0.9, 0.7, t), lerp(-4.5, -4.2, t), 1.1); g = (8, -0.6, 0.95); lens = 35
    elif f < T['s7']:
        t = ss(T['s6'], T['s7'], f)
        c = (8 + lerp(0.7, -0.4, t), -3.4, lerp(0.42, 0.6, t)); g = (8, -0.7, lerp(0.3, 0.7, t)); lens = 20
        if T['s6'] + 3 <= f < T['s6'] + 28: shake = 0.06 * (1 - (f - T['s6'] - 3) / 25)
    elif f < T['s7b']:
        pv, lv, _, _, _ = pose_V(f)
        c = (lv[0] - 0.4, -5.2, 0.9); g = (lv[0] + 0.6, -0.3, 0.95); lens = 28
        if f < T['s7'] + 10: shake = 0.04 * (1 - (f - T['s7']) / 10)
    else:
        pv, lv, _, _, _ = pose_V(f); h = f - T['s7b']
        d = lerp(3.4, 2.6, ss(0, 60, h))
        c = (lv[0] + d, lerp(-1.4, -1.0, ss(0, 90, h)), 0.75); g = (lv[0], -0.4, 1.05); lens = 30
    if shake:
        r = random.Random(f)
        c = (c[0] + r.uniform(-shake, shake), c[1] + r.uniform(-shake, shake), c[2] + r.uniform(-shake, shake))
    return c, g, lens

CX, CY, CZ, GX, GY, GZ, LN = [], [], [], [], [], [], []
for f in range(NF):
    c, g, lens = cam_at(f)
    CX.append(c[0]); CY.append(c[1]); CZ.append(c[2]); GX.append(g[0]); GY.append(g[1]); GZ.append(g[2]); LN.append(lens)
key(cam, 'location', 0, CX); key(cam, 'location', 1, CY); key(cam, 'location', 2, CZ)
key(tgt, 'location', 0, GX); key(tgt, 'location', 1, GY); key(tgt, 'location', 2, GZ)
cam_d.animation_data_create(); cam_d.animation_data.action = bpy.data.actions.new('camA')
fc = cam_d.animation_data.action.fcurves.new('lens'); fc.keyframe_points.add(NF)
co = []
for i, v in enumerate(LN): co += [i, v]
fc.keyframe_points.foreach_set('co', co); fc.update()

# ---------------------------------------------------------------- render
sc.render.engine = 'BLENDER_EEVEE'
sc.eevee.taa_render_samples = int(os.environ.get('SAMPLES', '10'))
sc.eevee.use_gtao = True; sc.eevee.gtao_distance = 0.4
sc.eevee.use_soft_shadows = True; sc.eevee.shadow_cascade_size = '2048'
sun.data.shadow_cascade_max_distance = 40; sun.data.shadow_cascade_count = 4
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = int(os.environ.get('PCT', '100'))
sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = NF - 1
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
sc.render.filter_size = 1.2
OUT = os.environ.get('OUT', os.path.join(HERE, 'frames'))
os.makedirs(OUT, exist_ok=True)
if MODE == 'render':
    sc.render.filepath = os.path.join(OUT, 'f_'); sc.render.use_overwrite = False; sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
else:
    fs = [int(x) for x in (argv[1] if len(argv) > 1 else '60').split(',')]
    for f in fs:
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, 'still_%04d.jpg' % f)
        bpy.ops.render.render(write_still=True)
    if '--save' in argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'cena3d.blend'))

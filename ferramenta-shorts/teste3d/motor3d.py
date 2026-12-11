"""MOTOR 3D (E SE): personagens toon 3D com esqueleto, rosto animado, efeitos e cenarios, tudo por codigo no Blender.
Importado pelos roteiros 3D (ex.: ep_pesos3d.py). Tudo e' funcao do frame (deterministico)."""
import bpy, bmesh, math, random, os
from mathutils import Matrix, Vector, Euler

FPS = 30
HIDE = (0.0, 0.0, -500.0)
COL = None
NF = 0

def reset(nf):
    global COL, NF
    bpy.ops.wm.read_factory_settings(use_empty=True)
    COL = bpy.context.scene.collection; NF = nf
    return bpy.context.scene

# ------------------------------------------------------------------ util
def ss(a, b, x):
    if b == a: return 1.0 if x >= b else 0.0
    t = max(0.0, min(1.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def lerpv(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))
def tri(x): return max(0.0, 1 - abs(x))
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lin(c): return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

def key(idb, path, idx, pairs, interp='LINEAR'):
    """pairs = [(frame, valor)]; cria/acrescenta a curva"""
    if not pairs: return
    ad = idb.animation_data or idb.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(idb.name + 'A')
    fc = ad.action.fcurves.find(path, index=idx) or ad.action.fcurves.new(path, index=idx)
    n0 = len(fc.keyframe_points); fc.keyframe_points.add(len(pairs))
    co = []
    for f, v in pairs: co += [f, v]
    kp = fc.keyframe_points
    if n0 == 0:
        kp.foreach_set('co', co)
        kp.foreach_set('interpolation', [{'CONSTANT': 0, 'LINEAR': 1, 'BEZIER': 2}[interp]] * len(pairs))
    else:
        for i, (f, v) in enumerate(pairs):
            k = kp[n0 + i]; k.co = (f, v); k.interpolation = interp
    fc.update()

def keyvec(idb, path, frames, vecs, interp='LINEAR'):
    for i in range(len(vecs[0])):
        key(idb, path, i, [(f, v[i]) for f, v in zip(frames, vecs)], interp)

# ------------------------------------------------------------------ materiais
MATS = {}
TEX = {'wood': 1, 'brick': 2, 'stone': 3, 'sand': 4, 'asphalt': 5, 'concrete': 5, 'track': 6, 'fabric': 7, 'metal': 8, 'grass': 9, 'tile': 10, 'plaster': 11}
def toon(name, col, shade=0.62, cool=True, spec=False, flat=False, rim=True, alpha=False, emit=1.0, tex=None):
    k = (name, col, shade, spec, flat, alpha, emit, tex)
    if k in MATS: return MATS[k]
    m = bpy.data.materials.new(name); m.use_nodes = True
    m['tcol'] = col; m['tshade'] = shade; m['tcool'] = int(cool); m['tspec'] = int(spec); m['tflat'] = int(flat); m['trim'] = int(rim); m['talpha'] = (int(alpha) if isinstance(alpha, bool) else float(alpha)); m['temit'] = emit; m['ttex'] = TEX.get(tex, 0) if tex else 0
    nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = emit
    base = lin(hexc(col))
    if flat:
        em.inputs['Color'].default_value = (*base, 1)
    else:
        dif = N.new('ShaderNodeBsdfDiffuse'); s2r = N.new('ShaderNodeShaderToRGB'); bw = N.new('ShaderNodeRGBToBW')
        ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
        sh = tuple(c * shade for c in base)
        if cool: sh = (sh[0] * 0.88, sh[1] * 0.93, min(1, sh[2] * 1.12 + 0.025))
        e = ramp.color_ramp.elements
        e[0].position = 0.0; e[0].color = (*sh, 1); e[1].position = 0.42; e[1].color = (*base, 1)
        if spec:
            hi = e.new(0.86); hi.color = (*[min(1, c * 1.45 + 0.16) for c in base], 1)
        L.new(dif.outputs[0], s2r.inputs[0]); L.new(s2r.outputs['Color'], bw.inputs[0]); L.new(bw.outputs[0], ramp.inputs[0])
        if rim:
            lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.18
            rr = N.new('ShaderNodeValToRGB'); rr.color_ramp.interpolation = 'CONSTANT'
            rr.color_ramp.elements[0].color = (0, 0, 0, 1); rr.color_ramp.elements[1].position = 0.72; rr.color_ramp.elements[1].color = (0.09, 0.09, 0.11, 1)
            L.new(lw.outputs['Facing'], rr.inputs[0])
            add = N.new('ShaderNodeMix'); add.data_type = 'RGBA'; add.blend_type = 'ADD'; add.inputs['Factor'].default_value = 1.0
            L.new(ramp.outputs[0], add.inputs[6]); L.new(rr.outputs[0], add.inputs[7]); L.new(add.outputs[2], em.inputs['Color'])
        else:
            L.new(ramp.outputs[0], em.inputs['Color'])
    if alpha:   # some pelo alpha da COR DO OBJETO (obj.color[3]) -> fumaca/poeira que se desfaz
        oi = N.new('ShaderNodeObjectInfo'); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
        L.new(oi.outputs['Alpha'], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
        m.blend_method = 'BLEND'; m.shadow_method = 'NONE'; m.show_transparent_back = False
    else:
        L.new(em.outputs[0], out.inputs[0])
    MATS[k] = m
    return m

_OL = {}
def outline_mat(col='#1d1418'):
    if col in _OL: return _OL[col]
    m = bpy.data.materials.new('outline'); m.use_nodes = True; m['tcol'] = col; m['tout'] = 1
    n = m.node_tree.nodes; n.clear(); e = n.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*lin(hexc(col)), 1)
    o = n.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0], o.inputs[0]); m.use_backface_culling = True
    _OL[col] = m; return m

# ------------------------------------------------------------------ geometria
def _torus(bm, R, r, seg, mseg=10):
    rings = []
    for i in range(seg):
        a = 2 * math.pi * i / seg; ring = []
        for j in range(mseg):
            b = 2 * math.pi * j / mseg; d = R + r * math.cos(b)
            ring.append(bm.verts.new((d * math.cos(a), d * math.sin(a), r * math.sin(b))))
        rings.append(ring)
    for i in range(seg):
        A, B = rings[i], rings[(i + 1) % seg]
        for j in range(mseg): bm.faces.new((A[j], B[j], B[(j + 1) % mseg], A[(j + 1) % mseg]))

_UID = 0
def _prim(kind, segs):
    """primitivas pela API de dados (bpy.ops fica lento com milhares de objetos na cena)"""
    bm = bmesh.new()
    if kind == 'sphere': bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=max(6, segs // 2), radius=1)
    elif kind in ('cyl', 'cylcap', 'cylinder'): bmesh.ops.create_cone(bm, cap_ends=(kind != 'cyl'), cap_tris=False, segments=segs, radius1=1, radius2=1, depth=2)
    elif kind == 'cone': bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=1, radius2=0, depth=2)
    elif kind == 'cube': bmesh.ops.create_cube(bm, size=2)
    elif kind.startswith('torus'): _torus(bm, 1.0, float(kind.split(':')[1]), segs)
    elif kind == 'plane': bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1)
    elif kind.startswith('grid'):
        n = int(kind.split(':')[1]); bmesh.ops.create_grid(bm, x_segments=n, y_segments=n, size=1)
    global _UID
    _UID += 1; nm = '%s_%d' % (kind.split(':')[0], _UID)
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nm, me); COL.objects.link(o)
    return o

REST = {}
def make(kind, loc, scale=(1, 1, 1), rot=(0, 0, 0), mat=None, ol=0.0, parent=None, smooth=True, segs=24, name=None, cut=None, subsurf=0, olcol='#1d1418', bevel=0.0):
    o = _prim(kind, segs)
    if name: o.name = name
    me = o.data
    me.transform(Euler(rot).to_matrix().to_4x4() @ Matrix.Diagonal((*scale, 1)))
    if bevel > 0:   # quinas chanfradas (nada de caixa crua)
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=2, profile=0.5, affect='EDGES', clamp_overlap=True)
        bm.to_mesh(me); bm.free()
    if cut:
        bm = bmesh.new(); bm.from_mesh(me)
        vs = [v for v in bm.verts if cut(v.co)]
        bmesh.ops.delete(bm, geom=vs, context='VERTS'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    if mat: me.materials.append(mat)
    if subsurf:
        m = o.modifiers.new('ss', 'SUBSURF'); m.levels = subsurf; m.render_levels = subsurf
    if ol > 0:
        if not me.materials: me.materials.append(toon('x', '#ffffff'))
        me.materials.append(outline_mat(olcol))
        o['ol'] = ol; o['olc'] = olcol
        m = o.modifiers.new('ol', 'SOLIDIFY'); m.thickness = ol; m.offset = 1; m.use_flip_normals = True
        m.material_offset = len(me.materials) - 1; m.use_rim = False
    if parent is not None:
        o.parent = parent; o.location = Vector(loc) - REST[parent.name]
    else:
        o.location = loc
    return o

def lathe(prof, loc, mat, segs=20, ol=0.0, parent=None, name=None, smooth=True):
    """peca torneada (perfil [(z, raio)] de baixo para cima): pes de mesa, poste do cais, bigorna, vasos"""
    bm = bmesh.new(); rings = []
    for z, r in prof: rings.append([bm.verts.new((loc[0] + r * math.cos(2 * math.pi * k / segs), loc[1] + r * math.sin(2 * math.pi * k / segs), loc[2] + z)) for k in range(segs)])
    for A, B in zip(rings, rings[1:]):
        for k in range(segs): bm.faces.new((A[k], A[(k + 1) % segs], B[(k + 1) % segs], B[k]))
    for R_, up in ((rings[0], False), (rings[-1], True)):
        f = bm.faces.new(R_ if up else R_[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    global _UID
    _UID += 1; nm = name or 'lathe_%d' % _UID
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(nm, me); COL.objects.link(o)
    if mat: me.materials.append(mat)
    if ol > 0:
        me.materials.append(outline_mat('#1d1418')); o['ol'] = ol; o['olc'] = '#1d1418'
        m = o.modifiers.new('ol', 'SOLIDIFY'); m.thickness = ol; m.offset = 1; m.use_flip_normals = True; m.material_offset = len(me.materials) - 1; m.use_rim = False
    if parent is not None:
        me.transform(Matrix.Translation(-REST[parent.name])); o.parent = parent; o.location = Vector((0, 0, 0))
    return o

def cuff(loc, rin, rout, h, mat, parent=None, name=None, ol=0.01, segs=40, axis='z'):
    """ARGOLA DE FERRO modelada (padrao 09/12): aro grosso com bordas salientes chanfradas, sulco no meio,
    8 rebites de cabeca redonda, dobradica (2 nos + pino) e chapa de trava na frente -- tudo numa malha so'
    (vis() pode escalar 0/1). Medidas reais: rin = furo, rout = face externa, h = altura do aro."""
    bm = bmesh.new(); c = 0.006; lip = 0.012; lh = h * 0.2; hh = h / 2
    prof = [(rin + c, -hh), (rout + lip - c, -hh), (rout + lip, -hh + c), (rout + lip, -hh + lh - c), (rout + lip - c, -hh + lh),
            (rout, -hh + lh + 0.004), (rout, -0.012), (rout - 0.008, -0.004), (rout - 0.008, 0.004), (rout, 0.012), (rout, hh - lh - 0.004),
            (rout + lip - c, hh - lh), (rout + lip, hh - lh + c), (rout + lip, hh - c), (rout + lip - c, hh), (rin + c, hh), (rin, hh - c), (rin, -hh + c)]
    rings = [[bm.verts.new((r * math.cos(2 * math.pi * k / segs), r * math.sin(2 * math.pi * k / segs), z)) for k in range(segs)] for r, z in prof]
    for i in range(len(rings)):
        A, B = rings[i], rings[(i + 1) % len(rings)]
        for k in range(segs): bm.faces.new((A[k], A[(k + 1) % segs], B[(k + 1) % segs], B[k]))
    def blob(kind, M_):
        g = bmesh.new()
        if kind == 's': bmesh.ops.create_uvsphere(g, u_segments=10, v_segments=6, radius=1)
        elif kind == 'c': bmesh.ops.create_cone(g, cap_ends=True, cap_tris=False, segments=12, radius1=1, radius2=1, depth=2)
        else: bmesh.ops.create_cube(g, size=2)
        g.transform(M_); me_ = bpy.data.meshes.new('tmp'); g.to_mesh(me_); g.free(); bm.from_mesh(me_); bpy.data.meshes.remove(me_)
    for k in range(8):   # rebites
        a = 2 * math.pi * (k + 0.5) / 8
        for zz in (-hh + lh * 2.4, hh - lh * 2.4):
            blob('s', Matrix.Translation((rout * math.cos(a), rout * math.sin(a), zz)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Diagonal((0.009, 0.011, 0.011, 1)))
    a = math.pi / 2   # dobradica atras (+y)
    for zz in (-hh * 0.5, hh * 0.5):
        blob('c', Matrix.Translation(((rout + 0.012) * math.cos(a), (rout + 0.012) * math.sin(a), zz)) @ Matrix.Diagonal((0.016, 0.016, hh * 0.42, 1)))
    blob('c', Matrix.Translation(((rout + 0.012) * math.cos(a), (rout + 0.012) * math.sin(a), 0)) @ Matrix.Diagonal((0.007, 0.007, hh * 0.98, 1)))
    a = -math.pi / 2  # chapa de trava na frente (-y) com parafuso
    blob('b', Matrix.Translation((0, -(rout + 0.006), 0)) @ Matrix.Diagonal((h * 0.32, 0.008, hh * 0.55, 1)))
    blob('c', Matrix.Translation((0, -(rout + 0.016), 0)) @ Matrix.Rotation(math.pi / 2, 4, 'X') @ Matrix.Diagonal((0.013, 0.013, 0.006, 1)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if axis == 'x': bm.transform(Matrix.Rotation(math.pi / 2, 4, 'Y'))
    bm.transform(Matrix.Translation(loc))
    global _UID
    _UID += 1; nm = name or 'cuff_%d' % _UID
    me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(nm, me); COL.objects.link(o)
    me.materials.append(mat)
    if ol > 0:
        me.materials.append(outline_mat('#1d1418')); o['ol'] = ol; o['olc'] = '#1d1418'
        m = o.modifiers.new('ol', 'SOLIDIFY'); m.thickness = ol; m.offset = 1; m.use_flip_normals = True; m.material_offset = len(me.materials) - 1; m.use_rim = False
    if parent is not None:
        me.transform(Matrix.Translation(-REST[parent.name])); o.parent = parent; o.location = Vector((0, 0, 0))
    else:
        me.transform(Matrix.Translation(-Vector(loc))); o.location = loc
    return o

def skin_tube(name, prof, axis, mat, root, bones, splits, bw=0.04, ol=0.0, segs=16, olcol='#1d1418', ys=0.94):
    """tubo de revolucao (perfil [(z, raio)] de cima para baixo) em coordenadas de descanso; o player faz o skinning:
    cada vertice segue o osso do seu trecho e mistura suave (largura bw) perto de cada junta"""
    prof = sorted(prof, key=lambda q: -q[0]); zs = []
    for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
        n = max(1, int(math.ceil((z0 - z1) / 0.016)))
        for k in range(n): t = k / n; zs.append((z0 + (z1 - z0) * t, r0 + (r1 - r0) * t))
    zs.append(prof[-1])
    bm = bmesh.new(); rings = []
    for z, r in zs:
        cx = axis(z); rings.append([bm.verts.new((cx + r * math.cos(2 * math.pi * k / segs), r * ys * math.sin(2 * math.pi * k / segs), z)) for k in range(segs)])
    for A, B in zip(rings, rings[1:]):
        for k in range(segs): bm.faces.new((A[k], A[(k + 1) % segs], B[(k + 1) % segs], B[k]))
    for R, z, up in ((rings[0], zs[0][0], True), (rings[-1], zs[-1][0], False)):   # tampas arredondadas
        r = zs[0][1] if up else zs[-1][1]; c = bm.verts.new((axis(z), 0, z + (0.6 if up else -0.6) * r))
        for k in range(segs):
            q = (R[k], R[(k + 1) % segs], c) if not up else (R[(k + 1) % segs], R[k], c)
            bm.faces.new(q[::-1] if up else q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    o.parent = root; o.location = (0, 0, 0)
    o['skin'] = ','.join(bones); o['skz'] = list(splits); o['skw'] = bw
    o['skp'] = [c for b in bones for c in REST[b]]
    if ol > 0: o['ol'] = ol; o['olc'] = olcol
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

def text3d(body, loc, size, col, rot=(math.pi / 2, 0, 0), parent=None, extrude=0.01, flat=True):
    global _UID
    _UID += 1; cu = bpy.data.curves.new('txt%d' % _UID, 'FONT'); t = bpy.data.objects.new('txt%d' % _UID, cu); COL.objects.link(t)
    cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = extrude
    t.rotation_euler = rot; cu.materials.append(toon('txt' + col, col, flat=flat))
    if parent is not None: t.parent = parent; t.location = Vector(loc) - REST[parent.name]
    else: t.location = loc
    return t

def vis(obj, pairs):
    """pairs [(frame, 0/1)] -> escala 0/1 em degrau"""
    for i in range(3): key(obj, 'scale', i, [(f, float(v)) for f, v in pairs], 'CONSTANT')

# ------------------------------------------------------------------ personagem
CAMPOS = lambda f: (0, -10, 1)
CUTS = set()   # quadros de corte (o episodio preenche): transicao suave nunca atravessa corte
BLEND_N = 16   # quadros de mistura entre uma acao e a seguinte
# acao sobreposta: na troca de pose o quadril sai primeiro, o tronco vem atras, depois ombro, cotovelo, mao e cabeca (nada muda tudo junto = robo)
BLEND_DELAY = {'hips': 0, 'hipL': 0, 'hipR': 0, 'knL': 1, 'knR': 1, 'anL': 2, 'anR': 2, 'spine': 2, 'shL': 4, 'shR': 4,
               'neck': 4, 'elL': 6, 'elR': 6, 'head': 6, 'wrL': 8, 'wrR': 8}
def joint_limits(j, v):
    """limites do corpo: braco nao entra no tronco, joelho/cotovelo nao dobram ao contrario, pescoco e cabeca nao viram demais"""
    x, y, z = v; c = lambda a, lo, hi: max(lo, min(hi, a))
    if j == 'spine': return (c(x, -0.5, 1.15), c(y, -0.35, 0.35), c(z, -0.8, 0.8))
    if j == 'neck': return (c(x, -0.45, 0.5), c(y, -0.25, 0.25), c(z, -0.6, 0.6))
    if j == 'head': return (c(x, -0.6, 0.55), c(y, -0.35, 0.35), c(z, -1.0, 1.0))
    if j in ('shL', 'shR'):
        X = 1 if j[-1] == 'L' else -1; inmax = 0.06 + 0.9 * min(1.0, max(0.0, -x) / 1.2)   # braco caido nao cruza o corpo
        y = min(y, inmax) if X > 0 else max(y, -inmax); return (c(x, -3.1, 1.3), c(y, -2.9, 2.9), z)
    if j in ('elL', 'elR'): return (c(x, -2.6, 0.05), y, z)
    if j in ('knL', 'knR'): return (c(x, -0.02, 2.6), y, z)
    if j in ('hipL', 'hipR'):
        X = 1 if j[-1] == 'L' else -1; y = min(y, 0.12) if X > 0 else max(y, -0.12)   # perna nao cruza a outra
        return (c(x, -2.3, 0.75), y, z)
    if j in ('wrL', 'wrR'): return (c(x, -1.3, 1.3), c(y, -0.8, 0.8), z)
    return v
LAG = {'hips': 0.85, 'spine': 0.7, 'neck': 0.6, 'head': 0.5, 'shL': 0.7, 'shR': 0.7, 'elL': 0.5, 'elR': 0.5, 'wrL': 0.4, 'wrR': 0.4,
       'hipL': 0.9, 'hipR': 0.9, 'knL': 0.8, 'knR': 0.8, 'anL': 0.6, 'anR': 0.6}
SPRING = {  # frequencia (Hz), amortecimento, resposta inicial -> cada parte do corpo tem seu peso
    'hips': (2.6, 0.8, 0.0), 'spine': (2.2, 0.7, 0.0), 'neck': (2.4, 0.62, 0.3), 'head': (2.3, 0.55, 0.4),
    'shL': (1.9, 0.6, 0.0), 'shR': (1.9, 0.6, 0.0), 'elL': (2.1, 0.52, 0.0), 'elR': (2.1, 0.52, 0.0), 'wrL': (2.4, 0.45, 0.0), 'wrR': (2.4, 0.45, 0.0),
    'hipL': (3.2, 0.85, 0.0), 'hipR': (3.2, 0.85, 0.0), 'knL': (3.4, 0.85, 0.0), 'knR': (3.4, 0.85, 0.0)}   # pernas: mola firme (peso), sem tremer
JOINTS = ['hips', 'spine', 'neck', 'head', 'shL', 'elL', 'wrL', 'shR', 'elR', 'wrR', 'hipL', 'knL', 'anL', 'hipR', 'knR', 'anR']

EXP = {  # brow tilt, brow h, eye open, pupil z, smile, frown, open, o
    'neutral': (0.0, 0.0, 1.0, 0.0, 0.55, 0, 0, 0), 'worried': (0.38, 0.012, 1.05, 0.0, 0, 0.9, 0, 0),
    'sad': (0.45, -0.004, 0.72, -0.012, 0, 1.0, 0, 0), 'smug': (-0.25, 0.0, 0.6, 0.0, 1.0, 0, 0, 0),
    'laugh': (0.12, 0.014, 0.12, 0.0, 0, 0, 1.0, 0), 'strain': (0.32, -0.006, 0.35, 0.0, 0, 0, 0.45, 0),
    'determined': (-0.42, -0.012, 0.82, 0.0, 0, 0.5, 0.0, 0), 'grit': (-0.45, -0.014, 0.75, 0.0, 0, 0, 0.32, 0),
    'shocked': (0.18, 0.032, 1.3, 0.0, 0, 0, 0, 1.0), 'grin': (-0.1, 0.006, 0.85, 0.0, 0.0, 0, 0.62, 0),
    'panting': (0.3, 0.0, 0.62, -0.006, 0, 0, 0.5, 0), 'happy': (0.0, 0.01, 0.9, 0.0, 1.0, 0, 0, 0),
    'pain': (0.5, -0.01, 0.2, 0.0, 0, 0, 0.55, 0), 'angry': (-0.55, -0.016, 0.8, 0.0, 0, 1.0, 0, 0),
    'scared': (0.5, 0.03, 1.3, 0.0, 0, 0, 0.3, 0.3), 'kind': (0.15, 0.006, 0.7, 0.0, 1.0, 0, 0, 0),
    'serious': (-0.15, -0.004, 0.85, 0.0, 0, 0.3, 0, 0), 'proud': (0.05, 0.01, 0.55, 0.0, 1.0, 0, 0.25, 0),
    'sleep': (0.1, -0.004, 0.06, 0.0, 0, 0, 0.12, 0), 'listen': (0.25, 0.02, 1.15, 0.0, 0, 0, 0, 0.35),
}
EXP2 = {  # palpebra inclinada (+triste/-brava), palpebra de baixo (bochecha sobe), sorriso aberto com dentes, tamanho da pupila, boca de canto
    'neutral': (0, 0.12, 0, 1, 0), 'worried': (0.45, 0, 0, 1, -0.2), 'sad': (0.55, 0, 0, 1.05, 0), 'smug': (-0.15, 0.45, 0.25, 1, 0.8),
    'laugh': (0.1, 0.7, 1.0, 1, 0), 'strain': (-0.35, 0.55, 0.75, 0.9, 0), 'determined': (-0.45, 0.2, 0, 0.95, 0), 'grit': (-0.55, 0.3, 0.7, 0.9, 0.15),
    'shocked': (0, 0, 0, 0.5, 0), 'grin': (-0.05, 0.5, 0.9, 1, 0.25), 'panting': (0.3, 0.2, 0, 1, 0), 'happy': (0, 0.55, 0.45, 1.05, 0),
    'pain': (0.6, 0.6, 0.7, 0.85, -0.3), 'angry': (-0.7, 0.2, 0, 0.8, 0), 'scared': (0.45, 0, 0, 0.55, 0), 'kind': (0.15, 0.55, 0.15, 1.1, 0),
    'serious': (-0.25, 0.15, 0, 0.95, 0), 'proud': (-0.05, 0.5, 0.5, 1, 0.45), 'sleep': (0.1, 0.3, 0, 1, 0), 'listen': (0.2, 0, 0, 1.1, 0.1),
}
for _k, _v in EXP2.items():
    _b = list(EXP[_k])
    if _v[2] > 0.3: _b[6] *= 0.3; _b[4] *= 0.5     # sorriso aberto substitui a boca aberta simples
    EXP[_k] = tuple(_b) + tuple(_v)
EXP3 = {  # boca cerrada com dentes (0..1), rugas: + testa (espanto/medo/tristeza), - entre as sobrancelhas (raiva/forca)
    'neutral': (0, 0), 'worried': (0, 0.6), 'sad': (0, 0.7), 'smug': (0, 0), 'laugh': (0, 0), 'strain': (1.0, -0.8), 'determined': (0, -0.5),
    'grit': (1.0, -0.7), 'shocked': (0, 1.0), 'grin': (0, 0), 'panting': (0, 0.2), 'happy': (0, 0), 'pain': (0.9, -0.4), 'angry': (0.85, -1.0),
    'scared': (0.75, 1.0), 'kind': (0, 0), 'serious': (0, -0.3), 'proud': (0, 0), 'sleep': (0, 0), 'listen': (0, 0.35)}
EXP_FIX = {  # ajustes para a emocao ler de longe (sobrancelha, olho, boca)
    'serious': {5: 0.7, 0: -0.3},
    'happy': {4: 1.0, 9: 0.6, 10: 0.5, 1: 0.012}, 'sad': {0: 0.62, 5: 1.0, 8: 0.6, 2: 0.7}, 'angry': {0: -0.68, 1: -0.02, 8: -0.75, 2: 0.78},
    'shocked': {1: 0.03, 2: 1.35, 7: 1.0, 11: 0.45}, 'scared': {0: 0.55, 1: 0.026, 2: 1.32, 11: 0.5, 6: 0.0}, 'worried': {0: 0.5, 1: 0.016},
    'grit': {0: -0.5, 10: 0.0}, 'strain': {0: 0.2, 10: 0.0, 6: 0.0}, 'pain': {0: 0.55, 10: 0.0, 6: 0.0}}
for _k, _v in EXP3.items():
    _b = list(EXP[_k])
    for _i, _x in EXP_FIX.get(_k, {}).items(): _b[_i] = _x
    EXP[_k] = tuple(_b) + tuple(_v)
def _exp_mix(base_, **over):   # expressao nova a partir de outra (indices: 0 sobrancelha incl., 1 altura, 2 olho aberto, 4 sorriso, 5 boca triste, 6 aberta, 7 'o')
    v = list(EXP[base_])
    for k, x in over.items(): v[int(k[1:])] = x
    return tuple(v)
EXP['confiante'] = _exp_mix('happy', i0=-0.3, i2=0.9, i4=0.85)          # sobrancelha firme + sorriso: decidido e feliz
EXP['curioso'] = _exp_mix('happy', i0=0.2, i1=0.016, i2=1.1, i4=0.6)      # sobrancelha sobe, olho aberto, sorriso leve
EXP['animado'] = _exp_mix('happy', i0=-0.1, i2=1.0, i4=0.6, i6=0.4)        # sorriso de boca aberta
EXP['esforco_feliz'] = _exp_mix('grin', i0=0.28, i1=0.004, i2=0.55)       # forca sorrindo: sobrancelha arqueada, olho apertado, sorriso de dentes
EXP['ofegante_feliz'] = _exp_mix('grin', i0=0.15, i2=0.75, i6=0.75)       # cansado mas feliz: boca aberta sorrindo
OTHER_EXMAP = {'neutral': 'happy', 'serious': 'confiante', 'determined': 'confiante', 'listen': 'curioso'}   # palito: ninguem de cara fechada sem motivo
HERO_EXMAP = {'sad': 'curioso', 'worried': 'curioso', 'determined': 'confiante', 'serious': 'confiante', 'angry': 'confiante',
              'grit': 'animado', 'neutral': 'happy', 'listen': 'curioso', 'strain': 'esforco_feliz', 'panting': 'ofegante_feliz', 'pain': 'esforco_feliz'}   # palito: heroi feliz, nunca de boca virada para baixo
def expv(a, b=None, t=0.0):
    A = EXP[a]; Bv = EXP[b or a]; return tuple(lerp(x, y, t) for x, y in zip(A, Bv))

class Ator:
    def __init__(self, P, cfg):
        self.P = P; self.cfg = cfg; self.segs = []; self.J = {}; self.parts = {}; self.peso = None   # peso(f) -> 0..1 (argolas no corpo)
        self._build(cfg); ATORES.append(self)

    def _build(self, cfg):
        P = self.P; J = self.J
        pal = bool(cfg.get('palito'))
        if pal: cfg = dict(cfg, skin=cfg.get('skin_pal', '#fbf7f0')); self.cfg = cfg   # palito: rosto branco como no modelo antigo
        LINE = toon('palito_line', '#1d1418', shade=0.9)
        sk = toon(P + 'skin', cfg['skin']); sh = toon(P + 'shirt', cfg['shirt']); st = toon(P + 'pants', cfg['pants'])
        hr = toon(P + 'hair', cfg['hair'], shade=0.55, spec=True); shoe = toon(P + 'shoe', cfg['shoe'], spec=True)
        white = toon('white', '#fbfbf8', shade=0.82); dark = toon('dark', '#2a1c20', shade=0.9)
        iris = toon(P + 'iris', cfg.get('iris', '#6b4226'), shade=0.8)
        mouthm = toon('mouth', '#6e1d2a', shade=0.8); tong = toon('tongue', '#e2737e', shade=0.8)
        hi = toon('hi', '#ffffff', flat=True); blush = toon('blush', '#f4a3a0', flat=True)
        metal = toon('metal', '#7d8592', shade=0.5, spec=True); IRONM = toon('ironcuff', '#4a4e57', shade=0.48, spec=True, tex='metal'); sk_d = toon(P + 'skin_d', cfg['skin'], shade=0.75)
        browm = toon(P + 'brow', cfg.get('brow', cfg['hair']), shade=0.7)
        J['root'] = empty(P + 'root', (0, 0, 0))
        J['hips'] = empty(P + 'hips', (0, 0, 0.92), J['root'])
        J['spine'] = empty(P + 'spine', (0, 0, 0.98), J['hips'])
        J['neck'] = empty(P + 'neck', (0, 0, 1.36), J['spine'])
        J['head'] = empty(P + 'head', (0, 0, 1.43), J['neck'])
        HD = J['head']
        if pal:   # boneco palito: cabeca grande (escala fixa num no' entre a cabeca e o rosto; a cabeca continua com o squash animado)
            HD = empty(P + 'hdS', (0, 0, 1.43), J['head']); HD.scale = (PAL_HEAD,) * 3; HD.location.z = 1.66 - 1.43 - 0.23 * PAL_HEAD   # centro da cabeca fica na altura de sempre (encosta no casaco)
        for s, X in (('L', 1), ('R', -1)):
            J['sh' + s] = empty(P + 'sh' + s, (0.235 * X, 0, 1.30), J['spine'])
            J['el' + s] = empty(P + 'el' + s, (0.245 * X, 0, 1.05), J['sh' + s])
            J['wr' + s] = empty(P + 'wr' + s, (0.245 * X, 0, 0.81), J['el' + s])
            J['hip' + s] = empty(P + 'hip' + s, (0.1 * X, 0, 0.86), J['hips'])
            J['kn' + s] = empty(P + 'kn' + s, (0.1 * X, 0, 0.48), J['hip' + s])
            J['an' + s] = empty(P + 'an' + s, (0.1 * X, 0, 0.09), J['kn' + s])
            J['eye' + s] = empty(P + 'eye' + s, (0.088 * X, -0.205, 1.685), HD)
            J['pup' + s] = empty(P + 'pup' + s, (0.088 * X, -0.205, 1.685), J['eye' + s])
            J['brow' + s] = empty(P + 'brow' + s, (0.09 * X, -0.222, 1.77), HD)
            J['slv' + s] = empty(P + 'slv' + s, (0.245 * X, 0, 1.05), J['el' + s])
        J['mouth'] = empty(P + 'mouth', (0, -0.214, 1.555), HD)
        for k in ('smile', 'frown', 'open', 'o'):
            J['m_' + k] = empty(P + 'm_' + k, (0, -0.214, 1.555), J['mouth'])
        OLT = 0.011; longS = cfg.get('sleeves') == 'long'; longP = cfg.get('legs') == 'long'
        if not pal:
            make('sphere', (0, 0.005, 0.9), (0.192, 0.145, 0.13), mat=st, ol=OLT, parent=J['hips'])
            # tronco de adolescente: peito, cintura e ombros arredondados num tubo so' que dobra entre quadril e coluna
            bl = cfg.get('belly', 1)
            torso = [(1.39, .09), (1.37, .135), (1.34, .165), (1.29, .178), (1.21, .176), (1.13, .166 * bl), (1.06, .16 * bl), (1.0, .166 * bl), (0.94, .176)]
            skin_tube(P + 'torso', torso, lambda z: 0.0, sh, root=J['root'], bones=[P + 'hips', P + 'spine'], splits=(1.0,), bw=0.05, ol=OLT, segs=24, ys=0.74)
            if cfg.get('stripe'):
                for X in (1, -1): make('cylcap', (0.155 * X, -0.09, 1.15), (0.012, 0.012, 0.19), mat=toon(P + 'stripe', cfg['stripe'], shade=0.8), parent=J['spine'], segs=8)
            if cfg.get('numero'):
                make('cylcap', (0, -0.15, 1.18), (0.075, 0.075, 0.006), rot=(math.pi / 2, 0, 0), mat=white, parent=J['spine'], segs=20)
                text3d(cfg['numero'], (0, -0.158, 1.18), 0.1, cfg['shirt'], parent=J['spine'], extrude=0.002, flat=False)
            if cfg.get('apron'):
                ap = toon(P + 'apron', cfg['apron'], shade=0.7, spec=True)
                make('cube', (0, -0.158, 1.08), (0.165, 0.012, 0.21), mat=ap, ol=0.008, parent=J['spine'], subsurf=1)
                make('cube', (0, -0.168, 0.74), (0.175, 0.012, 0.17), mat=ap, ol=0.008, parent=J['hips'], subsurf=1)
                for X in (1, -1): make('cyl', (0.1 * X, -0.05, 1.3), (0.012, 0.012, 0.1), rot=(0.5, 0, 0), mat=ap, parent=J['spine'], segs=6)
            make('cylcap', (0, 0, 1.40), (0.064, 0.06, 0.065), mat=sk, ol=OLT, parent=J['neck'], segs=14)
        else:   # palito: casaco curto (tronco), pescoco de traco
            jk = [(1.38, .05), (1.372, .11), (1.36, .15), (1.34, .175), (1.31, .188), (1.27, .19), (1.2, .188), (1.12, .185), (1.04, .183), (0.97, .182), (0.92, .18), (0.89, .174), (0.87, .16), (0.858, .13), (0.852, .08)]
            skin_tube(P + 'torso', jk, lambda z: 0.0, sh, root=J['root'], bones=[P + 'hips', P + 'spine'], splits=(1.0,), bw=0.05, ol=OLT, segs=32, ys=0.72)
            for X in (1, -1): make('sphere', (0.2 * X, 0, 1.29), (0.05, 0.05, 0.05), mat=sh, ol=OLT, parent=J['sh' + ('L' if X > 0 else 'R')], segs=12)   # ombro do casaco
            make('cylcap', (0, 0, 1.40), (0.026, 0.026, 0.06), mat=LINE, parent=J['neck'], segs=10)
            if cfg.get('numero'):
                make('cylcap', (0, -0.152, 1.17), (0.07, 0.07, 0.008), rot=(math.pi / 2, 0, 0), mat=white, parent=J['spine'], segs=20)
                text3d(cfg['numero'], (0, -0.162, 1.17), 0.095, cfg['shirt'], parent=J['spine'], extrude=0.002, flat=False)
            if cfg.get('apron'):
                ap = toon(P + 'apron', cfg['apron'], shade=0.7, spec=True)
                make('cube', (0, -0.138, 1.06), (0.14, 0.01, 0.2), mat=ap, ol=0.008, parent=J['spine'], subsurf=1)
        make('sphere', (0, 0, 1.66), (0.25, 0.24, 0.245), mat=sk, ol=0.012, parent=HD, segs=32)
        for s, X in (('L', 1), ('R', -1)):
            if not pal: make('sphere', (0.246 * X, 0.005, 1.645), (0.025, 0.04, 0.055), mat=sk, ol=0.008, parent=HD, segs=12)
            J['chk' + s] = empty(P + 'chk' + s, (0.13 * X, -0.17, 1.6), HD)   # bochecha: sobe e incha no sorriso (aperta o olho por baixo)
            if cfg.get('blush', True): make('sphere', (0.148 * X, -0.205, 1.6), (0.038, 0.012, 0.022), mat=blush, parent=J['chk' + s], segs=12)
        if not pal: make('sphere', (0, -0.243, 1.62), (0.022, 0.018, 0.02), mat=sk_d, ol=0.006, parent=HD, segs=12)
        hz = 1.665; sty = cfg.get('hairstyle', 'spiky')
        if sty in ('spiky', 'topete', 'short', 'pony'):
            make('sphere', (0, 0.012, hz), (0.268, 0.262, 0.27), mat=hr, ol=0.012, parent=HD, segs=32,
                 cut=lambda c: (c.z < 0.165 and c.y < -0.05) or c.z < -0.12 or (c.y < -0.2 and c.z < 0.16))
        if sty == 'spiky':
            for a, el, ln in ((-0.5, 0.55, 0.12), (-0.2, 0.7, 0.14), (0.15, 0.62, 0.13), (0.45, 0.5, 0.11), (-0.78, 0.5, 0.1), (0.78, 0.5, 0.1), (0, 1.05, 0.13), (-0.3, 1.1, 0.12), (0.35, 1.05, 0.12)):
                d = Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el)))
                make('cone', tuple(Vector((0, 0.01, hz)) + d * 0.24 + d * ln * 0.5), (0.065, 0.05, ln * 0.75), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=hr, ol=0.009, parent=HD, segs=10)
        elif sty == 'topete':
            for a, el, ln in ((-0.35, 0.95, 0.2), (0.0, 1.0, 0.22), (0.35, 0.95, 0.2), (-0.6, 0.6, 0.14), (0.6, 0.6, 0.14), (0, 1.35, 0.16)):
                d = Vector((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el) + 0.35, math.sin(el))).normalized()
                make('cone', tuple(Vector((0, 0.01, hz)) + d * 0.24 + d * ln * 0.45), (0.08, 0.06, ln * 0.8), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=hr, ol=0.009, parent=HD, segs=10)
        elif sty == 'pony':
            make('sphere', (0, 0.25, 1.62), (0.08, 0.08, 0.14), mat=hr, ol=0.009, parent=HD, segs=14)
        elif sty == 'avo':   # careca em cima, cabelo branco dos lados e atras
            make('sphere', (0, 0.02, hz - 0.01), (0.262, 0.255, 0.26), mat=hr, ol=0.011, parent=HD, segs=32,
                 cut=lambda c: c.z > 0.07 or c.z < -0.14 or c.y < -0.07)
            for X in (1, -1):
                make('sphere', (0.23 * X, -0.03, 1.69), (0.06, 0.07, 0.06), mat=hr, ol=0.009, parent=HD, segs=12)
        if cfg.get('mustache'):
            mm = toon(P + 'must', cfg['mustache'], shade=0.75)
            for X in (1, -1): make('sphere', (0.045 * X, -0.236, 1.585), (0.055, 0.022, 0.024), rot=(0, -0.3 * X, 0), mat=mm, ol=0.006, parent=HD, segs=14)
        if cfg.get('glasses'):
            gm = toon('glass', '#3a2c22', shade=0.8)
            for X in (1, -1): make('torus:0.12', (0.088 * X, -0.255, 1.685), (0.072, 0.072, 0.072), rot=(math.pi / 2, 0, 0), mat=gm, parent=HD, segs=20)
            make('cyl', (0, -0.262, 1.69), (0.008, 0.008, 0.02), rot=(0, math.pi / 2, 0), mat=gm, parent=HD, segs=6)
        if cfg.get('cap'):
            cm = toon(P + 'cap', cfg['cap'], shade=0.7)
            make('sphere', (0, 0.01, 1.7), (0.27, 0.265, 0.2), mat=cm, ol=0.01, parent=HD, segs=24, cut=lambda c: c.z < 0.0)
            make('cylcap', (0, -0.27, 1.72), (0.18, 0.12, 0.008), mat=cm, ol=0.008, parent=HD, segs=20)
        bw_ = 1.15 if cfg.get('bushy') else 1.0
        for s, X in (('L', 1), ('R', -1)):
            e = J['eye' + s]; p = J['pup' + s]; ex = 0.088 * X
            make('sphere', (ex, -0.205, 1.685), (0.06, 0.03, 0.078), mat=white, ol=0.006, parent=e, segs=20)
            make('sphere', (ex, -0.226, 1.68), (0.041, 0.02, 0.056), mat=iris, parent=p, segs=20)
            make('sphere', (ex, -0.236, 1.678), (0.022, 0.014, 0.031), mat=dark, parent=p, segs=16)
            make('sphere', (ex - 0.016 * X, -0.248, 1.7), (0.013, 0.006, 0.016), mat=hi, parent=p, segs=10)
            make('sphere', (ex - 0.012 * X, -0.246, 1.662), (0.007, 0.004, 0.007), mat=hi, parent=p, segs=8)
            make('sphere', (ex, -0.214, 1.755), (0.062, 0.012, 0.008), rot=(0, 0.12 * X, 0), mat=dark, parent=e, segs=14)
            make('torus:0.46', (0.09 * X, -0.228, 1.73), (0.064 * bw_, 0.064 * bw_, 0.034 * bw_), rot=(math.pi / 2, 0, 0), mat=browm, ol=0.005, parent=J['brow' + s], segs=20,
                 cut=lambda c: c.z < 0.016)   # arco grosso: forma de sobrancelha de desenho
        for s, X in (('L', 1), ('R', -1)):
            ex = 0.088 * X; ez = 1.685; HL = 0.084
            J['lidU' + s] = empty(P + 'lidU' + s, (ex, -0.205, ez + HL), HD)
            make('sphere', (ex, -0.207, ez), (0.068, 0.036, HL), mat=sk, parent=J['lidU' + s], segs=20, cut=lambda c: c.z < -0.02)
            J['lidD' + s] = empty(P + 'lidD' + s, (ex, -0.205, ez - HL), HD)
            make('sphere', (ex, -0.207, ez), (0.068, 0.036, HL), mat=sk, parent=J['lidD' + s], segs=20, cut=lambda c: c.z > 0.02)
            J['lash' + s] = empty(P + 'lash' + s, (ex, -0.205, ez + HL), HD)
            make('sphere', (ex, -0.205, ez + HL), (0.07, 0.012, 0.0075), mat=dark, parent=J['lash' + s], segs=14)
        J['mouth'].scale = (1.25, 1.0, 1.22)   # boca maior: expressao le no plano aberto
        J['m_grin'] = empty(P + 'm_grin', (0, -0.214, 1.575), J['mouth'])
        make('sphere', (0, -0.214, 1.575), (0.088, 0.026, 0.066), mat=mouthm, ol=0.006, parent=J['m_grin'], segs=24, cut=lambda c: c.z > 0.03)
        make('sphere', (0, -0.231, 1.566), (0.07, 0.012, 0.014), mat=white, parent=J['m_grin'], segs=16)
        make('sphere', (0, -0.228, 1.528), (0.042, 0.012, 0.02), mat=tong, parent=J['m_grin'], segs=14)
        make('torus:0.3', (0, -0.218, 1.575), (0.07, 0.07, 0.055), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_smile'], segs=24, cut=lambda c: c.z > 0.004)
        make('torus:0.3', (0, -0.218, 1.497 if cfg.get('mustache') else 1.525), (0.062, 0.062, 0.05), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_frown'], segs=24, cut=lambda c: c.z < -0.004)
        make('sphere', (0, -0.212, 1.555), (0.056, 0.02, 0.04), mat=mouthm, parent=J['m_open'], segs=20)
        make('sphere', (0, -0.222, 1.534), (0.032, 0.012, 0.015), mat=tong, parent=J['m_open'], segs=14)
        make('sphere', (0, -0.224, 1.585), (0.042, 0.01, 0.009), mat=white, parent=J['m_open'], segs=14)
        make('sphere', (0, -0.214, 1.545), (0.038, 0.018, 0.05), mat=mouthm, parent=J['m_o'], segs=16)
        make('torus:0.25', (0, -0.222, 1.545), (0.04, 0.04, 0.052), rot=(math.pi / 2, 0, 0), mat=dark, parent=J['m_o'], segs=18)
        make('sphere', (0, -0.226, 1.518), (0.022, 0.01, 0.012), mat=tong, parent=J['m_o'], segs=12)
        # C: boca cerrada (raiva, forca, dor, medo): retangulo arredondado com as duas fileiras de dentes
        J['m_cl'] = empty(P + 'm_cl', (0, -0.214, 1.55), J['mouth'])
        make('cube', (0, -0.214, 1.55), (0.078, 0.016, 0.03), mat=mouthm, ol=0.006, parent=J['m_cl'], subsurf=2)
        make('cube', (0, -0.226, 1.561), (0.068, 0.008, 0.011), mat=white, parent=J['m_cl'], subsurf=1)
        make('cube', (0, -0.226, 1.539), (0.066, 0.008, 0.01), mat=white, parent=J['m_cl'], subsurf=1)
        for tx in (-0.04, -0.013, 0.013, 0.04): make('cube', (tx, -0.233, 1.55), (0.0022, 0.002, 0.022), mat=dark, parent=J['m_cl'])
        # F: rugas da testa (espanto/medo/tristeza) e de raiva entre as sobrancelhas
        J['wrU'] = empty(P + 'wrU', (0, -0.2, 1.86), HD)
        for zz, ww in ((1.845, 0.075), (1.875, 0.06)): make('torus:0.12', (0, -0.175 + 0.6 * (zz - 1.845), zz - 0.06), (ww, ww, 0.06), rot=(math.pi / 2, 0, 0), mat=sk_d, parent=J['wrU'], segs=24, cut=lambda c: c.z < 0.035)
        J['wrA'] = empty(P + 'wrA', (0, -0.225, 1.75), HD)
        for X in (1, -1): make('cube', (0.017 * X, -0.226, 1.75), (0.0035, 0.004, 0.022), rot=(0, 0.25 * X, 0), mat=sk_d, parent=J['wrA'])
        rings = {}
        if pal:   # BONECO PALITO 3D: bracos e pernas sao um traco preto (tubo fino com pele nos ossos: dobra no cotovelo/joelho), mao = bolinha, pe = gota preta
            RL = 0.02
            for s, X in (('L', 1), ('R', -1)):
                ax = lambda z, X=X: (0.235 + 0.01 * min(1.0, max(0.0, (1.30 - z) / 0.25))) * X
                prof = [(round(1.32 - 0.04 * k, 3), RL) for k in range(14)] + [(0.78, RL * 0.9)]
                skin_tube(P + 'armK' + s, prof, ax, LINE, root=J['root'], bones=[P + 'sh' + s, P + 'el' + s, P + 'wr' + s], splits=(1.05, 0.80), bw=0.035, ol=0.0, segs=10, ys=1.0)
                make('sphere', (0.245 * X, -0.004, 0.748), (0.052, 0.042, 0.06), mat=LINE, parent=J['wr' + s], segs=18)   # mãozinha preta (luva), maior para ler no plano aberto
                make('sphere', (0.245 * X - 0.014 * X, -0.044, 0.764), (0.021, 0.021, 0.032), rot=(-0.6, 0.3 * X, 0), mat=LINE, parent=J['wr' + s], segs=12)   # polegar
                lx = lambda z, X=X: 0.1 * X
                prof = [(round(0.88 - 0.05 * k, 3), RL * 1.1) for k in range(16)] + [(0.08, RL)]
                skin_tube(P + 'leg' + s, prof, lx, LINE, root=J['root'], bones=[P + 'hip' + s, P + 'kn' + s, P + 'an' + s], splits=(0.48, 0.12), bw=0.04, ol=0.0, segs=10, ys=1.0)
                make('sphere', (0.1 * X, -0.06, 0.04), (0.062, 0.118, 0.042), mat=LINE, parent=J['an' + s], segs=18)   # sapatinho preto
                make('cube', (0.1 * X, -0.055, 0.008), (0.06, 0.112, 0.008), mat=LINE, parent=J['an' + s], subsurf=2)   # sola reta (pisa chapado)
                if cfg.get('argolas'):
                    rings['w' + s] = cuff((0.245 * X, 0, 0.855), 0.04, 0.085, 0.12, IRONM, parent=J['el' + s], ol=0.01)
                    rings['a' + s] = cuff((0.1 * X, 0, 0.2), 0.045, 0.1, 0.14, IRONM, parent=J['kn' + s], ol=0.01)
            self.rings = rings; return
        # PELE NO ESQUELETO: braco e perna sao um tubo continuo que dobra no cotovelo/joelho (o player liga cada vertice
        # aos ossos sh/el/wr e hip/kn/an pelo peso) -> nada de boneco de madeira com pecas soltas
        for s, X in (('L', 1), ('R', -1)):
            make('sphere', (0.235 * X, 0, 1.30), (0.08, 0.076, 0.078), mat=sh, ol=OLT, parent=J['sh' + s], segs=16)
            ax = lambda z, X=X: (0.235 + 0.01 * min(1.0, max(0.0, (1.30 - z) / 0.25))) * X
            arm = [(1.34, .07), (1.30, .076), (1.25, .072), (1.18, .064), (1.11, .059), (1.06, .056), (1.03, .055), (0.99, .059), (0.95, .058), (0.90, .052), (0.85, .045), (0.80, .04), (0.78, .039)]   # ombro, biceps, cotovelo, antebraco e punho
            bones = [P + 'sh' + s, P + 'el' + s, P + 'wr' + s]; spl = (1.05, 0.80)
            if longS:
                skin_tube(P + 'armS' + s, [(z, r + 0.011) for z, r in arm if z >= 1.0], ax, sh, root=J['root'], bones=bones, splits=spl, bw=0.035, ol=OLT)
                skin_tube(P + 'armK' + s, [(z, r) for z, r in arm if z <= 1.10], ax, sk, root=J['root'], bones=bones, splits=spl, bw=0.035, ol=OLT)
            else:
                skin_tube(P + 'armS' + s, [(z, r + 0.012) for z, r in arm if z >= 1.12], ax, sh, root=J['root'], bones=bones, splits=spl, bw=0.035, ol=OLT)
                skin_tube(P + 'armK' + s, [(z, r) for z, r in arm if z <= 1.24], ax, sk, root=J['root'], bones=bones, splits=spl, bw=0.035, ol=OLT)
            if longS:   # manga longa: pivo no cotovelo (encolhe = arregaca)
                make('cyl', (0.245 * X, 0, 0.93), (0.056, 0.056, 0.12), mat=sh, ol=OLT, parent=J['slv' + s], segs=14)
                make('torus:0.35', (0.245 * X, 0, 0.815), (0.056, 0.056, 0.056), mat=toon(P + 'cuff', cfg.get('stripe', cfg['shirt']), shade=0.7), parent=J['slv' + s], segs=16)
            # mao modelada: palma + 4 dedos em 2 falanges (levemente dobrados) + polegar
            W = J['wr' + s]; hx = 0.245 * X
            make('sphere', (hx, -0.004, 0.748), (0.034, 0.05, 0.052), mat=sk, ol=OLT, parent=W, segs=16)
            for fy, fl in ((-0.031, 0.92), (-0.011, 1.0), (0.01, 0.97), (0.029, 0.82)):
                make('sphere', (hx - 0.004 * X, fy, 0.700 - 0.004 * (1 - fl)), (0.0125, 0.0125, 0.024 * fl), rot=(0, 0.25 * X, 0), mat=sk, ol=0.005, parent=W, segs=10)
                make('sphere', (hx - 0.017 * X, fy, 0.663 + 0.01 * (1 - fl)), (0.0115, 0.0115, 0.02 * fl), rot=(0, 0.75 * X, 0), mat=sk, ol=0.005, parent=W, segs=10)
            make('sphere', (hx - 0.016 * X, -0.05, 0.733), (0.015, 0.015, 0.026), rot=(-0.75, 0.35 * X, 0), mat=sk, ol=0.005, parent=W, segs=10)
            make('sphere', (hx - 0.026 * X, -0.068, 0.708), (0.013, 0.013, 0.02), rot=(-1.0, 0.6 * X, 0), mat=sk, ol=0.005, parent=W, segs=10)
            lx = lambda z, X=X: 0.1 * X
            leg = [(0.90, .096), (0.84, .102), (0.76, .097), (0.66, .087), (0.57, .076), (0.51, .069), (0.46, .068), (0.40, .075), (0.33, .076), (0.26, .065), (0.19, .055), (0.13, .05), (0.07, .048)]   # coxa, joelho, panturrilha, tornozelo
            bones = [P + 'hip' + s, P + 'kn' + s, P + 'an' + s]; spl = (0.48, 0.12)
            if longP:
                skin_tube(P + 'leg' + s, [(z, r + 0.013) for z, r in leg if z >= 0.1], lx, st, root=J['root'], bones=bones, splits=spl, bw=0.04, ol=OLT)
            else:
                skin_tube(P + 'legS' + s, [(z, r + 0.014) for z, r in leg if z >= 0.62], lx, st, root=J['root'], bones=bones, splits=spl, bw=0.04, ol=OLT)
                skin_tube(P + 'legK' + s, [(z, r) for z, r in leg if 0.14 <= z <= 0.70], lx, sk, root=J['root'], bones=bones, splits=spl, bw=0.04, ol=OLT)
                skin_tube(P + 'sock' + s, [(z, r + 0.006) for z, r in leg if z <= 0.22], lx, white, root=J['root'], bones=bones, splits=spl, bw=0.04, ol=OLT)
            # tenis modelado: solado, biqueira, calcanhar, lingua, cadarco e faixa lateral
            A = J['an' + s]; fx = 0.1 * X
            make('cube', (fx, -0.05, 0.017), (0.074, 0.142, 0.019), mat=white, ol=0.007, parent=A, subsurf=2)
            make('sphere', (fx, -0.112, 0.05), (0.068, 0.078, 0.048), mat=shoe, ol=0.01, parent=A, segs=18)
            make('sphere', (fx, 0.022, 0.066), (0.066, 0.068, 0.068), mat=shoe, ol=0.01, parent=A, segs=18)
            make('sphere', (fx, -0.045, 0.072), (0.064, 0.085, 0.055), mat=shoe, ol=0.01, parent=A, segs=18)
            make('sphere', (fx, -0.05, 0.112), (0.034, 0.06, 0.022), rot=(-0.35, 0, 0), mat=white, ol=0.005, parent=A, segs=12)
            for k in range(3):
                make('cyl', (fx, -0.082 + 0.024 * k, 0.106 + 0.009 * k), (0.004, 0.004, 0.04), rot=(0, math.pi / 2, 0), mat=white, ol=0.003, parent=A, segs=6)
            make('sphere', (fx + 0.048 * X, -0.03, 0.055), (0.022, 0.07, 0.011), rot=(0.25, 0, 0), mat=white, parent=A, segs=12)
            make('torus:0.3', (fx, 0.0, 0.128), (0.06, 0.06, 0.05), mat=shoe, ol=0.006, parent=A, segs=16)
            if cfg.get('argolas'):
                rings['w' + s] = cuff((0.245 * X, 0, 0.855), 0.056, 0.098, 0.13, IRONM, parent=J['el' + s], ol=0.01)   # argola de ferro modelada
                rings['a' + s] = cuff((0.1 * X, 0, 0.2), 0.07, 0.122, 0.15, IRONM, parent=J['kn' + s], ol=0.01)
        self.rings = rings

    # ------------ linha do tempo
    def seg(self, f0, f1, act, at=(0, 0, 0), rz=0.0, expr='neutral', **kw):
        """act(g, f, d) -> pose dict (+ chaves especiais 'dz','dx','dy','drz','rx','ry'); at = posicao (ou funcao f->(x,y,z)); expr str ou [(g, nome)]"""
        em = self.cfg.get('exmap')
        if em: expr = em.get(expr, expr) if isinstance(expr, str) else [(gg, em.get(nm, nm)) for gg, nm in expr]
        d = dict(f0=f0, f1=f1, act=act, at=at, rz=rz, expr=expr); d.update(kw)
        if 'per' in kw and 'autostep' not in kw and callable(at):   # toda corrida: passada presa ao chao (sem moonwalk)
            try:
                q0, q1 = at(f0), at(max(f0, f1 - 1))
                if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) > 1.0: d['autostep'] = (kw['per'], 0.71 + 3.25 * kw.get('amp', 0.9))
            except Exception: pass
        self.segs.append(d); return d

    def state(self, f, nofaces=False):
        for d in self.segs:
            if d['f0'] <= f < d['f1']:
                g = f - d['f0']; d['_w'] = self.peso(f) if self.peso else 0.0
                if d.get('autostep') and callable(d['at']):   # fase da passada = distancia andada / tamanho da passada
                    cache = d.setdefault('_dist', {}); per, L = d['autostep']
                    if f not in cache:
                        fs = d['f0']; acc = 0.0; pv = d['at'](fs)
                        for ff in range(fs, f + 1):
                            if ff in cache: acc = cache[ff]; pv = d['at'](ff); continue
                            q = d['at'](ff); acc += math.hypot(q[0] - pv[0], q[1] - pv[1]); pv = q; cache[ff] = acc
                    d['_gs'] = cache[f] / L * per
                p = d['act'](g, f, d)
                if d['_w'] > 0 and not d.get('noheavy'): p = heavy(p, d, d['_w'], g, f)
                at = d['at'](f) if callable(d['at']) else d['at']
                rz = d['rz'](f) if callable(d['rz']) else d['rz']
                if 'face' in d and not nofaces:   # vira para um ponto (ou para a camera) + desvio
                    tg = d['face'](f) if callable(d['face']) else d['face']
                    if isinstance(tg, str): tg = CAMPOS(f)
                    dx, dy = tg[0] - at[0], tg[1] - at[1]
                    w = d.get('tocam', 0.0)
                    if w:   # mistura: olha o parceiro mas abre o corpo para a camera
                        cp = CAMPOS(f); n1 = math.hypot(dx, dy) or 1; cx, cy = cp[0] - at[0], cp[1] - at[1]; n2 = math.hypot(cx, cy) or 1
                        dx, dy = dx / n1 * (1 - w) + cx / n2 * w, dy / n1 * (1 - w) + cy / n2 * w
                    rz = math.atan2(dx, -dy) + math.radians(d.get('off', 0))
                ex = d['expr']
                if isinstance(ex, str): ev = expv(ex)
                else:
                    ev = expv(ex[0][1]); prev = ex[0][1]
                    for gg, nm in ex[1:]:
                        if g >= gg: ev = expv(prev, nm, ss(gg, gg + 10, g)); prev = nm
                flap = d['flap'](g) if 'flap' in d else 0.0
                look = d['look'](g) if callable(d.get('look')) else d.get('look', (0, 0))
                return p, at, rz, ev, flap, look, d
        return None

    def bake(self, seed=1):
        J = self.J; fr_on = []; R = {j: [] for j in JOINTS}; GZ = []; RL = []; RZ = []; RX = []; RY = []; SC = []
        EYE = []; PUP = []; BR = []; LID = []; MW = []; PS = []; MK = []; HS = []; CHK = []; CLW = []; MO = {k: [] for k in ('smile', 'frown', 'open', 'o', 'grin')}; SEGID = []
        rnd = random.Random(seed); blinks = []; t = 0
        while t < NF: t += rnd.randint(55, 110); blinks.append(t)
        hidden = []; BL = None; lastex = None; lastev = None; evx = None; evv = None; evt_prev = None; acc_f = -999
        ph = [rnd.uniform(0, 6.28) for _ in range(8)]
        lph = [rnd.uniform(0, 6.28) for _ in range(40)]; lspd = rnd.uniform(0.85, 1.15)   # camada de vida: cada personagem com seu ritmo
        prev_raw = None; still_s = 1.0
        ZSM = [None]
        ACTS = [] if os.environ.get("NOACTS") else make_acts(rnd, NF); speech_s = 0.0; beat_s = 0.0; prev_flap = 0.0; SPR = {}
        # micro-movimento dos olhos (sacadas): alvo novo a cada 0.8-3 s, chega em 4 quadros
        sac = []; t = 0; cur_s = (0.0, 0.0)
        while t < NF:
            n = rnd.randint(25, 90); nxt = (rnd.uniform(-0.007, 0.007), rnd.uniform(-0.004, 0.004)); sac.append((t, cur_s, nxt)); cur_s = nxt; t += n
        def saccade(f):
            v = (0.0, 0.0)
            for t0, a, b_ in sac:
                if t0 > f: break
                k = ss(t0, t0 + 4, f); v = (lerp(a[0], b_[0], k), lerp(a[1], b_[1], k))
            return v
        for f in range(NF):
            st = self.state(f)
            if st is None: hidden.append(f); continue
            p, at, rz, ev, flap, look, d = st
            fr_on.append(f)
            contig = (fr_on[-2] if len(fr_on) > 1 else -9) == f - 1 and f not in CUTS
            newseg = (SEGID[-1] if SEGID else None) is not d or not contig
            SEGID.append(d)
            raw = {j: tuple(p.get(j, (0, 0, 0))) for j in JOINTS}
            # ---- camada de vida (organica, nunca repete): respiracao, peso, cotovelos soltos, balanco do tronco e da cabeca
            mv_ = sum(abs(raw[j][i] - prev_raw[j][i]) for j in JOINTS for i in range(3)) if prev_raw is not None else 0.0
            prev_raw = raw; still_s += ((1.0 - min(1.0, mv_ / 0.12)) - still_s) * 0.08
            speech_s += ((1.0 if flap > 0.15 else 0.0) - speech_s) * (0.2 if flap > 0.15 else 0.04)
            if flap - prev_flap > 0.25: beat_s = 1.0            # silaba forte: batida
            beat_s *= 0.86; prev_flap = flap
            if d.get('life', True): raw = life_layer(raw, f * lspd, lph, still_s, loco_of(d, raw), ACTS, speech_s, beat_s)
            # pelve inclina para o lado, pernas ficam no prumo (senao o corpo inteiro tomba de lado)
            hy = raw['hips'][1]
            if hy: raw = dict(raw); raw['hipL'] = (raw['hipL'][0], raw['hipL'][1] - hy, raw['hipL'][2]); raw['hipR'] = (raw['hipR'][0], raw['hipR'][1] - hy, raw['hipR'][2])
            rl = (at[0] + p.get('dx', 0), at[1] + p.get('dy', 0), at[2] + p.get('dz', 0))
            rzz = rz + p.get('drz', 0); rxx = p.get('rx', 0); ryy = p.get('ry', 0)
            if newseg:
                BL = None
                dl = tuple(RL[-1][i] - rl[i] for i in range(3)) if RL else (9, 9, 9)
                if contig and math.sqrt(sum(x * x for x in dl)) < 0.3:   # troca de acao sem corte: a pose anterior escorre para a nova (sem salto); personagem que muda de lugar = corte de cena, sem deslizar
                    dzr = (RZ[-1] - rzz + math.pi) % (2 * math.pi) - math.pi
                    BL = dict(f0=f, j={j: tuple(R[j][-1][i] - raw[j][i] for i in range(3)) for j in JOINTS},
                              rl=dl if math.sqrt(sum(x * x for x in dl)) < 1.2 else (0, 0, 0), rz=dzr, rx=RX[-1] - rxx, ry=RY[-1] - ryy,
                              ev=tuple(a - b_ for a, b_ in zip(lastev, ev)))
            w = 0.0
            if BL:
                w = 1 - ss(BL['f0'], BL['f0'] + BLEND_N, f)
                if f > BL['f0'] + BLEND_N + 8: BL = None; w = 0.0
            for j in JOINTS:
                cur = raw[j]
                if BL:
                    wj = 1 - ss(BL['f0'] + BLEND_DELAY[j], BL['f0'] + BLEND_DELAY[j] + BLEND_N, f)
                    if wj > 0: cur = tuple(cur[i] + BL['j'][j][i] * wj for i in range(3))
                sp = SPR.get(j)
                if j in SPRING and d.get('lag', True) and contig and sp is not None:   # mola de 2a ordem: acelera, passa um pouco e assenta
                    fq, zz, rr = SPRING[j]
                    if loco_of(d, raw): fq *= 2.2; zz = max(zz, 0.8)
                    k1 = zz / (math.pi * fq); k2 = 1 / (2 * math.pi * fq) ** 2; k3 = rr * zz / (2 * math.pi * fq); T = 1 / 30.0
                    k2 = max(k2, T * T / 2 + T * k1 / 2, T * k1)
                    y, yd, xp = sp; xd = [(cur[i] - xp[i]) / T for i in range(3)]
                    y = [y[i] + T * yd[i] for i in range(3)]
                    yd = [yd[i] + T * (cur[i] + k3 * xd[i] - y[i] - k1 * yd[i]) / k2 for i in range(3)]
                    SPR[j] = (y, yd, cur); cur = tuple(y)
                else:
                    SPR[j] = (list(cur), [0.0, 0.0, 0.0], cur)
                R[j].append(joint_limits(j, cur))
            if w:
                rl = tuple(rl[i] + BL['rl'][i] * w for i in range(3)); rzz += BL['rz'] * w; rxx += BL['rx'] * w; ryy += BL['ry'] * w
                ev = tuple(a + b_ * w for a, b_ in zip(ev, BL['ev']))
            # fisica: depois das molas, o ponto do corpo mais baixo (pe, joelho, bumbum, costas) encosta no piso real;
            # so' o pulo (dz > 0 de pe, ou 'air') tira do chao. Nunca flutua, nunca afunda, sentado/ajoelhado apoia certo.
            if d.get('ground', True):
                fin = {j: R[j][-1] for j in JOINTS}; rot = abs(rxx) > 1e-3 or abs(ryy) > 1e-3
                air = p.get('air', 0.0 if rot else max(p.get('dz', 0.0), 0.0))
                sc_ = d.get('scale', 1.0)
                if callable(d.get('at')):
                    tz = at[2] + air - contact_low(fin, rxx, ryy) * sc_
                    if loco_of(d, p) and contig and ZSM[0] is not None:   # corrida: corpo em altura suave (sem afundar a cada passo); pe so' nao atravessa o chao
                        ZSM[0] += (0.45 if tz > ZSM[0] else 0.06) * (tz - ZSM[0]); tz = max(tz, ZSM[0])   # envelope: sobe junto, desce devagar
                    else: ZSM[0] = tz
                    rl = (rl[0], rl[1], tz)
                else:   # piso medido EMBAIXO de cada ponto de apoio (areia em rampa, degrau): deitado, a cabeca nao entra no morro
                    cps = contact_pts(fin, rxx, ryy); lo = min(q.z - r for q, r in cps); cz, sz = math.cos(rzz), math.sin(rzz); need = -9.0
                    for q, r in cps:
                        if q.z - r > lo + 0.25: continue
                        wx = rl[0] + sc_ * (cz * q.x - sz * q.y); wy = rl[1] + sc_ * (sz * q.x + cz * q.y)
                        need = max(need, floor_at(wx, wy, at[2]) - (q.z - r) * sc_)
                    rl = (rl[0], rl[1], need + air)
            lastev = ev
            # expressao com mola: chega, passa um pouco e assenta (rosto vivo, nao troca seca)
            if not contig or evx is None: evx = list(ev); evv = [0.0] * len(ev); evt_prev = ev
            else:
                for i in range(len(ev)): evv[i] += 0.16 * (ev[i] - evx[i]) - 0.42 * evv[i]; evx[i] += evv[i]
                if sum(abs(a - b_) for a, b_ in zip(ev, evt_prev)) > 0.25: acc_f = f   # mudou de emocao: gesto de cabeca
                evt_prev = ev
            n1 = math.sin(f / 23.0 + ph[0]) + 0.5 * math.sin(f / 9.0 + ph[1]); n2 = math.sin(f / 31.0 + ph[2]) + 0.4 * math.sin(f / 11.0 + ph[3])
            n3 = math.sin(f / 41.0 + ph[4]) + 0.5 * math.sin(f / 15.0 + ph[5]); n4 = math.sin(f / 27.0 + ph[6])
            ev = list(evx)
            ev[0] += 0.07 * n1 + 0.1 * flap; ev[1] += 0.003 * n2 + 0.006 * flap; ev[2] *= 1 + 0.05 * n3
            if ev[4] > 0.1: ev[4] += 0.1 * n4
            if ev[5] > 0.1: ev[5] += 0.1 * n4
            for i in (4, 5, 6, 7): ev[i] = max(0.0, ev[i])
            # cabeca acompanha a fala e as emocoes
            hd = list(R['head'][-1]); ga = f - acc_f
            if 0 <= ga < 30: hd[0] += 0.12 * math.sin(ga / 3.2) * math.exp(-ga / 7.0); hd[1] += 0.05 * math.sin(ga / 4.0) * math.exp(-ga / 8.0)
            hd[0] += 0.05 * flap * math.sin(f / 4.0); hd[2] += 0.025 * n2
            R['head'][-1] = tuple(hd)
            GZ.append(at[2]); RL.append(rl); RZ.append(rzz); RX.append(rxx); RY.append(ryy); SC.append(d.get('scale', 1.0))
            if ev[9] > 0.1: ev[9] += 0.06 * n3
            bt, bh, eo, pz, sm, frn, op, oo, lt, ll, gr, ps_, mk, cl, wr = ev; cl = max(0.0, min(1.0, cl))
            bt *= 2.0; bh = max(-0.026, min(0.042, bh * 1.9))   # sobrancelha bem marcada: a emocao le de longe
            exname = d['expr'] if isinstance(d['expr'], str) else None
            if newseg and lastex is not None and exname != lastex: blinks.append(f + 2)   # pisca ao mudar de emocao
            lastex = exname
            b = 1.0
            for bb in blinks:
                if abs(f - bb) <= 3: b = min(b, abs(f - bb) / 3.0)
            sc_ = saccade(f)
            EYE.append(1.0 + 0.8 * max(0.0, eo - 1.0)); PUP.append((look[0] + sc_[0], look[1] + pz + sc_[1])); BR.append((bt - 0.15 * lt, bh - 0.006 * (1 - b) - 0.004 * max(0, -lt)))
            cov = 2.0 * (1.0 - max(0.0, min(1.0, eo)) * b)          # palpebra de cima: 0 aberta .. 2 fechada (pisca com a palpebra)
            LID.append((cov, lt, max(0.0, ll) * (0.4 + 0.6 * b) + 0.5 * (1 - b)))
            PS.append(max(0.4, ps_)); MK.append(mk)
            ga2 = f - acc_f; HS.append(0.07 * math.sin(ga2 / 2.6) * math.exp(-ga2 / 6.0) if 0 <= ga2 < 30 else 0.0)   # cabeca estica e assenta ao mudar de emocao
            op2 = max(op, flap) * (1 - min(1.0, gr * 1.2)); gr2 = max(gr, 0.0) * (0.85 + 0.25 * flap)
            MW.append(0.75 + 0.35 * (0.5 + 0.5 * _nz(f, ph[3] + 1.0, 5.3, 2.9, 1.7)) if flap > 0.05 else 1.0)   # labios mudam de largura ao falar
            sup = (1 - min(1, op2 * 1.5 + gr2 * 2)) * (1 - cl); op2 *= (1 - cl); gr2 *= (1 - cl); CLW.append((cl, wr, flap))
            CHK.append(max(sm * sup, gr2, 0.8 * max(0.0, ll), 0.5 * frn * 0)); MO['smile'].append(sm * sup); MO['frown'].append(frn * sup); MO['open'].append(op2); MO['o'].append(oo * (1 - min(1, gr2 * 2))); MO['grin'].append(gr2)
        # escondido: chaves em degrau na fronteira
        hid = set(hidden)
        hk = [f for f in hidden if (f - 1 not in hid) or (f + 1 not in hid)]
        allf = sorted(fr_on + hk)
        idx = {f: i for i, f in enumerate(fr_on)}
        def series(getter, default):
            return [(f, getter(idx[f]) if f in idx else default) for f in allf]
        for j in JOINTS:
            for i in range(3): key(J[j], 'rotation_euler', i, series(lambda k, j=j, i=i: R[j][k][i], 0.0))
        for i in range(3): key(J['root'], 'location', i, series(lambda k, i=i: RL[k][i], HIDE[i]))
        key(J['root'], 'rotation_euler', 2, series(lambda k: RZ[k], 0.0))
        J['root']['gz'] = 0.0; key(J['root'], '["gz"]', 0, series(lambda k: GZ[k], 0.0))
        key(J['root'], 'rotation_euler', 0, series(lambda k: RX[k], 0.0))
        key(J['root'], 'rotation_euler', 1, series(lambda k: RY[k], 0.0))
        for i in range(3): key(J['root'], 'scale', i, series(lambda k: SC[k], 1.0))
        for s, X in (('L', 1), ('R', -1)):
            for i in range(3): key(J['eye' + s], 'scale', i, series(lambda k: EYE[k], 1.0))
            b0 = J['pup' + s].location.copy()
            key(J['pup' + s], 'location', 0, series(lambda k: b0.x + PUP[k][0], b0.x))
            key(J['pup' + s], 'location', 2, series(lambda k: b0.z + PUP[k][1], b0.z))
            bb = J['brow' + s].location.copy()
            key(J['brow' + s], 'rotation_euler', 1, series(lambda k, X=X: BR[k][0] * X, 0.0))
            key(J['brow' + s], 'location', 2, series(lambda k: bb.z + BR[k][1], bb.z))
        HL = 0.084
        for s, X in (('L', 1), ('R', -1)):
            key(J['pup' + s], 'scale', 0, series(lambda k: PS[k], 1.0)); key(J['pup' + s], 'scale', 2, series(lambda k: PS[k], 1.0))
            key(J['lidU' + s], 'scale', 2, series(lambda k: max(0.001, LID[k][0]), 0.001))
            key(J['lidU' + s], 'rotation_euler', 1, series(lambda k, X=X: 0.45 * LID[k][1] * X * min(1.0, LID[k][0] * 2.5), 0.0))
            key(J['lidD' + s], 'scale', 2, series(lambda k: max(0.001, LID[k][2]), 0.001))
            lb = J['lash' + s].location.copy()
            def _lh(k): return min(2 * HL, LID[k][0] * HL)
            def _lw(k): u = (HL - _lh(k)) / HL; return math.sqrt(max(0.0, 1 - u * u))
            key(J['lash' + s], 'location', 2, series(lambda k: lb.z - _lh(k), lb.z))
            key(J['lash' + s], 'location', 1, series(lambda k: lb.y - 0.034 * _lw(k), lb.y))
            key(J['lash' + s], 'scale', 0, series(lambda k: max(0.001, _lw(k)) if LID[k][0] > 0.08 else 0.001, 0.001))
            key(J['lash' + s], 'rotation_euler', 1, series(lambda k, X=X: 0.45 * LID[k][1] * X * min(1.0, LID[k][0] * 2.5), 0.0))
        for s, X in (('L', 1), ('R', -1)):
            cb = J['chk' + s].location.copy()
            key(J['chk' + s], 'location', 2, series(lambda k: cb.z + 0.022 * CHK[k], cb.z)); key(J['chk' + s], 'location', 1, series(lambda k: cb.y - 0.016 * CHK[k], cb.y))
        for i in range(3): key(J['m_cl'], 'scale', i, series(lambda k, i=i: max(0.001, CLW[k][0] * ((1 + 0.6 * CLW[k][2]) if i == 2 else 1.0)), 0.001))
        for i in range(3): key(J['wrU'], 'scale', i, series(lambda k: max(0.001, min(1.0, CLW[k][1])), 0.001))
        for i in range(3): key(J['wrA'], 'scale', i, series(lambda k: max(0.001, min(1.0, -CLW[k][1])), 0.001))
        key(J['mouth'], 'rotation_euler', 1, series(lambda k: 0.28 * MK[k], 0.0))
        mb = J['mouth'].location.copy(); key(J['mouth'], 'location', 0, series(lambda k: mb.x + 0.018 * MK[k], mb.x))
        for i in range(3): key(J['head'], 'scale', i, series(lambda k, i=i: 1 + HS[k] if i == 2 else 1 - 0.5 * HS[k], 1.0))
        for k_, arr in MO.items():
            e = J['m_' + k_]
            if k_ == 'grin':
                for i in (0, 1): key(e, 'scale', i, series(lambda k: max(0.001, min(1, arr[k] * 2.5) * (0.85 + 0.15 * arr[k])), 0.001))
                key(e, 'scale', 2, series(lambda k: max(0.001, arr[k]), 0.001)); continue
            if k_ == 'open':
                key(e, 'scale', 0, series(lambda k: min(1, arr[k] * 3) * MW[k], 0.0)); key(e, 'scale', 1, series(lambda k: min(1, arr[k] * 3), 0.0))
                key(e, 'scale', 2, series(lambda k: arr[k], 0.0))
                b0 = e.location.copy(); key(e, 'location', 2, series(lambda k: b0.z - 0.012 * arr[k], b0.z))
            else:
                for i in range(3): key(e, 'scale', i, series(lambda k, arr=arr: arr[k], 0.0))

# ------------------------------------------------------------------ poses
def base():
    p = {j: [0.0, 0.0, 0.0] for j in JOINTS}
    p['shL'][1] = -0.1; p['shR'][1] = 0.1; p['elL'][0] = -0.15; p['elR'][0] = -0.15
    return p
def mixp(a, b, t):
    out = {j: [lerp(a[j][i], b[j][i], t) for i in range(3)] for j in JOINTS}
    for k in ('dx', 'dy', 'dz', 'drz', 'rx', 'ry'):
        if k in a or k in b: out[k] = lerp(a.get(k, 0), b.get(k, 0), t)
    return out
def idle(p, f, k=1.0):
    p['spine'][0] += 0.02 * math.sin(f / 22) * k
    ws = math.sin(f / 48.0)   # transfere o peso de uma perna para a outra
    p['hips'][1] += 0.035 * ws * k; p['spine'][1] -= 0.03 * ws * k; p['head'][1] += 0.012 * ws * k
    p['knL'][0] += 0.05 * max(0, ws) * k; p['knR'][0] += 0.05 * max(0, -ws) * k
    p['shL'][1] -= 0.03 * math.sin(f / 22) * k; p['shR'][1] += 0.03 * math.sin(f / 22) * k
    p['head'][2] += 0.05 * math.sin(f / 37) * k; p['head'][1] += 0.03 * math.sin(f / 29) * k
    return p
def run_pose(f, period, amp, lean, pump=1.0):
    """corrida humana de verdade: a perna que VOLTA para a frente (balanco) dobra o joelho forte (calcanhar sobe atras),
    a coxa sobe na frente, o pe toca o chao embaixo do quadril com o joelho quase esticado, amortece no apoio e empurra
    com a ponta do pe no fim; braco oposto a perna, cotovelo dobrado; o corpo sobe no voo e desce no apoio"""
    p = base(); ph = 2 * math.pi * f / period; s = math.sin(ph); c = math.cos(ph)
    for sd, sg in (('L', 1), ('R', -1)):
        ss, cc = sg * s, sg * c                 # perna R anda meio ciclo atrasada
        sw = max(0.0, cc); st = max(0.0, -cc)   # balanco (coxa indo para a frente) / apoio (pe no chao, coxa indo para tras)
        la = min(amp, 0.82)                     # perna nunca abre demais (corpo afundava a cada passo)
        p['hip' + sd][0] = -la * ss - 0.22 * la * sw * max(0.0, ss + 0.3)   # joelho sobe na frente no fim do balanco
        p['kn' + sd][0] = 0.1 + amp * 1.85 * sw ** 1.4 * (1 - 0.35 * max(0.0, ss)) + 0.42 * amp * st ** 2 * max(0.0, ss + 0.2)
        p['an' + sd][0] = 0.55 * amp * max(0.0, -ss) * st - 0.28 * amp * sw   # empurra com a ponta / ponta sobe no balanco
    p['shL'][0] = amp * 0.95 * pump * s; p['shR'][0] = -amp * 0.95 * pump * s
    p['elL'][0] = -1.35 + 0.2 * s; p['elR'][0] = -1.35 - 0.2 * s
    p['spine'][0] = lean; p['head'][0] = -lean * 0.6 - 0.05 * abs(s) * amp
    p['spine'][2] = 0.14 * s * amp; p['hips'][2] = -0.12 * s * amp
    p['dz'] = abs(s) * 0.07 * amp
    return p
def walk_pose(f, period=26, amp=0.35):
    p = run_pose(f, period, amp, 0.04, 0.6); ph = 2 * math.pi * f / period; sn = math.sin(ph)
    p['elL'][0] = -0.25 - 0.35 * max(0.0, sn); p['elR'][0] = -0.25 - 0.35 * max(0.0, -sn)   # cotovelo dobra quando o braco vai a frente
    p['knL'][0] *= 0.6; p['knR'][0] *= 0.6
    p['dz'] = 0.008 * (1 - abs(math.cos(ph)))                     # o sobe-desce vem da perna (contato com o chao)
    p['hips'][2] = -0.14 * sn * amp / 0.35; p['spine'][2] = 0.16 * sn * amp / 0.35   # quadril e ombro torcem ao contrario
    p['hips'][1] = 0.05 * math.cos(ph)                            # quadril cai para o lado da perna livre
    p['anL'][0] = 0.25 * max(0, math.cos(ph)) - 0.15 * max(0, -math.cos(ph)); p['anR'][0] = 0.25 * max(0, -math.cos(ph)) - 0.15 * max(0, math.cos(ph))
    return p

# peso das argolas: o corpo inteiro sente (passo afunda, joelho cede, bracos pendem, poeira)
def heavy(p, d, w, g, f):
    nm = getattr(d['act'], '__name__', '')
    if 'run' in nm or 'walk' in nm or ('per' in d and abs(p.get('hipL', (0, 0, 0))[0]) > 0.05):
        hp = p.get('hipL', (0, 0, 0))[0]; s = max(-1.0, min(1.0, hp / 0.6)) if hp else 0.0
        c = abs(s) ** 3   # no apoio (passada aberta) o corpo afunda
        p['knL'][0] += 0.32 * w * c; p['knR'][0] += 0.32 * w * c
        p['dz'] = p.get('dz', 0) * (1 - 0.6 * w) - 0.07 * w * c
        p['spine'][0] += 0.1 * w; p['head'][0] -= 0.06 * w
        for sd in ('L', 'R'):
            p['sh' + sd][0] *= (1 - 0.45 * w); p['el' + sd][0] *= (1 - 0.3 * w)
    else:   # parado: bracos pesados pendem rentes ao corpo, ombros caidos
        for sd, X in (('L', 1), ('R', -1)):
            if abs(p['sh' + sd][0]) < 0.4: p['sh' + sd][1] *= (1 - 0.7 * w)
        p['spine'][0] += 0.04 * w; p['dz'] = p.get('dz', 0) - 0.012 * w
    return p

def _nz(f, ph, a, b, c):
    """ruido suave (soma de senos incomensuraveis): -1..1, nunca repete igual"""
    return (math.sin(f / a + ph) + 0.6 * math.sin(f / b + ph * 1.7 + 1.3) + 0.3 * math.sin(f / c + ph * 2.3 + 0.7)) / 1.9
def loco_of(d, raw):
    nm = getattr(d.get('act'), '__name__', '')
    return 'run' in nm or 'walk' in nm or ('per' in d and abs(raw['hipL'][0]) > 0.05)
_FKP = {'hips': (0, 0, 0.92), 'hipL': (0.1, 0, 0.86), 'knL': (0.1, 0, 0.48), 'anL': (0.1, 0, 0.09),
        'hipR': (-0.1, 0, 0.86), 'knR': (-0.1, 0, 0.48), 'anR': (-0.1, 0, 0.09)}
def _fkm(j, r):
    pv = Vector(_FKP[j]); return Matrix.Translation(pv) @ Euler(r, 'XYZ').to_matrix().to_4x4() @ Matrix.Translation(-pv)
def fk_lowz(raw):
    """altura do ponto mais baixo dos pes (sola: calcanhar e ponta) com o corpo na posicao de descanso -> 0 = pe no chao"""
    H = _fkm('hips', raw['hips']); lo = 9.0
    for sd, X in (('L', 1), ('R', -1)):
        M = H @ _fkm('hip' + sd, raw['hip' + sd]) @ _fkm('kn' + sd, raw['kn' + sd]) @ _fkm('an' + sd, raw['an' + sd])
        for q in ((0.1 * X, 0.04, 0.0), (0.1 * X, -0.17, 0.006), (0.1 * X, -0.06, 0.0)):
            lo = min(lo, (M @ Vector(q)).z)
    return lo
# ---- cinematica do braco: mao alcanca um ponto do proprio corpo (argola no pulso/tornozelo)
_FKP.update({'spine': (0, 0, 0.98), 'shL': (0.235, 0, 1.30), 'elL': (0.245, 0, 1.05), 'wrL': (0.245, 0, 0.81),
             'shR': (-0.235, 0, 1.30), 'elR': (-0.245, 0, 1.05), 'wrR': (-0.245, 0, 0.81)})
CHAIN = {'handL': (('hips', 'spine', 'shL', 'elL', 'wrL'), (0.245, -0.01, 0.73)), 'handR': (('hips', 'spine', 'shR', 'elR', 'wrR'), (-0.245, -0.01, 0.73)),
         'cuffwL': (('hips', 'spine', 'shL', 'elL'), (0.245, 0, 0.855)), 'cuffwR': (('hips', 'spine', 'shR', 'elR'), (-0.245, 0, 0.855)),
         'tipwL': (('hips', 'spine', 'shL', 'elL', 'wrL'), (0.245, 0, 0.62)), 'tipwR': (('hips', 'spine', 'shR', 'elR', 'wrR'), (-0.245, 0, 0.62)),
         'cuffaL': (('hips', 'hipL', 'knL'), (0.1, 0, 0.2)), 'cuffaR': (('hips', 'hipR', 'knR'), (-0.1, 0, 0.2)),
         'kneeL': (('hips', 'hipL'), (0.135, -0.075, 0.55)), 'kneeR': (('hips', 'hipR'), (-0.135, -0.075, 0.55)),
         'soleL': (('hips', 'hipL', 'knL', 'anL'), (0.1, -0.03, -0.02)), 'soleR': (('hips', 'hipR', 'knR', 'anR'), (-0.1, -0.03, -0.02))}
_FKP.update({'neck': (0, 0, 1.36), 'head': (0, 0, 1.43)})
# pontos que encostam no chao (cadeia, ponto em repouso, raio): sola, joelho, canela, coxa, bumbum, costas, peito, cabeca
CONTACT = []
for _s, _X in (('L', 1), ('R', -1)):
    _leg = ('hips', 'hip' + _s, 'kn' + _s, 'an' + _s)
    CONTACT += [(_leg, (0.1 * _X, 0.04, 0.0), 0), (_leg, (0.1 * _X, -0.17, 0.006), 0), (_leg, (0.1 * _X, -0.06, 0.0), 0)]
    CONTACT += [(_leg[:3], (0.1 * _X, -0.07, 0.48), 0), (_leg[:3], (0.1 * _X, -0.07, 0.27), 0), (_leg[:2], (0.1 * _X, 0.07, 0.62), 0),
                (('hips',), (0.08 * _X, 0.11, 0.82), 0)]
CONTACT += [(('hips',), (0, 0.0, 0.77), 0), (('hips', 'spine'), (0, 0.15, 1.1), 0), (('hips', 'spine'), (0, 0.15, 1.3), 0),
            (('hips', 'spine'), (0, -0.16, 1.15), 0), (('hips', 'spine', 'neck', 'head'), (0, 0, 1.66), 0.25)]
def contact_pts(fin, rx=0.0, ry=0.0):
    """pontos de apoio do corpo (pe, joelho, bumbum, costas, cabeca) ja' girados pelo corpo inteiro: [(ponto, raio)]"""
    Rt = Euler((rx, ry, 0.0), 'XYZ').to_matrix().to_4x4(); cache = {}; out = []
    for js, pt, r in CONTACT:
        Mx = cache.get(js)
        if Mx is None:
            Mx = Rt
            for j in js: Mx = Mx @ _fkm(j, tuple(fin[j]))
            cache[js] = Mx
        out.append((Mx @ Vector(pt), r))
    return out
def contact_low(fin, rx=0.0, ry=0.0):
    """altura do ponto do corpo mais baixo (pe, joelho, bumbum, costas, cabeca), com o giro do corpo inteiro -> 0 = encosta no chao"""
    Rt = Euler((rx, ry, 0.0), 'XYZ').to_matrix().to_4x4(); cache = {}; lo = 9.0
    for js, pt, r in CONTACT:
        Mx = cache.get(js)
        if Mx is None:
            Mx = Rt
            for j in js: Mx = Mx @ _fkm(j, tuple(fin[j]))
            cache[js] = Mx
        lo = min(lo, (Mx @ Vector(pt)).z - r)
    return lo
ATORES = []
PAL_HEAD = 1.28
def palito_contato():
    """cabeca do palito e' maior: ajusta o ponto de apoio da cabeca (deitado)"""
    del CONTACT[:]
    for _s, _X in (('L', 1), ('R', -1)):   # perna de traco: apoio rente a linha (pe = gota preta)
        _leg = ('hips', 'hip' + _s, 'kn' + _s, 'an' + _s)
        CONTACT.extend([(_leg, (0.1 * _X, 0.04, -0.002), 0), (_leg, (0.1 * _X, -0.14, 0.0), 0), (_leg, (0.1 * _X, -0.05, -0.002), 0)])
        CONTACT.extend([(_leg[:3], (0.1 * _X, -0.025, 0.48), 0), (_leg[:3], (0.1 * _X, -0.025, 0.27), 0), (_leg[:2], (0.1 * _X, 0.025, 0.62), 0),
                        (('hips',), (0.08 * _X, 0.11, 0.86), 0)])
    CONTACT.extend([(('hips',), (0, 0.0, 0.85), 0), (('hips', 'spine'), (0, 0.13, 1.1), 0), (('hips', 'spine'), (0, 0.13, 1.3), 0),
                    (('hips', 'spine'), (0, -0.13, 1.15), 0), (('hips', 'spine', 'neck', 'head'), (0, 0, 1.66), 0.245 * PAL_HEAD)])
_FLOOR = {}
def floor_at(x, y, zg):
    """piso real do cenario sob (x, y): raio para baixo ignorando os personagens; so' vale perto da altura pedida"""
    k = (round(x, 2), round(y, 2), round(zg, 2))
    if k in _FLOOR: return _FLOOR[k]
    if not _FLOOR.get('_skip'):
        sk = set()
        for A in ATORES:
            st = [A.J['root']]
            while st:
                o = st.pop(); sk.add(o.name); st.extend(o.children)
        _FLOOR['_skip'] = sk
    sk = _FLOOR['_skip']; sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
    org = Vector((x, y, zg + 0.45)); dn = Vector((0, 0, -1)); z = zg
    for _ in range(10):
        hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, org, dn, distance=0.9)
        if not hit: break
        if ob.name in sk or nrm.z < 0.5 or max(ob.dimensions.x, ob.dimensions.y) < 1.5: org = loc + dn * 0.002; continue   # objeto solto (peso, argola) nao e' piso
        z = loc.z; break
    _FLOOR[k] = z; return z
def fk_pt(p, name):
    js, pt = CHAIN[name]; Mx = Matrix.Identity(4)
    for j in js: Mx = Mx @ _fkm(j, tuple(p[j]))
    return Mx @ Vector(pt)
def ik_arm(p, s, target, iters=40):
    """ajusta ombro (frente/lado/giro) e cotovelo para a mao do lado s chegar em target (coordenadas do corpo)"""
    tg = Vector(target); ks = [('sh' + s, 0), ('sh' + s, 1), ('sh' + s, 2), ('el' + s, 0)]
    lim = {('el' + s, 0): (-2.5, 0.0), ('sh' + s, 0): (-3.0, 1.2), ('sh' + s, 1): (-1.6, 1.6), ('sh' + s, 2): (-1.2, 1.2)}
    def err(): return (fk_pt(p, 'hand' + s) - tg).length
    e = err(); st = 0.25
    for _ in range(iters):
        imp = False
        for j, i in ks:
            for dv in (st, -st):
                old = p[j][i]; nv = max(lim[(j, i)][0], min(lim[(j, i)][1], old + dv)); p[j][i] = nv; e2 = err()
                if e2 < e - 1e-5: e = e2; imp = True; break
                p[j][i] = old
        if not imp:
            st *= 0.5
            if st < 0.004: break
    return e
def make_acts(rnd, nf):
    """atos espontaneos de quem esta parado: olhar em volta, trocar o peso, ombro, ajeitar o braco, acenar com a cabeca, respirar fundo"""
    acts = []; t = rnd.randint(10, 50)
    while t < nf:
        k = rnd.choice(('look', 'look', 'shift', 'shrug', 'arm', 'nod', 'sigh', 'tilt'))
        dur = {'look': rnd.randint(40, 75), 'shift': rnd.randint(50, 90), 'shrug': 26, 'arm': rnd.randint(35, 60), 'nod': 22, 'sigh': 45, 'tilt': rnd.randint(35, 60)}[k]
        acts.append((t, dur, k, rnd.choice((-1, 1)), rnd.uniform(0.7, 1.2))); t += dur + rnd.randint(15, 55)
    return acts
def _env(g, dur, a=0.3, r=0.35):
    if g < 0 or g > dur: return 0.0
    return ss(0, dur * a, g) * (1 - ss(dur * (1 - r), dur, g))
def life_layer(raw, f, ph, still, loco, acts=(), speech=0.0, beat=0.0):
    """vida em cima de qualquer acao: forte quando o personagem esta parado, suave quando ja' se mexe"""
    A = 0.6 + 0.7 * still
    out = {j: list(v) for j, v in raw.items()}
    br = math.sin(2 * math.pi * f / 84.0 + ph[0])                       # respiracao (~2,8 s)
    out['spine'][0] += 0.022 * br * A; out['neck'][0] -= 0.012 * br * A; out['head'][0] -= 0.008 * br * A
    for sd, X, o in (('L', 1, 0), ('R', -1, 5)):
        out['sh' + sd][1] -= 0.018 * br * A * X                          # ombros sobem e descem com o ar
        out['sh' + sd][0] += 0.07 * _nz(f, ph[1 + o], 37, 17, 7.3) * A     # braco balanca solto
        out['sh' + sd][1] += 0.04 * _nz(f, ph[2 + o], 43, 19, 8.1) * A * X
        hang = 1.0 - min(1.0, abs(raw['sh' + sd][0]) / 0.6)              # braco caido: cotovelo relaxado, nunca reto
        out['el' + sd][0] += (-0.16 * hang - 0.09 * (0.5 + 0.5 * _nz(f, ph[3 + o], 29, 13, 6.1))) * A
        out['wr' + sd][0] += 0.12 * _nz(f, ph[4 + o], 23, 11, 5.3) * A
    if not loco and abs(raw['hipL'][0]) < 0.8 and abs(raw['hipR'][0]) < 0.8:   # (sentado/ajoelhado nao tem contrapposto) postura natural (contrapposto): peso numa perna, a outra solta; troca de lado devagar
        S = math.tanh(2.5 * _nz(f, ph[20], 260, 140, 90) + 0.8 * (1 if ph[21] > 3.14 else -1)); C = 0.6 + 0.4 * still
        out['hips'][1] += 0.085 * S * C; out['spine'][1] -= 0.145 * S * C; out['head'][1] += 0.08 * S * C
        out['hips'][2] += 0.1 * S * C; out['spine'][2] -= 0.07 * S * C
        fk = 'knR' if S > 0 else 'knL'; fh = 'hipR' if S > 0 else 'hipL'; fa = 'anR' if S > 0 else 'anL'
        out[fk][0] += 0.42 * abs(S) * C; out[fh][0] -= 0.14 * abs(S) * C; out[fa][0] -= 0.12 * abs(S) * C
        out['shL'][1] -= 0.03 * S * C; out['shR'][1] -= 0.03 * S * C
        ws = _nz(f, ph[11], 71, 33, 15)                                    # peso passa de uma perna para outra
        out['hips'][1] += 0.04 * ws * A; out['spine'][1] -= 0.05 * ws * A
        out['knL'][0] += 0.07 * max(0, ws) * A; out['knR'][0] += 0.07 * max(0, -ws) * A
        out['hips'][2] += 0.05 * _nz(f, ph[12], 61, 27, 12) * A
    out['spine'][2] += 0.06 * _nz(f, ph[13], 53, 23, 10) * A
    out['spine'][1] += 0.025 * _nz(f, ph[14], 47, 21, 9) * A
    out['head'][0] += 0.05 * _nz(f, ph[15], 41, 18, 8) * A
    out['head'][2] += 0.09 * _nz(f, ph[16], 57, 26, 11) * A - 0.4 * (out['spine'][2] - raw['spine'][2])
    out['head'][1] += 0.045 * _nz(f, ph[17], 49, 22, 9.7) * A
    out['neck'][2] += 0.03 * _nz(f, ph[18], 39, 16, 7) * A
    # atos espontaneos (so' quando parado): o corpo nunca congela numa pose
    if not loco:
        still = max(still, 0.6)
        for t0, dur, k, sg, mg in acts:
            g = f - t0
            if g < 0: break
            if g > dur: continue
            e = _env(g, dur) * still * mg
            if k == 'look': out['head'][2] += 0.22 * sg * e; out['neck'][2] += 0.07 * sg * e; out['spine'][2] += 0.07 * sg * e; out['head'][0] -= 0.05 * e
            elif k == 'shift':
                out['hips'][1] += 0.09 * sg * e; out['spine'][1] -= 0.08 * sg * e; out['head'][1] += 0.04 * sg * e
                out['knL' if sg > 0 else 'knR'][0] += 0.22 * e; out['hipL' if sg > 0 else 'hipR'][0] -= 0.08 * e
            elif k == 'shrug':
                for sd, X in (('L', 1), ('R', -1)): out['sh' + sd][1] -= 0.2 * X * e; out['el' + sd][0] -= 0.25 * e
                out['head'][1] += 0.08 * sg * e; out['neck'][0] -= 0.05 * e
            elif k == 'arm':
                sd = 'L' if sg > 0 else 'R'; hang = 1.0 - min(1.0, abs(raw['sh' + sd][0]) / 0.6)
                out['sh' + sd][0] -= 0.35 * e * hang; out['el' + sd][0] -= 0.75 * e * hang; out['wr' + sd][0] += 0.3 * e * hang; out['head'][0] += 0.06 * e
            elif k == 'nod': out['head'][0] += 0.16 * math.sin(math.pi * 2 * g / dur) * e; out['neck'][0] += 0.05 * e
            elif k == 'sigh': out['spine'][0] -= 0.06 * math.sin(math.pi * g / dur) * mg; out['head'][0] -= 0.06 * math.sin(math.pi * g / dur) * mg
            elif k == 'tilt': out['head'][1] += 0.16 * sg * e; out['head'][0] += 0.04 * e
    # fala: gesto de batida na silaba forte + cabeca acompanha
    if speech > 0.05:
        out['head'][0] += 0.07 * beat * speech; out['spine'][0] += 0.025 * beat * speech
        for sd, X in (('L', 1), ('R', -1)):
            hang = 1.0 - min(1.0, abs(raw['sh' + sd][0]) / 0.6); w_ = speech * hang * (0.55 if sd == 'L' else 1.0)
            out['sh' + sd][0] -= (0.22 + 0.18 * beat) * w_; out['el' + sd][0] -= (0.5 + 0.35 * beat) * w_
            out['wr' + sd][1] += 0.25 * beat * w_ * X; out['sh' + sd][1] += 0.12 * w_ * X
    for j in ('hips', 'spine', 'neck', 'head', 'shL', 'elL', 'wrL', 'shR', 'elR', 'wrR'):   # exagero de desenho animado
        for i in range(3): out[j][i] = raw[j][i] + (1.0 if (j in ("head", "neck") and i == 2) else 1.7) * (out[j][i] - raw[j][i])
    if loco:   # andar/correr: cabeca estabiliza contra a torcao do tronco
        out['head'][2] -= 0.5 * raw['spine'][2]; out['neck'][2] -= 0.2 * raw['spine'][2]
    return {j: tuple(v) for j, v in out.items()}

# biblioteca de acoes: act(g, f, d) -> pose
def A_idle(g, f, d): return idle(base(), f, d.get('k', 1.0))
def A_talk(g, f, d):
    p = idle(base(), f); ph = (d.get('f0', 0) % 97) * 0.37 + d.get('ph', 0.0)   # fase fixa por cena (antes id(g) mudava todo quadro = tremor)
    a = _nz(f, ph, 13, 7.1, 3.7); b = _nz(f, ph + 2.1, 17, 9.3, 4.9); c = _nz(f, ph + 4.0, 23, 11, 5.5)
    beat = max(0.0, _nz(f, ph + 1.3, 9, 5.3, 3.1)) ** 2          # batidas de enfase, irregulares como fala de verdade
    p['shR'][0] = -0.55 + 0.22 * a - 0.12 * beat; p['elR'][0] = -1.15 + 0.3 * b - 0.2 * beat; p['shR'][1] = 0.22 + 0.1 * c
    p['wrR'][0] = 0.25 * a; p['shL'][0] = -0.12 + 0.1 * max(0.0, c); p['elL'][0] = -0.3 - 0.25 * max(0.0, c)   # mao esquerda acompanha as vezes
    p['head'][0] += 0.05 * b + 0.04 * beat; p['head'][2] += 0.07 * c; p['spine'][0] += 0.03 * beat; return p
def A_sad(g, f, d):
    p = idle(base(), f, 0.6); p['spine'][0] = 0.16; p['head'][0] = 0.35; p['shL'][1] = p['shR'][1] = 0.0; p['shL'][0] = p['shR'][0] = 0.1; return p
def A_cross(g, f, d):
    p = idle(base(), f)
    for s, X in (('L', 1), ('R', -1)):
        p['sh' + s][0] = -0.55; p['sh' + s][1] = 0.55 * X; p['el' + s][0] = -1.55; p['el' + s][2] = -0.6 * X
    p['spine'][0] = -0.06; p['head'][0] = -0.12; return p
def A_laugh_point(g, f, d):
    p = base(); r = math.sin(f * 0.62)
    p['shL'][0] = -1.45; p['shL'][2] = -0.3 * d.get('dirp', 1); p['elL'][0] = -0.1
    p['shR'][0] = -0.5; p['shR'][1] = 0.4; p['elR'][0] = -1.6
    p['spine'][0] = -0.2 + 0.06 * r; p['head'][0] = -0.3 + 0.08 * r; p['dz'] = 0.015 * abs(r); return p
def A_cheer(g, f, d):
    p = base(); r = math.sin(f * 0.6 + d.get('ph', 0))
    p['shL'][0] = -2.6; p['shR'][0] = -2.6; p['shL'][1] = -0.35 - 0.15 * r; p['shR'][1] = 0.35 + 0.15 * r
    p['elL'][0] = -0.2; p['elR'][0] = -0.2; p['spine'][0] = -0.15; p['head'][0] = -0.25; p['dz'] = 0.1 * abs(r); return p
def A_arms_open(g, f, d):
    p = idle(base(), f); k = ss(0, 12, g)
    p['shL'][1] = -1.35 * k; p['shR'][1] = 1.35 * k; p['shL'][0] = p['shR'][0] = -0.3 * k; p['elL'][0] = p['elR'][0] = -0.2
    p['spine'][0] = -0.15 * k; p['head'][0] = -0.2 * k; p['dz'] = 0.03 * abs(math.sin(f / 5)) * k; return p
def A_run(g, f, d): return run_pose(d.get('_gs', g) + d.get('ph', 0), d.get('per', 12), d.get('amp', 0.9), d.get('lean', 0.35), d.get('pump', 1.0))
def A_walk(g, f, d): return walk_pose(g + d.get('ph', 0), d.get('per', 26))
def A_tired(g, f, d):   # cansado, maos nos joelhos: quadril para tras dos calcanhares, joelhos a frente, costas curvas, cabeca levantada, ofegante
    p = base(); br = math.sin(f * 0.36); a = 0.45                    # respiracao ofegante ~1.7 Hz; inclinacao da pelve
    p['hips'][0] = a + 0.015 * br; p['spine'][0] = 0.42 + 0.05 * br; p['neck'][0] = -0.3; p['head'][0] = -0.38 - 0.04 * br
    for s_, X in (('L', 1), ('R', -1)):
        th = -0.62; kn = 1.0                                          # coxa a frente, canela inclinada, pe chapado
        p['hip' + s_][0] = th - a; p['hip' + s_][1] = 0.07 * X; p['kn' + s_][0] = kn; p['an' + s_][0] = -(th + kn)
    for s_ in ('L', 'R'):   # maos apoiadas logo acima dos joelhos (cinematica do braco)
        p['sh' + s_][0] = -0.6; p['el' + s_][0] = -0.2
        ik_arm(p, s_, fk_pt(p, 'knee' + s_) + Vector((0, 0, 0.012 * br)), iters=25)
    return p
def A_crouch_start(g, f, d):
    p = base(); p['spine'][0] = 0.4; p['hipL'][0] = -0.5; p['knL'][0] = 0.7; p['knR'][0] = 0.35; p['hipR'][0] = 0.15
    p['shL'][0] = 0.4; p['shR'][0] = -0.4; p['elL'][0] = p['elR'][0] = -0.6; p['dz'] = -0.08; return p
def A_look_wrist(g, f, d):
    p = idle(base(), f); s = d.get('side', 'L'); o = 'R' if s == 'L' else 'L'; X = 1 if s == 'L' else -1
    p['sh' + s][0] = -0.95; p['sh' + s][1] = 0.35 * X; p['el' + s][0] = -1.35; p['wr' + s][0] = -0.2
    pull = d.get('pull', lambda g: 0)(g)
    p['sh' + o][0] = -0.75 - 0.15 * pull; p['sh' + o][1] = -0.5 * X * -1; p['el' + o][0] = -1.3 - 0.25 * pull
    p['head'][0] = 0.38; p['head'][2] = 0.15 * X; p['spine'][0] = 0.08; return p
def A_shocked(g, f, d):
    p = base(); k = ss(0, 6, g)
    p['shL'][0] = p['shR'][0] = -0.9 * k; p['elL'][0] = p['elR'][0] = -1.5 * k; p['shL'][1] = -0.3 * k; p['shR'][1] = 0.3 * k
    p['spine'][0] = -0.2 * k; p['head'][0] = -0.15 * k; return p
def A_strain_lift(g, f, d):
    p = idle(base(), f); tr = 0.022 * math.sin(f * 0.55) + 0.01 * math.sin(f * 0.93 + 1.0); s = d.get('side', 'R'); X = 1 if s == 'L' else -1
    p['sh' + s][0] = lerp(-0.2, d.get('h', -0.7), ss(0, 18, g)) + tr; p['el' + s][0] = -0.5; p['spine'][2] = 0.1 * X
    p['spine'][0] = 0.12 + 0.02 * math.sin(f * 0.5); p['head'][0] = 0.15; p['knL'][0] = p['knR'][0] = 0.15; return p
def A_point(g, f, d):
    p = idle(base(), f); s = d.get('side', 'R'); k = ss(0, 8, g)
    p['sh' + s][0] = -1.45 * k; p['el' + s][0] = -0.05; p['sh' + s][2] = d.get('yaw', 0) * k; return p
def A_rule(g, f, d):   # dedo levantado: "uma regra"
    p = idle(base(), f); k = ss(0, 10, g)
    p['shR'][0] = -0.6 * k; p['elR'][0] = -2.0 * k; p['shR'][1] = 0.2; p['head'][0] = 0.1; return p
def A_kneel(g, f, d):
    p = base(); p['hipL'][0] = -1.45; p['knL'][0] = 1.5; p['hipR'][0] = 0.15; p['knR'][0] = 1.55; p['anR'][0] = 0.6
    p['spine'][0] = 0.15; p['dz'] = -0.38; p['head'][0] = 0.15
    k = d.get('give', lambda g: 0)(g)
    p['shL'][0] = -1.0 * k - 0.1; p['elL'][0] = -0.6 * k; p['shR'][0] = -0.9 * k; p['elR'][0] = -0.7 * k; return p
def A_hammer(g, f, d):
    p = idle(base(), f, 0.4); per = d.get('per', 22); ph = (g % per) / per
    up = ss(0.0, 0.55, ph) * (1 - ss(0.62, 0.72, ph))
    p['shR'][0] = lerp(-0.5, -2.6, up); p['elR'][0] = lerp(-0.9, -0.5, up); p['shR'][1] = 0.15
    p['shL'][0] = -0.7; p['elL'][0] = -0.9; p['spine'][0] = 0.25 - 0.12 * up; p['head'][0] = 0.3; return p
def A_pour(g, f, d):
    p = idle(base(), f, 0.4); k = ss(0, 20, g)
    p['shL'][0] = p['shR'][0] = -1.0; p['elL'][0] = p['elR'][0] = -0.7; p['spine'][0] = 0.3 * k; p['wrR'][1] = 0.5 * k; p['head'][0] = 0.3; return p
def A_fork(g, f, d):   # tenta levantar o garfo e nao consegue
    p = base(); tr = 0.03 * math.sin(f * 0.6) + 0.012 * math.sin(f * 1.0 + 0.7)
    p['shR'][0] = -0.55 + 0.06 * math.sin(f / 9) + tr; p['elR'][0] = -1.0 + tr; p['spine'][0] = 0.3; p['head'][0] = 0.35
    p['shL'][0] = -0.35; p['elL'][0] = -1.0; return p
def A_sit(g, f, d):
    p = idle(base(), f, 0.5); p['hipL'][0] = p['hipR'][0] = -1.5; p['knL'][0] = p['knR'][0] = 1.5; p['dz'] = -0.42
    p['shL'][0] = p['shR'][0] = -0.3; p['elL'][0] = p['elR'][0] = -0.7; return p
def A_sit_ground(g, f, d):   # sentado no chao: bumbum no chao, joelhos um pouco dobrados, pes para fora, maos apoiadas atras
    p = idle(base(), f, 0.5); p['spine'][0] = -0.12
    for s_, X in (('L', 1), ('R', -1)):
        p['hip' + s_][0] = -1.35; p['hip' + s_][1] = -0.1 * X; p['kn' + s_][0] = 0.55; p['an' + s_][0] = 0.25
    lz = contact_low(p)
    for s_, X in (('L', 1), ('R', -1)):
        p['sh' + s_][0] = 0.45; p['el' + s_][0] = -0.15; ik_arm(p, s_, Vector((0.27 * X, 0.3, lz + 0.03)), iters=25)
    return p
def A_prone(g, f, d):   # deitado de brucos, bracos abertos pesados
    p = base(); p['rx'] = math.pi / 2; p['dz'] = 0.2
    p['shL'][1] = -1.2; p['shR'][1] = 1.2; p['shL'][0] = p['shR'][0] = 0.0; p['elL'][0] = p['elR'][0] = -0.1
    p['head'][2] = 0.6 + 0.02 * math.sin(f / 15); p['spine'][0] = 0.02 * math.sin(f / 15); return p
def A_lie_back(g, f, d):
    p = base(); p['rx'] = -math.pi / 2; p['dz'] = 0.18
    p['shL'][1] = -0.6; p['shR'][1] = 0.6; p['head'][0] = -0.3 + 0.05 * math.sin(f / 3); p['knL'][0] = 0.6; p['hipL'][0] = -0.4; return p
def A_rafa_stomp(g, f, d):
    p = idle(base(), f); hit = d['hit']; k = ss(hit - 10, hit - 3, g) * (1 - ss(hit, hit + 4, g))
    p['hipR'][0] = -0.9 * k; p['knR'][0] = 1.0 * k; p['spine'][0] = -0.1 * k
    if g >= hit + 2:   # pula num pe, segurando o pe machucado
        h = g - hit - 2; hop = abs(math.sin(h / 4.5))
        p['hipR'][0] = -0.7; p['knR'][0] = 1.9; p['shL'][0] = -0.3; p['shR'][0] = 0.6; p['elR'][0] = -0.4
        p['spine'][0] = 0.35; p['dz'] = 0.14 * hop; p['head'][0] = -0.2; p['drz'] = 0.3 * math.sin(h / 8)
    return p
def A_grab_wrist(g, f, d):   # rafa puxa a manga / tenta arrancar (puxando para tras)
    p = base(); tug = d.get('tug', 0)
    p['shL'][0] = p['shR'][0] = -1.2; p['elL'][0] = p['elR'][0] = -0.35; p['shL'][1] = 0.35; p['shR'][1] = -0.35
    if tug:
        t = 0.5 + 0.5 * math.sin(f * 0.42)
        p['spine'][0] = -0.35 - 0.1 * t; p['hipL'][0] = -0.4; p['knL'][0] = 0.3; p['hipR'][0] = 0.3; p['knR'][0] = 0.5; p['dz'] = -0.06; p['dx'] = -0.04 * t
    return p
def A_hold_out(g, f, d):   # heroi com o braco estendido para o rafa
    p = idle(base(), f); s = d.get('side', 'L'); X = 1 if s == 'L' else -1
    p['sh' + s][0] = -0.95; p['sh' + s][2] = d.get('yaw', 0.0); p['el' + s][0] = -0.25; return p
def A_take_ring(g, f, d):   # tira a argola do pulso (puxa e segura na mao)
    p = idle(base(), f); k = ss(0, 15, g); pl = ss(18, 30, g)
    p['shL'][0] = -0.8 * k; p['elL'][0] = -1.2 * k; p['shR'][0] = -0.9 * k + 0.4 * pl; p['elR'][0] = -1.1 * k + 0.6 * pl; p['shR'][1] = 0.4 * k
    p['head'][0] = 0.35; return p
def A_chin_hit(g, f, d):
    p = idle(base(), f); hit = d.get('hit', 14); up = ss(hit - 4, hit, g)
    p['shR'][0] = lerp(-0.2, -2.3, up); p['elR'][0] = lerp(-0.4, -2.2, up)
    knock = ss(hit, hit + 3, g) * (1 - ss(hit + 10, hit + 30, g))
    p['head'][0] = -0.5 * knock; p['spine'][0] = -0.2 * knock; p['dy'] = 0.05 * knock; return p
def A_jump(g, f, d):
    T0, Tf = d.get('t0', 10), d.get('tf', 40); H = d.get('H', 2.0)
    p = base()
    if g < T0:
        c = ss(0, T0, g); p['knL'][0] = p['knR'][0] = 0.9 * c; p['hipL'][0] = p['hipR'][0] = -0.6 * c; p['spine'][0] = 0.4 * c; p['dz'] = -0.18 * c
        p['shL'][0] = p['shR'][0] = 0.6 * c
    elif g < Tf:
        t = (g - T0) / (Tf - T0); p['dz'] = 4 * H * t * (1 - t)
        p['shL'][0] = p['shR'][0] = -2.4 * (1 - t) - 0.5; p['shL'][1] = -0.4; p['shR'][1] = 0.4
        p['knL'][0] = p['knR'][0] = 0.3 + 0.6 * t; p['hipL'][0] = p['hipR'][0] = -0.3
    else:   # aterrissa: joelhos amortecem o peso e voltam com leve rebote
        gi = g - Tf; k = math.exp(-gi / 6.0) * (1 - math.exp(-gi / 1.2))
        k = max(k, 0) * 2.2 + 0.05 * math.exp(-gi / 10.0) * math.sin(gi * 0.6)
        p['knL'][0] = p['knR'][0] = 1.0 * k; p['hipL'][0] = p['hipR'][0] = -0.6 * k; p['spine'][0] = 0.35 * k; p['dz'] = -0.17 * k
        p['shL'][0] = p['shR'][0] = -0.4 * k; p['head'][0] = 0.15 * k
    return p
def A_fall_back(g, f, d):
    p = base(); T = 13.0; u = min(1.0, g / T); t = u * u   # gravidade: comeca devagar e acelera
    gi = max(0.0, g - T); bo = math.exp(-gi / 4.0) * abs(math.sin(gi * 0.75)) if g > T else 0.0
    p['rx'] = -(math.pi / 2) * t + 0.12 * bo; p['dz'] = lerp(0, 0.18, t) + 0.25 * math.sin(math.pi * u) * (1 - u) + 0.07 * bo
    fl = math.exp(-gi / 5.0) * math.sin(gi * 0.8) if g > T else 0.0   # bracos e pernas balancam no impacto
    p['shL'][1] = -0.9 * t - 0.35 * fl; p['shR'][1] = 0.9 * t + 0.35 * fl; p['shL'][0] = p['shR'][0] = -1.6 * (1 - t) * u
    p['knL'][0] = 0.7 * t + 0.3 * fl; p['hipL'][0] = -0.5 * t - 0.25 * fl; p['knR'][0] = 0.2 * fl
    p['head'][0] = -0.2 * t + 0.25 * fl; return p
def A_put_ring_back(g, f, d):
    p = A_sit_ground(g, f, d); k = ss(0, 15, g)
    p['shL'][0] = -0.9 * k + 0.5 * (1 - k); p['elL'][0] = -1.2 * k; p['shR'][0] = -0.95 * k + 0.5 * (1 - k); p['elR'][0] = -1.0 * k; p['head'][0] = 0.3 * k
    return p
def A_push(g, f, d):   # flexao (treino com as argolas)
    p = base(); t = 0.5 + 0.5 * math.sin(f / 9); p['rx'] = math.pi / 2 - 0.35; p['dz'] = 0.32 + 0.1 * t
    p['shL'][0] = p['shR'][0] = -1.57 + 0.0; p['elL'][0] = p['elR'][0] = -0.9 * (1 - t) - 0.1; p['head'][0] = -0.6; return p
def A_pull_rope(g, f, d):
    p = base(); t = math.sin(f * 0.38) * 0.05
    p['spine'][0] = -0.45 + t; p['shL'][0] = p['shR'][0] = -1.4; p['elL'][0] = p['elR'][0] = -0.1
    p['hipL'][0] = -0.6; p['knL'][0] = 0.5; p['hipR'][0] = 0.4; p['knR'][0] = 0.7; p['dz'] = -0.1; p['head'][0] = 0.2; return p
def A_wrap(g, f, d):   # da voltas com a corda: bracos circulando
    p = base(); ph = f / 5.0
    p['shL'][0] = -1.2 + 0.5 * math.sin(ph); p['shR'][0] = -1.2 + 0.5 * math.sin(ph + 1.2); p['elL'][0] = p['elR'][0] = -0.6
    p['shL'][2] = 0.5 * math.cos(ph); p['shR'][2] = 0.5 * math.cos(ph + 1.2)
    p['spine'][0] = 0.3; p['knL'][0] = p['knR'][0] = 0.4; p['hipL'][0] = p['hipR'][0] = -0.3; p['dz'] = -0.05; return p
def A_hand_shoulder(g, f, d):
    p = idle(base(), f); k = ss(0, 12, g); s = d.get('side', 'R')
    p['sh' + s][0] = -1.1 * k; p['sh' + s][2] = d.get('yaw', 0.5) * k; p['el' + s][0] = -0.4 * k; return p
def A_show_wrists(g, f, d):
    p = idle(base(), f); k = ss(0, 12, g)
    p['shL'][0] = p['shR'][0] = -1.1 * k; p['elL'][0] = p['elR'][0] = -0.6 * k; p['shL'][1] = 0.2 * k; p['shR'][1] = -0.2 * k; return p
def A_lift_fail(g, f, d):   # rafa agachado puxando a argola do chao: agacha com a pelve, costas retas inclinadas, treme de forca
    p = base(); t = math.sin(f * 0.5) * 0.035; a = 0.28
    p['hips'][0] = a; p['spine'][0] = 0.55 + t; p['neck'][0] = -0.2; p['head'][0] = -0.35
    for s_, X in (('L', 1), ('R', -1)):
        th = -0.8; kn = 1.45
        p['hip' + s_][0] = th - a; p['hip' + s_][1] = 0.12 * X; p['kn' + s_][0] = kn; p['an' + s_][0] = -(th + kn)
        p['sh' + s_][0] = -0.62 + t; p['sh' + s_][1] = -0.12 * X; p['el' + s_][0] = -0.1
    if d.get('grab') is not None:   # as duas maos na argola do chao (cinematica do braco ate a argola de verdade)
        lz = contact_low(p); gy = d['grab']
        for s_, X in (('L', 1), ('R', -1)): ik_arm(p, s_, Vector((0.1 * X, gy, lz + 0.07 + 0.01 * t)), iters=30)
    fall = ss(d.get('fall', 999), d.get('fall', 999) + 10, g)
    if fall > 0:   # solta a argola e cai sentado PARA TRAS (pernas abertas, a argola fica entre os pes)
        q = A_sit_ground(g, f, d); q['head'][0] = -0.15; q['dy'] = 0.6; out = mixp(p, q, fall); return out
    return p
def A_throw(g, f, d):   # arremesso de beisebol
    rel = d.get('rel', 25); wind = ss(0, rel - 6, g); thr = ss(rel - 6, rel + 2, g)
    p = base(); p['shR'][0] = lerp(lerp(0, 1.2, wind), -1.6, thr); p['shR'][1] = 0.6 * wind * (1 - thr); p['elR'][0] = -1.3 * wind * (1 - thr) - 0.2
    p['spine'][2] = lerp(0.4 * wind, -0.5, thr); p['hipL'][0] = -0.9 * wind * (1 - thr) - 0.3 * thr; p['knL'][0] = 0.6 * wind; p['spine'][0] = 0.3 * thr
    p['shL'][0] = -0.8 * wind; return p
def A_listen(g, f, d):
    p = idle(base(), f); k = ss(0, 10, g); p['head'][2] = 0.6 * k * d.get('dir', 1); p['head'][0] = -0.1 * k; return p

# ------------------------------------------------------------------ efeitos (pools reaproveitados)
class Pool:
    def __init__(self, maker, n):
        self.objs = [maker(i) for i in range(n)]; self.busy = [[] for _ in range(n)]; self.jobs = [[] for _ in range(n)]
    def spawn(self, f0, f1, fn):
        for i, b in enumerate(self.busy):
            if all(f1 < a - 1 or f0 > c + 1 for a, c in b):
                b.append((f0, f1)); self.jobs[i].append((f0, f1, fn)); return self.objs[i]
        return None
    def bake(self, alpha=False, rot=False):
        for o, jobs in zip(self.objs, self.jobs):
            L = [[], [], []]; S = [[], [], []]; A = []; Rr = [[], [], []]
            for f0, f1, fn in sorted(jobs, key=lambda j: j[0]):
                if f0 > 0:
                    for i in range(3): L[i].append((f0 - 1, HIDE[i])); S[i].append((f0 - 1, 0.0))
                    A.append((f0 - 1, 0.0))
                for f in range(max(0, f0), min(NF, f1 + 1)):
                    r = fn(f - f0, f)
                    loc, sc = r[0], r[1]; al = r[2] if len(r) > 2 else 1.0; ro = r[3] if len(r) > 3 else (0, 0, 0)
                    for i in range(3): L[i].append((f, loc[i])); S[i].append((f, sc[i] if isinstance(sc, (tuple, list)) else sc)); Rr[i].append((f, ro[i]))
                    A.append((f, al))
                if f1 + 1 < NF:
                    for i in range(3): L[i].append((f1 + 1, HIDE[i])); S[i].append((f1 + 1, 0.0))
                    A.append((f1 + 1, 0.0))
            if not jobs:
                for i in range(3): L[i].append((0, HIDE[i])); S[i].append((0, 0.0))
            for i in range(3): key(o, 'location', i, L[i]); key(o, 'scale', i, S[i])
            if rot and jobs:
                for i in range(3): key(o, 'rotation_euler', i, Rr[i])
            if alpha and A: key(o, 'color', 3, A)

class FX:
    """efeitos mais reais: poeira em nuvens que se desfazem, estilhacos com quique, onda de choque, faiscas, respingos, raio, chuva"""
    def __init__(self):
        dm = toon('dust', '#e8d6bd', shade=0.72, alpha=True, rim=False)
        sm = toon('smoke', '#b9b3ad', shade=0.7, alpha=True, rim=False)
        self.dust = Pool(lambda i: make('sphere', HIDE, (1, 1, 1), mat=dm if i % 3 else sm, segs=14, name='dust%d' % i), 260)
        cm = toon('debris', '#9c958c', shade=0.6, spec=True)
        self.debris = Pool(lambda i: make('cube', HIDE, (1, 1, 1), mat=cm, ol=0.0, segs=4, smooth=False, name='deb%d' % i), 120)
        wm = toon('shock', '#fff4dc', flat=True, alpha=True)
        self.shock = Pool(lambda i: make('torus:0.08', HIDE, (1, 1, 1), mat=wm, segs=40, name='shock%d' % i), 16)
        spk = toon('spark', '#ffb43a', flat=True, emit=3.0)
        self.spark = Pool(lambda i: make('cylcap', HIDE, (0.006, 0.006, 0.05), mat=spk, segs=5, name='spark%d' % i), 220)
        wt = toon('drop', '#e9f6ff', shade=0.8, alpha=True, rim=False)
        self.drop = Pool(lambda i: make('sphere', HIDE, (1, 1, 1), mat=wt, segs=10, name='drop%d' % i), 120)
        fl = toon('flash', '#ffffff', flat=True, alpha=True)
        self.flash = Pool(lambda i: make('sphere', HIDE, (1, 1, 1), mat=fl, segs=16, name='flash%d' % i), 4)
        for o in self.dust.objs + self.shock.objs + self.drop.objs + self.flash.objs: o.color = (1, 1, 1, 0)
        self.spl = []
        wd = toon('wind', '#ffffff', flat=True, alpha=True)
        self.wind = Pool(lambda i: make('cylcap', HIDE, (0.006, 0.006, 0.5), mat=wd, segs=5, name='wind%d' % i), 140)
        for o in self.wind.objs: o.color = (1, 1, 1, 0)

    def puff(self, f, pos, n=6, size=0.25, spread=0.6, up=0.5, life=30, seed=0, drift=(0, 0, 0)):
        r = random.Random(seed * 977 + f)
        for j in range(n):
            ang = r.uniform(0, 2 * math.pi); sp = r.uniform(0.4, 1.0) * spread; sz = size * r.uniform(0.7, 1.3); lf = int(life * r.uniform(0.8, 1.2))
            up_ = up * r.uniform(0.5, 1.2); f0 = f + r.randint(0, 3)
            def fn(g, ff, ang=ang, sp=sp, sz=sz, lf=lf, up_=up_):
                t = g / lf; e = 1 - (1 - t) ** 3
                x = pos[0] + math.cos(ang) * sp * e + drift[0] * t; y = pos[1] + math.sin(ang) * sp * e + drift[1] * t; z = pos[2] + up_ * e + drift[2] * t
                s = sz * (0.4 + 1.3 * e); a = 0.9 * (1 - ss(0.35, 1.0, t))
                return (x, y, z), (s, s, s * 0.85), a
            self.dust.spawn(f0, f0 + lf, fn)

    def debris_burst(self, f, pos, n=10, speed=3.0, seed=0, size=0.05):
        r = random.Random(seed * 31 + f)
        for j in range(n):
            v = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0.8, 1.8))).normalized() * speed * r.uniform(0.5, 1.1)
            sz = size * r.uniform(0.5, 1.4); spin = Vector((r.uniform(-0.6, 0.6), r.uniform(-0.6, 0.6), r.uniform(-0.6, 0.6)))
            path = []; p = Vector(pos); vv = v.copy()
            for k in range(45):
                vv.z -= 9.8 / FPS; p = p + vv / FPS
                if p.z < sz: p.z = sz; vv.z = -vv.z * 0.35; vv.x *= 0.6; vv.y *= 0.6; spin *= 0.6
                path.append(p.copy())
            def fn(g, ff, path=path, sz=sz, spin=spin):
                q = path[min(g, len(path) - 1)]; return tuple(q), (sz, sz * 0.8, sz * 0.6), 1.0, tuple(spin * g)
            self.debris.spawn(f, f + 44, fn)

    def shockwave(self, f, pos, R=2.5, life=14):
        def fn(g, ff):
            t = g / life; s = 0.2 + R * (1 - (1 - t) ** 2); return (pos[0], pos[1], pos[2] + 0.03), (s, s, s * 0.4), 0.85 * (1 - t)
        self.shock.spawn(f, f + life, fn)

    def sparks(self, f, pos, n=14, speed=2.5, seed=0, up=1.0):
        r = random.Random(seed * 13 + f)
        for j in range(n):
            v = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0.3, 1.2) * up)).normalized() * speed * r.uniform(0.5, 1.2)
            lf = r.randint(8, 16)
            def fn(g, ff, v=v, lf=lf):
                t = g / FPS; p = Vector(pos) + v * t + Vector((0, 0, -4.9 * t * t)); dirv = (v + Vector((0, 0, -9.8 * t))).normalized()
                s = 1.0 - g / lf; rot = dirv.to_track_quat('Z', 'Y').to_euler()
                return tuple(p), (s, s, 1.0 + 1.5 * s), 1.0, tuple(rot)
            self.spark.spawn(f, f + lf, fn)

    def splash(self, f, pos, n=16, speed=3.0, seed=0, size=0.07):
        r = random.Random(seed * 7 + f)
        for j in range(n):
            v = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(1.2, 2.5))).normalized() * speed * r.uniform(0.5, 1.2); sz = size * r.uniform(0.6, 1.4)
            def fn(g, ff, v=v, sz=sz):
                t = g / FPS; p = Vector(pos) + v * t + Vector((0, 0, -4.9 * t * t)); a = 0.9 * (1 - g / 26)
                return tuple(p), (sz, sz, sz * 1.4), a
            self.drop.spawn(f, f + 26, fn)

    def flash_at(self, f, pos, R=1.0, life=6):
        def fn(g, ff):
            t = g / life; s = R * (0.4 + 0.8 * t); return pos, (s, s, s), 0.9 * (1 - t)
        self.flash.spawn(f, f + life, fn)

    def gust(self, f, pos, vel, seed=0, n=2):
        """riscos de vento passando pelo corredor: nascem na frente e correm para tras mais rapido que ele"""
        r = random.Random(seed * 131 + f); sp = math.hypot(vel[0], vel[1]) or 1.0; ux, uy = vel[0] / sp, vel[1] / sp
        rz = math.atan2(-ux, uy)
        for j in range(n):
            side = r.uniform(-0.7, 0.7); z = r.uniform(0.25, 1.9); L = r.uniform(0.6, 1.2); lf = r.randint(5, 8)
            x0 = pos[0] + ux * 2.0 - uy * side; y0 = pos[1] + uy * 2.0 + ux * side
            def fn(g, ff, x0=x0, y0=y0, z=z, L=L, lf=lf):
                t = g / lf; d = -(sp * 1.0 + 25.0) / 30.0 * g
                return (x0 + ux * d, y0 + uy * d, z), (1, 1, L), 0.55 * math.sin(math.pi * min(1, t)), (math.pi / 2, 0, rz)
            self.wind.spawn(f, f + lf, fn)

    def bake(self):
        self.dust.bake(alpha=True); self.debris.bake(rot=True); self.shock.bake(alpha=True)
        self.spark.bake(rot=True); self.drop.bake(alpha=True); self.flash.bake(alpha=True); self.wind.bake(alpha=True, rot=True)

def rain(cam, frames, n=140, seed=3):
    """chuva presa a camera: tracos caindo em laco so' nos frames da tempestade"""
    rm = toon('rain', '#cfe0f0', flat=True, alpha=True)
    r = random.Random(seed); objs = []
    fr = sorted(frames)
    for i in range(n):
        o = make('cylcap', HIDE, (0.006, 0.006, 0.22), rot=(math.pi / 2 + 0.2, 0, 0), mat=rm, segs=4, name='rain%d' % i); o.color = (1, 1, 1, 0.55)
        o.parent = cam
        x = r.uniform(-1.6, 1.6); z = r.uniform(-1.0, -9.0); y0 = r.uniform(-3, 3); ph = r.uniform(0, 1); sp = r.uniform(0.18, 0.28)
        pairs = []; prev = None
        for f in fr:
            if prev is not None and f != prev + 1: pairs.append((prev + 1, None))
            yy = 3 - ((ph + f * sp / 6.0) % 1.0) * 6.0
            pairs.append((f, (x * (-z) / 3.0, yy * (-z) / 3.0 * 0.6, z))); prev = f
        L = [[], [], []]; S = []
        if fr and fr[0] > 0:
            for i_ in range(3): L[i_].append((fr[0] - 1, HIDE[i_]))
            S.append((fr[0] - 1, 0.0))
        for f, v in pairs:
            if v is None:
                for i_ in range(3): L[i_].append((f, HIDE[i_]))
                S.append((f, 0.0)); continue
            for i_ in range(3): L[i_].append((f, v[i_]))
            S.append((f, 1.0))
        if fr and fr[-1] + 1 < NF:
            for i_ in range(3): L[i_].append((fr[-1] + 1, HIDE[i_]))
            S.append((fr[-1] + 1, 0.0))
        for i_ in range(3): key(o, 'location', i_, L[i_])
        for i_ in range(3): key(o, 'scale', i_, S, 'CONSTANT')
        objs.append(o)
    return objs

def crack_mesh(name, seed, R=1.0):
    rnd = random.Random(seed); bm = bmesh.new()
    for k in range(8):
        a = k / 8 * 2 * math.pi + rnd.uniform(-0.3, 0.3); pts = [Vector((0, 0, 0))]; ang = a
        for j in range(5):
            ang += rnd.uniform(-0.5, 0.5); ln = rnd.uniform(0.1, 0.22) * R
            pts.append(pts[-1] + Vector((math.cos(ang), math.sin(ang), 0)) * ln)
            if j == 2 and rnd.random() < 0.6:   # galho
                b = pts[-1] + Vector((math.cos(ang + 0.8), math.sin(ang + 0.8), 0)) * ln * 0.8
                n = Vector((-math.sin(ang + 0.8), math.cos(ang + 0.8), 0)) * 0.012
                bm.faces.new([bm.verts.new(pts[-1] + n), bm.verts.new(b), bm.verts.new(pts[-1] - n)])
        for j in range(len(pts) - 1):
            p0, p1 = pts[j], pts[j + 1]; d = (p1 - p0).normalized(); n = Vector((-d.y, d.x, 0))
            w0 = 0.04 * (1 - j / 5) * R + 0.005; w1 = 0.04 * (1 - (j + 1) / 5) * R + 0.004
            bm.faces.new([bm.verts.new(p0 + n * w0), bm.verts.new(p1 + n * w1), bm.verts.new(p1 - n * w1), bm.verts.new(p0 - n * w0)])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); COL.objects.link(o); me.materials.append(toon('crack', '#24100d', flat=True))
    return o

def slabs(pos, seed, n=6, R=0.45):
    """placas de concreto levantadas em volta do impacto"""
    r = random.Random(seed); out = []; m = toon('slab', '#b9b2a8', shade=0.6, spec=True)
    for k in range(n):
        a = k / n * 2 * math.pi + r.uniform(-0.3, 0.3); d = R * r.uniform(0.6, 1.0)
        o = make('cube', (pos[0] + math.cos(a) * d, pos[1] + math.sin(a) * d, 0.01), (r.uniform(0.08, 0.16), r.uniform(0.06, 0.12), 0.025),
                 rot=(r.uniform(-0.3, 0.3), r.uniform(0.15, 0.45) * (1 if math.cos(a) > 0 else -1), a), mat=m, ol=0.006, smooth=False, segs=4)
        out.append(o)
    return out

# ------------------------------------------------------------------ torcida modelada e animada
CROWD_SHIRTS = ['#e2382f', '#2f6fd6', '#f2c230', '#ffffff', '#3cae5a', '#f07f2a', '#9b4fd0', '#1f2a44', '#ff7fb0', '#22a7a0']
CROWD_SKIN = ['#f6cfa8', '#eec08f', '#c99067', '#8d5a3b', '#f1d1b5']
CROWD_HAIR = ['#2b2330', '#5a3a22', '#f2b93b', '#a33a1e', '#1a1a1a', '#d9d4cc']

def crowd_figure_mesh(name, variant):
    """mini personagem (corpo + bracos com shape key 'up', pernas) numa malha so'; cabeca separada (vira)"""
    bm = bmesh.new()
    def add_sphere(c, s, mi, seg=10):
        r = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(5, seg // 2), radius=1)
        for v in r['verts']: v.co = Vector((v.co.x * s[0] + c[0], v.co.y * s[1] + c[1], v.co.z * s[2] + c[2]))
        for fc in {fc for v in r['verts'] for fc in v.link_faces}: fc.material_index = mi; fc.smooth = True
        return r['verts']
    body = add_sphere((0, 0, 0.42), (0.17, 0.13, 0.22), 0)
    add_sphere((0.07, 0, 0.12), (0.06, 0.06, 0.14), 3, 6); add_sphere((-0.07, 0, 0.12), (0.06, 0.06, 0.14), 3, 6)
    armL = add_sphere((0.2, 0, 0.42), (0.045, 0.045, 0.16), 0, 6); armR = add_sphere((-0.2, 0, 0.42), (0.045, 0.045, 0.16), 0, 6)
    hL = add_sphere((0.21, -0.01, 0.25), (0.045, 0.045, 0.045), 1, 6); hR = add_sphere((-0.21, -0.01, 0.25), (0.045, 0.045, 0.045), 1, 6)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    # shape key: bracos para cima (gira em torno do ombro)
    ids = {}
    tmp = bmesh.new(); tmp.from_mesh(me); tmp.verts.ensure_lookup_table()
    me.shape_keys if False else None
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    o.shape_key_add(name='Basis'); up = o.shape_key_add(name='up')
    for i, v in enumerate(me.vertices):
        x, y, z = v.co
        if abs(x) > 0.15 and z > 0.18 and z < 0.62:   # braco/mao
            sx = 1 if x > 0 else -1; sh = Vector((0.19 * sx, 0, 0.56)); rel = Vector((x, y, z)) - sh
            ang = -2.5 * sx; c, s = math.cos(ang), math.sin(ang)
            nx = rel.x * c - rel.z * s; nz = rel.x * s + rel.z * c
            up.data[i].co = sh + Vector((nx, rel.y, nz))
    cl = o.shape_key_add(name='clap'); wv = o.shape_key_add(name='wave')
    for i, v in enumerate(me.vertices):
        x, y, z = v.co
        if abs(x) > 0.15 and z > 0.18 and z < 0.62:
            sx = 1 if x > 0 else -1; sh = Vector((0.19 * sx, 0, 0.56)); rel = Vector((x, y, z)) - sh
            r1 = Matrix.Rotation(-1.75, 3, 'X'); r2 = Matrix.Rotation(-0.62 * sx, 3, 'Z')   # bracos a frente, maos se encontram (palmas)
            cl.data[i].co = sh + r2 @ (r1 @ rel)
            if sx > 0: wv.data[i].co = sh + Matrix.Rotation(-2.75, 3, 'Y') @ rel           # um braco la' em cima (aceno / punho)
    tmp.free()
    return o

def crowd_head_mesh(name, hairstyle):
    bm = bmesh.new()
    def add_sphere(c, s, mi, seg=12, cut=None):
        r = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(5, seg // 2), radius=1)
        dele = []
        for v in r['verts']:
            if cut and cut(v.co): dele.append(v)
            v.co = Vector((v.co.x * s[0] + c[0], v.co.y * s[1] + c[1], v.co.z * s[2] + c[2]))
        for fc in {fc for v in r['verts'] for fc in v.link_faces}: fc.material_index = mi; fc.smooth = True
        if dele: bmesh.ops.delete(bm, geom=dele, context='VERTS')
    add_sphere((0, 0, 0.16), (0.15, 0.14, 0.145), 1, 12)
    if hairstyle == 0: add_sphere((0, 0.01, 0.175), (0.158, 0.152, 0.15), 2, 12, cut=lambda c: (c.z < 0.25 and c.y < -0.2) or c.z < -0.3)
    elif hairstyle == 1:
        add_sphere((0, 0.01, 0.175), (0.158, 0.152, 0.15), 2, 12, cut=lambda c: (c.z < 0.35 and c.y < -0.1) or c.z < -0.5)
        add_sphere((0, 0.12, 0.08), (0.11, 0.06, 0.12), 2, 10)
    else: add_sphere((0, 0.015, 0.2), (0.16, 0.155, 0.13), 2, 12, cut=lambda c: (c.z < 0.45 and c.y < 0.0) or c.z < -0.2)
    for X in (1, -1):
        add_sphere((0.05 * X, -0.13, 0.18), (0.025, 0.012, 0.032), 4, 6)
        add_sphere((0.05 * X - 0.008 * X, -0.141, 0.19), (0.008, 0.004, 0.009), 5, 5)
    add_sphere((0, -0.135, 0.11), (0.03, 0.01, 0.014), 4, 8)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return me

def build_crowd(x0, x1, y_first, ytier, ztier, ntier, side=1, spacing=0.95, seed=11, actions=None):
    """torcida: cada pessoa = corpo (malha com shape key) + cabeca (vira). Cores por objeto. actions = dict de acoes compartilhadas"""
    r = random.Random(seed)
    skins = [toon('csk%d' % i, c, shade=0.72) for i, c in enumerate(CROWD_SKIN)]
    shirts = [toon('csh%d' % i, c, shade=0.7) for i, c in enumerate(CROWD_SHIRTS)]
    hairs = [toon('chr%d' % i, c, shade=0.6) for i, c in enumerate(CROWD_HAIR)]
    pants = [toon('cpn%d' % i, c, shade=0.7) for i, c in enumerate(['#2a3550', '#3a3a3a', '#5a4632', '#1f2a44'])]
    ink = toon('cink', '#1c1416', flat=True); wht = toon('cwht', '#ffffff', flat=True)
    bodies = [crowd_figure_mesh('cbody%d' % v, v) for v in range(4)]
    for b in bodies: b.location = HIDE
    heads = [crowd_head_mesh('chead%d' % h, h) for h in range(3)]
    people = []
    for t in range(ntier):
        y = (y_first + t * ytier) * side; z = ztier * (t + 1)
        x = x0 + r.uniform(0, 0.4)
        while x < x1:
            if r.random() < 0.9:
                v = r.randrange(4); bo = bpy.data.objects.new('cp%d' % len(people), bodies[v].data); COL.objects.link(bo)
                bo.location = (x + r.uniform(-0.12, 0.12), y + r.uniform(-0.1, 0.1), z); bo.rotation_euler = (0, 0, 0 if side > 0 else math.pi)
                sc_ = r.uniform(0.92, 1.15); bo.scale = (sc_, sc_, sc_)
                for m in (shirts[r.randrange(len(shirts))], skins[r.randrange(len(skins))], hairs[0], pants[r.randrange(len(pants))]):
                    bo.data.materials.append(m) if len(bo.data.materials) < 4 else None
                for i, m in enumerate((shirts[r.randrange(len(shirts))], skins[r.randrange(len(skins))], hairs[r.randrange(len(hairs))], pants[r.randrange(len(pants))])):
                    bo.material_slots[i].link = 'OBJECT'; bo.material_slots[i].material = m
                hd = bpy.data.objects.new('ch%d' % len(people), heads[r.randrange(3)]); COL.objects.link(hd)
                for m in (skins[0], skins[0], hairs[0], ink, ink, wht): hd.data.materials.append(m) if len(hd.data.materials) < 6 else None
                sk = skins[r.randrange(len(skins))]
                for i, m in enumerate((sk, sk, hairs[r.randrange(len(hairs))], ink, ink, wht)):
                    hd.material_slots[i].link = 'OBJECT'; hd.material_slots[i].material = m
                hd.parent = bo; hd.location = (0, 0, 0.6)
                ol = bo.modifiers.new('ol', 'SOLIDIFY') if False else None
                grp = r.randrange(4)
                if actions:
                    bo.animation_data_create(); bo.animation_data.action = actions['bob'][grp]
                    hd.animation_data_create(); hd.animation_data.action = actions['head'][0 if side > 0 else 1]
                people.append((bo, hd, v, grp))
            x += spacing * r.uniform(0.9, 1.15)
    return bodies, people

def crowd_actions(cheer_pairs, turn_pairs_pos, turn_pairs_neg, nf):
    """acoes compartilhadas: bob (delta_location z) por grupo; cabeca vira (rotation z). cheer_pairs: [(f, intensidade 0..1)]"""
    def inten(f):
        v = 0.0
        for a, b, k in cheer_pairs:
            v = max(v, k * ss(a, a + 10, f) * (1 - ss(b - 10, b, f)))
        return v
    bob = []
    for gph in range(4):
        act = bpy.data.actions.new('bob%d' % gph); fc = act.fcurves.new('delta_location', index=2)
        pts = []
        for f in range(0, nf, 2):
            k = inten(f); pts += [f, 0.015 * math.sin(f / 9 + gph * 1.7) + 0.16 * k * abs(math.sin(f / 4.5 + gph * 1.3))]
        fc.keyframe_points.add(len(pts) // 2); fc.keyframe_points.foreach_set('co', pts); fc.update(); bob.append(act)
    head = []
    for pairs in (turn_pairs_pos, turn_pairs_neg):
        act = bpy.data.actions.new('head'); fc = act.fcurves.new('rotation_euler', index=2)
        fc.keyframe_points.add(len(pairs)); fc.keyframe_points.foreach_set('co', [c for p in pairs for c in p]); fc.update(); head.append(act)
    return {'bob': bob, 'head': head}, inten

def crowd_arms(bodies, cheer_fn, nf):
    for gi, b in enumerate(bodies):
        kb = b.data.shape_keys.key_blocks['up']; pts = []
        for f in range(0, nf, 2):
            k = cheer_fn(f); pts.append((f, min(1, k * (0.6 + 0.4 * abs(math.sin(f / 6 + gi * 0.9))))))
        key(b.data.shape_keys, 'key_blocks["up"].value', 0, pts)

# ------------------------------------------------------------------ ceu / luz
def sky_dome(center, R, top, bottom, name='sky', stars=False):
    o = make('sphere', center, (R, R, R), segs=32, name=name)
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; Lk = m.node_tree.links; N.clear()
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); rp = N.new('ShaderNodeValToRGB')
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*lin(hexc(bottom)), 1)
    rp.color_ramp.elements[1].position = 0.4; rp.color_ramp.elements[1].color = (*lin(hexc(top)), 1)
    em = N.new('ShaderNodeEmission'); ou = N.new('ShaderNodeOutputMaterial')
    Lk.new(tc.outputs['Normal'], sep.inputs[0]); Lk.new(sep.outputs['Z'], rp.inputs[0]); Lk.new(rp.outputs[0], em.inputs[0])
    if stars:
        vn = N.new('ShaderNodeTexVoronoi'); vn.inputs['Scale'].default_value = 180; rs = N.new('ShaderNodeValToRGB')
        rs.color_ramp.elements[0].position = 0.0; rs.color_ramp.elements[0].color = (1, 1, 1, 1); rs.color_ramp.elements[1].position = 0.035; rs.color_ramp.elements[1].color = (0, 0, 0, 1)
        ad = N.new('ShaderNodeMix'); ad.data_type = 'RGBA'; ad.blend_type = 'ADD'; ad.inputs['Factor'].default_value = 1.0
        Lk.new(tc.outputs['Generated'], vn.inputs['Vector']); Lk.new(vn.outputs['Distance'], rs.inputs[0])
        Lk.new(rp.outputs[0], ad.inputs[6]); Lk.new(rs.outputs[0], ad.inputs[7]); Lk.new(ad.outputs[2], em.inputs[0])
    m['tsky'] = 1; m['tsky_top'] = top; m['tsky_bot'] = bottom; m['tstars'] = int(stars)
    Lk.new(em.outputs[0], ou.inputs[0]); o.data.materials.append(m); o.data.flip_normals()
    return o, em

def build_crowd_merged(x0, x1, y_first, ytier, ztier, ntier, side=1, spacing=0.95, seed=11, ngroups=4, rows_per=1, fill=0.9, z0=None):
    """torcida em POUCOS objetos (1 por grupo): mesma aparencia, render rapido. Shape keys: 'up' (bracos), 'turn' (cabeca vira)."""
    r = random.Random(seed)
    pal = [toon('csh%d' % i, c, shade=0.7) for i, c in enumerate(CROWD_SHIRTS)]
    skins = [toon('csk%d' % i, c, shade=0.72) for i, c in enumerate(CROWD_SKIN)]
    hairs = [toon('chr%d' % i, c, shade=0.6) for i, c in enumerate(CROWD_HAIR)]
    pants = [toon('cpn%d' % i, c, shade=0.7) for i, c in enumerate(['#2a3550', '#3a3a3a', '#5a4632', '#1f2a44'])]
    ink = toon('cink', '#1c1416', flat=True); wht = toon('cwht', '#ffffff', flat=True)
    MATS_ = pal + skins + hairs + pants + [ink, wht]
    iS, iK, iH, iP, iI, iW = 0, len(pal), len(pal) + len(skins), len(pal) + len(skins) + len(hairs), len(MATS_) - 2, len(MATS_) - 1
    bodies = [crowd_figure_mesh('cbodyT%d_%d' % (seed, v), v) for v in range(4)]
    heads = [crowd_head_mesh('cheadT%d_%d' % (seed, h), h) for h in range(3)]
    BT_ = []
    for b in bodies:
        me = b.data; kb = me.shape_keys.key_blocks
        BT_.append(([tuple(v.co) for v in kb['Basis'].data], {k: [tuple(v.co) for v in kb[k].data] for k in ('up', 'clap', 'wave')}, [(list(p.vertices), p.material_index) for p in me.polygons]))
        b.location = HIDE
    HT_ = [([tuple(v.co) for v in h.vertices], [(list(p.vertices), p.material_index) for p in h.polygons]) for h in heads]
    CH = 40.0; nch = max(1, int(math.ceil((x1 - x0) / CH)))   # torcida em blocos de 40 m: o motor so' desenha o bloco que aparece no quadro
    G = [dict(V=[], U=[], C=[], W=[], T=[], F=[], M=[]) for _ in range(ngroups * nch)]
    rot = 0.0 if side > 0 else math.pi; c_, s_ = math.cos(rot), math.sin(rot)
    def tr(p, ox, oy, oz, sc):
        x, y, z = p[0] * sc, p[1] * sc, p[2] * sc; return (x * c_ - y * s_ + ox, x * s_ + y * c_ + oy, z + oz)
    turn = 1.25 * (1 if side > 0 else -1)
    rows = [(t, ro) for t in range(ntier) for ro in range(rows_per)]
    for t, ro in rows:
        y = (y_first + t * ytier + ro * ytier / rows_per) * side; z = z0 + ztier * t if z0 is not None else ztier * (t + 1); x = x0 + r.uniform(0, 0.4) + ro * spacing * 0.5
        while x < x1:
            if r.random() < fill:
                g = G[r.randrange(ngroups) * nch + min(nch - 1, int((x - x0) / CH))]; v = r.randrange(4); sc = r.uniform(0.92, 1.15)
                ox, oy = x + r.uniform(-0.12, 0.12), y + r.uniform(-0.1, 0.1)
                ms = {0: iS + r.randrange(len(pal)), 1: iK + r.randrange(len(skins)), 2: iH + r.randrange(len(hairs)), 3: iP + r.randrange(len(pants))}
                bv, bu, bf = BT_[v]; n0 = len(g['V'])
                for vi_, p in enumerate(bv):
                    P = tr(p, ox, oy, z, sc); g['V'].append(P); g['T'].append(P)
                    g['U'].append(tr(bu['up'][vi_], ox, oy, z, sc)); g['C'].append(tr(bu['clap'][vi_], ox, oy, z, sc)); g['W'].append(tr(bu['wave'][vi_], ox, oy, z, sc))
                for vi, mi in bf: g['F'].append([n0 + i for i in vi]); g['M'].append(ms.get(mi, ms[0]))
                hv, hf = HT_[r.randrange(3)]; n0 = len(g['V']); hz = 0.6
                hm = {0: ms[1], 1: ms[1], 2: iH + r.randrange(len(hairs)), 3: iI, 4: iI, 5: iW}
                ct, st = math.cos(turn), math.sin(turn)
                for p in hv:
                    P = tr((p[0], p[1], p[2] + hz), ox, oy, z, sc); g['V'].append(P); g['U'].append(P); g['C'].append(P); g['W'].append(P)
                    q = (p[0] * ct - p[1] * st, p[0] * st + p[1] * ct, p[2] + hz); g['T'].append(tr(q, ox, oy, z, sc))
                for vi, mi in hf: g['F'].append([n0 + i for i in vi]); g['M'].append(hm.get(mi, ms[1]))
            x += spacing * r.uniform(0.9, 1.15)
    objs = []
    for gi, g in enumerate(G):
        if not g['V']: continue
        me = bpy.data.meshes.new('crowd%d_%d' % (seed, gi)); me.from_pydata(g['V'], [], g['F'])
        for m in MATS_: me.materials.append(m)
        me.polygons.foreach_set('material_index', g['M']); me.polygons.foreach_set('use_smooth', [True] * len(g['F'])); me.update()
        o = bpy.data.objects.new('crowd%d_%d' % (seed, gi), me); COL.objects.link(o)
        o.shape_key_add(name='Basis'); ku = o.shape_key_add(name='up'); kt = o.shape_key_add(name='turn')
        ku.data.foreach_set('co', [c for p in g['U'] for c in p]); kt.data.foreach_set('co', [c for p in g['T'] for c in p])
        kc = o.shape_key_add(name='clap'); kw = o.shape_key_add(name='wave')
        kc.data.foreach_set('co', [c for p in g['C'] for c in p]); kw.data.foreach_set('co', [c for p in g['W'] for c in p])
        o['cg'] = gi // nch; objs.append(o)
    return objs

def animate_crowd(objs, inten, turn_pairs, nf, seed=0, floor=0.0):
    """torcida viva: cada grupo alterna (com transicao) socar o ar pulando, bater palma e acenar; intensidade nunca abaixo de floor"""
    for gi, o in enumerate(objs):
        cg = o.get('cg', gi); r = random.Random(seed * 31 + 7 + cg * 97)   # mesmo grupo = mesmo ritmo em todos os blocos
        ph = cg * 1.7 + seed; plan = []; t = -r.randint(0, 60)
        while t < nf:
            n = r.randint(45, 120); plan.append((t, t + n, r.choice(('pump', 'clap', 'clap', 'wave', 'pump')))); t += n
        def wmode(f, m):
            w = 0.0
            for a_, b_, mm in plan:
                if mm == m and a_ - 8 <= f <= b_ + 8: w = max(w, ss(a_ - 8, a_ + 8, f) * (1 - ss(b_ - 8, b_ + 8, f)))
            return w
        UP, CL, WV, BZ = [], [], [], []
        for f in range(0, nf, 2):
            I = max(floor, inten(f)); big = ss(0.75, 0.95, inten(f))
            wp, wc, ww = wmode(f, 'pump'), wmode(f, 'clap'), wmode(f, 'wave')
            wp = wp + (1 - wp) * big; wc *= 1 - big; ww *= 1 - big; sm = max(1e-6, wp + wc + ww); wp, wc, ww = wp / sm, wc / sm, ww / sm
            pump = abs(math.sin(f / 4.6 + ph)); clap = 0.5 + 0.5 * math.sin(f * 0.75 + ph); wave = 0.5 + 0.5 * math.sin(f / 3.8 + ph)
            UP.append((f, min(1, I * wp * (0.55 + 0.45 * pump))))
            CL.append((f, min(1, I * wc * (0.72 + 0.28 * clap) * 1.15)))
            WV.append((f, min(1, I * ww * (0.6 + 0.4 * wave) * 1.2)))
            BZ.append((f, 0.012 * math.sin(f / 9 + ph) + I * (wp * (0.05 + 0.15 * big) * pump + wc * 0.025 * clap + ww * 0.02 * wave)))
        key(o, 'location', 2, BZ)
        sk = o.data.shape_keys
        key(sk, 'key_blocks["up"].value', 0, UP); key(sk, 'key_blocks["clap"].value', 0, CL); key(sk, 'key_blocks["wave"].value', 0, WV)
        key(sk, 'key_blocks["turn"].value', 0, turn_pairs)
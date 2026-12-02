# Bonequinha 3D (Blender 4.0): modelo em pecas articuladas + animacao por estado + render com fundo transparente.
#   blender -b --python boneca3d.py -- teste saida.png [pose]        -> 1 quadro de teste
#   blender -b --python boneca3d.py -- render work/estado.json work/b3d [passo] [resto]   -> quadros f%05d.png
import bpy, bmesh, math, random, json, sys, os
from mathutils import Vector
R = math.radians; random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

def mat(name, rgb, rough=.5, emit=0, sheen=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if emit: b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    if coat: b.inputs['Coat Weight'].default_value = coat
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    return m
def hx(h): return tuple(((int(h[i:i+2], 16) / 255) ** 2.2) for i in (1, 3, 5))
M = dict(pele=mat('pele', hx('#f2c6a2'), .45, sheen=.3), pele2=mat('pele2', hx('#e7b08c'), .5), polo=mat('polo', hx('#b3122b'), .7, sheen=.5),
         polo2=mat('polo2', hx('#8a0d20'), .7), calca=mat('calca', hx('#17171c'), .75), sapato=mat('sapato', hx('#2a1a14'), .35),
         branco=mat('branco', hx('#ffffff'), .25, coat=1), mel=mat('mel', hx('#b47a2c'), .25, coat=1), pupila=mat('pupila', hx('#1a0f08'), .2, coat=1),
         brilho=mat('brilho', (1, 1, 1), .1, emit=3), sobr=mat('sobr', hx('#4a2c14'), .6), labio=mat('labio', hx('#c2182f'), .25, coat=.6),
         boca=mat('boca', hx('#4a0a14'), .6), cab1=mat('cab1', hx('#553517'), .5, sheen=.4), cab2=mat('cab2', hx('#9a6524'), .45, sheen=.4),
         cab3=mat('cab3', hx('#c8923c'), .4, sheen=.4), logo=mat('logo', hx('#f4f4f4'), .5))

def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o); o.parent = parent; o.location = loc; o.rotation_mode = 'XYZ'; return o
def fin(o, m, parent, loc, smooth=True, sub=0):
    o.data.materials.append(M[m]); o.parent = parent; o.location = loc
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if sub: o.modifiers.new('s', 'SUBSURF').render_levels = sub
    return o
def esfera(name, m, parent, loc, r, sc=(1, 1, 1), rot=(0, 0, 0), seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2); o = bpy.context.object; o.name = name; o.scale = sc; o.rotation_euler = rot
    return fin(o, m, parent, loc)
def capsula(name, m, parent, r, comp, r2=None, loc=(0, 0, 0)):
    """capsula pendurada: topo na origem, desce 'comp' no eixo -Z; r no topo, r2 embaixo"""
    r2 = r2 or r; bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r2, radius2=r, depth=comp, location=(0, 0, -comp / 2)); c = bpy.context.object
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=40, ring_count=20, location=(0, 0, 0)); a = bpy.context.object
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r2, segments=40, ring_count=20, location=(0, 0, -comp)); b = bpy.context.object
    for o in (a, b): o.select_set(True)
    c.select_set(True); bpy.context.view_layer.objects.active = c; bpy.ops.object.join(); c.name = name
    bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); return fin(c, m, parent, loc)

# ---------- corpo ----------
root = empty('root'); quadril = empty('quadril', root, (0, 0, .30)); tronco = empty('tronco', quadril, (0, 0, .02))
esfera('bacia', 'calca', quadril, (0, 0, .0), .125, (1.0, .78, .62))
for sd, n in ((-1, 'E'), (1, 'D')):
    p = empty('perna' + n, quadril, (sd * .062, 0, -.02)); capsula('calca' + n, 'calca', p, .066, .225, .078)
    esfera('sapato' + n, 'sapato', p, (0, -.035, -.285), .06, (.82, 1.45, .5))
esfera('torso', 'polo', tronco, (0, 0, .125), .135, (.95, .72, 1.12))
esfera('decote', 'pele', tronco, (0, -.083, .215), .045, (.75, .4, 1.1))
for sd in (-1, 1): esfera('gola%d' % sd, 'polo2', tronco, (sd * .048, -.072, .238), .042, (.9, .5, .55), (R(-20), 0, R(sd * -38)))
esfera('logo', 'logo', tronco, (.062, -.098, .13), .014, (1.5, .3, 1))
capsula('pescoco', 'pele', tronco, .042, .05, loc=(0, 0, .285))
for sd, n in ((-1, 'E'), (1, 'D')):                      # E = esquerda da TELA (x<0), D = direita da tela
    om = empty('ombro' + n, tronco, (sd * .128, 0, .215)); capsula('manga' + n, 'polo', om, .052, .075, .05); capsula('braco' + n, 'pele', om, .04, .125, .037)
    co = empty('cotovelo' + n, om, (0, 0, -.125)); capsula('antebraco' + n, 'pele', co, .037, .11, .031)
    mao = empty('mao' + n, co, (0, 0, -.125)); esfera('palma' + n, 'pele', mao, (0, 0, -.022), .043, (.95, .62, 1.12))
    esfera('polegar' + n, 'pele', mao, (-sd * .034, -.012, -.012), .019, (.8, .8, 1.5), (0, R(sd * 35), 0))
    for i in range(4): esfera('dedo%s%d' % (n, i), 'pele', mao, ((i - 1.5) * .019, -.004, -.062 - (.004 if i in (0, 3) else 0)), .0125, (1, 1, 1.9))
# ---------- cabeca ----------
cab = empty('cabeca', tronco, (0, 0, .315)); HC = Vector((0, 0, .175)); RH = .2
esfera('cranio', 'pele', cab, HC, RH, (1, .94, 1.04), seg=64)
esfera('nariz', 'pele2', cab, HC + Vector((0, -.186, -.028)), .02, (1, .8, .85))
for sd in (-1, 1): esfera('orelha%d' % sd, 'pele', cab, HC + Vector((sd * .195, .0, -.01)), .035, (.45, .8, 1.1))
olhos = []
for sd, n in ((-1, 'E'), (1, 'D')):
    e = empty('olho' + n, cab, HC + Vector((sd * .078, -.150, .02))); olhos.append(e)
    esfera('esclera' + n, 'branco', e, (0, 0, 0), .056, (1, .62, 1.14)); esfera('iris' + n, 'mel', e, (0, -.022, -.003), .038, (1, .42, 1.04))
    esfera('pupila' + n, 'pupila', e, (0, -.034, -.003), .019, (1, .35, 1.04)); esfera('brilho' + n, 'brilho', e, (.014, -.040, .015), .009)
    esfera('cilio' + n, 'sobr', e, (0, .007, .009), .058, (1.02, .6, 1.1))
    esfera('sobr' + n, 'sobr', cab, HC + Vector((sd * .082, -.166, .108)), .034, (1.2, .3, .12), (R(8), R(sd * 12), R(sd * -6)))
boca = empty('boca', cab, HC + Vector((0, -.181, -.068))); boca.rotation_euler = (R(-12), 0, 0)
def meia_lua(name, m, r, esp, y):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=esp); o = bpy.context.object; o.name = name; o.rotation_euler = (R(90), 0, 0); bpy.ops.object.transform_apply(rotation=True)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_outer=True)
    bmesh.ops.holes_fill(bm, edges=bm.edges[:]); bm.to_mesh(o.data); bm.free(); o.scale = (1.25, 1, 1.15); return fin(o, m, boca, (0, y, 0), smooth=False)
meia_lua('labios', 'labio', .05, .016, 0); meia_lua('dentro', 'boca', .04, .016, -.004)
bpy.ops.mesh.primitive_cube_add(size=1); dn = bpy.context.object; dn.name = 'dentes'; dn.scale = (.082, .012, .014); fin(dn, 'branco', boca, (0, -.009, -.008), smooth=False)
bpy.ops.mesh.primitive_cube_add(size=1); lg = bpy.context.object; lg.name = 'lingua'; lg.scale = (.05, .012, .016); fin(lg, 'labio', boca, (0, -.008, -.043), smooth=False)
# ---------- cabelo cacheado cor de mel ----------
esfera('touca', 'cab1', cab, HC + Vector((0, .04, .04)), .212, (1.04, 1.0, 1.02), seg=48)
def cacho(p0, dir_out, comp, raio, voltas, m):
    pts = []; n = max(24, int(voltas * 14)); u = Vector((-dir_out.y, dir_out.x, 0)); u = u.normalized() if u.length > 1e-4 else Vector((1, 0, 0)); ph = random.uniform(0, 6.28)
    for i in range(n + 1):
        s = i / n; eixo = p0 + dir_out * (.055 * (1 - math.exp(-4 * s))) + Vector((0, 0, -comp * s)) + dir_out * (.03 * math.sin(s * math.pi))
        a = ph + s * voltas * 2 * math.pi + .5 * math.sin(s * 9 + ph); rr = raio * (.5 + .5 * min(1, s * 4)) * (1 - .2 * s) * (1 + .18 * math.sin(s * 13 + ph * 2))
        pts.append(eixo + u * (math.cos(a) * rr) + dir_out * (math.sin(a) * rr))
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = random.uniform(.0058, .0078); cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 4
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('cacho', cu); S.collection.objects.link(o); o.data.materials.append(M[m]); o.parent = cab; return o
cachos = []
for k in range(560):
    az = random.uniform(-180, 180); el = random.uniform(-20, 88)          # az 0 = frente (-Y)
    frente = abs(az) < 62
    if frente and el < 58: continue                                         # rosto livre
    d = Vector((math.sin(R(az)) * math.cos(R(el)), -math.cos(R(az)) * math.cos(R(el)), math.sin(R(el))))
    p0 = HC + Vector((0, .03, .03)) + d * .2
    lado = 1 - el / 90
    comp = random.uniform(.05, .10) + lado * random.uniform(.10, .26) * (1.0 if abs(az) > 62 else .25)
    if frente: comp = random.uniform(.03, .06)
    out = Vector((d.x, d.y, 0)); out = out.normalized() if out.length > .05 else Vector((random.uniform(-1, 1), random.uniform(-1, 1), 0)).normalized()
    cachos.append(cacho(p0, out, comp, random.uniform(.012, .019), comp / random.uniform(.021, .028) + 1, random.choices(['cab1', 'cab2', 'cab3'], [3, 5, 2])[0]))
for k in range(230):                                                         # cachinhos curtos em pe, dando volume no topo
    az = random.uniform(-180, 180); el = random.uniform(28, 90)
    if abs(az) < 58 and el < 60: continue
    d = Vector((math.sin(R(az)) * math.cos(R(el)), -math.cos(R(az)) * math.cos(R(el)), math.sin(R(el)))); u = d.cross(Vector((0, 0, 1))); u = u.normalized() if u.length > .05 else Vector((1, 0, 0)); v = d.cross(u)
    p0 = HC + Vector((0, .04, .04)) + d * .205; ph = random.uniform(0, 6.28); rr = random.uniform(.013, .02); alt = random.uniform(.03, .055); pts = []
    for i in range(37):
        q = i / 36; a2 = ph + q * 2.6 * 2 * math.pi; pts.append(p0 + d * (alt * q) + (u * math.cos(a2) + v * math.sin(a2)) * rr * (1 - .3 * q) + Vector((0, 0, -.02 * q * q)))
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = random.uniform(.006, .008); cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(len(pts) - 1); sp.use_endpoint_u = True; sp.order_u = 4
    for pt, q in zip(sp.points, pts): pt.co = (*q, 1)
    o = bpy.data.objects.new('cacho', cu); S.collection.objects.link(o); o.data.materials.append(M[random.choices(['cab1', 'cab2', 'cab3'], [3, 5, 2])[0]]); o.parent = cab; cachos.append(o)
for sd in (-1, 1):                                                           # mechas da frente, emoldurando o rosto
    for j in range(9):
        az = sd * random.uniform(52, 78); el = random.uniform(20, 62); d = Vector((math.sin(R(az)) * math.cos(R(el)), -math.cos(R(az)) * math.cos(R(el)), math.sin(R(el))))
        cachos.append(cacho(HC + Vector((0, .01, .02)) + d * .205, Vector((sd * .8, -.6, 0)).normalized(), random.uniform(.16, .30), random.uniform(.012, .017), random.uniform(7, 11), random.choice(['cab2', 'cab3', 'cab2', 'cab1'])))
# junta os cachos em 3 malhas (uma por cor) para o render ficar rapido
bpy.ops.object.select_all(action='DESELECT')
for o in cachos: o.select_set(True)
bpy.context.view_layer.objects.active = cachos[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); cachos[0].name = 'cachos'
for pl in cachos[0].data.polygons: pl.use_smooth = True
# ---------- cena ----------
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); S.collection.objects.link(cam); S.camera = cam
cam.location = (0, -6, .62); cam.rotation_euler = (R(90), 0, 0); cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36; cam_d.lens = 149
def luz(name, loc, energia, tam, cor=(1, 1, 1)):
    d = bpy.data.lights.new(name, 'AREA'); d.energy = energia; d.size = tam; d.color = cor; o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, .6)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
luz('chave', (-2.2, -4, 2.6), 190, 2.5, (1, .96, .9)); luz('preench', (3, -3.5, .8), 55, 3, (.9, .95, 1)); luz('contra', (1.5, 3.5, 2.6), 260, 2, (1, .9, .75)); luz('baixo', (0, -3, -.6), 20, 3)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .55, .6, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .32
S.render.engine = os.environ.get('MOTOR', 'CYCLES'); S.cycles.samples = int(os.environ.get('AMOSTRAS', 32)); S.cycles.use_denoising = False; S.cycles.device = 'CPU'; S.render.threads_mode = 'AUTO'
S.cycles.max_bounces = 3; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .05
S.render.film_transparent = True; S.render.resolution_x = 720; S.render.resolution_y = 1024; S.render.resolution_percentage = 100
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.image_settings.compression = 30
S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; S.render.use_persistent_data = True

# ---------- animacao ----------
O = bpy.data.objects
POSE = {  # por braco: (abrir para o lado, levar para a frente, dobrar cotovelo) em graus; E = esquerda da tela, D = direita
 'idle': ((14, 6, 22), (14, 6, 22)), 'hip': ((16, 4, 30), (58, 30, 55)), 'point': ((16, 4, 26), (84, 18, 14)), 'pointUp': ((16, 4, 26), (132, 12, 12)),
 'cheer': ((138, 8, 26), (138, 8, 26)), 'shock': ((48, 50, 118), (48, 50, 118)), 'shrug': ((40, 28, 96), (40, 28, 96)), 'think': ((16, 4, 26), (30, 60, 125))}
def aplicar(e):
    t = e['t']; k = e.get('k', 1); k = 1 - (1 - max(0, min(1, k))) ** 3; A, B = POSE[e.get('from', e['pose'])], POSE[e['pose']]
    fala = e.get('talk', 0); gesto = math.sin(t * 5.3) * 7 * (1 if e.get('falando') else .25)
    for i, n in enumerate('ED'):
        sd = -1 if n == 'E' else 1; ab, fr, co = (A[i][j] + (B[i][j] - A[i][j]) * k for j in range(3))
        if e.get('wave') and (n == 'D' or e['pose'] == 'cheer'): ab += math.sin(t * 9 + i) * 12; co += math.sin(t * 9 + 1 + i) * 16
        ab += math.sin(t * 2.1 + i * 1.7) * 2.5; fr += gesto * (1 if i else -.6); co += gesto * 1.4 * (1 if i else .7)
        O['ombro' + n].rotation_euler = (R(-fr), R(-sd * ab), 0); O['cotovelo' + n].rotation_euler = (R(-co), 0, R(sd * -10)); O['mao' + n].rotation_euler = (R(-8), 0, R(sd * math.sin(t * 3 + i) * 8))
    O['tronco'].rotation_euler = (R(math.sin(t * 2.6) * 1.5), R(math.sin(t * 1.9) * 2.2), R(math.sin(t * 1.4) * 5 + e.get('vira', 0)))
    O['tronco'].location.z = .02 + math.sin(t * 3.2) * .006
    O['cabeca'].rotation_euler = (R(math.sin(t * 4.1) * 3 * (1 if e.get('falando') else .4) - 2), R(math.sin(t * 1.7) * 5), R(math.sin(t * 1.25) * 9 + e.get('olha', 0) * 14))
    O['boca'].scale = (1.12 - .22 * fala, 1, .30 + fala * .8)
    pis = .08 if (t * 1.0 + .3) % 3.4 < .12 else (1.12 if e.get('wide') else 1)
    for o in olhos: o.scale = (1, 1, pis)
    for n in ('dentes', 'lingua'): O[n].hide_render = fala < .05
    O['root'].rotation_euler = (0, 0, R(e.get('gira', 0)))

a = sys.argv[sys.argv.index('--') + 1:]
if a[0] == 'teste':
    aplicar({'t': 1.3, 'pose': a[2] if len(a) > 2 else 'point', 'talk': .6, 'falando': 1}); S.render.filepath = os.path.abspath(a[1]); bpy.ops.render.render(write_still=True)
else:
    E = json.load(open(a[1])); passo = int(a[3]) if len(a) > 3 else 1; resto = int(a[4]) if len(a) > 4 else 0; os.makedirs(a[2], exist_ok=True)
    for i, e in enumerate(E):
        out = os.path.abspath(os.path.join(a[2], 'f%05d.png' % e['f']))
        if i % passo != resto or os.path.exists(out): continue
        aplicar(e); S.render.filepath = out; bpy.ops.render.render(write_still=True)

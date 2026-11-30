# MODELOS EXCLUSIVOS do video ww1en (Primeira Guerra Mundial, 1914-1918) -- baseados na folha 4 (referencias/ww1en/).
# blender -b --python blender/v_ww1en.py  ->  web/assets/library/kit/v_ww1en_<nome>.glb   (Blender Z para cima; frente = -Y; 1 unidade = 1 m)
import bpy, math, random
_m = {}
OUT = '/home/user/gibsoncorrea/ferramenta-shorts/web/assets/library/kit/'
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
def mat(h, rough=.9):
    if h in _m: return _m[h]
    m = bpy.data.materials.new(h); m.use_nodes = True; c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*[(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c], 1)
    m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = rough; _m[h] = m; return m
def obj(o, col): o.data.materials.append(mat(col)); return o
def cube(x, y, z, sx, sy, sz, col, rz=0, rx=0, ry=0):
    bpy.ops.mesh.primitive_cube_add(location=(x, y, z)); o = bpy.context.active_object; o.scale = (sx / 2, sy / 2, sz / 2); o.rotation_euler = (rx, ry, rz); return obj(o, col)
def cyl(x, y, z, r, h, col, axis='Z', v=10, r2=None, rot=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z)); o = bpy.context.active_object
    if axis == 'X': o.rotation_euler = (0, math.pi / 2, 0)
    if axis == 'Y': o.rotation_euler = (math.pi / 2, 0, 0)
    if rot: o.rotation_euler = rot
    return obj(o, col)
def ball(x, y, z, r, col, sx=1, sy=1, sz=1, seg=10):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=7, radius=r, location=(x, y, z)); o = bpy.context.active_object; o.scale = (sx, sy, sz); return obj(o, col)
def torus(x, y, z, R, r, col, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=16, minor_segments=5, location=(x, y, z), rotation=rot); return obj(bpy.context.active_object, col)
def save(nome):   # 29/11: objetos com nome "wheel..."/"propeller" ficam SEPARADOS (pivo no centro) para o motor girar
    rodas = [o for o in bpy.context.scene.objects if o.name.startswith(('wheel', 'propeller'))]
    for o in bpy.context.scene.objects: o.select_set(o not in rodas)
    bpy.context.view_layer.objects.active = [o for o in bpy.context.scene.objects if o not in rodas][0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(scale=True, rotation=True)
    for o in rodas:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(location=False, scale=True, rotation=True); bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')
    for o in bpy.context.scene.objects: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_ww1en_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
STONE, STONE2, OCHRE, CREAM, ROOFR, WOOD, WOOD2, MUD, MUD2, SAND, KHAKI, IRON = '#b9ad98', '#a39784', '#d8b56a', '#ece0c4', '#9c4a32', '#7a5636', '#5f4128', '#5b4a36', '#4a3b2b', '#b8a77c', '#6f6a45', '#3d3f42'
# 1) Ponte Latina (Sarajevo, sobre o rio Miljacka): ponte de pedra otomana, tabuleiro com corcova, 4 arcos VAZADOS e "olhos" redondos entre eles
reset()
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 2.0)); br = bpy.context.active_object; br.scale = (13, 2.3, 2.0); obj(br, STONE)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=12); bpy.ops.object.mode_set(mode='OBJECT')
for v in br.data.vertices:
    if v.co.z > 0: v.co.z += .55 * math.cos(v.co.x * math.pi / 2)   # corcova no meio
cuts = []
for x in (-9.0, -3.0, 3.0, 9.0): cuts.append(cyl(x, 0, .3, 2.5 if abs(x) < 5 else 2.0, 6, STONE, 'Y', v=24))
for x in (-6.0, 0, 6.0): cuts.append(cyl(x, 0, 2.6, .5, 6, STONE, 'Y', v=14))
for c in cuts:
    m = br.modifiers.new('b', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = c
    bpy.context.view_layer.objects.active = br; bpy.ops.object.modifier_apply(modifier=m.name)
for c in cuts: bpy.data.objects.remove(c, do_unlink=True)
for s_ in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(location=(0, s_ * 2.15, 4.25)); pa = bpy.context.active_object; pa.scale = (13, .18, .3); obj(pa, STONE2)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=12); bpy.ops.object.mode_set(mode='OBJECT')
    for v in pa.data.vertices: v.co.z += .55 / .3 * math.cos(v.co.x * 13 * math.pi / 26) if False else 0
    for v in pa.data.vertices: pass
cube(0, 0, -.2, 30, 6, .4, '#5d7f86')
save('ponte')
# 2) predio austro-hungaro do cais Appel (3 andares, fachada ocre/creme, cornija, janelas altas, telhado vermelho, loja no terreo)
for nome, wall in (('predio', OCHRE), ('predio2', CREAM)):
    reset(); cube(0, 0, 5.5, 12, 8, 11, wall)
    cube(0, -4.05, 1.6, 12.2, .1, 3.2, '#8a6d4c'); cube(0, -4.1, 3.4, 12.4, .3, .35, '#efe6d2'); cube(0, -4.1, 10.8, 12.6, .5, .5, '#efe6d2')
    for f in (0, 1):
        for i in range(5): x = -4.8 + i * 2.4; z = 5.2 + f * 3.0; cube(x, -4.06, z, 1.1, .1, 1.9, '#3f5a70'); cube(x, -4.12, z + 1.15, 1.4, .15, .25, '#efe6d2')
    for i in range(3): cube(-3.6 + i * 3.6, -4.08, 1.4, 1.8, .1, 2.4, '#2f3f4c')
    cube(0, -4.08, 2.9, 7, .1, .5, '#c9b27a')
    for s in (-1, 1): cube(0, s * 2.1, 12.4, 12.8, 4.6, .25, ROOFR, rx=-s * .55)
    save(nome)
# 3) minarete (Sarajevo otomana, ao fundo nas colinas)
reset(); cyl(0, 0, 7, .9, 14, '#efe9dc', v=12); cyl(0, 0, 11.5, 1.25, .5, '#d9d0bd', v=12); cyl(0, 0, 15.5, .95, 3, '#6d7f8a', v=12, r2=.05); ball(0, 0, 14.1, .9, '#efe9dc')
cube(5, 0, 2.5, 8, 7, 5, '#ece4d2'); ball(5, 0, 5, 3.2, '#7b8f9a', sz=.7)
save('minarete')
# 4) carro conversivel de 1914 (Graf & Stift Double Phaeton do arquiduque): capo comprido, paralamas curvos, 2 bancos, rodas de raio, capota baixada atras
reset()
cube(0, 0, .95, 5.2, 1.7, .55, '#1f2a24'); cube(1.75, 0, 1.35, 1.6, 1.3, .6, '#1f2a24'); cube(2.6, 0, 1.35, .12, 1.25, .7, '#b9a35a')
for k, x in enumerate((-1.6, 1.8)):
    for j, s in enumerate((-1, 1)):
        a_ = cyl(x, s * .95, .5, .5, .16, '#1b1b1b', 'Y', v=16); b_ = cyl(x, s * 1.02, .5, .3, .05, '#c9b37a', 'Y', v=12)
        for r_ in range(6): cube(x, s * 1.05, .5, .05, .02, .55, '#8a7a4a', ry=r_ * math.pi / 6)   # raios da roda (girando da para ver)
        sp_ = list(bpy.context.scene.objects)[-6:]
        bpy.ops.object.select_all(action='DESELECT'); [o_.select_set(True) for o_ in [a_, b_] + sp_]; bpy.context.view_layer.objects.active = a_; bpy.ops.object.join(); a_.name = f'wheel_{k}{j}'
        cube(x, s * .92, .95, 1.4, .35, .1, '#1f2a24')
cube(-.2, 0, 1.45, .2, 1.6, .7, '#1f2a24'); cube(-1.7, 0, 1.4, .25, 1.6, .9, '#1f2a24')
cube(.35, 0, 1.15, .8, 1.5, .25, '#6e3b28'); cube(-1.15, 0, 1.15, .9, 1.5, .25, '#6e3b28'); cube(-2.4, 0, 1.55, .5, 1.7, .5, '#2a2a2a')
cyl(.9, .25, 1.75, .2, .05, '#222222', rot=(0, .8, 0)); cube(1.0, 0, 1.75, .05, 1.4, .45, '#bcd3e0', ry=-.3)
for s in (-1, 1): cyl(2.45, s * .55, 1.45, .16, .2, '#e8e0b0', 'X', v=10)
cyl(-2.65, .7, 1.9, .02, .9, '#c9b37a'); cube(-2.65, .9, 2.25, .02, .35, .25, '#c8102e'); cube(-2.65, .9, 2.15, .02, .35, .08, '#f2d64b')
for o in bpy.context.scene.objects: o.select_set(True)
bpy.ops.transform.rotate(value=math.radians(-90), orient_axis='Z', center_override=(0, 0, 0))   # frente para +Z do motor (como os veiculos da biblioteca)
save('carro')
# 5) lampiao de rua (cais Appel, 1914)
reset(); cyl(0, 0, 2, .07, 4, IRON, v=8); cube(0, 0, 4.2, .4, .4, .5, '#f4e3a8'); cyl(0, 0, 4.55, .3, .25, IRON, v=4, r2=.02); save('lampiao')
# 6) mesa de mapas do gabinete de guerra: mesa longa com mapa da Europa aberto, alfinetes, tinteiro, cadeiras; bandeiras dos imperios
reset(); cube(0, 0, .95, 4.6, 2.2, .12, WOOD)
for x in (-2.1, 2.1):
    for y in (-.95, .95): cyl(x, y, .45, .08, .9, WOOD2, v=8)
cube(0, 0, 1.02, 3.8, 1.7, .02, '#e6d9b4'); cube(-.6, .1, 1.035, 1.4, .9, .01, '#9bb48a'); cube(.7, -.2, 1.035, 1.2, 1.0, .01, '#c9b38a'); cube(.1, .5, 1.035, 2.6, .3, .01, '#8fb6cf')
for i in range(9): cyl(-1.4 + i * .35, -.3 + (i % 3) * .3, 1.1, .02, .12, '#c8102e' if i % 2 else '#1a1a6a', v=6)
for x in (-1.3, 0, 1.3): cube(x, 1.5, .5, .55, .55, .08, WOOD2); cube(x, 1.75, .95, .55, .08, 1.0, WOOD2)
save('mesa_mapa')
# 7) retrato emoldurado (imperador) e 8) mastro com bandeira imperial (aguia negra sobre amarelo)
reset(); cube(0, 0, 2.6, 1.6, .1, 2.0, '#b48a3a'); cube(0, -.06, 2.6, 1.3, .05, 1.7, '#5b4a3a'); ball(0, -.1, 2.85, .3, '#efd8b8', sy=.2); cube(0, -.1, 2.25, .6, .05, .7, '#33405a'); save('retrato')
reset(); cyl(0, 0, 2.2, .05, 4.4, '#c9b37a', v=8); cube(.75, 0, 3.8, 1.5, .03, 1.0, '#f2d64b'); ball(.75, -.03, 3.8, .25, '#1a1a1a', sy=.2); save('bandeira')
# 9) vagao de tropas 1914 (vagao de carga com porta de correr aberta, inscricao a giz) e 10) locomotiva a vapor
reset(); cube(0, 0, 2.2, 9, 2.8, 2.8, '#6d3b2a'); cube(0, 0, 3.75, 9.3, 3.0, .3, '#4a3a30')
for x in (-3.1, 3.1):
    for s in (-1, 1): cyl(x, s * 1.2, .55, .5, .14, '#222222', 'Y', v=14)
cube(0, -1.42, 2.1, 2.2, .06, 2.4, '#1e1612'); cube(-2.5, -1.43, 2.6, 2.4, .02, .5, '#ece6d6'); cube(0, 0, .85, 9.2, 2.2, .3, '#2d2d2d')
save('vagao_tropa')
reset(); cyl(0, 0, 2.2, 1.2, 6, '#1f1f22', 'X', v=16); cube(-3.8, 0, 2.6, 2.6, 2.6, 3.4, '#1f1f22'); cube(-3.8, 0, 4.4, 3.0, 3.0, .25, '#3a2a22')
cyl(2.2, 0, 3.9, .38, 1.6, '#1f1f22', v=12, r2=.5); cyl(.3, 0, 3.6, .55, .7, '#b08a3c', v=12); cyl(3.0, 0, 2.2, 1.25, .2, '#8a1c1c', 'X', v=16)
for x in (-1.6, 0, 1.6):
    for s in (-1, 1): cyl(x, s * 1.15, 1.0, .9, .15, '#8a1c1c', 'Y', v=16)
cube(3.4, 0, .7, .6, 2.4, .5, '#3a3a3a'); cube(-3.8, -1.32, 2.8, 1.0, .05, .9, '#c9d7de')
save('locomotiva')
# 11) cobertura de estacao de trem (ferro e vidro, colunas de ferro fundido)
reset()
for x in range(-3, 4):
    for s in (-1, 1): cyl(x * 4, s * 4, 2.6, .16, 5.2, '#3b4a46', v=8)
for s in (-1, 1): cube(0, s * 2, 5.9, 29, 4.4, .12, '#a9c0c4', rx=-s * .35)
cube(0, 0, 6.6, 29, .3, .3, '#3b4a46'); cube(0, 0, 5.2, 29, 8.4, .2, '#3b4a46')
save('estacao')
# 12) parede de trincheira (revestimento de tabuas + sacos de areia no parapeito), 13) arame farpado, 14) cratera, 15) arvore morta, 16) passarela de tabuas
reset()
cube(0, 0, .9, 8, .5, 1.8, MUD)
for i in range(16): cube(-3.75 + i * .5, -.27, .9, .42, .06, 1.7, WOOD if i % 2 else WOOD2)
for r in range(3):
    for i in range(11 - r): ball(-3.6 + i * .72 + r * .36, .05, 1.95 + r * .32, .38, SAND if (i + r) % 2 else '#a99a70', sx=1, sy=.75, sz=.48, seg=8)
for x in (-2.5, 1.5): cyl(x, -.35, 1.1, .07, 2.4, WOOD2, v=6)
save('trincheira')
reset()
for x in (-3, -1, 1, 3): cube(x, 0, .55, .08, .08, 1.1, WOOD2, ry=(.25 if x > 0 else -.25)); cube(x + .3, 0, .55, .08, .08, 1.1, WOOD2, ry=-.3)
for h in (.35, .65, .95):
    for i in range(12): torus(-3.3 + i * .6, 0, h + (i % 2) * .08, .32, .012, '#4a4a4c', rot=(math.pi / 2, 0, i * .7))
save('arame')
reset(); torus(0, 0, .05, 2.6, .9, MUD, (0, 0, 0)); cyl(0, 0, -.15, 2.3, .2, MUD2, v=16)
for i in range(7): a = i * .9; ball(math.cos(a) * 3.3, math.sin(a) * 3.3, .15, .3 + (i % 3) * .1, '#6a5640', seg=6)
save('cratera')
reset(); cyl(0, 0, 2.6, .28, 5.2, '#4b3d33', v=7, r2=.1); cyl(.4, 0, 3.6, .1, 1.8, '#4b3d33', v=6, rot=(0, .9, 0)); cyl(-.35, .1, 3.0, .09, 1.4, '#4b3d33', v=6, rot=(.4, -.8, 0)); cyl(.1, -.2, 4.4, .06, 1.0, '#4b3d33', v=5, rot=(-.6, .3, 0)); save('arvore_morta')
reset()
for i in range(10): cube(-2.25 + i * .5, 0, .12, .36, 1.0, .06, WOOD if i % 2 else WOOD2)
for s in (-1, 1): cube(0, s * .42, .06, 5, .1, .1, WOOD2)
save('passarela')
# 17) arvorezinha de Natal com velas (Tregua de Natal de 1914: os alemaes puseram arvores com velas nos parapeitos)
reset(); cyl(0, 0, .3, .07, .6, WOOD2, v=6)
for k in range(4): cyl(0, 0, .75 + k * .38, .65 - k * .15, .55, '#2f5a36', v=9, r2=.05)
for k in range(10): a = k * 1.3; h = .7 + (k % 4) * .35; r = .55 - (k % 4) * .13; cyl(math.cos(a) * r, math.sin(a) * r, h + .1, .025, .14, '#f4ecd0', v=5); ball(math.cos(a) * r, math.sin(a) * r, h + .2, .04, '#ffd36a', seg=5)
ball(0, 0, 2.35, .09, '#ffd36a', seg=6); save('natal')
# 18) tanque britanico Mark I (Somme, set. 1916): perfil LOSANGULAR com a esteira dando a volta no casco, chifre da frente alto, sponsons laterais com canhao de 6 libras, rodas traseiras de direcao
reset()
import bmesh
def prisma(pts, y0, y1, col):   # extruda um contorno (x, z) entre y0 e y1
    me = bpy.data.meshes.new('p'); bm = bmesh.new(); n = len(pts)
    vs = [bm.verts.new((x, y0, z)) for x, z in pts] + [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(vs[:n][::-1]); bm.faces.new(vs[n:])
    for i in range(n): j = (i + 1) % n; bm.faces.new((vs[i], vs[j], vs[n + j], vs[n + i]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('p', me); bpy.context.scene.collection.objects.link(o); return obj(o, col)
PERFIL = [(-3.9, .15), (3.2, .15), (4.5, 1.2), (4.3, 2.35), (3.4, 2.55), (-3.2, 2.55), (-4.2, 1.6)]
for s_ in (-1, 1):
    prisma(PERFIL, s_ * 1.0, s_ * 1.42, '#6b6a4a')
    prisma([(x * .9, .35 + (z - .15) * .86) for x, z in PERFIL], s_ * 1.43, s_ * 1.46, '#4f4e36')
    for i in range(16): cube(-3.6 + i * .5, s_ * 1.22, .1, .22, .46, .08, '#3a3a2a')
    cube(.3, s_ * 1.8, 1.3, 2.0, .7, 1.15, '#6b6a4a'); cyl(1.5, s_ * 1.95, 1.45, .09, 1.2, '#2e2e2a', 'X', v=8)
cube(-.1, 0, 1.5, 6.6, 2.0, 2.0, '#625f42'); cube(1.6, 0, 2.75, 1.4, 1.6, .45, '#6b6a4a')
for x in (-1.0, .4): cube(x, -1.0, 2.0, .5, .06, .18, '#1f1f1a')
for y in (-.5, .5): cyl(-5.1, y, .55, .55, .18, '#2e2e2a', 'Y', v=14)
cube(-4.5, 0, .7, 1.4, .12, .12, '#2e2e2a')
save('tanque')
# 19) canhao de campanha britanico de 18 libras (escudo, rodas de madeira, conteira)
reset(); cyl(0, 0, 1.25, .1, 3.0, '#4b5038', 'X', v=10); cube(-.4, 0, 1.2, 1.0, .45, .4, '#4b5038'); cube(.2, 0, 1.35, .1, 1.7, 1.2, '#4b5038')
for s in (-1, 1): cyl(-.2, s * .8, .7, .7, .12, '#6a4a2e', 'Y', v=16); cyl(-.2, s * .8, .7, .12, .2, '#3a3a3a', 'Y', v=8)
cube(-2.0, 0, .45, 2.6, .25, .2, '#4b5038', ry=.25); save('canhao')
# 20) navio de transporte de tropas camuflado "dazzle" (1917-18): casco listrado preto/branco/azul, 2 chamines
reset()
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 2.2)); h = bpy.context.active_object; h.scale = (18, 3.2, 2.2); obj(h, '#e9e9e4')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .3
    if v.co.z < 0: v.co.y *= .75
for i in range(9): cube(-15 + i * 3.6, -3.25, 2.2, 1.4, .1, 3.2, '#1d2433' if i % 2 else '#6d8aa8', ry=.45 if i % 3 else -.4)
cube(-2, 0, 5.3, 14, 5, 2.0, '#efefea'); cube(-2, 0, 6.5, 8, 4.2, 1.2, '#efefea')
for x in (-5, 1): cyl(x, 0, 8.6, .9, 4.2, '#1d2433', v=12)
cyl(9, 0, 7, .12, 9, '#3a3a3a', v=6); cyl(-12, 0, 6.5, .12, 8, '#3a3a3a', v=6)
for x in range(-10, 8, 2): ball(x, -2.1, 6.5, .35, '#6b6a3f', seg=6)
save('navio')
# 21) vagao-restaurante do marechal Foch (Compiegne, 11/11/1918): carro de madeira envernizada, janelas altas, plataforma com corrimao
reset(); cube(0, 0, 2.3, 16, 2.9, 2.8, '#5a2f22'); cube(0, 0, 3.85, 16.4, 3.0, .35, '#2b2b2b'); cube(0, 0, .75, 15.6, 2.4, .3, '#1f1f1f')
for i in range(9): cube(-6.4 + i * 1.6, -1.47, 2.6, 1.1, .06, 1.2, '#e8d9a8')
cube(0, -1.48, 1.55, 15.6, .05, .12, '#c9a84a'); cube(0, -1.48, 3.4, 15.6, .05, .12, '#c9a84a')
for x in (-5.5, 5.5):
    for s in (-1, 1): cyl(x - .9, s * 1.2, .5, .45, .14, '#222222', 'Y', v=14); cyl(x + .9, s * 1.2, .5, .45, .14, '#222222', 'Y', v=14)
for s in (-1, 1): cube(s * 8.4, 0, 1.0, .8, 2.6, .12, '#2b2b2b'); cube(s * 8.75, 0, 1.6, .06, 2.6, 1.0, '#9a8a6a')
save('vagao_foch')
# 22) cruz de madeira (cemiterio de Flandres) e 23) papoula (Papaver rhoeas, "In Flanders Fields")
reset(); cube(0, 0, .75, .14, .1, 1.5, '#e7e1d2'); cube(0, 0, 1.15, .7, .1, .13, '#e7e1d2'); cube(0, -.06, 1.15, .4, .02, .07, '#3a3a3a'); save('cruz')
reset(); random.seed(5)
for i in range(14):
    x, y = random.uniform(-1.2, 1.2), random.uniform(-1.2, 1.2); h = random.uniform(.35, .7); cyl(x, y, h / 2, .015, h, '#4f6b33', v=4)
    ball(x, y, h + .05, .12, '#d0241f', 1, 1, .55, seg=8); ball(x, y, h + .09, .035, '#1a1a1a', seg=5)
for i in range(10): ball(random.uniform(-1.3, 1.3), random.uniform(-1.3, 1.3), .12, .22, '#5f8040', 1, 1, .5, seg=6)
save('papoulas')
# 24) Galeria dos Espelhos (Versalhes, 28/06/1919): arco espelhado com moldura dourada, 25) lustre de cristal, 26) mesa do tratado
reset(); cube(0, 0, 3.4, 3.4, .25, 6.8, '#e8dcc0'); cube(0, -.14, 3.0, 2.4, .05, 4.6, '#c7d7e2'); cyl(0, -.14, 5.3, 1.2, .05, '#c7d7e2', 'Y', v=16)
for x in (-1.25, 1.25): cube(x, -.17, 3.0, .12, .05, 4.6, '#c9a84a')
for x in (-1.6, 1.6): cube(x, -.2, 3.4, .35, .25, 6.8, '#d8c79c')
cube(0, -.2, 6.6, 3.6, .3, .35, '#c9a84a'); save('espelho')
reset(); cyl(0, 0, 1.4, .02, 1.2, '#c9a84a', v=6)
for k, r in enumerate((.9, .65, .4)):
    torus(0, 0, .6 + k * .3, r, .03, '#d9b94e')
    for i in range(10 - k * 3): a = i * 2 * math.pi / (10 - k * 3); ball(math.cos(a) * r, math.sin(a) * r, .5 + k * .3, .07, '#fff2c4', seg=6)
ball(0, 0, .3, .18, '#f4f0e0', seg=8); save('lustre')
reset(); cube(0, 0, .85, 3.4, 1.4, .1, '#7a2f2a'); cube(0, 0, .9, 3.5, 1.5, .02, '#2f5a3a')
for x in (-1.5, 1.5):
    for y in (-.6, .6): cyl(x, y, .4, .06, .8, '#c9a84a', v=8)
cube(0, -.2, .93, .6, .45, .02, '#f4f0e0'); cyl(.5, .1, 1.0, .06, .12, '#1a1a1a', v=8); cyl(.55, .1, 1.12, .01, .25, '#e8e0c0', v=4, rot=(.4, .3, 0))
save('mesa_tratado')
# 27) biplano: em blender/objetos_ww1en.py (formas.py, objeto em destaque)

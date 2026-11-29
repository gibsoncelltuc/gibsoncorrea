# MODELOS EXCLUSIVOS do video porco30 (Guerra do Porco, Ilha de San Juan, 1859) -- baseados na folha 4 (referencias/porco30/).
# blender -b --python blender/v_porco30.py  ->  web/assets/library/kit/v_porco30_<nome>.glb   (Y para cima; 1 unidade = 1 m; personagem ~2,25 m)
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
def cube(x, y, z, sx, sy, sz, col, rz=0, rx=0, ry=0):   # (x, y, z) = centro; y = profundidade, z = altura (Blender Z-up)
    bpy.ops.mesh.primitive_cube_add(location=(x, y, z)); o = bpy.context.active_object; o.scale = (sx / 2, sy / 2, sz / 2); o.rotation_euler = (rx, ry, rz); return obj(o, col)
def cyl(x, y, z, r, h, col, axis='Z', v=10, r2=None, rot=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z)); o = bpy.context.active_object
    if axis == 'X': o.rotation_euler = (0, math.pi / 2, 0)
    if axis == 'Y': o.rotation_euler = (math.pi / 2, 0, 0)
    if rot: o.rotation_euler = rot
    return obj(o, col)
def ball(x, y, z, r, col, sx=1, sy=1, sz=1, seg=10):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=7, radius=r, location=(x, y, z)); o = bpy.context.active_object; o.scale = (sx, sy, sz); return obj(o, col)
def save(nome):
    for o in bpy.context.scene.objects: o.select_set(True)
    bpy.context.view_layer.objects.active = bpy.context.scene.objects[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(scale=True, rotation=True)
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_porco30_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
LOG, LOG2, ROOF, STONE = '#7a5233', '#6a4529', '#4b3a2e', '#8d8478'
# 1) cabana de toras (cabana de pioneiro dos anos 1850 no Territorio de Washington: toras horizontais, cantos cruzados, telhado de tabuas rachadas, chamine de pedra)
reset()
for i in range(9):
    z = .16 + i * .32; c = LOG if i % 2 else LOG2
    cyl(0, 2.1, z, .17, 6.4, c, 'X'); cyl(0, -2.1, z, .17, 6.4, c, 'X'); cyl(3.0, 0, z + .16, .17, 4.8, c, 'Y'); cyl(-3.0, 0, z + .16, .17, 4.8, c, 'Y')
for s in (-1, 1): cube(0, s * 1.25, 3.55, 6.9, 2.9, .12, ROOF, rx=-s * .62)
cube(0, 0, 4.4, 6.9, .2, .2, ROOF)
for x in (-2.95, 2.95):
    for k in range(4): cube(x, 0, 3.0 + k * .28, .3, 3.6 - k * .9, .3, LOG2)
for k in range(12): cube(-3.35, .2, .3 + k * .42, .9, 1.1 - (k > 8) * .3, .42, STONE if k % 2 else '#7b7367')
cube(.9, -2.27, 1.05, 1.0, .1, 2.1, '#4a3020'); cube(-1.4, -2.27, 1.6, .8, .08, .7, '#c9d7de'); cube(-1.4, -2.29, 1.6, .9, .06, .08, LOG2); cube(-1.4, -2.29, 1.6, .08, .06, .8, LOG2)
save('cabana')
# 2) cerca de trilhos em zigue-zague ("worm fence", tipica das fazendas de fronteira) - 1 segmento de 8 m
reset()
for k in range(6):
    x = -3.5 + k * 1.4; a = .5 if k % 2 else -.5
    for j in range(5): cube(x, 0, .18 + j * .26, 1.75, .14, .14, '#8a6a45' if j % 2 else '#7b5c3b', rz=a)
save('cerca')
# 3) horta de batatas (a horta do fazendeiro Lyman Cutlar): 5 leiras de terra com pes de batata (folhas verde-escuras, flores brancas/lilas)
reset(); random.seed(3)
for r in range(5):
    y = -2.4 + r * 1.2; cyl(0, y, .05, .42, 7.6, '#5a3d27', 'X', v=8)
    for k in range(9):
        x = -3.4 + k * .85 + random.uniform(-.1, .1); ball(x, y, .42, .36, '#3f6b2a' if k % 2 else '#4b7a31', 1.1, 1, .8, seg=8)
        if k % 3 == 0: ball(x + .1, y - .1, .78, .07, '#efe9f5' if r % 2 else '#c7b3e0', seg=6)
save('batatas')
# 4) barraca de parede do Exercito dos EUA (tenda de lona branca com paredes baixas, usada no American Camp)
reset()
cube(0, 0, .6, 3.0, 3.6, 1.2, '#ece6d6')
for s in (-1, 1): cube(s * .85, 0, 1.75, 1.95, 3.7, .06, '#e4ddca', ry=s * .78)
cube(0, -1.82, .75, .9, .05, 1.5, '#cfc6ae'); cyl(0, 1.95, 1.2, .04, 2.6, '#6a4b2c'); cyl(0, -1.95, 1.2, .04, 2.6, '#6a4b2c')
for s in (-1, 1):
    for y in (-1.5, 0, 1.5): cyl(s * 2.3, y, .5, .015, 1.4, '#bdb39a', rot=(0, s * .9, 0))
save('barraca')
# 5) mastro com a bandeira dos EUA de 1859 (32 estrelas; 13 listras) - mastro de madeira, 9 m
reset(); cyl(0, 0, 4.5, .1, 9, '#d8d2c4', v=8, r2=.06); ball(0, 0, 9.05, .14, '#c9a227')
for k in range(13): cube(1.35, 0, 8.55 - k * .1, 2.6, .03, .1, '#b22234' if k % 2 == 0 else '#f4f1ea')
cube(.62, -.01, 8.2, 1.15, .04, .72, '#2b2c6b')
for i in range(4):
    for j in range(8): ball(.15 + j * .135, -.04, 7.93 + i * .17, .03, '#ffffff', seg=5)
save('mastro')
# 6) blockhouse do English Camp (Garrison Bay): casa-forte de toras, 2 andares, o de cima maior e girado/saliente, seteiras, telhado em piramide
reset()
for i in range(8): z = .16 + i * .32; cube(0, 0, z, 4.2, 4.2, .3, '#c9c3b6' if i % 2 else '#bdb6a8')
for i in range(6): z = 2.75 + i * .32; cube(0, 0, z, 5.4, 5.4, .3, '#c9c3b6' if i % 2 else '#bdb6a8')
for s in (-1, 1):
    for t in (-1, 1): cube(s * 1.6, t * 2.72, 3.6, .3, .05, .16, '#2a2622'); cube(s * 2.72, t * 1.6, 3.6, .05, .3, .16, '#2a2622')
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=4.3, depth=2.2, location=(0, 0, 5.75), rotation=(0, 0, math.pi / 4)); obj(bpy.context.active_object, '#5b5149')
cube(0, -2.13, .95, .9, .1, 1.9, '#4a3a2c')
save('blockhouse')
# 7) fragata britanica a vapor (HMS Tribune/Satellite, 1850s): casco preto com faixa branca e portinholas, 3 mastros com vergas, chamine entre mastros
reset()
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.6)); h = bpy.context.active_object; h.scale = (13, 2.4, 1.6); obj(h, '#1c1c20')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .25
    if v.co.z < 0: v.co.y *= .7
cube(0, 0, 2.4, 25, 4.9, .45, '#f2efe6'); cube(0, 0, 3.25, 26, 4.2, .2, '#3b2a1e')
for k in range(14): cube(-11 + k * 1.6, -2.45, 2.4, .5, .1, .32, '#1c1c20')
for x, hh in ((-7.5, 15), (.5, 18), (8, 14)):
    cyl(x, 0, 3.3 + hh / 2, .22, hh, '#5a4330', v=8, r2=.12)
    for k, w in enumerate((8, 6.5, 5)): cyl(x, 0, 3.3 + hh * (.45 + k * .2), .1, w, '#5a4330', 'Y', v=6)
    for k, w in enumerate((7, 5.6)): cube(x + .15, 0, 3.3 + hh * (.36 + k * .2), .1, w * .95, 2.3, '#e9e3d2')
cyl(-3.6, 0, 6.2, .55, 5.2, '#2a2a2e', v=12); cyl(-3.6, 0, 8.9, .62, .3, '#b08a3c', v=12)
cyl(13.5, 0, 4.2, .1, 8, '#5a4330', rot=(0, math.radians(62), 0))
cube(-12.4, 0, 6, .05, 1.6, 1.0, '#c8102e'); cube(-12.4, 0, 6.2, .05, .4, 1.0, '#ffffff'); cube(-12.4, 0, 6.2, .06, 1.6, .25, '#ffffff')
save('fragata')
# 8) pinheiro-de-douglas (Pseudotsuga menziesii: conifera alta e escura, copa conica irregular, tronco marrom-avermelhado)
reset(); cyl(0, 0, 3, .35, 6, '#6b3f2a', v=8, r2=.22)
for k in range(7): z = 2.6 + k * 1.55; r = 3.0 - k * .38; cyl(0, 0, z + .9, r, 2.2, '#2f4a2c' if k % 2 else '#355434', v=9, r2=r * .35, rot=(0, 0, k * .7))
save('abeto')
# 9) carvalho de Garry (Quercus garryana: tronco retorcido, copa arredondada e baixa nas pradarias de San Juan)
reset(); cyl(0, 0, 1.4, .35, 2.8, '#5d4a3a', v=8, r2=.25, rot=(.12, .08, 0)); cyl(.5, 0, 2.9, .18, 1.6, '#5d4a3a', v=7, rot=(0, .6, 0)); cyl(-.5, .2, 2.8, .16, 1.4, '#5d4a3a', v=7, rot=(.3, -.7, 0))
for x, y, z, r in ((0, 0, 3.6, 1.6), (1.3, .2, 3.3, 1.2), (-1.2, -.3, 3.4, 1.25), (.3, -.9, 3.9, 1.0), (-.4, .9, 3.9, 1.0)): ball(x, y, z, r, '#4c6b35' if x > 0 else '#557640', 1, 1, .8)
save('carvalho')

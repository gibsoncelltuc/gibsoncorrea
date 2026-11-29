# MODELOS EXCLUSIVOS do video ww1en (guerra Russia x Ucrania, 1994-2026) -- baseados na folha 4 (referencias/ruaen/).
# blender -b --python blender/v_ruaen.py  ->  web/assets/library/kit/v_ruaen_<nome>.glb   (Blender Z para cima; frente = -Y; 1 unidade = 1 m)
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
def save(nome):
    for o in bpy.context.scene.objects: o.select_set(True)
    bpy.context.view_layer.objects.active = bpy.context.scene.objects[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(scale=True, rotation=True)
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_ruaen_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
# 1) Ponte Latina (Sarajevo, sobre o rio Miljacka): ponte de pedra otomana, tabuleiro com corcova, 4 arcos VAZADOS e "olhos" redondos entre eles
# 1) predio de paineis sovietico (Kyiv, "khrushchyovka" de 9 andares): blocos cinza-bege, varandas, janelas em grade
for nome, col in (('bloco', '#c9c2b2'), ('bloco2', '#b8c0c4')):
    reset(); cube(0, 0, 13.5, 16, 10, 27, col)
    for f in range(9):
        for i in range(6): cube(-6.2 + i * 2.5, -5.03, 2 + f * 3, 1.3, .06, 1.5, '#3f5566' if (f + i) % 4 else '#e8d8a8')
        for i in (1, 4): cube(-6.2 + i * 2.5, -5.4, 1.3 + f * 3, 2.2, .8, .12, '#9a9488')
    cube(0, 0, 27.2, 16.4, 10.4, .4, '#7a7468'); save(nome)
# 2) cupulas douradas (mosteiro de Sao Miguel, Kyiv): igreja azul-celeste com 5 cupulas douradas
reset(); cube(0, 0, 5, 14, 10, 10, '#7fb3d9'); cube(0, -5.05, 4, 3, .1, 5, '#f4f4f0')
for x, y, h, r in ((0, 0, 14, 2.4), (-4.5, -3, 11.5, 1.4), (4.5, -3, 11.5, 1.4), (-4.5, 3, 11.5, 1.4), (4.5, 3, 11.5, 1.4)):
    cyl(x, y, h - 2, r * .9, 4, '#7fb3d9', v=14); ball(x, y, h + .5, r, '#e2b23a', sz=1.25, seg=16); cyl(x, y, h + r * 1.3 + .6, .12, 1.4, '#e2b23a', v=6)
save('cupulas')
# 3) Monumento da Independencia (Maidan): coluna branca alta com a estatua dourada no topo
reset(); cyl(0, 0, 1.5, 4, 3, '#e8e2d4', v=16); cyl(0, 0, 18, 1.2, 30, '#f4f0e6', v=16); cyl(0, 0, 33.5, 1.8, 1.2, '#d8d2c4', v=12)
cyl(0, 0, 35.5, .5, 3, '#d9b04a', v=10, r2=.3); ball(0, 0, 37.3, .45, '#d9b04a'); cube(.6, 0, 36.2, 1.6, .1, .3, '#d9b04a', ry=.5); save('maidan')
# 4) tanque russo T-72 com a letra "Z" branca (fevereiro de 2022)
reset(); cube(0, 0, 1.0, 6.6, 3.4, 1.0, '#4f5a3c'); cube(2.8, 0, .9, 1.4, 3.3, .7, '#4f5a3c', ry=.45)
cyl(-.4, 0, 1.85, 1.5, .8, '#56603f', v=16, r2=1.2); cyl(3.0, 0, 2.0, .12, 5.6, '#3a4230', 'X', v=8)
for s in (-1, 1):
    cube(0, s * 1.6, .55, 6.8, .5, .9, '#2c2f24')
    for i in range(6): cyl(-2.6 + i * 1.05, s * 1.62, .5, .38, .52, '#3a3d30', 'Y', v=10)
cube(-.4, -1.52, 1.9, .9, .05, .08, '#f4f4f0', rx=0, ry=.0); cube(-.4, -1.53, 1.62, .9, .05, .08, '#f4f4f0'); cube(-.4, -1.53, 1.76, .1, .05, .5, '#f4f4f0', ry=.9)
save('t72_set')
# 5) caminhao militar do comboio (KamAZ com lona)
reset(); cube(2.6, 0, 1.6, 2.2, 2.5, 2.0, '#55603f'); cube(-1.4, 0, 1.9, 5.4, 2.6, 2.4, '#6b7350'); cube(0, 0, .75, 8, 2.2, .3, '#2c2f24')
for x in (2.8, -.6, -2.6):
    for s in (-1, 1): cyl(x, s * 1.15, .55, .55, .4, '#1f1f1f', 'Y', v=12)
cube(3.72, 0, 1.9, .05, 2.0, .8, '#9fb8c8'); cube(-1.4, -1.32, 2.1, .9, .02, .9, '#f4f4f0'); save('caminhao_set')
# 6) usina siderurgica Azovstal (Mariupol): altos-fornos, chamines listradas, galpoes
reset(); cube(0, 0, 6, 40, 16, 12, '#7a6a5a'); cube(-10, 0, 13, 12, 10, 2, '#6a5a4a')
for x in (-14, -6, 4, 12): cyl(x, 4, 18, 1.4, 36, '#a04a3a' if x % 4 else '#e8e0d0', v=12)
for x in (-8, 8): cyl(x, -4, 14, 4, 16, '#5a4a3a', v=14, r2=3); cyl(x, -4, 23, 1.2, 4, '#3a3a3a', v=10)
for i in range(10): cube(-18 + i * 4, -8.05, 5, 2, .1, 3, '#2a2622')
save('azovstal')
# 7) trincheira moderna (sacos de areia + troncos + rede de camuflagem)
reset(); cube(0, 0, .9, 8, .6, 1.8, '#5a4a36')
for r in range(3):
    for i in range(11 - r): ball(-3.6 + i * .72 + r * .36, .0, 1.95 + r * .32, .38, '#8a8a62' if (i + r) % 2 else '#7a7a55', 1, .75, .48, seg=8)
for i in range(8): cyl(-3.5 + i * 1.0, -.33, .9, .14, 1.8, '#5a4330', v=6)
cube(0, .6, 3.0, 8.6, 2.2, .06, '#5a6a3a', rx=.4); save('trincheira')
# 8) girassois (campo de girassol, simbolo da Ucrania) e 9) trigo maduro
reset(); random.seed(8)
for i in range(16):
    x, y = random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5); h = random.uniform(1.3, 1.9)
    cyl(x, y, h / 2, .04, h, '#4f6b33', v=5); cyl(x, y - .05, h, .26, .06, '#f2c230', 'Y', v=12); cyl(x, y - .09, h, .12, .05, '#5a3a20', 'Y', v=10)
    ball(x + .15, y, h * .5, .14, '#5f8040', 1, .3, .6, seg=6)
save('girassois')
reset(); random.seed(9)
for i in range(40): x, y = random.uniform(-1.6, 1.6), random.uniform(-1.6, 1.6); h = random.uniform(.8, 1.1); cyl(x, y, h / 2, .015, h, '#d8b860', v=4); ball(x, y, h + .06, .05, '#e2c470', 1, 1, 2.2, seg=5)
save('trigo')
# 10) ponte da Crimeia (Ponte de Kerch): arco de aco sobre o vao navegavel, pilares
reset(); cube(0, 0, 8, 120, 6, 1.2, '#b8b8b0')
for x in range(-56, 60, 12): cyl(x, 0, 3.6, .9, 9, '#a8a8a0', v=10)
for i in range(24):
    a = math.pi * i / 23; x = -24 + 48 * i / 23; z = 8.6 + math.sin(a) * 14; cyl(x, 0, (8.6 + z) / 2, .25, z - 8.6, '#c8c8c0', v=6)
bpy.ops.mesh.primitive_torus_add(major_radius=24, minor_radius=.8, major_segments=40, minor_segments=6, location=(0, 0, 8.6), rotation=(math.pi / 2, 0, 0)); obj(bpy.context.active_object, '#d8d8d0')
save('ponte_crimeia')
# 11) mesa do Memorando de Budapeste (1994): mesa longa com bandeirinhas e papeis
reset(); cube(0, 0, .8, 5, 1.6, .1, '#6a4a32')
for x in (-2.3, 2.3):
    for y in (-.65, .65): cyl(x, y, .4, .06, .8, '#5a3a28', v=6)
for i, c in enumerate(('#2a5bb8', '#d8282f', '#26397a', '#c8102e')): cyl(-1.8 + i * 1.2, .5, 1.1, .02, .6, '#c9c9c9', v=5); cube(-1.6 + i * 1.2, .5, 1.3, .4, .02, .26, c)
for x in (-1.5, 0, 1.5): cube(x, -.2, .86, .6, .45, .02, '#f4f0e0')
save('mesa_budapeste')
# 12) ruina de predio bombardeado (Mariupol)
reset(); random.seed(12)
for i in range(6): h = random.uniform(6, 18); cube(-6 + i * 2.4, -3, h / 2, 2.3, .6, h, '#b0a898'); [cube(-6 + i * 2.4, -3.32, 2 + k * 3, 1.0, .06, 1.4, '#2a2622') for k in range(int(h // 3))]
for i in range(16): ball(random.uniform(-7, 7), random.uniform(-4, 1), .2, random.uniform(.4, 1.2), '#8a8276' if i % 2 else '#6f675c', 1, 1, .6, seg=6)
save('ruina')
# 13) barreira de ouricos tcheco + pneus (estradas bloqueadas em Kyiv, 2022)
reset()
for x in (-2.5, 0, 2.5):
    for r in ((0, math.radians(55), 0), (math.radians(55), 0, math.radians(90)), (0, math.radians(-55), math.radians(90))): cube(x, 0, .9, .2, .2, 2.6, '#4a4a4a', rx=r[0], ry=r[1], rz=r[2])
for x in (-4, 4): [torus(x, 0, .25 + k * .4, .5, .2, '#1f1f1f') for k in range(3)]
save('barricada')
# 14) corveta russa (classe Bykov/Merkury, Mar Negro): casco cinza, superestrutura, mastro de radar, canhao na proa, bandeira
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.8)); h = bpy.context.active_object; h.scale = (14, 2.2, 1.8); obj(h, '#7a828a')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .25
cube(-1, 0, 4.4, 9, 3.4, 2.4, '#8a929a'); cube(-1.5, 0, 6.4, 4, 2.4, 1.6, '#8a929a'); cyl(-1.5, 0, 9.5, .15, 5, '#4a525a', v=6); cube(-1.5, 0, 10.5, .2, 2.4, .6, '#5a626a')
cyl(9, 0, 4.2, .9, .8, '#6a727a', v=12); cyl(10.6, 0, 4.3, .12, 3, '#4a525a', 'X', v=8); cube(-12, 0, 6, .05, 1.4, .9, '#f4f4f0'); cube(-12, 0, 5.85, .06, 1.4, .3, '#1f4aa8')
save('corveta')

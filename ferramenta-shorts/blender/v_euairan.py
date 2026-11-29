# MODELOS EXCLUSIVOS do video ww1en (EUA x Ira, 1979-2026) -- baseados na folha 4 (referencias/euairan/).
# blender -b --python blender/v_euairan.py  ->  web/assets/library/kit/v_euairan_<nome>.glb   (Blender Z para cima; frente = -Y; 1 unidade = 1 m)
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
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_euairan_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
# 1) Ponte Latina (Sarajevo, sobre o rio Miljacka): ponte de pedra otomana, tabuleiro com corcova, 4 arcos VAZADOS e "olhos" redondos entre eles
SANDC, BEIGE = '#d8c49a', '#cdb88e'
# 1) embaixada dos EUA em Teera (1979): predio de tijolo de 2 andares, muro alto com portao, mastro
reset(); cube(0, 0, 4, 18, 9, 8, '#a8704a'); cube(0, 0, 8.2, 18.4, 9.4, .4, '#7a5a40')
for f in range(2):
    for i in range(7): cube(-7.2 + i * 2.4, -4.53, 2.2 + f * 3.6, 1.2, .06, 1.8, '#3f5566')
cube(0, -4.6, 1.6, 2.4, .1, 3.0, '#5a3a28'); cyl(10, -6, 5, .1, 10, '#d8d8d8', v=8)
for x in (-14, 14): cube(x, -9, 1.6, 10, .6, 3.2, '#b8a888')
cube(0, -9, 3.0, 8, .4, .3, '#8a8a8a'); [cyl(-3.8 + i * .6, -9, 1.5, .05, 3, '#4a4a4a', v=5) for i in range(13)]
save('embaixada')
# 2) Torre Azadi (Teera, 1971): arco em Y invertido de marmore claro, com cupula no topo
reset()
for s in (-1, 1): cube(s * 6, 0, 9, 4, 8, 18, '#e8e2d4', ry=-s * .28)
cube(0, 0, 21, 9, 6, 8, '#ece6d8'); ball(0, 0, 26, 3.4, '#9ab0c0', sz=.9); cyl(0, 0, 13, 4.2, 1.2, '#cfc8b8', 'Y', v=24)
cube(0, 0, .4, 30, 14, .8, '#d8d2c4'); save('azadi')
# 3) plataforma de petroleo no Golfo (1988): conves sobre pernas, guindaste, chama
reset()
for x in (-5, 5):
    for y in (-5, 5): cyl(x, y, 4, .5, 14, '#c8a040', v=8)
cube(0, 0, 11, 14, 14, 1, '#8a8a8a'); cube(-2, 2, 14, 7, 6, 5, '#d8d8d0'); cyl(4, -3, 18, .3, 12, '#c84030', v=6, rot=(0, .5, 0))
cyl(6, 5, 16, .5, 9, '#4a4a4a', v=8); ball(6, 5, 21.5, 1.2, '#ff9a2a'); save('plataforma')
# 4) fragata iraniana (Sahand, 1988) e 5) destroier americano
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.8)); h = bpy.context.active_object; h.scale = (12, 2, 1.8); obj(h, '#9aa0a4')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .25
cube(-1, 0, 4.4, 8, 3, 2.4, '#aab0b4'); cyl(-1, 0, 8, .14, 5, '#4a4a4a', v=6); cyl(8, 0, 4.2, .8, .8, '#7a8084', v=12); cube(-11, 0, 6, .05, 1.4, .9, '#239f40'); cube(-11, 0, 5.7, .06, 1.4, .3, '#da0000')
save('fragata_ira')
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 2)); h = bpy.context.active_object; h.scale = (15, 2.4, 2); obj(h, '#7c868c')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .25
cube(-1, 0, 5, 9, 3.6, 3, '#8a949a', ry=0); cube(-1, 0, 7.6, 5, 3, 2.2, '#8a949a'); cyl(-1, 0, 11, .16, 6, '#4a4a4a', v=6); cyl(11, 0, 4.6, .9, .8, '#6c767c', v=12); cyl(12.6, 0, 4.7, .12, 3.2, '#4c565c', 'X', v=8)
save('destroier')
# 6) tamareira (palmeira de tamaras) e 7) torre de controle de aeroporto
reset(); cyl(0, 0, 4, .35, 8, '#7a5a3a', v=8, r2=.28)
for i in range(9): a = i * 2 * math.pi / 9; cube(math.cos(a) * 1.6, math.sin(a) * 1.6, 8.0, 3.6, .5, .08, '#5a7a3a', rz=a, ry=.45)
save('tamareira')
reset(); cyl(0, 0, 7, 1.6, 14, '#d8d2c4', v=12); cyl(0, 0, 15, 3, 2.4, '#5a7a8a', v=12); cyl(0, 0, 16.6, 3.3, .6, '#a8a29a', v=12); save('torre_aeroporto')
# 8) hangar de base aerea (arco), 9) bateria Patriot, 10) bunker de concreto
reset()
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=8, depth=26, location=(0, 0, 0), rotation=(math.pi / 2, 0, math.pi / 2)); obj(bpy.context.active_object, '#b8ae98')
cube(0, 0, -4.2, 28, 18, 8.4, '#b8ae98'); cube(0, -8.1, 2.4, 9, .2, 6, '#5a5a52'); bpy.ops.object.select_all(action='DESELECT'); save('hangar')
reset(); cube(0, 0, .9, 5, 2.4, 1.2, '#c2b28a')
for s in (-1, 1): cyl(s * 1.6, 0, .4, .45, .3, '#2a2a2a', 'Y', v=10)
for i in range(4): cube(-.2 + (i % 2) * 1.0, (-.5 + (i // 2) * 1.0), 2.4, .9, .9, 3.6, '#bcae84', ry=-.55)
save('patriot')
reset(); cube(0, 0, 1.6, 8, 6, 3.2, '#a8a296'); cube(0, -3.05, 1.2, 2, .1, 2.2, '#3a3a3a'); [ball(-3 + i * 1.5, 3.2, .6, .7, SANDC, 1, .7, .5, seg=6) for i in range(5)]; save('bunker')
# 11) montanha de Fordow (usina subterranea perto de Qom): montanha de rocha com entradas de tunel, dutos de ventilacao, cerca
reset(); bpy.ops.mesh.primitive_cone_add(vertices=9, radius1=40, radius2=6, depth=26, location=(0, 0, 13)); obj(bpy.context.active_object, '#b39a78')
for x in (-10, 0, 10): cube(x, -26, 3, 5, 8, 6, '#8a7a62'); cube(x, -30.1, 2.4, 3.4, .2, 4.2, '#2a2622')
for x in (-18, 18): cyl(x, -20, 18, .7, 4, '#d8d2c4', v=8)
save('fordow')
# 12) torre Milad (Teera, 2008): fuste alto, cabeca octogonal, antena
reset(); cyl(0, 0, 0.5, 6, 1, '#c8c2b4', v=8); cyl(0, 0, 40, 2.2, 80, '#d8d2c4', v=12, r2=1.4); cyl(0, 0, 76, 7, 10, '#5a7a8a', v=8, r2=5); cyl(0, 0, 82, 5, 2, '#d8d2c4', v=8); cyl(0, 0, 96, .6, 26, '#e8e2d4', v=8, r2=.1)
save('milad')
# 13) predio moderno de Teera (concreto, janelas em faixa)
for nome, col in (('predio', '#d8d0c0'), ('predio2', '#c0b8a8')):
    reset(); cube(0, 0, 10, 12, 10, 20, col)
    for f in range(6): cube(0, -5.03, 2 + f * 3.2, 11, .06, 1.4, '#4a6a7a')
    save(nome)
# 14) petroleiro (VLCC) e 15) porta-avioes americano
reset(); cube(0, 0, 3, 60, 10, 6, '#8a2a2a'); cube(0, 0, 6.2, 60, 10, .4, '#5a4a3a'); cube(-24, 0, 11, 8, 9, 9, '#f2f2ee'); cyl(-26, 0, 17, .9, 4, '#1a1a1a', v=10)
for i in range(6): cyl(-12 + i * 6, 0, 6.8, .4, .8, '#d8c050', v=8)
save('petroleiro')
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 5)); h = bpy.context.active_object; h.scale = (55, 8, 5); obj(h, '#6c767c')
for v in h.data.vertices:
    if v.co.x > .5 and v.co.z < 0: v.co.y *= .5
cube(0, 0, 10.3, 112, 22, .6, '#4a5258'); cube(8, 9, 16, 10, 4, 12, '#7c868c'); cyl(8, 9, 25, .3, 8, '#4a4a4a', v=6)
for i in range(6): cube(-40 + i * 12, -3 + (i % 2) * 6, 11.2, 0.1, 6, .1, '#e8e8e0')
save('porta_avioes')
# 16) mina naval (esfera com chifres)
reset(); ball(0, 0, 0, 1, '#3a3a3a', seg=14)
for a in range(8): t = a * math.pi / 4; cyl(math.cos(t) * 1.05, math.sin(t) * 1.05, 0, .1, .5, '#5a5a5a', v=6, rot=(math.pi / 2, 0, t + math.pi / 2))
save('mina')
# 17) mesa de negociacao (Islamabad/Doha, 2026)
reset(); bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=2.4, depth=.1, location=(0, 0, .85)); obj(bpy.context.active_object, '#5a3a28'); cyl(0, 0, .4, .4, .8, '#4a2a1a', v=10)
for i, c in enumerate(('#239f40', '#26397a', '#1b6a3a', '#7a1430')): a = i * math.pi / 2; cyl(math.cos(a) * 1.8, math.sin(a) * 1.8, 1.2, .02, .6, '#c9c9c9', v=5); cube(math.cos(a) * 1.8 + .2, math.sin(a) * 1.8, 1.4, .4, .02, .26, c)
for i in range(4): a = i * math.pi / 2 + .6; cube(math.cos(a) * 1.4, math.sin(a) * 1.4, .91, .6, .45, .02, '#f4f0e0', rz=a)
save('mesa_paz')

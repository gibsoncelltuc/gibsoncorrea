# MODELOS EXCLUSIVOS do video ww1en (Segunda Guerra Mundial, 1939-1945) -- baseados na folha 4 (referencias/ww2en/).
# blender -b --python blender/v_ww2en.py  ->  web/assets/library/kit/v_ww2en_<nome>.glb   (Blender Z para cima; frente = -Y; 1 unidade = 1 m)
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
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_ww2en_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
# 1) Ponte Latina (Sarajevo, sobre o rio Miljacka): ponte de pedra otomana, tabuleiro com corcova, 4 arcos VAZADOS e "olhos" redondos entre eles
WOOD, WOOD2, STEEL, GREY, RUIN, RUIN2 = '#7a5636', '#5f4128', '#5d6468', '#6f7377', '#9c8f80', '#7f7468'
# 1) torre de radio de Gleiwitz (1935): torre de treliça de MADEIRA de 111 m (aqui em escala de cena), afinando para cima
reset()
H = 40
for i in range(4):
    a = i * math.pi / 2 + math.pi / 4
    x0, y0 = math.cos(a) * 4.2, math.sin(a) * 4.2; x1, y1 = math.cos(a) * .8, math.sin(a) * .8
    L = math.hypot(x1 - x0, H, y1 - y0); m = cyl((x0 + x1) / 2, (y0 + y1) / 2, H / 2, .18, L, WOOD, v=6)
    m.rotation_euler = (math.atan2(y1 - y0, H) * -1 if False else 0, 0, 0)
    import mathutils; d = mathutils.Vector((x1 - x0, y1 - y0, H)).normalized(); m.rotation_mode = 'QUATERNION'; m.rotation_quaternion = mathutils.Vector((0, 0, 1)).rotation_difference(d)
for k in range(12):
    z = 1 + k * 3.3; r = 4.2 - (4.2 - .8) * z / H
    for i in range(4):
        a = i * math.pi / 2; cube(math.cos(a) * r * .71, math.sin(a) * r * .71, z, .14, 2 * r * .72, .14, WOOD2, rz=a)
cube(0, 0, H + .6, 2.2, 2.2, 1.2, WOOD); cyl(0, 0, H + 3, .08, 4, '#3a3a3a', v=6)
save('torre_radio')
# 2) predio da estacao de radio (casa de tijolo, telhado de 4 aguas, janelas com luz acesa a noite)
reset(); cube(0, 0, 2.2, 10, 7, 4.4, '#a35a3e')
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=7.4, depth=3, location=(0, 0, 5.9), rotation=(0, 0, math.pi / 4)); obj(bpy.context.active_object, '#5a3a30'); bpy.context.active_object.scale = (1.0, .72, 1)
for i in range(4): cube(-3.6 + i * 2.4, -3.52, 2.6, 1.2, .06, 1.5, '#f4d37a')
cube(3.9, -3.52, 1.2, 1.1, .06, 2.4, '#3a2a20'); save('estacao_radio')
# 3) tanque alemao Panzer III (1939-41): casco baixo, torre com canhao, esteiras com rodas, cruz branca/preta
reset(); cube(0, 0, 1.15, 5.4, 2.4, .9, '#5a5e5a'); cube(.1, 0, 1.85, 2.4, 1.9, .6, '#5a5e5a', ry=0); cube(.2, 0, 2.15, 2.0, 1.7, .5, '#61655f')
cyl(1.9, 0, 2.15, .09, 2.4, '#3a3d3a', 'X', v=8)
for s in (-1, 1):
    cube(0, s * 1.3, .65, 5.6, .5, .9, '#2f312f')
    for i in range(6): cyl(-2.1 + i * .85, s * 1.32, .5, .35, .52, '#4a4c4a', 'Y', v=10)
    cube(-.8, s * 1.22, 1.3, .5, .02, .5, '#f4f4f0'); cube(-.8, s * 1.23, 1.3, .2, .02, .5, '#1a1a1a'); cube(-.8, s * 1.23, 1.3, .5, .02, .2, '#1a1a1a')
save('panzer')
# 4) casa de madeira de aldeia polonesa (troncos, telhado de palha alto)
reset(); cube(0, 0, 1.4, 7, 5, 2.8, '#8a6a45')
for s in (-1, 1): cube(0, s * 1.6, 3.9, 7.6, 3.6, .35, '#b39a5a', rx=-s * .8)
for x in (-2, 2): cube(x, -2.52, 1.6, 1.0, .06, .9, '#c9d7de')
cube(0, -2.52, 1.0, .9, .06, 2.0, '#4a3020'); save('casa_polonesa')
# 5) barquinho de Dunquerque ("little ship": barco de pesca/passeio civil) e 6) contratorpedeiro britanico
reset(); bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=1, location=(0, 0, .5)); h = bpy.context.active_object; h.scale = (3.4, 1.1, .75); obj(h, '#f2efe6')
cube(0, 0, .95, 6.4, 2.0, .15, '#7a5636'); cube(-.6, 0, 1.6, 2.0, 1.4, 1.2, '#f2efe6'); cube(-.6, 0, 2.25, 2.2, 1.5, .12, '#3a5a7a'); cube(0, -1.0, .5, 6.6, .05, .25, '#b22222')
save('barquinho')
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1.5)); h = bpy.context.active_object; h.scale = (12, 1.8, 1.5); obj(h, '#7c868c')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .25
cube(-1, 0, 3.6, 5, 2.6, 2.4, '#8c969c'); cyl(1, 0, 6.2, .7, 3, '#6c767c', v=10); cyl(-3, 0, 6.0, .7, 2.6, '#6c767c', v=10)
for x in (7, -8): cyl(x, 0, 3.4, 1.0, .9, '#6c767c', v=10); cyl(x + (1.6 if x > 0 else -1.6), 0, 3.5, .14, 3, '#4c565c', 'X', v=8)
cyl(-1, 0, 9, .1, 8, '#3a3a3a', v=6); save('contratorpedeiro')
# 7) cupula de St Paul (Londres): tambor com colunas, cupula, lanterna e cruz
reset(); cube(0, 0, 6, 26, 14, 12, '#d8d2c4'); cyl(0, 0, 14, 7, 4, '#d8d2c4', v=24)
for i in range(24): a = i * 2 * math.pi / 24; cyl(math.cos(a) * 7.3, math.sin(a) * 7.3, 14, .35, 4, '#e8e2d4', v=6)
cyl(0, 0, 16.6, 6.6, 1.2, '#cfc8b8', v=24); ball(0, 0, 17.2, 6.4, '#9fb0aa', sz=1.15, seg=20)
cyl(0, 0, 25.6, 1.2, 3, '#d8d2c4', v=12); ball(0, 0, 27.6, .7, '#c9a84a'); cube(0, 0, 29, .2, .2, 2, '#c9a84a'); cube(0, 0, 29.3, 1.0, .2, .2, '#c9a84a')
for x in (-11, 11): cyl(x, -5, 15, 1.6, 6, '#d8d2c4', v=10); ball(x, -5, 18.5, 1.4, '#9fb0aa')
save('stpaul')
# 8) balao de barragem (Blitz, 1940): balao prateado com 3 aletas e cabo
reset(); ball(0, 0, 0, 1, '#c9ccd0', sx=4, sy=1.6, sz=1.6, seg=16)
for a in (0, 2.1, 4.2): cube(-3.6, math.cos(a) * 1.2, math.sin(a) * 1.2, 1.6, .1 + abs(math.cos(a)) * 0, 1.2, '#b9bcc0', rx=a)
cyl(0, 0, -14, .02, 28, '#3a3a3a', v=4); save('balao_barragem')
# 9) predio de Londres (tijolo, chamines) e 10) holofote antiaereo
reset(); cube(0, 0, 6, 10, 8, 12, '#8a4a3a'); cube(0, 0, 12.3, 10.4, 8.4, .6, '#5a3a30')
for f in range(3):
    for i in range(4): cube(-3.6 + i * 2.4, -4.02, 3 + f * 3.2, 1.1, .06, 1.8, '#f4d37a' if (i + f) % 3 == 0 else '#2f3f4c')
for x in (-3, 0, 3): cube(x, 2, 13.4, .8, .8, 1.6, '#7a3a2a'); cyl(x, 2, 14.3, .25, .3, '#b0603a', v=8)
save('predio_londres')
reset(); cyl(0, 0, .6, .8, 1.2, '#4a4f4a', v=10); cyl(0, 0, 1.7, .7, 1.2, '#5a5f5a', 'X', v=14, rot=(0, math.radians(55), 0)); cyl(.45, 0, 2.2, .62, .1, '#fff6c8', 'X', v=14, rot=(0, math.radians(55), 0)); save('holofote')
# 11) izba russa (casa de troncos com janelas entalhadas azuis) e 12) betula (tronco branco com riscos pretos)
reset()
for i in range(8): z = .17 + i * .34; cyl(0, 2.2, z, .18, 6.6, '#8a6a45', 'X'); cyl(0, -2.2, z, .18, 6.6, '#7a5a3a', 'X'); cyl(3.1, 0, z + .17, .18, 4.8, '#8a6a45', 'Y'); cyl(-3.1, 0, z + .17, .18, 4.8, '#7a5a3a', 'Y')
for s in (-1, 1): cube(0, s * 1.3, 3.8, 7.2, 3.0, .15, '#6a5a4a', rx=-s * .7)
for x in (-1.6, 1.4): cube(x, -2.33, 1.6, 1.0, .06, 1.0, '#c9d7de'); cube(x, -2.36, 1.6, 1.3, .04, 1.3, '#3a6aa8')
save('izba')
reset(); cyl(0, 0, 4, .2, 8, '#efece6', v=8, r2=.1)
for k in range(9): cube(0, -.2, 1 + k * .75, .18, .02, .06, '#2a2a2a', rz=k)
for x, y, z, r in ((0, 0, 7.2, 1.6), (.8, .3, 6.2, 1.2), (-.8, -.2, 6.4, 1.2), (0, .5, 8.4, 1.0)): ball(x, y, z, r, '#6f9a3d' if x >= 0 else '#80aa48', 1, 1, 1.2)
save('betula')
# 13) encouracado americano (Pearl Harbor 1941): casco cinza, mastros-gaiola, torres de 3 canhoes
reset(); bpy.ops.mesh.primitive_cube_add(location=(0, 0, 2)); h = bpy.context.active_object; h.scale = (20, 3.2, 2); obj(h, '#7c868c')
for v in h.data.vertices:
    if v.co.x > .5: v.co.y *= .3
cube(0, 0, 4.4, 30, 5.4, .5, '#8a7a5a')
for x in (12, 7, -9, -14): cube(x, 0, 5.3, 3, 2.6, 1.4, '#6c767c'); [cyl(x + (2.2 if x > 0 else -2.2), y, 5.4, .13, 3.4, '#4c565c', 'X', v=8) for y in (-.6, 0, .6)]
for x in (3, -4):
    for k in range(6): cyl(x, 0, 6 + k * 1.6, 1.0 - k * .1, .1, '#4c565c', v=10)
    cyl(x, 0, 10.5, .12, 9, '#4c565c', v=6); cube(x, 0, 15.2, 2.2, 2.2, 1.4, '#6c767c')
cyl(-.5, 0, 8, 1.0, 5, '#5c666c', v=10); save('encouracado')
# 14) coqueiro do Havai
reset(); cyl(.6, 0, 3.5, .25, 7.2, '#8a6a45', v=8, r2=.16, rot=(0, .18, 0))
for i in range(7): a = i * 2 * math.pi / 7; cube(1.3 + math.cos(a) * 1.4, math.sin(a) * 1.4, 7.0, 3.2, .6, .08, '#3f8a3a', rz=a, ry=.35)
save('coqueiro')
# 15) predio em ruinas (Stalingrado/Berlim): paredes quebradas em escada, janelas vazias, entulho
for nome, col in (('ruina', RUIN), ('ruina2', RUIN2)):
    reset(); random.seed(len(nome))
    for i in range(6):
        h = random.uniform(5, 13); cube(-5 + i * 2, -3, h / 2, 2.0, .5, h, col)
        for k in range(int(h // 3)): cube(-5 + i * 2, -3.26, 1.8 + k * 3, .9, .06, 1.4, '#2a2622')
    cube(-6, 0, 4, .5, 6, 8, col); cube(6, 1, 2.5, .5, 4, 5, col)
    for i in range(14): ball(random.uniform(-6, 6), random.uniform(-4, 1), .2, random.uniform(.4, 1.1), '#8a7e70' if i % 2 else '#6f6458', 1, 1, .6, seg=6)
    save(nome)
# 16) chafariz Barmaley (Stalingrado): roda de criancas dancando em volta de um crocodilo
reset(); cyl(0, 0, .3, 3.2, .6, '#9a9488', v=20)
for i in range(6): a = i * math.pi / 3; ball(math.cos(a) * 2.0, math.sin(a) * 2.0, 1.6, .35, '#c9c2b4'); cyl(math.cos(a) * 2.0, math.sin(a) * 2.0, 1.0, .25, 1.1, '#c9c2b4', v=8)
ball(0, 0, 1.2, .6, '#8a9a7a', sx=2.2, sy=.8, sz=.7); save('barmaley')
# 17) lancha de desembarque Higgins (LCVP): caixa com rampa na frente
reset(); cube(0, 0, .9, 10.8, 3.2, 1.8, '#5a6a5a'); cube(0, 0, .5, 10.4, 2.8, .2, '#3a4a3a'); cube(5.5, 0, 1.0, .2, 3.0, 2.0, '#4a5a4a', ry=-.15)
cube(-4.6, 0, 2.2, 1.4, 1.6, .8, '#4a5a4a'); save('lancha')
# 18) ourico tcheco (obstaculo de praia: 3 vigas de aco cruzadas)
reset()
for r in ((0, math.radians(55), 0), (math.radians(55), 0, math.radians(90)), (0, math.radians(-55), math.radians(90))): cube(0, 0, .9, .2, .2, 2.6, '#4a4a4a', rx=r[0], ry=r[1], rz=r[2])
save('ourico')
# 19) Reichstag em ruinas (Berlim, maio 1945): fachada com colunas, cupula so com o esqueleto de ferro
reset(); cube(0, 0, 6, 34, 16, 12, '#9a9286'); cube(0, -8.3, 8, 14, 1, 8, '#a8a094')
for i in range(6): cyl(-5 + i * 2, -9.1, 6, .5, 10, '#b0a89c', v=10)
cube(0, -9.2, 11.6, 14, 1.4, 1.4, '#8a8276')
for i in range(12): a = i * 2 * math.pi / 12; cyl(math.cos(a) * 5, math.sin(a) * 5, 16, .15, 8, '#3a3a3a', v=6, rot=(math.sin(a) * .5, -math.cos(a) * .5, 0))
for x in (-15, 15): cube(x, -6, 14, 4, 4, 4, '#8a8276')
for i in range(10): cube(-14 + i * 3, -8.1, 7, 1, .1, 2.4, '#2a2622')
save('reichstag')
# 20) coluna da vitoria (praca com coluna e estatua) e 21) cordao de bandeirolas
reset(); cyl(0, 0, 1, 3, 2, '#c9c2b4', v=12); cyl(0, 0, 12, 1.0, 20, '#d8d2c4', v=16); cyl(0, 0, 22.4, 1.6, .8, '#c9c2b4', v=12); ball(0, 0, 23.8, .7, '#6a6a5a'); cyl(0, 0, 23.0, .4, 1.4, '#6a6a5a', v=8)
for i in range(4): a = i * math.pi / 2 + math.pi / 4; ball(math.cos(a) * 3.6, math.sin(a) * 3.6, 1.6, .9, '#4a4a3a', sx=1.6)
save('coluna')
reset()
for i in range(16):
    x = -7.5 + i
    cube(x, 0, -abs(math.sin(i * math.pi / 15)) * .8, .7, .02, .6, ['#c8102e', '#f4f4f0', '#26397a'][i % 3])
cube(0, 0, .3, 16, .02, .02, '#3a3a3a'); save('bandeirolas')
# 22) nuvem em cogumelo (vista de longe, 06/08/1945)
reset(); cyl(0, 0, 14, 2.6, 28, '#d8c8b0', v=14, r2=4)
for i in range(9): a = i * 2 * math.pi / 9; ball(math.cos(a) * 7, math.sin(a) * 7, 30, 5.5, '#e6d6bc')
ball(0, 0, 33, 8.5, '#efe0c6', sz=.7); for_ring = [ball(math.cos(i) * 11, math.sin(i) * 11, 27, 3.8, '#cbb89c') for i in range(0, 7)]
for i in range(8): a = i * 2 * math.pi / 8; ball(math.cos(a) * 6, math.sin(a) * 6, 1.6, 3.6, '#b8a88e')
save('cogumelo')
# 23) torre de canhoes do USS Missouri e 24) mesa da rendicao (02/09/1945, mesa coberta de feltro verde)
reset(); cube(0, 0, 1.6, 8, 6, 3.2, '#7c868c', ry=0); cyl(0, 0, .5, 3.8, 1.0, '#6c767c', v=16)
for y in (-1.6, 0, 1.6): cyl(7.5, y, 2.2, .3, 11, '#5c666c', 'X', v=10)
save('torre_missouri')
reset(); cube(0, 0, .8, 3.2, 1.4, .08, '#2f5a3a')
for x in (-1.4, 1.4):
    for y in (-.55, .55): cyl(x, y, .4, .05, .8, '#5a4330', v=6)
cube(-.4, 0, .86, .7, .5, .02, '#f4f0e0'); cube(.5, 0, .86, .7, .5, .02, '#f4f0e0'); save('mesa_rendicao')

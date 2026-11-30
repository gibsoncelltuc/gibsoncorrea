# MODELOS EXCLUSIVOS da serie WHAT IF (wif_titanic, wif_moon, wif_hole, wif_humans) -- 30/11, baseados nas folhas 4 (referencias/wif_*/)
# blender -b --python blender/v_whatif.py  ->  web/assets/library/kit/v_wif_<video>_<nome>.glb   (Blender Z para cima; frente = -Y; 1 unidade = 1 m)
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
def cyl(x, y, z, r, h, col, axis='Z', v=12, r2=None, rot=None):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z)); o = bpy.context.active_object
    if axis == 'X': o.rotation_euler = (0, math.pi / 2, 0)
    if axis == 'Y': o.rotation_euler = (math.pi / 2, 0, 0)
    if rot: o.rotation_euler = rot
    return obj(o, col)
def ball(x, y, z, r, col, sx=1, sy=1, sz=1, seg=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=8, radius=r, location=(x, y, z)); o = bpy.context.active_object; o.scale = (sx, sy, sz); return obj(o, col)
def torus(x, y, z, R, r, col, rot=(0, 0, 0), seg=24):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=6, location=(x, y, z), rotation=rot); return obj(bpy.context.active_object, col)
def save(nome):
    for o in bpy.context.scene.objects: o.select_set(True)
    bpy.context.view_layer.objects.active = bpy.context.scene.objects[0]; bpy.ops.object.join(); bpy.ops.object.transform_apply(scale=True, rotation=True)
    bpy.ops.export_scene.gltf(filepath=OUT + f'v_wif_{nome}.glb', export_format='GLB', export_yup=True); print('OK', nome, len(bpy.context.active_object.data.polygons))
def janelas(x0, y, z0, n, m, dx, dz, w, h, col='#3f5566'):
    for i in range(n):
        for j in range(m): cube(x0 + i * dx, y, z0 + j * dz, w, .06, h, col)

# ======================= EP 01 TITANIC (1912) [folha 4: casco preto com faixa dourada, fundo vermelho, superestrutura branca, 4 chamines amarelo-palha com topo preto]
BLK, RED, WHT, BUFF, TEAK = '#1a1a1c', '#8a2a22', '#f2efe6', '#d9a54a', '#a8865a'
reset()   # navio inteiro (269 m na vida real; aqui 60 m para caber no plano), proa em +X
cube(0, 0, 2.2, 60, 7, 4.4, BLK); cube(0, 0, .4, 59, 6.8, .8, RED); cube(0, 0, 4.45, 60.2, 7.1, .12, '#c9a04a')
cyl(30.5, 0, 2.6, 3.5, 4.8, BLK, v=3, rot=(0, 0, 0)); cube(0, 0, 5.4, 44, 6.2, 2.0, WHT); cube(-2, 0, 7.2, 34, 5.6, 1.6, WHT); cube(16, 0, 8.6, 4, 4.6, 1.2, WHT)
janelas(-20, -3.12, 5.1, 30, 2, 1.4, .9, .5, .4, '#2a3a4a')
for i, x in enumerate((12, 3, -6, -15)):
    cyl(x, 0, 11.5, 1.5, 7.0, BUFF, v=14); cyl(x, 0, 15.2, 1.55, .9, BLK, v=14)
cyl(24, 0, 12, .18, 14, '#6a5a48', v=6); cyl(-24, 0, 11, .18, 12, '#6a5a48', v=6); cube(24, 0, 13.5, .9, .9, .9, '#6a5a48')   # mastros (cesto da gavea no da frente)
for i in range(8):
    for s in (-1, 1): cube(-14 + i * 4, s * 2.7, 8.6, 2.6, .9, .7, WHT)   # botes salva-vidas no convés de cima (para metade das pessoas)
save('titanic_navio')
reset()   # trecho do conves dos botes (noite): piso de teca, amurada branca, botes nos turcos, chamine gigante ao fundo
cube(0, 0, -.1, 40, 14, .2, TEAK)
for i in range(40): cube(-20 + i, 0, .01, .04, 14, .02, '#8a6a44')
for i in range(41): cyl(-20 + i, -5.0, .55, .04, 1.1, WHT, v=6)
cube(0, -5.0, 1.12, 40, .12, .08, WHT); cube(0, -5.0, .6, 40, .05, .05, WHT)
for x in (-14, -7, 7, 14):
    cube(x, -4.4, 1.6, 6.5, 1.8, 1.0, WHT); cube(x, -4.4, 2.15, 6.6, 1.9, .1, '#c9c3b6')
    for s in (-3.0, 3.0): cyl(x + s, -4.2, 2.4, .08, 2.6, WHT, v=6); cube(x + s, -4.6, 3.6, .1, .9, .1, WHT, rx=.6)
cube(0, 4.8, 2.0, 40, 1.0, 4.0, WHT); janelas(-18, 4.27, 1.2, 18, 2, 2.1, 1.4, 1.0, .8, '#e8d8a0')
cyl(-4, 10, 13, 3.4, 22, BUFF, v=16); cyl(-4, 10, 24.5, 3.45, 2.4, BLK, v=16); cyl(12, 12, 12, 3.4, 22, BUFF, v=16); cyl(12, 12, 23.5, 3.45, 2.4, BLK, v=16)
cyl(18, -3, 1.4, .1, 2.8, '#b08a3a', v=8); cyl(18, -3, 3.0, .35, .5, '#c9a04a', v=10, r2=.2)   # sino do vigia
save('titanic_conves')
reset()   # cais de Nova York 1912 (Chelsea Piers): galpao comprido de pedra rosada com arcos, letreiro, cabeços de amarracao
cube(0, 0, 5, 60, 14, 10, '#c9a088'); cube(0, 0, 10.4, 61, 14.6, .8, '#7a5a4a')
for i in range(10): cube(-27 + i * 6, -7.03, 4, 4, .1, 6.5, '#4a5a66'); cyl(-27 + i * 6, -7.06, 7.2, 2.0, .12, '#c9a088', 'Y', v=16)
cube(0, -7.2, 9.0, 18, .2, 1.4, '#e8e0c8'); cube(0, -7.3, 9.0, 16, .1, .8, '#2a4a3a')
for i in range(12): cyl(-28 + i * 5, -9.5, .4, .3, .8, '#2a2a2a', v=10)
cube(0, -10, -.05, 62, 6, .1, '#8a8278')
save('titanic_cais')
reset()   # predios de tijolo de Manhattan 1912 (fundo)
cube(0, 0, 9, 12, 10, 18, '#9a5a42'); janelas(-4.6, -5.03, 2, 6, 6, 1.85, 2.7, .9, 1.4); cube(0, 0, 18.4, 12.6, 10.6, .8, '#d8c8a8')
save('titanic_predio')
reset()   # salao da conferencia de Londres (1913-14): mesa comprida com feltro verde, cadeiras, papeis, tinteiros
cube(0, 0, .85, 10, 2.2, .14, '#5a3a24'); cube(0, 0, .93, 9.8, 2.0, .02, '#2f5a3a')
for x in (-4.6, 4.6):
    for y in (-.9, .9): cube(x, y, .42, .14, .14, .84, '#4a2e1c')
for i in range(6):
    cube(-4 + i * 1.6, -.4, .95, .5, .35, .01, '#f4f1e8', rz=random.Random(i).uniform(-.2, .2)); cyl(-3.6 + i * 1.6, .3, 1.0, .06, .12, '#1a1a1a', v=8)
save('titanic_mesa')
reset()   # navio da Patrulha Internacional do Gelo (cutter branco de 1914, 1 chamine)
cube(0, 0, 1.6, 22, 4.4, 3.2, WHT); cube(0, 0, .3, 21.6, 4.3, .6, RED); cyl(11.2, 0, 1.9, 2.2, 3.4, WHT, v=3); cube(-1, 0, 4.0, 9, 3.4, 1.6, WHT)
cyl(0, 0, 6.2, .8, 3.2, BUFF, v=12); cyl(0, 0, 7.9, .82, .4, BLK, v=12); cyl(6, 0, 7, .1, 8, '#6a5a48', v=6); cube(0, -2.21, 2.6, 6, .05, .8, '#c8102e')
save('titanic_patrulha')

# ======================= EP 02 MOON [folha 4: litoral com mare, vila de pescadores, observatorio com cupula]
reset()   # farol listrado na pedra
cyl(0, 0, 1, 4, 2, '#6a6a6a', v=10, r2=3);
for k in range(6): cyl(0, 0, 3 + k * 2, 1.6 - k * .12, 2, '#f4f1e8' if k % 2 else '#c8102e', v=14, r2=1.6 - (k + 1) * .12)
cyl(0, 0, 15.6, .9, 1.6, '#ffe8a0', v=10); cyl(0, 0, 17, 1.1, 1.2, '#2a2a2a', v=10, r2=.1)
save('moon_farol')
reset()   # barco de pesca de madeira (encalhado quando a mare baixa)
cube(0, 0, .6, 6, 2.2, 1.2, '#3f6f8a'); cyl(3.0, 0, .6, 1.1, 1.2, '#3f6f8a', v=3); cube(0, 0, 1.22, 5.8, 2.0, .06, '#a8865a'); cube(-1, 0, 1.9, 1.8, 1.6, 1.3, '#f4f1e8'); cyl(.8, 0, 3, .07, 4, '#6a5a48', v=6)
save('moon_barco')
reset()   # casa de pescador
cube(0, 0, 2, 6, 5, 4, '#e8dcc0'); cube(0, 0, 4.6, 6.6, 5.6, .3, '#8a3a2a', rx=0); cyl(0, 0, 5.6, 3.9, 2.2, '#8a3a2a', v=4, r2=.2, rot=(0, 0, math.pi / 4))
cube(0, -2.53, 1.2, 1.1, .06, 2.2, '#5a3a24'); cube(-1.9, -2.53, 2.4, 1.0, .06, 1.0, '#3f6f8a'); cube(1.9, -2.53, 2.4, 1.0, .06, 1.0, '#3f6f8a')
save('moon_casa')
reset()   # cupula do observatorio por fora (fundo) com a fenda aberta
cyl(0, 0, 3, 6, 6, '#e8e4da', v=20); ball(0, 0, 6, 6, '#d8d8dc', sz=.9); cube(0, -3.5, 7.5, 1.6, 6, 6, '#1a1e2a')
save('moon_cupula')
reset()   # telescopio grande no tripe (dentro do observatorio)
cyl(0, 0, 4, 1.0, 9, '#2a3a6a', rot=(0, .9, 0)); cyl(-3.5, 0, 6.6, 1.15, .5, '#c9a04a', rot=(0, .9, 0)); cube(0, 0, 1.2, 1.6, 1.6, 2.4, '#3a3a40')
for a in range(3): t = a * 2.09; cyl(math.cos(t) * 1.2, math.sin(t) * 1.2, .8, .1, 1.8, '#3a3a40', rot=(math.sin(t) * .5, -math.cos(t) * .5, 0))
save('moon_telescopio')
reset()   # parede do observatorio por dentro: painel curvo com mapa de estrelas e o ceu pela fenda
for k in range(14): t = -1.1 + k * .17; cube(math.sin(t) * 12, -math.cos(t) * 12 + 12, 5, 1.8, .3, 10, '#2a2e40' if k not in (6, 7) else '#0e1426', rz=t)
for k in range(40): r = random.Random(k); ball(r.uniform(-8, 8), 0.5, r.uniform(2, 9.5), .07, '#f4f1c8', seg=6)
save('moon_parede')

# ======================= EP 03 HOLE [folha 4: quintal de suburbio, torre de perfuracao de Kola (Artico), mina de ouro funda, nucleo incandescente]
reset()   # casa de suburbio com varanda
cube(0, 0, 3, 12, 8, 6, '#d8e0e8'); cyl(0, 0, 7.4, 8.2, 3, '#4a5a6a', v=4, r2=.3, rot=(0, 0, math.pi / 4)); janelas(-4, -4.03, 2.2, 3, 2, 4, 2.4, 1.6, 1.4)
cube(0, -4.03, 1.3, 1.4, .08, 2.6, '#8a3a2a'); cube(0, -5.2, .3, 12, 2.4, .6, '#a8a29a')
for i in range(5): cyl(-5.6 + i * 2.8, -6.3, 1.4, .1, 2.2, '#f4f4f2', v=6)
save('hole_casa')
reset()   # cerca de madeira branca (trecho de 10 m)
for i in range(21): cube(-5 + i * .5, 0, .55, .12, .06, 1.1, '#f4f1e8')
cube(0, 0, .35, 10, .05, .1, '#f4f1e8'); cube(0, 0, .85, 10, .05, .1, '#f4f1e8')
save('hole_cerca')
reset()   # buraco cavado com monte de terra (o tubo que atravessa a Terra)
cyl(0, 0, -.02, 1.2, .05, '#0e0a08', v=24); torus(0, 0, .02, 1.25, .18, '#6a4a2a', seg=24)
for k in range(5): r = random.Random(k); ball(1.8 + r.uniform(-.4, .4), r.uniform(-.5, .5), .2, .55 + r.uniform(0, .3), '#7a5a3a', sz=.55)
save('hole_buraco')
reset()   # torre de perfuracao SG-3 de Kola (galpao comprido + torre trelicada), Artico
cube(0, 0, 4, 30, 10, 8, '#8a8e92'); cube(0, 0, 8.3, 30.4, 10.4, .6, '#5a5e62'); janelas(-12, -5.03, 2.5, 9, 2, 3, 3, 1.6, 1.4)
for z in range(10):
    for s in (-1, 1):
        cyl(10 + s * 2.4 * (1 - z / 14), s * 2.4 * (1 - z / 14), 9 + z * 3, .12, 3.2, '#c8502a', v=6); cyl(10 + s * 2.4 * (1 - z / 14), -s * 2.4 * (1 - z / 14), 9 + z * 3, .12, 3.2, '#c8502a', v=6)
    cube(10, 0, 9 + z * 3, 4.8 * (1 - z / 14), 4.8 * (1 - z / 14), .12, '#c8502a')
save('hole_torre')
reset()   # tunel da mina (paredes de rocha, escoras de madeira, luzes, duto de ar e ventilador gigante)
for i in range(10):
    x = -18 + i * 4; cube(x, 0, 2, .3, .3, 4, '#6a4a2a'); cube(x, 5, 2, .3, .3, 4, '#6a4a2a'); cube(x, 2.5, 4.1, .3, 5.4, .3, '#6a4a2a'); ball(x, 2.5, 3.8, .18, '#ffe8a0', seg=8)
for i in range(16): r = random.Random(i); ball(-20 + i * 2.6, 7 + r.uniform(0, 1), r.uniform(0, 5), 2.2 + r.uniform(0, .8), '#5a5048', seg=8)
cyl(0, 5.6, 4.8, .7, 40, '#9aa2a8', 'X', v=14)
cyl(14, 5.6, 2.6, 2.4, .5, '#5a6a72', 'Y', v=20); cyl(14, 5.3, 2.6, .4, .4, '#c8502a', 'Y', v=10)
for a in range(4): cube(14, 5.25, 2.6, .5, .08, 4.2, '#2a2a2a', ry=a * math.pi / 4)
save('hole_mina')
reset()   # vagoneta da mina nos trilhos
cube(0, 0, .9, 2.4, 1.4, 1.0, '#4a4e52', ry=0); cube(0, 0, 1.45, 2.2, 1.2, .2, '#c9a04a')
for x in (-.8, .8):
    for y in (-.72, .72): cyl(x, y, .35, .3, .12, '#2a2a2a', 'Y', v=12)
for y in (-.6, .6): cube(0, y, .05, 8, .1, .1, '#6a6a6a')
save('hole_vagoneta')
reset()   # caverna do nucleo: rocha escura com rachaduras de lava e poca brilhante
for i in range(18): r = random.Random(i + 50); ball(-24 + i * 2.8, 6 + r.uniform(0, 3), r.uniform(0, 6), 3 + r.uniform(0, 1.5), '#2a1a14', seg=8)
for i in range(12): r = random.Random(i + 90); cube(r.uniform(-20, 20), r.uniform(4, 6), r.uniform(1, 7), .25, .1, r.uniform(1.5, 4), '#ff7a1a', rz=r.uniform(-.5, .5), ry=r.uniform(-.8, .8))
cyl(0, -2, .02, 6, .05, '#ff9a2a', v=24); cyl(0, -2, .04, 4.2, .05, '#ffd060', v=24)
save('hole_nucleo')
reset()   # pa (objeto-heroi): cabo de madeira com punho, lamina de aco
cyl(0, 0, 1.0, .045, 1.5, '#a8784a', v=10); cube(0, 0, 1.82, .36, .06, .08, '#a8784a'); cube(0, 0, .2, .34, .04, .44, '#9aa2a8'); cyl(0, 0, -.05, .17, .06, '#9aa2a8', 'Y', v=12)
save('hole_pa')

# ======================= EP 04 HUMANS [folha 4: cidade moderna, metro de Nova York, Pripyat/Chernobyl, ruinas cobertas de mato, Gize]
reset()   # arranha-ceu de vidro
cube(0, 0, 20, 12, 12, 40, '#6a8aa8'); janelas(-5, -6.03, 1.5, 6, 13, 2, 3, 1.4, 1.8, '#c8dbe6'); cube(0, 0, 40.5, 12.4, 12.4, 1, '#3a4a5a')
save('humans_arranha')
reset()   # carro moderno (sedan) parado e abandonado
cube(0, 0, .65, 4.6, 1.8, .7, '#c83a2a'); cube(-.2, 0, 1.25, 2.4, 1.6, .6, '#c83a2a'); cube(-.2, 0, 1.26, 2.2, 1.62, .45, '#2a3a4a')
for x in (-1.5, 1.5):
    for y in (-.9, .9): cyl(x, y, .35, .35, .2, '#1a1a1a', 'Y', v=14)
save('humans_carro')
reset()   # semaforo
cyl(0, 0, 2.5, .08, 5, '#3a3a3a', v=8); cube(0, 0, 5.2, .4, .4, 1.2, '#2a2a2a'); ball(0, -.21, 5.6, .12, '#c8102e', seg=8); ball(0, -.21, 5.2, .12, '#f2c919', seg=8); ball(0, -.21, 4.8, .12, '#3a8a3a', seg=8)
save('humans_semaforo')
reset()   # tunel do metro inundado: plataforma, trilhos, pilares de aco e azulejo branco
cube(0, 4, 2.5, 40, .3, 5, '#e8e4da'); cube(0, 2, 5.1, 40, 5, .3, '#5a5a5a')
for i in range(11): cube(-20 + i * 4, 1.2, 2.5, .3, .3, 5, '#3a4a5a')
cube(0, 3.0, .6, 40, 2, 1.2, '#9a948a'); cube(0, 3.3, 3.0, 6, .1, .8, '#2a4a8a')
save('humans_metro')
reset()   # vagao do metro parado
cube(0, 0, 1.8, 16, 3, 3.2, '#b8bcc0'); janelas(-6.5, -1.53, 2.2, 8, 1, 1.8, 1, 1.1, 1.0, '#2a3a4a'); cube(0, -1.53, 1.0, 16, .05, .2, '#c8102e')
save('humans_vagao')
reset()   # roda-gigante de Pripyat (parque que nunca abriu, 1986)
torus(0, 0, 14, 11, .25, '#f2c919', rot=(math.pi / 2, 0, 0), seg=32)
for a in range(12): t = a * math.pi / 6; cyl(math.cos(t) * 5.5, 0, 14 + math.sin(t) * 5.5, .1, 11, '#d8c040', rot=(0, math.pi / 2 - t, 0)); cube(math.cos(t) * 11, -.6, 14 + math.sin(t) * 11 - 1, 1.4, 1.2, 1.4, '#e8c030')
for s in (-1, 1): cyl(s * 3.5, .4, 7, .25, 15, '#8a8a8a', rot=(0, s * .25, 0))
save('humans_roda')
reset()   # predio sovietico abandonado de Pripyat (paineis, janelas quebradas, mato no topo)
cube(0, 0, 12, 24, 10, 24, '#c8c0b0'); janelas(-10.5, -5.03, 1.5, 8, 8, 3, 3, 1.6, 1.6, '#1a1c20')
for i in range(8): ball(-10 + i * 3, 0, 24.3, 1.4, '#4f7a3a', sz=.5)
save('humans_predio')
reset()   # predio coberto de mato (ruinas, 20 anos depois)
cube(0, 0, 10, 14, 12, 20, '#8a8278'); janelas(-5.2, -6.03, 1.5, 5, 6, 2.6, 3.1, 1.4, 1.8, '#1a1c20')
for i in range(26): r = random.Random(i + 7); ball(r.uniform(-7, 7), -6.1, r.uniform(0, 20), r.uniform(.8, 1.8), '#3f6a2e' if i % 2 else '#4f7a3a', sy=.4)
for i in range(6): r = random.Random(i + 70); ball(r.uniform(-6, 6), 0, 20.5, 2.0, '#4f7a3a', sz=.6)
save('humans_ruina')
reset()   # ponte de aco enferrujada e quebrada no meio
for s in (-1, 1):
    cube(s * 14, 0, 6, 22, 6, .8, '#8a4a2a', ry=s * .12); cyl(s * 26, 0, 3, 1.2, 6, '#7a7068', v=8)
    for i in range(6): cyl(s * (5 + i * 4), -2.8, 8, .15, 4, '#7a3a22', rot=(0, s * .5, 0)); cyl(s * (5 + i * 4), 2.8, 8, .15, 4, '#7a3a22', rot=(0, s * .5, 0))
    cube(s * 14, -2.8, 10, 22, .3, .3, '#7a3a22', ry=s * .12); cube(s * 14, 2.8, 10, 22, .3, .3, '#7a3a22', ry=s * .12)
save('humans_ponte')
reset()   # garrafa de plastico (objeto-heroi)
cyl(0, 0, .14, .07, .24, '#9ad0e8', v=16); cyl(0, 0, .29, .07, .06, '#9ad0e8', v=16, r2=.025); cyl(0, 0, .335, .028, .03, '#2f6fd0', v=12); cyl(0, 0, .16, .072, .07, '#e83a3a', v=16)
save('humans_garrafa')

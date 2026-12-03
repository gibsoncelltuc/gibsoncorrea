# Cabeça do Borrão (jogo 10, Estúdio Borrão) feita por código no Blender.
# Uma peça só (regra: uma peça por modelo): cabeça preta, máscara branca, olhos de torta, sorriso de dentes,
# cartola torta e tinta escorrendo. Sem brilho no modelo. O corpo continua de peças no Roblox (para animar).
# Uso: blender -b -P fazer_borrao.py  ->  Borrao.fbx, Borrao.obj, previa_borrao.png
import bpy, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(nome, cor, rug=0.45):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug
    return m
PRETO, BRANCO = mat('tinta', (0.012, 0.012, 0.012), 0.25), mat('papel', (0.85, 0.83, 0.78), 0.7)
pecas = []

def bola(r, pos, esc, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=pos, segments=seg, ring_count=seg // 2)
    o = bpy.context.active_object; o.scale = esc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); pecas.append(o); return o

def cil(r, h, pos, rot, m, v=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=pos, rotation=rot)
    o = bpy.context.active_object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); pecas.append(o); return o

def cubo(tam, pos, rot, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos, rotation=rot)
    o = bpy.context.active_object; o.scale = tam; o.data.materials.append(m)
    b = o.modifiers.new('b', 'BEVEL'); b.width = 0.04; b.segments = 2; pecas.append(o); return o

# Blender: Z para cima, a cara olha para -Y
bola(2.1, (0, 0, 0), (1.05, 1, 1), PRETO)                       # cabeça
bola(1.0, (0, -1.55, -0.45), (1.75, 0.6, 1.3), BRANCO)          # máscara
for x in (-0.75, 0.75):
    bola(0.5, (x, -2.2, 0.15), (0.75, 0.35, 1.5), PRETO)        # olho de torta
    cubo((0.16, 0.08, 0.45), (x * 0.85, -2.37, 0.35), (0, math.radians(25), 0), BRANCO)  # corte do olho
bola(1.0, (0, -2.05, -1.0), (1.55, 0.32, 0.55), PRETO)            # boca
for k in range(-3, 4):  # dentes de cima, seguindo a curva da boca e subindo nos cantos (sorriso)
    x = k * 0.36
    y = -2.05 - 0.32 * math.sqrt(max(0.0, 1 - (x / 1.55) ** 2)) - 0.03
    cubo((0.29, 0.1, 0.42), (x, y, -0.72 + abs(k) * 0.06), (0, math.radians(-k * 5), math.radians(k * 9)), BRANCO)
# cartola torta e tinta escorrendo. Sem brilho no modelo. O corpo continua de peças no Roblox (para animar).
# Uso: blender -b -P fazer_borrao.py  ->  Borrao.fbx, Borrao.obj, previa_borrao.png
import bpy, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(nome, cor, rug=0.45):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug
    return m
PRETO, BRANCO = mat('tinta', (0.012, 0.012, 0.012), 0.25), mat('papel', (0.85, 0.83, 0.78), 0.7)
pecas = []

def bola(r, pos, esc, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=pos, segments=seg, ring_count=seg // 2)
    o = bpy.context.active_object; o.scale = esc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); pecas.append(o); return o

def cil(r, h, pos, rot, m, v=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=pos, rotation=rot)
    o = bpy.context.active_object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); pecas.append(o); return o

def cubo(tam, pos, rot, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos, rotation=rot)
    o = bpy.context.active_object; o.scale = tam; o.data.materials.append(m)
    b = o.modifiers.new('b', 'BEVEL'); b.width = 0.04; b.segments = 2; pecas.append(o); return o

# Blender: Z para cima, a cara olha para -Y
bola(2.1, (0, 0, 0), (1.05, 1, 1), PRETO)                       # cabeça
bola(1.0, (0, -1.55, -0.45), (1.75, 0.6, 1.3), BRANCO)          # máscara
for x in (-0.75, 0.75):
    bola(0.5, (x, -2.2, 0.15), (0.75, 0.35, 1.5), PRETO)        # olho de torta
    cubo((0.16, 0.08, 0.45), (x * 0.85, -2.37, 0.35), (0, math.radians(25), 0), BRANCO)  # corte do olho
bola(1.0, (0, -2.05, -1.0), (1.55, 0.32, 0.55), PRETO)            # boca
for k in range(-3, 4):  # dentes de cima, seguindo a curva da boca e subindo nos cantos (sorriso)
    x = k * 0.36
    y = -2.05 - 0.32 * math.sqrt(max(0.0, 1 - (x / 1.55) ** 2)) - 0.03
    cubo((0.29, 0.1, 0.42), (x, y, -0.72 + abs(k) * 0.06), (0, math.radians(-k * 5), math.radians(k * 9)), BRANCO)
# cartola torta
inc = math.radians(14)
cil(2.0, 0.22, (0.45, 0, 2.0), (0, inc, 0), PRETO)
cil(1.25, 1.8, (0.45 + math.sin(inc) * 0.95, 0, 2.0 + math.cos(inc) * 0.95), (0, inc, 0), PRETO)
cil(1.28, 0.42, (0.45 + math.sin(inc) * 0.35, 0, 2.0 + math.cos(inc) * 0.35), (0, inc, 0), BRANCO)
# tinta escorrendo (gotas compridas com bolinha na ponta)
for x, comp in ((-1.4, 1.4), (0.2, 2.1), (1.2, 1.0)):
    cil(0.17, comp, (x, 0.5, -1.7 - comp / 2), (0, 0, 0), PRETO, 16)
    bola(0.24, (x, 0.5, -1.75 - comp), (1, 1, 1.3), PRETO, 16)

# junta tudo numa peça só, aplica modificadores e põe a origem no centro da cabeça
for o in pecas:
    o.select_set(True)
bpy.context.view_layer.objects.active = pecas[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
cab = bpy.context.active_object; cab.name = 'Borrao'
bpy.context.scene.cursor.location = (0, 0, 0)
bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
tris = sum(len(p.vertices) - 2 for p in cab.data.polygons)
bb = [cab.matrix_world @ __import__('mathutils').Vector(c) for c in cab.bound_box]
centro = [sum(v[i] for v in bb) / 8 for i in range(3)]
print('TRIANGULOS', tris, 'CENTRO_CAIXA', [round(c, 2) for c in centro])
bpy.ops.export_scene.fbx(filepath=os.path.join(AQUI, 'Borrao.fbx'), use_selection=True, apply_scale_options='FBX_SCALE_ALL', mesh_smooth_type='FACE')
bpy.ops.wm.obj_export(filepath=os.path.join(AQUI, 'Borrao.obj'), export_selected_objects=True)

# prévia em fundo claro
s = bpy.context.scene
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.8, 0.8, 0.8, 1)
bpy.ops.object.light_add(type='AREA', location=(-4, -6, 6)); l = bpy.context.active_object; l.data.energy = 900; l.data.size = 5
l.rotation_euler = (math.radians(50), 0, math.radians(-30))
bpy.ops.object.camera_add(location=(4.5, -11, 1.5), rotation=(math.radians(88), 0, math.radians(22))); s.camera = bpy.context.active_object
s.camera.data.lens = 50
s.render.engine = 'BLENDER_EEVEE'; s.view_settings.view_transform = 'Standard'
s.render.resolution_x, s.render.resolution_y = 800, 800
s.render.filepath = os.path.join(AQUI, 'previa_borrao.png'); bpy.ops.render.render(write_still=True)

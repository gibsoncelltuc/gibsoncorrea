# Blender: katana e pedestal, cada peça em separado e sem brilho embutido (a lição do reel "da foto para espada").
# O brilho, a aura e o corte são feitos depois no Roblox, com efeitos de partícula.
# Uso: blender -b -P fazer_armas.py
import bpy, bmesh, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))

def limpar():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)

def material(o, nome, cor, metal=0.0, rug=0.5):
    m = bpy.data.materials.get(nome) or bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = cor; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rug
    o.data.materials.append(m)

def juntar(nome):
    bpy.ops.object.select_all(action='SELECT')
    bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
    bpy.ops.object.join(); o = bpy.context.active_object; o.name = nome; return o

def exportar(nome):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=os.path.join(AQUI, nome + '.fbx'), use_selection=True, apply_scale_options='FBX_SCALE_ALL', mesh_smooth_type='FACE')
    bpy.ops.wm.obj_export(filepath=os.path.join(AQUI, nome + '.obj'), export_selected_objects=True)

# ---------- KATANA (lâmina curva para +Z, cabo para -Z) ----------
def katana():
    limpar()
    # lâmina: perfil em cunha extrudado ao longo de uma curva leve
    me = bpy.data.meshes.new('lamina'); bm = bmesh.new()
    n = 24; comp = 3.6
    anel = []
    for i in range(n + 1):
        t = i / n; z = t * comp
        curva = 0.18 * t * t  # leve curvatura para as costas
        larg = 0.2 * (1 - 0.3 * t) if i < n else 0.0
        esp = 0.035 * (1 - 0.5 * t)
        ponta = 1.0 if i < n - 2 else (n - i) / 2.0
        larg *= ponta
        vs = [bm.verts.new((curva + larg, 0, z)), bm.verts.new((curva, -esp, z)), bm.verts.new((curva - larg * 0.15, 0, z)), bm.verts.new((curva, esp, z))]
        anel.append(vs)
    for i in range(n):
        for k in range(4):
            a, b = anel[i][k], anel[i][(k + 1) % 4]; c, d = anel[i + 1][(k + 1) % 4], anel[i + 1][k]
            try: bm.faces.new((a, b, c, d))
            except ValueError: pass
    bm.faces.new(list(reversed(anel[0])))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('Lamina', me); bpy.context.collection.objects.link(o)
    material(o, 'aco', (0.82, 0.86, 0.92, 1), metal=1.0, rug=0.18)
    # guarda (tsuba)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.32, depth=0.08, location=(0, 0, -0.04))
    material(bpy.context.active_object, 'ouro', (0.85, 0.65, 0.2, 1), metal=1.0, rug=0.3)
    # cabo com amarração
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.085, depth=1.3, location=(0, 0, -0.73))
    bpy.ops.transform.resize(value=(1, 1.35, 1)); material(bpy.context.active_object, 'cabo', (0.08, 0.12, 0.35, 1))
    for i in range(7):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.025, major_segments=12, minor_segments=4, location=(0, 0, -0.18 - i * 0.18))
        bpy.ops.transform.resize(value=(1, 1.35, 1)); material(bpy.context.active_object, 'fita', (0.9, 0.92, 1, 1))
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.1, depth=0.1, location=(0, 0, -1.42))
    bpy.ops.transform.resize(value=(1, 1.35, 1)); material(bpy.context.active_object, 'ouro', (0.85, 0.65, 0.2, 1), metal=1.0, rug=0.3)
    return juntar('Katana')

# ---------- PEDESTAL (degraus, colunas e suporte da espada) ----------
def pedestal():
    limpar()
    pedra, azul, ouro = (0.78, 0.8, 0.86, 1), (0.15, 0.35, 0.85, 1), (0.85, 0.65, 0.2, 1)
    for i, (r, h) in enumerate(((2.2, 0.35), (1.8, 0.35), (1.4, 0.35))):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r, depth=h, location=(0, 0, h / 2 + i * h))
        material(bpy.context.active_object, 'pedra', pedra, rug=0.8)
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.05, major_segments=8, minor_segments=4, location=(0, 0, (i + 1) * h))
        material(bpy.context.active_object, 'azul', azul, metal=0.3, rug=0.4)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        x, y = math.cos(a) * 1.05, math.sin(a) * 1.05
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.13, depth=2.0, location=(x, y, 2.05))
        material(bpy.context.active_object, 'azul', azul, metal=0.3, rug=0.4)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.2, radius2=0, depth=0.45, location=(x, y, 3.28))
        material(bpy.context.active_object, 'ouro', ouro, metal=1, rug=0.3)
    # bloco central onde a espada fica cravada
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 1.35)); bpy.ops.transform.resize(value=(0.7, 0.7, 0.5))
    material(bpy.context.active_object, 'pedra', pedra, rug=0.8)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.06, major_segments=16, minor_segments=4, location=(0, 0, 1.62))
    material(bpy.context.active_object, 'ouro', ouro, metal=1, rug=0.3)
    return juntar('Pedestal')

katana(); exportar('Katana')
pedestal(); exportar('Pedestal')

# prévia em fundo branco liso, peça por peça (como o reel ensina) e a montagem final
limpar()
for nome, x in (('Katana', -3.5), ('Pedestal', 0.5)):
    bpy.ops.import_scene.fbx(filepath=os.path.join(AQUI, nome + '.fbx'))
    o = bpy.context.selected_objects[0]; o.location = (x, 0, 1.7 if nome == 'Katana' else 0)
bpy.ops.import_scene.fbx(filepath=os.path.join(AQUI, 'Pedestal.fbx')); bpy.context.selected_objects[0].location = (5, 0, 0)
bpy.ops.import_scene.fbx(filepath=os.path.join(AQUI, 'Katana.fbx')); k = bpy.context.selected_objects[0]
k.location = (5, 0, 3.4); k.rotation_euler = (0, math.radians(180), 0)  # cravada: ponta dentro do bloco
bpy.ops.object.camera_add(location=(0.7, -14, 3.2), rotation=(math.radians(85), 0, 0)); bpy.context.scene.camera = bpy.context.active_object
bpy.context.active_object.data.lens = 32
bpy.ops.object.light_add(type='SUN', location=(3, -5, 8), rotation=(math.radians(40), math.radians(20), 0)); bpy.context.active_object.data.energy = 4
w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
w.node_tree.nodes['Background'].inputs[1].default_value = 0.8
s = bpy.context.scene
s.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
s.view_settings.view_transform = 'Standard'
s.render.resolution_x, s.render.resolution_y = 1400, 700
s.render.filepath = os.path.join(AQUI, 'previa_armas.png'); bpy.ops.render.render(write_still=True)

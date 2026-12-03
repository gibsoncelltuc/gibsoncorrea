# Blender: gera as peças 3D da onda de energia (cabeça, anel de choque, cabeça de gelo) para importar no Roblox Studio.
# Uso: blender -b -P fazer_modelos.py
import bpy, math, os
AQUI = os.path.dirname(os.path.abspath(__file__))

def limpar():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def exportar(nome):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=os.path.join(AQUI, nome + '.fbx'), use_selection=True, apply_scale_options='FBX_SCALE_ALL', mesh_smooth_type='FACE')
    bpy.ops.wm.obj_export(filepath=os.path.join(AQUI, nome + '.obj'), export_selected_objects=True)

def juntar(nome):
    bpy.ops.object.select_all(action='SELECT')
    bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
    bpy.ops.object.join()
    bpy.context.active_object.name = nome

# 1) cabeça da onda: núcleo + labaredas finas abrindo para trás (o golpe viaja para +Z)
limpar()
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=24, ring_count=12, location=(0, 0, 0))
bpy.ops.transform.resize(value=(1, 1, 1.25))
for anel, (raio, abre, comp, grossura, n) in enumerate(((0.55, 18, 3.6, 0.22, 8), (0.85, 32, 2.6, 0.16, 10))):
    for i in range(n):
        a = i / n * 2 * math.pi + anel * 0.3
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=grossura, radius2=0.0, depth=comp, location=(0, 0, 0))
        o = bpy.context.active_object
        o.rotation_euler = (math.radians(180 - abre), 0, 0)
        bpy.ops.object.transform_apply(rotation=True)
        o.location = (0, 0, -comp / 2 * math.cos(math.radians(abre)) + 0.2)
        o.rotation_euler = (0, 0, a)
        o.location = (math.cos(a) * raio * 0.3, math.sin(a) * raio * 0.3, o.location.z)
juntar('CabecaOnda')
exportar('CabecaOnda')

# 2) anel de choque: toro fino
limpar()
bpy.ops.mesh.primitive_torus_add(major_radius=2.0, minor_radius=0.12, major_segments=48, minor_segments=8)
bpy.context.active_object.name = 'AnelChoque'
exportar('AnelChoque')

# 3) cabeça de gelo: cristais pontudos em leque
limpar()
for i in range(9):
    a = (i - 4) * 0.28
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.35 + 0.1 * (i % 2), radius2=0.0, depth=2.6 - abs(i - 4) * 0.25,
        location=(math.sin(a) * 0.8, math.cos(a) * 0.3, 0.6 - abs(i - 4) * 0.1), rotation=(math.radians(-8), a * 0.8, 0))
bpy.ops.mesh.primitive_ico_sphere_add(radius=0.7, subdivisions=1, location=(0, 0, -0.5))
juntar('CabecaGelo')
exportar('CabecaGelo')

# prévia: as três peças lado a lado com material que brilha
limpar()
for nome, x, cor in (('CabecaOnda', -4, (1, 0.85, 0.3, 1)), ('AnelChoque', 0, (0.5, 0.85, 1, 1)), ('CabecaGelo', 4, (0.7, 0.95, 1, 1))):
    bpy.ops.import_scene.fbx(filepath=os.path.join(AQUI, nome + '.fbx'))
    o = bpy.context.selected_objects[0]
    o.location = (x, 0, 0)
    if nome != 'AnelChoque':
        o.rotation_euler = (0, math.radians(90), 0)
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor
    if 'Emission Color' in b.inputs:
        b.inputs['Emission Color'].default_value = cor; b.inputs['Emission Strength'].default_value = 1.5
    o.data.materials.append(m)
bpy.ops.object.camera_add(location=(0, -20, 3), rotation=(math.radians(82), 0, 0)); bpy.context.scene.camera = bpy.context.active_object
bpy.ops.object.light_add(type='SUN', location=(3, -5, 8)); bpy.context.active_object.data.energy = 4
w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.05, 0.07, 0.12, 1)
s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
s.render.resolution_x, s.render.resolution_y = 1200, 500
s.render.filepath = os.path.join(AQUI, 'previa.png'); bpy.ops.render.render(write_still=True)

# Rifle de ferrolho (estilo 1900) modelado por codigo e renderizado de lado, fundo transparente -> dados/armas/rifle.png
import bpy, bmesh, math, sys
OUT = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(n, cor, rough=.5, metal=0., ruido=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if ruido:   # veio da madeira
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.4, 6, 6)
        w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 3; w.inputs['Distortion'].default_value = 1.5; w.wave_type = 'BANDS'
        cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*ruido[0], 1); cr.color_ramp.elements[1].color = (*ruido[1], 1)
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], w.inputs['Vector']); nt.links.new(w.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    return m
MAD = mat('madeira', (.12, .05, .018), .4, ruido=((.07, .028, .01), (.17, .07, .025)))
MET = mat('metal', (.08, .08, .09), .32, 1.); MET2 = mat('metal2', (.25, .25, .27), .28, 1.); COU = mat('couro', (.06, .03, .012), .7)
def perfil(nome, pts, esp, m, bev=.012):
    bm = bmesh.new(); vs = [bm.verts.new((x, 0, y)) for x, y in pts]; f = bm.faces.new(vs); f.normal_update()
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v, 'co', v.co + __import__('mathutils').Vector((0, esp, 0))) for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]
    for v in bm.verts: v.co.y -= esp / 2
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o)
    bv = o.modifiers.new('b', 'BEVEL'); bv.width = bev; bv.segments = 4; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o
def cil(nome, x0, x1, z, r, m, verts=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=x1 - x0, location=((x0 + x1) / 2, 0, z), rotation=(0, math.pi / 2, 0)); o = bpy.context.object; o.name = nome; o.data.materials.append(m)
    bpy.ops.object.shade_smooth(); return o
# coronha + guarda-mao (perfil de lado, unidades ~ metros; comprimento total ~1.25)
perfil('coronha', [(0, .03), (.02, .14), (.28, .1), (.38, .075), (.44, .055), (.52, .06), (.56, .035), (.95, .045), (1.0, .03), (1.0, -.005), (.55, -.01), (.47, -.03), (.36, -.03), (.28, .0), (.02, -.035)], .045, MAD)
cil('cano', .55, 1.27, .045, .011, MET)
cil('camara', .4, .62, .05, .022, MET2)
for x in (.72, .9): cil('braco', x, x + .025, .045, .03, MET2)
bpy.ops.mesh.primitive_cube_add(size=1, location=(1.245, 0, .062)); o = bpy.context.object; o.scale = (.012, .006, .02); o.data.materials.append(MET)   # alca de mira
bpy.ops.mesh.primitive_cube_add(size=1, location=(.66, 0, .066)); o = bpy.context.object; o.scale = (.03, .008, .015); o.data.materials.append(MET)
cil('ferrolho', .42, .47, .05, .03, MET2)   # bolinha do ferrolho
bpy.ops.mesh.primitive_cylinder_add(radius=.006, depth=.07, location=(.445, .03, .02), rotation=(math.radians(60), 0, 0)); bpy.context.object.data.materials.append(MET2)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.016, location=(.445, .05, -.01)); bpy.context.object.data.materials.append(MET2); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=.035, minor_radius=.006, location=(.47, 0, -.035), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(MET)   # guarda-mato
bpy.ops.mesh.primitive_cylinder_add(radius=.004, depth=.04, location=(.47, 0, -.03)); bpy.context.object.data.materials.append(MET)
# bandoleira de couro (curva) da coronha ao cano
cu = bpy.data.curves.new('band', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
for p, co in zip(sp.bezier_points, ((.2, -.02, -.02), (.55, -.03, -.14), (.85, -.02, -.005))): p.co = co; p.handle_left_type = p.handle_right_type = 'AUTO'
cu.bevel_depth = .008; cu.bevel_resolution = 2; ob = bpy.data.objects.new('band', cu); sc.collection.objects.link(ob); ob.data.materials.append(COU); ob.scale = (1, .3, 1)
# luz de estudio + camera de lado
bpy.ops.object.light_add(type='AREA', location=(.6, -1.5, 1.2)); l = bpy.context.object; l.data.energy = 140; l.data.size = 2; l.rotation_euler = (math.radians(50), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(.6, -.5, -1.)); l = bpy.context.object; l.data.energy = 30; l.data.size = 2; l.rotation_euler = (math.radians(150), 0, 0)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Strength'].default_value = .6
bpy.ops.object.camera_add(location=(.635, -3, .03), rotation=(math.pi / 2, 0, 0)); c = bpy.context.object; c.data.type = 'ORTHO'; c.data.ortho_scale = 1.32; sc.camera = c
sc.render.resolution_x = 1800; sc.render.resolution_y = 500; sc.render.film_transparent = True; sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = False
sc.view_settings.view_transform = 'Standard'; sc.render.filepath = OUT; bpy.ops.render.render(write_still=True)

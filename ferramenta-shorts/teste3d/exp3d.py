"""Exporta a cena montada no Blender para o player em codigo (Three.js).
Blender = so' modelagem/montagem. Sai: scene.glb (modelos, sem animacao) + tracks.bin/tracks.json
(curvas de animacao em chaves, avaliadas no navegador quadro a quadro) + meta.json (camera, luzes, mundo)."""
import bpy, json, os, struct, math


def run(out, NF, cam, tgt, extra=None):
    os.makedirs(out, exist_ok=True)
    dg = bpy.context.evaluated_depsgraph_get()
    # textos 3D viram malha (o glTF nao exporta curva de texto)
    for o in [o for o in bpy.data.objects if o.type == 'FONT']:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        n = bpy.data.objects.new(o.name + '_t', me)
        for c in o.users_collection: c.objects.link(n)
        n.parent = o.parent; n.matrix_parent_inverse = o.matrix_parent_inverse.copy(); n.rotation_mode = o.rotation_mode
        n.location = o.location; n.rotation_euler = o.rotation_euler; n.scale = o.scale
        for k in o.keys():
            if not k.startswith('_'): n[k] = o[k]
        if o.animation_data and o.animation_data.action: n.animation_data_create().action = o.animation_data.action
        for ch in list(o.children): ch.parent = n
        bpy.data.objects.remove(o)
    # contorno (casca invertida) e ondas do mar viram parametros: o player desenha
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        for m in list(o.modifiers):
            if m.type == 'SOLIDIFY' and m.name == 'ol': o.modifiers.remove(m)
            elif m.type == 'WAVE':
                o['wave'] = 1; o.modifiers.remove(m)
    # curvas
    curves = []; blob = bytearray()
    def grab(idb, kind, name):
        ad = getattr(idb, 'animation_data', None)
        if not ad or not ad.action: return
        for fc in ad.action.fcurves:
            kp = fc.keyframe_points; n = len(kp)
            if n == 0: continue
            co = [0.0] * (2 * n); kp.foreach_get('co', co); it = [0] * n; kp.foreach_get('interpolation', it)
            vals = co[1::2]
            if n > 1 and max(vals) - min(vals) < 1e-7 and kind != 'obj':
                pass
            off = len(blob); blob.extend(struct.pack('<%df' % (2 * n), *co)); blob.extend(bytes(it)); pad = (-len(blob)) % 4; blob.extend(b'\0' * pad)
            curves.append(dict(k=kind, n=name, p=fc.data_path, i=fc.array_index, o=off, c=n))
    for o in bpy.data.objects: grab(o, 'obj', o.name)
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.data.shape_keys: grab(o.data.shape_keys, 'shape', o.name)
        if o.type == 'LIGHT': grab(o.data, 'light', o.name)
        if o.type == 'CAMERA': grab(o.data, 'camdata', o.name)
    sc = bpy.context.scene
    if sc.node_tree: grab(sc.node_tree, 'comp', 'comp')
    open(os.path.join(out, 'tracks.bin'), 'wb').write(bytes(blob))
    # luzes, camera, mundo
    lights = []
    for o in bpy.data.objects:
        if o.type != 'LIGHT': continue
        mw = o.matrix_world
        d = mw.to_3x3() @ __import__('mathutils').Vector((0, 0, -1))
        lights.append(dict(name=o.name, type=o.data.type, color=list(o.data.color), energy=o.data.energy, pos=list(mw.translation), dir=list(d.normalized()),
                           parent=o.parent.name if o.parent else None))
    bg = sc.world.node_tree.nodes['Background'].inputs
    meta = dict(NF=NF, fps=sc.render.fps, cam=cam.name, tgt=tgt.name, sensor=cam.data.sensor_height, lens=cam.data.lens,
                lights=lights, world=list(bg[0].default_value)[:3], world_strength=bg[1].default_value, curves=curves)
    if extra: meta.update(extra)
    json.dump(meta, open(os.path.join(out, 'tracks.json'), 'w'))
    # glTF: so' modelos (sem animacao), eixos do Blender (Z para cima), nomes preservados
    for o in bpy.data.objects: o.select_set(False)
    # escala 0 no quadro atual estraga a matriz (rotacao some no glTF, filhos degeneram): exporta com 1 e guarda a original
    for o in [o for o in bpy.data.objects if o.parent is not None and o.parent.type == 'CAMERA']:
        mb = o.matrix_basis.copy(); o.parent = None; o.matrix_basis = mb   # presos a camera: o player cola de novo na camera
    for o in bpy.data.objects:   # animacao ja' copiada: o exportador nao reavalia nada (senao pega o quadro 0)
        if o.animation_data and o.animation_data.action: o.animation_data.action = None
    for o in bpy.data.objects:
        if any(abs(v) < 1e-6 for v in o.scale):
            o['s0'] = list(o.scale)
            if o.animation_data: o.animation_data.action = None   # curvas ja' foram copiadas acima
            o.scale = (1.0, 1.0, 1.0)
    bpy.ops.export_scene.gltf(filepath=os.path.join(out, 'scene.glb'), export_format='GLB', export_yup=False, export_apply=True,
                              export_animations=False, export_extras=True, export_cameras=False, export_lights=False,
                              export_morph=True, export_morph_normal=False, export_texcoords=False, export_normals=True,
                              export_materials='EXPORT')
    print('EXPORT_OK', len(curves), 'curvas', len(blob) // 1024, 'KB')

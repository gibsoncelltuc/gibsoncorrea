# Prévia em vídeo (Blender) dos efeitos novos, montada com as MESMAS peças, cores e tempos do código dos jogos.
# Não é gravação do Roblox: o jogo só roda no Roblox Studio. Uso: blender -b -P fazer_previa.py -- <cena>
import bpy, math, os, sys, random
AQUI = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(AQUI, '..', 'modelos3d')
CENA = sys.argv[sys.argv.index('--') + 1]
FPS = 24
random.seed(3)

def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(nome, cor, emis=0.0, metal=0.0, rug=0.5):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rug
    b.inputs['Emission Color'].default_value = (*cor, 1); b.inputs['Emission Strength'].default_value = emis
    return m

def caixa(nome, tam, pos, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos, rotation=rot)
    o = bpy.context.active_object; o.name = nome; o.scale = tam; o.data.materials.append(m); return o

def bola(nome, r, pos, m):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=pos, segments=20, ring_count=10)
    o = bpy.context.active_object; o.name = nome; o.data.materials.append(m)
    bpy.ops.object.shade_smooth(); return o

def cilindro(nome, r, h, pos, m, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=pos, rotation=rot)
    o = bpy.context.active_object; o.name = nome; o.data.materials.append(m); return o

def mundo(cor_cima, cor_baixo, forca=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], ramp.inputs['Fac'])
    ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[0].color = (*cor_baixo, 1)
    ramp.color_ramp.elements[1].position = 0.75; ramp.color_ramp.elements[1].color = (*cor_cima, 1)
    nt.links.new(ramp.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = forca

def sol(rot, energia, cor=(1, 0.85, 0.7)):
    bpy.ops.object.light_add(type='SUN', rotation=rot); l = bpy.context.active_object.data; l.energy = energia; l.color = cor; l.angle = 0.2

def camera(pos, alvo, lente=30):
    bpy.ops.object.camera_add(location=pos); c = bpy.context.active_object; c.data.lens = lente
    t = bpy.data.objects.new('alvo', None); bpy.context.collection.objects.link(t); t.location = alvo
    k = c.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
    bpy.context.scene.camera = c; return c, t

def chave(o, f, **props):
    for k, v in props.items():
        setattr(o, k, v); o.keyframe_insert(data_path=k, frame=f)

def boneco(pos, cor_camisa=(0.1, 0.45, 0.9), rot_z=0.0):
    pele, calca = mat('pele', (1, 0.8, 0.3)), mat('calca', (0.15, 0.2, 0.35))
    camisa = mat('camisa', cor_camisa)
    bpy.ops.object.empty_add(location=pos, rotation=(0, 0, rot_z)); raiz = bpy.context.active_object
    partes = [caixa('tronco', (2, 1, 2), (0, 0, 3), camisa), caixa('cabeca', (1.2, 1.2, 1.2), (0, 0, 4.6), pele),
              caixa('bracoE', (1, 1, 2), (-1.5, 0, 3), pele), caixa('bracoD', (1, 1, 2), (1.5, 0, 3), pele),
              caixa('pernaE', (1, 1, 2), (-0.5, 0, 1), calca), caixa('pernaD', (1, 1, 2), (0.5, 0, 1), calca)]
    for p in partes:
        p.parent = raiz
    return raiz, partes

def chao(cor, tam=200, z=0):
    return caixa('chao', (tam, tam, 1), (0, 0, z - 0.5), mat('chao', cor, rug=0.9))

def render(nome, quadros, res=(540, 960)):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'; s.eevee.use_bloom = True; s.eevee.bloom_intensity = 0.04; s.eevee.bloom_threshold = 0.9
    s.eevee.use_soft_shadows = True; s.eevee.taa_render_samples = 16
    s.view_settings.view_transform = 'Standard'
    s.render.resolution_x, s.render.resolution_y = res; s.render.fps = FPS
    s.frame_start, s.frame_end = 1, quadros
    s.render.image_settings.file_format = 'PNG'
    s.render.filepath = os.path.join(AQUI, 'quadros', nome, 'q_')
    bpy.ops.render.render(animation=True)

def importar(nome):
    bpy.ops.import_scene.fbx(filepath=os.path.join(MOD, nome + '.fbx'))
    return bpy.context.selected_objects[0]

# ---------------- A: construção mágica (lote + bicho) ----------------
def cena_construir():
    limpar(); bpy.context.scene.render.fps = FPS
    mundo((0.35, 0.3, 0.7), (1.0, 0.55, 0.45), 0.55); sol((math.radians(55), 0, math.radians(-40)), 4.5, (1, 0.8, 0.6))
    chao((0.2, 0.42, 0.12))
    ouro = mat('ouro', (1, 0.8, 0.3), emis=2.5)
    terra, madeira = mat('terra', (0.55, 0.42, 0.3), rug=0.95), mat('madeira', (0.47, 0.33, 0.22))
    pecas = [caixa('base', (16, 16, 0.4), (0, 0, 0.2), terra)]
    for (x, y, sx, sy) in ((8, 0, 0.3, 16), (-8, 0, 0.3, 16), (0, 8, 16, 0.3), (0, -8, 16, 0.3)):
        pecas.append(caixa('cerca', (sx, sy, 1), (x, y, 0.9), madeira))
    corpo_cor = mat('bicho', (0.95, 0.75, 0.45)); preto = mat('olho', (0.02, 0.02, 0.02))
    bichos = []
    for (bx, by) in ((-3, 1), (3, -2)):
        bichos += [bola('corpo', 1.3, (bx, by, 1.7), corpo_cor), bola('cab', 0.8, (bx, by - 1, 2.9), corpo_cor),
                   bola('olhoE', 0.17, (bx - 0.3, by - 1.7, 3.0), preto), bola('olhoD', 0.17, (bx + 0.3, by - 1.7, 3.0), preto)]
    # cada peça: cópia dourada voa do céu girando, encaixa (com leve passada) e a peça real aparece
    todas = sorted(pecas, key=lambda o: o.location.z) + bichos
    inicio = 2
    for i, o in enumerate(todas):
        f0 = inicio + (i * 3 if o not in bichos else 40 + (bichos.index(o) // 4) * 10 + (bichos.index(o) % 4) * 2)
        copia = o.copy(); copia.data = o.data.copy(); bpy.context.collection.objects.link(copia)
        copia.data.materials.clear(); copia.data.materials.append(ouro)
        fim = o.location.copy()
        chave(copia, 1, location=fim + __import__('mathutils').Vector((random.uniform(-6, 6), random.uniform(25, 35), 30)), rotation_euler=(random.uniform(0, 3), random.uniform(0, 3), 0))
        chave(copia, f0, location=fim + __import__('mathutils').Vector((random.uniform(-6, 6), random.uniform(25, 35), 30)), rotation_euler=(random.uniform(0, 3), random.uniform(0, 3), 0))
        chave(copia, f0 + 9, location=fim + __import__('mathutils').Vector((0, 0, -0.3)), rotation_euler=(0, 0, 0))
        chave(copia, f0 + 11, location=fim, rotation_euler=(0, 0, 0))
        chave(copia, f0 + 11, scale=o.scale.copy()); chave(copia, f0 + 18, scale=o.scale * 1.08)
        copia.hide_render = True; copia.keyframe_insert('hide_render', frame=1)
        copia.hide_render = False; copia.keyframe_insert('hide_render', frame=f0)
        copia.hide_render = True; copia.keyframe_insert('hide_render', frame=f0 + 18)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=1)
        o.hide_render = False; o.keyframe_insert('hide_render', frame=f0 + 11)
    c, t = camera((24, -30, 22), (0, 0, 2), 34)
    chave(c, 1, location=(26, -30, 24)); chave(c, 84, location=(14, -34, 17))
    render('a_construir', 84)

# ---------------- B: katana lendária e corte ----------------
def cena_katana():
    limpar()
    mundo((0.25, 0.5, 0.95), (0.7, 0.82, 1.0), 0.6); sol((math.radians(50), 0, math.radians(30)), 4.5, (1, 0.95, 0.88))
    chao((0.12, 0.3, 0.65))
    ped = importar('Pedestal'); ped.location = (-12, 10, 0); ped.scale = (2.2, 2.2, 2.2)
    k = importar('Katana'); k.location = (-12, 10, 6.2); k.scale = (2.2, 2.2, 2.2); k.rotation_euler = (0, math.radians(180), 0)
    azul = mat('azul', (0.35, 0.67, 1.0), emis=10)
    for i in range(14):  # aura: faíscas azuis subindo em volta da espada
        b = bola('fa', 0.12, (-12 + random.uniform(-1.5, 1.5), 10 + random.uniform(-1.5, 1.5), 4), azul)
        z0 = random.uniform(3, 6); off = random.randint(0, 40)
        chave(b, 1, location=(b.location.x, b.location.y, z0)); chave(b, 96, location=(b.location.x, b.location.y, z0 + 8 + off * 0.1))
    bpy.ops.object.light_add(type='POINT', location=(-12, 10, 7)); bpy.context.active_object.data.energy = 1500; bpy.context.active_object.data.color = (0.35, 0.67, 1)
    heroi, partes = boneco((0, -2, 0), (0.9, 0.2, 0.25))
    kh = importar('Katana'); kh.scale = (0.75, 0.75, 0.75); kh.parent = partes[3]; kh.location = (0, -0.6, -0.4); kh.rotation_euler = (math.radians(-90), 0, 0)
    braco = partes[3]
    chave(braco, 30, rotation_euler=(0, 0, 0)); chave(braco, 38, rotation_euler=(math.radians(-30), 0, math.radians(70)))
    chave(braco, 44, rotation_euler=(math.radians(-20), 0, math.radians(-80)))
    chave(heroi, 30, location=(0, -2, 0)); chave(heroi, 44, location=(0, -4, 0))
    # bonecos de treino que voam com o corte
    alvos = [boneco((x, -12, 0), (0.55, 0.55, 0.6))[0] for x in (-7, 0, 7)]
    for a in alvos:
        chave(a, 42, location=a.location.copy(), rotation_euler=(0, 0, 0))
        chave(a, 60, location=a.location + __import__('mathutils').Vector((a.location.x * 1.5, -12, 9)), rotation_euler=(math.radians(-120), random.uniform(-1, 1), 0))
        chave(a, 78, location=a.location + __import__('mathutils').Vector((a.location.x * 2, -18, 0)), rotation_euler=(math.radians(-200), 0, 0))
    # meia-lua do corte: 9 segmentos acendem em sequência e se esticam
    branco = mat('corteB', (1, 1, 1), emis=14)
    for i in range(9):
        a = math.radians(-70 + i * 17.5); r = 6
        s = caixa('corte', (0.25, 2.2, 0.5 + 0.7 * math.sin(math.pi * i / 8)), (math.sin(a) * r, -4 - math.cos(a) * r, 3), azul if i % 3 else branco, rot=(0, math.radians(12), -a))
        f = 40 + i // 2
        s.hide_render = True; s.keyframe_insert('hide_render', frame=1); s.hide_render = False; s.keyframe_insert('hide_render', frame=f)
        chave(s, f, scale=s.scale.copy()); chave(s, f + 7, scale=(0.05, 3.5, 0.1))
        s.hide_render = True; s.keyframe_insert('hide_render', frame=f + 8)
    c, t = camera((26, 4, 12), (-4, -2, 3), 24)
    chave(c, 1, location=(22, 12, 12)); chave(t, 1, location=(-10, 8, 5))
    chave(c, 30, location=(26, 2, 11)); chave(t, 30, location=(-3, -3, 3))
    chave(c, 96, location=(24, -6, 11)); chave(t, 96, location=(-1, -10, 4))
    render('b_katana', 96)

# ---------------- C: roleta, revelação lendária ----------------
def cena_roleta():
    limpar()
    mundo((0.1, 0.0, 0.02), (0.45, 0.04, 0.03), 0.5); sol((math.radians(40), 0, 0), 1.2, (1, 0.4, 0.3))
    chao((0.25, 0.04, 0.03))
    lua = bola('lua', 6, (30, 70, 34), mat('lua', (1, 0.85, 0.8), emis=3))
    heroi, _ = boneco((0, -6, 0), (0.15, 0.4, 0.9))
    fogo = mat('fogo', (1, 0.32, 0.1), emis=12); branco = mat('br', (1, 0.95, 0.85), emis=16)
    N = 30; caminho = []
    for f in range(1, 121):
        t = f / FPS; s = min(t / 3.2, 1)
        caminho.append((math.sin(t * 3) * 7 * s, 6 + math.cos(t * 3) * 7 * s, -6 + s * 30 + math.sin(t * 5) * 1.5))
    gomos = []
    for i in range(N):
        g = bola('gomo', 1.3 - i / N * 0.9, (0, 6, -20), branco if i % 4 == 0 else fogo); gomos.append(g)
    for f in range(1, 121, 2):
        for i, g in enumerate(gomos):
            idx = max(0, f - 1 - i * 2); p = caminho[idx] if f - 1 - i * 2 >= 0 else (0, 6, -10)
            g.location = p; g.keyframe_insert('location', frame=f)
    for g in gomos:
        chave(g, 80, scale=(1, 1, 1)); chave(g, 92, scale=(0.01, 0.01, 0.01))
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.06, location=(0, 6, 0.15)); anel = bpy.context.active_object; anel.data.materials.append(fogo)
    chave(anel, 1, scale=(0.5, 0.5, 1)); chave(anel, 80, scale=(16, 16, 1))
    anel.hide_render = True; anel.keyframe_insert('hide_render', frame=84)
    raio = cilindro('raio', 1, 140, (0, 6, 70), branco, v=32)
    raio.data.materials.clear(); raio.data.materials.append(mat('raioM', (1, 0.85, 0.7), emis=5))
    raio.hide_render = True; raio.keyframe_insert('hide_render', frame=1); raio.hide_render = False; raio.keyframe_insert('hide_render', frame=79)
    chave(raio, 79, scale=(0.05, 0.05, 1)); chave(raio, 86, scale=(1.8, 1.8, 1)); chave(raio, 150, scale=(1.5, 1.5, 1))
    bpy.ops.object.light_add(type='POINT', location=(0, 6, 8)); luz = bpy.context.active_object; luz.data.color = (1, 0.35, 0.1)
    chave(luz.data, 1, energy=2000); chave(luz.data, 80, energy=6000); chave(luz.data, 88, energy=9000); chave(luz.data, 110, energy=4000)
    # título gigante
    def letreiro(txt, z, tam, m, f0):
        bpy.ops.object.text_add(location=(0, -22, z), rotation=(math.radians(90), 0, 0)); o = bpy.context.active_object
        o.data.body = txt; o.data.align_x = 'CENTER'; o.data.size = tam; o.data.extrude = 0.08; o.data.materials.append(m)
        chave(o, f0, scale=(0.01, 0.01, 0.01)); chave(o, f0 + 6, scale=(1.25, 1.25, 1.25)); chave(o, f0 + 10, scale=(1, 1, 1))
        return o
    placa = caixa('placa', (17, 0.2, 5.6), (0, -21.6, 12.1), mat('placa', (0.06, 0.01, 0.01)))
    chave(placa, 87, scale=(0.01, 0.2, 0.01)); chave(placa, 91, scale=(17, 0.2, 5.6))
    letreiro('LENDÁRIO', 13.2, 1.7, mat('tit', (1, 0.45, 0.15), emis=4), 88); letreiro('SERPENTE DE FOGO', 10.8, 1.15, mat('sub', (1, 0.95, 0.85), emis=3), 92)
    c, t = camera((0, -40, 8), (0, 6, 8), 26)
    for f in range(1, 85, 6):
        a = f / FPS * 0.45
        c.location = (math.sin(a) * 34, 6 - math.cos(a) * 34 - 10, 6 + f / FPS * 2.2); c.keyframe_insert('location', frame=f)
        t.location = (0, 6, 6 + f / FPS * 1.8); t.keyframe_insert('location', frame=f)
    chave(c, 86, location=(0, -38, 11)); chave(t, 86, location=(0, 0, 11)); chave(c, 150, location=(0, -36, 11)); chave(t, 150, location=(0, 0, 11))
    render('c_roleta', 150)

# ---------------- D: mundos (portais no início e a ilha nova com baú) ----------------
def cena_mundos():
    limpar()
    mundo((0.3, 0.45, 0.9), (1.0, 0.7, 0.55), 0.6); sol((math.radians(50), 0, math.radians(-30)), 4.5, (1, 0.9, 0.75))
    chao((0.25, 0.45, 0.2), 120)
    cores = [(0.05, 0.6, 0.15), (0.2, 0.55, 1.0), (1.0, 0.25, 0.05)]
    marmore = mat('marm', (0.92, 0.92, 0.95), rug=0.4)
    for i, cor in enumerate(cores):
        x = (i - 1) * 9
        caixa('colE', (1, 1, 8), (x - 3, 15, 4), marmore); caixa('colD', (1, 1, 8), (x + 3, 15, 4), marmore); caixa('topo', (7, 1, 1), (x, 15, 8.5), marmore)
        caixa('veu', (5, 0.3, 7.5), (x, 15, 4.2), mat('veu%d' % i, cor, emis=1.2))
    h1, _ = boneco((0, 4, 0), (0.9, 0.2, 0.25), math.radians(180))
    chave(h1, 1, location=(0, 4, 0)); chave(h1, 30, location=(0, 15, 0))  # caminha para dentro do portal
    for ch in [h1] + list(h1.children):
        ch.hide_render = False; ch.keyframe_insert('hide_render', frame=1); ch.hide_render = True; ch.keyframe_insert('hide_render', frame=31)
    # ilha nova longe, com árvores do tema vulcão e baú
    X = 400
    caixa('ilha', (120, 120, 1), (X, 0, -0.45), mat('basalto', (0.22, 0.13, 0.11), rug=0.95))
    tronco, copa = mat('tronco', (0.12, 0.07, 0.05)), mat('copa', (0.9, 0.2, 0.04), emis=0.8)
    for _ in range(40):
        x, y = random.uniform(-55, 55), random.uniform(-55, 55)
        if (abs(x) < 10 and abs(y) < 14) or y > 4: continue
        h = random.uniform(5, 12)
        caixa('t', (1, 1, h), (X + x, y, h / 2), tronco); bola('c', random.uniform(2.5, 4.5), (X + x, y, h + 2), copa)
    bau = caixa('bau', (2, 1.5, 1.5), (X, -6, 0.75), mat('mad', (0.55, 0.35, 0.15)))
    tampa = caixa('tampa', (2.1, 1.6, 0.5), (X, -6, 1.75), mat('ouroB', (0.95, 0.72, 0.2), metal=1, rug=0.3))
    chave(tampa, 70, location=(X, -6, 1.75), rotation_euler=(0, 0, 0)); chave(tampa, 76, location=(X, -6.6, 2.4), rotation_euler=(math.radians(-60), 0, 0))
    moeda = mat('moeda', (1, 0.8, 0.2), emis=4)
    for k in range(12):
        m = cilindro('m', 0.35, 0.1, (X, -6, 1.5), moeda, rot=(math.radians(90), 0, 0), v=16)
        a = k / 12 * 6.28
        m.hide_render = True; m.keyframe_insert('hide_render', frame=1); m.hide_render = False; m.keyframe_insert('hide_render', frame=75)
        chave(m, 75, location=(X, -6, 1.5)); chave(m, 90, location=(X + math.cos(a) * 3, -6 + math.sin(a) * 3, 5 + k % 3))
    heroi2, _ = boneco((X, 2, 0), (0.9, 0.2, 0.25), math.radians(180))
    c, t = camera((0, -16, 7), (0, 15, 5), 28)
    chave(c, 1, location=(0, -14, 7)); chave(t, 1, location=(0, 15, 5))
    chave(c, 40, location=(0, 10, 4.5)); chave(t, 40, location=(0, 20, 4.5))
    # corte: depois do portal, a câmera já está na ilha nova
    c.location = (X + 14, 16, 9); c.keyframe_insert('location', frame=41); t.location = (X, -4, 2); t.keyframe_insert('location', frame=41)
    for o in (c, t):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if kp.co[0] in (40, 41): kp.interpolation = 'CONSTANT'
    chave(c, 96, location=(X + 8, 6, 5)); chave(t, 96, location=(X, -6, 1.5))
    render('d_mundos', 96)

{'construir': cena_construir, 'mundos': cena_mundos, 'katana': cena_katana, 'roleta': cena_roleta}[CENA]()

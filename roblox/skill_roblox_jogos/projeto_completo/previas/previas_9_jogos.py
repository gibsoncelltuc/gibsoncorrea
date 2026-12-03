# Prévias em vídeo (Blender) dos 9 jogos novos, um de cada gênero do top 10 do Roblox (dez/2026).
# Não é gravação do Roblox: o jogo só roda no Roblox Studio. Uso: blender -b -P previas_9_jogos.py -- <cena>
# Cenas: ninho, esteira, vila, mares, luz, mina, jardim, duelo, ladeira
import bpy, math, os, sys, random
from mathutils import Vector as V
AQUI = os.path.dirname(os.path.abspath(__file__))
# reaproveita as peças básicas (mat, caixa, bola, cilindro, mundo, sol, camera, chave, boneco, chao, render)
exec(open(os.path.join(AQUI, 'fazer_previa.py')).read().split('# ---------------- A:')[0])
R = math.radians
N = 192  # 8 s a 24 qps
def _render_8(nome, quadros):  # igual ao render() da fazer_previa.py, com 8 amostras (metade do tempo)
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'; s.eevee.use_bloom = True; s.eevee.bloom_intensity = 0.03; s.eevee.bloom_threshold = 1.0
    s.eevee.use_soft_shadows = True; s.eevee.taa_render_samples = 8
    s.view_settings.view_transform = 'Standard'
    s.render.resolution_x, s.render.resolution_y = 540, 960; s.render.fps = FPS
    s.frame_start, s.frame_end = int(os.environ.get('INICIO', 1)), quadros  # INICIO=140 refaz só do quadro 140 em diante
    s.render.image_settings.file_format = 'PNG'
    s.render.filepath = os.path.join(AQUI, 'quadros', nome, 'q_')
    teste = os.environ.get('SO_QUADROS')
    if teste:
        for f in map(int, teste.split(',')):
            s.frame_set(f); s.render.filepath = os.path.join(AQUI, 'quadros', nome, 'teste_%04d.png' % f)
            bpy.ops.render.render(write_still=True)
        return
    bpy.ops.render.render(animation=True)
def render(nome, quadros):
    sc = bpy.context.scene; sc.view_settings.exposure = EXPO.get(nome, -0.9)
    _render_8(nome, quadros)
EXPO = {'j5_luz': -0.5, 'j8_duelo': 0.2, 'j9_ladeira': -0.6, 'j3_vila': -0.5}

def cone(nome, r1, r2, h, pos, m, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=h, location=pos, rotation=rot)
    o = bpy.context.active_object; o.name = nome; o.data.materials.append(m); return o

def toro(nome, r1, r2, pos, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r1, minor_radius=r2, location=pos, rotation=rot)
    o = bpy.context.active_object; o.name = nome; o.data.materials.append(m); return o

def vazio(pos=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.object.empty_add(location=pos, rotation=rot); return bpy.context.active_object

def filho(pai, o, loc):
    o.parent = pai; o.location = loc; return o

def vis(o, liga=None, desliga=None):
    """Mostra o objeto (e os filhos) só entre os quadros liga e desliga."""
    for x in [o] + list(o.children_recursive):
        x.hide_render = liga is not None; x.keyframe_insert('hide_render', frame=1)
        if liga is not None:
            x.hide_render = False; x.keyframe_insert('hide_render', frame=liga)
        if desliga is not None:
            x.hide_render = True; x.keyframe_insert('hide_render', frame=desliga)

def pop(o, f, s=1.0):
    chave(o, 1, scale=(0.01,) * 3); chave(o, f, scale=(0.01,) * 3); chave(o, f + 5, scale=(s * 1.25,) * 3); chave(o, f + 9, scale=(s,) * 3)

def linear(o):
    for dono in (o, getattr(o, 'data', None)):
        ad = getattr(dono, 'animation_data', None)
        if ad and ad.action:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

def constante(dono):
    ad = dono.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

def passos(partes, f0, f1, amp=0.6, vel=0.55):
    """Balança braços e pernas do boneco (caminhada) entre f0 e f1."""
    for f in range(f0, f1 + 1, 2):
        a = math.sin(f * vel) * amp if f < f1 else 0
        for p, s in ((partes[4], 1), (partes[5], -1), (partes[2], -1), (partes[3], 1)):
            p.rotation_euler = (a * s, 0, 0); p.keyframe_insert('rotation_euler', frame=f)

def emis_chave(m, f, v):
    e = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; e.default_value = v; e.keyframe_insert('default_value', frame=f)

def luz_ponto(pos, cor, energia, raio=0.5):
    bpy.ops.object.light_add(type='POINT', location=pos); l = bpy.context.active_object
    l.data.color = cor; l.data.energy = energia; l.data.shadow_soft_size = raio; return l

def explosao(centro, cor, f, n=16, alcance=6, r=0.35, sobe=3):
    m = mat('expl', cor, emis=8)
    for k in range(n):
        a = k / n * 6.28 + random.uniform(-0.2, 0.2); el = random.uniform(-0.3, 1)
        b = bola('fx', r, centro, m); vis(b, f, f + 16)
        destino = V(centro) + V((math.cos(a) * alcance, math.sin(a) * alcance, sobe + el * alcance * 0.5))
        chave(b, f, location=V(centro), scale=(1, 1, 1)); chave(b, f + 15, location=destino, scale=(0.05, 0.05, 0.05))

def olhos(pai, x, y, z, r=0.32):
    branco, preto = mat('olhoB', (1, 1, 1)), mat('pupila', (0.02, 0.02, 0.03))
    for s in (-1, 1):
        filho(pai, bola('olho', r, (0, 0, 0), branco), (s * x, y, z))
        filho(pai, bola('pup', r * 0.55, (0, 0, 0), preto), (s * x, y - r * 0.7, z))

# ================= 1. NINHO DAS NUVENS (pets e família, como Adopt Me!) =================
def nuvem(pos, s, m):
    r0 = vazio(pos)
    for (x, y, z, rr) in ((0, 0, 0, 1.6), (1.5, 0, -0.3, 1.1), (-1.5, 0, -0.3, 1.2), (0.6, 0.3, 0.8, 1.1), (-0.7, -0.2, 0.6, 1.0)):
        filho(r0, bola('nv', rr * s, (0, 0, 0), m), (x * s, y * s, z * s))
    return r0

def cena_ninho():
    limpar(); random.seed(1)
    mundo((0.4, 0.65, 1.0), (1.0, 0.8, 0.88), 0.9); sol((R(50), 0, R(-35)), 4, (1, 0.95, 0.85))
    cilindro('ilha', 16, 2, (0, 0, -1), mat('grama', (0.3, 0.75, 0.3)), v=48)
    cone('base', 16, 2, 16, (0, 0, -10), mat('rocha', (0.5, 0.36, 0.26), rug=0.95), rot=(R(180), 0, 0), v=48)
    bn = mat('nuvem', (1, 1, 1), emis=0.15)
    for i in range(10):
        a = i / 10 * 6.28; d = random.uniform(26, 40)
        n = nuvem((math.cos(a) * d, math.sin(a) * d, random.uniform(-8, 5)), random.uniform(1.5, 3), bn)
        chave(n, 1, location=n.location.copy()); chave(n, N, location=n.location + V((5, 0, 0))); linear(n)
    caixa('casa', (7, 6, 5), (-9, 7, 2.5), mat('rosa', (1, 0.7, 0.78)))
    cone('telhado', 5.6, 0, 3, (-9, 7, 6.5), mat('telha', (0.55, 0.35, 0.9)), rot=(0, 0, R(45)), v=4)
    caixa('porta', (1.6, 0.2, 2.8), (-9, 3.95, 1.4), mat('portaM', (0.95, 0.85, 0.5)))
    for (x, y) in ((9, 8), (11, -4), (-12, -6)):
        cilindro('tr', 0.5, 4, (x, y, 2), mat('tronco', (0.45, 0.3, 0.2)), v=10); bola('copa', 2.2, (x, y, 5), mat('copaV', (0.25, 0.65, 0.3)))
    toro('ninho', 2, 0.5, (0, 0, 0.4), mat('palha', (0.85, 0.65, 0.3)))
    ovo = bola('ovo', 1.4, (0, 0, 1.9), mat('ovoM', (0.6, 0.85, 1.0), emis=0.3)); ovo.scale = (1, 1, 1.3)
    rosa = mat('pinta', (1, 0.55, 0.8))
    for k in range(9):
        a = k / 9 * 6.28; zz = random.uniform(-0.9, 0.9); c = math.cos(math.asin(zz / 1.4))
        filho(ovo, bola('pinta', 0.24, (0, 0, 0), rosa), (math.cos(a) * 1.33 * c, math.sin(a) * 1.33 * c, zz))
    for f in range(8, 86, 2):  # o ovo balança cada vez mais
        amp = 0.04 + 0.3 * (f - 8) / 78
        ovo.rotation_euler = (math.sin(f * 1.1) * amp * 0.5, math.sin(f * 0.9) * amp, 0); ovo.keyframe_insert('rotation_euler', frame=f)
    vis(ovo, None, 86)
    lz = luz_ponto((0, -1.5, 3.5), (1, 0.85, 1), 0)
    chave(lz.data, 1, energy=0); chave(lz.data, 84, energy=3000); chave(lz.data, 87, energy=12000); chave(lz.data, 102, energy=900); chave(lz.data, N, energy=400)
    for k in range(10):  # cascas voando
        a = k / 10 * 6.28
        c_ = caixa('casca', (0.7, 0.7, 0.15), (0, 0, 1.9), ovo.data.materials[0]); vis(c_, 86)
        chave(c_, 86, location=(0, 0, 1.9), rotation_euler=(0, 0, 0))
        chave(c_, 98, location=(math.cos(a) * 4, math.sin(a) * 4, 4.5), rotation_euler=(3, 1, 2))
        chave(c_, 112, location=(math.cos(a) * 6, math.sin(a) * 6, 0.1), rotation_euler=(6.28, 0, 3))
    arco = [(1, 0.2, 0.2), (1, 0.6, 0.1), (1, 0.95, 0.2), (0.3, 0.9, 0.3), (0.3, 0.6, 1), (0.6, 0.35, 1)]
    for k in range(18):  # brilhos de arco-íris
        b = bola('brilho', 0.22, (0, 0, 2), mat('br%d' % k, arco[k % 6], emis=6)); vis(b, 86, 120)
        a = k / 18 * 6.28
        chave(b, 86, location=(0, 0, 2)); chave(b, 118, location=(math.cos(a) * 9, math.sin(a) * 9, 3 + (k % 4) * 2), scale=(0.1, 0.1, 0.1))
    # o Nuvlin: bichinho de nuvem com cauda de arco-íris
    pet = vazio((0, 0, 1.8)); pb = mat('petB', (1, 1, 1), emis=0.35); boch = mat('boch', (1, 0.5, 0.65))
    for (x, y, z, rr, m) in ((0, 0, 0, 1.5, pb), (1.3, 0.2, -0.3, 1.0, pb), (-1.3, 0.2, -0.3, 1.0, pb), (0, 0.2, 1.1, 1.0, pb),
                             (0.95, -1.12, -0.15, 0.25, boch), (-0.95, -1.12, -0.15, 0.25, boch)):
        filho(pet, bola('p', rr, (0, 0, 0), m), (x, y, z))
    olhos(pet, 0.5, -1.25, 0.35, 0.3)
    for k, cr in enumerate(arco):
        t = k / 5
        filho(pet, bola('rabo', 0.45, (0, 0, 0), mat('arco%d' % k, cr, emis=2)), (0, 1.3 + 1.8 * t, -0.2 + 2.0 * math.sin(t * math.pi * 0.9)))
    pop(pet, 86, 1.0)
    for f in range(97, 141, 3):
        pet.location = (0, 0, 1.8 + abs(math.sin((f - 97) * 0.22)) * 1.6); pet.keyframe_insert('location', frame=f)
    chave(pet, 140, scale=(1, 1, 1)); chave(pet, 156, scale=(1.9, 1.9, 1.9)); chave(pet, 160, location=(0, 0, 2.6))
    heroi, partes = boneco((-5, -3, 0), (0.95, 0.4, 0.6), R(-40))
    chave(heroi, 160, location=(-5, -3, 0)); chave(heroi, 164, location=(-2.5, -1.5, 8)); chave(heroi, 168, location=(0, 0.3, 2.6 + 2.2))
    for f in range(168, N + 1, 4):
        u = (f - 168) / (N - 168)
        p = V((u * 3, -u * 7, 2.6 + u * 10))
        pet.location = p; pet.keyframe_insert('location', frame=f)
        heroi.location = p + V((0, 0.3, 2.2)); heroi.keyframe_insert('location', frame=f)
    c, t = camera((14, -20, 10), (0, 0, 2.5), 30)
    chave(c, 1, location=(14, -20, 10)); chave(c, 80, location=(6, -15, 6)); chave(c, 100, location=(5, -13, 5.5))
    chave(t, 1, location=(0, 0, 2.5)); chave(t, 100, location=(0, 0, 2.6)); chave(t, 150, location=(0, 0, 3.5))
    chave(c, 150, location=(11, -21, 9)); chave(c, N, location=(9, -26, 15)); chave(t, N, location=(2, -6, 10))
    render('j1_ninho', N)

# ================= 2. ESTEIRA DOS ESQUISITOS (roubar, como Steal a Brainrot / Steal An Egg) =================
def esquisito(tipo):
    r0 = vazio(); perna = mat('perninha', (0.1, 0.1, 0.12))
    if tipo == 0:
        filho(r0, caixa('torrada', (2.2, 1.2, 2.4), (0, 0, 0), mat('pao', (0.88, 0.62, 0.32))), (0, 0, 2.0)); fr, oz = 0.6, 2.4
    elif tipo == 1:
        b = filho(r0, bola('abacaxi', 1.1, (0, 0, 0), mat('abac', (1, 0.8, 0.15))), (0, 0, 2.0)); b.scale = (1, 1, 1.3)
        for k in range(3):
            filho(r0, cone('folha', 0.35, 0, 1.6, (0, 0, 0), mat('folhaV', (0.2, 0.7, 0.2)), rot=(R(-20 + k * 20), 0, 0), v=8), (0, (k - 1) * 0.3, 3.9))
        filho(r0, caixa('oculos', (1.7, 0.15, 0.45), (0, 0, 0), mat('oculosM', (0.02, 0.02, 0.02))), (0, -1.12, 2.45)); fr, oz = 1.0, None
    elif tipo == 2:
        filho(r0, cone('casquinha', 0.2, 1.0, 2.0, (0, 0, 0), mat('casq', (0.85, 0.6, 0.3))), (0, 0, 1.6))
        filho(r0, bola('bolaS', 1.1, (0, 0, 0), mat('morango', (1, 0.55, 0.7))), (0, 0, 3.1)); fr, oz = 1.0, 3.2
    elif tipo == 3:
        filho(r0, cilindro('meia', 0.8, 2.8, (0, 0, 0), mat('meiaB', (0.95, 0.95, 0.95))), (0, 0, 2.2))
        for z in (1.4, 2.6):
            filho(r0, cilindro('listra', 0.82, 0.35, (0, 0, 0), mat('listraV', (0.9, 0.15, 0.15))), (0, 0, z))
        fr, oz = 0.8, 3.0
    else:
        filho(r0, caixa('gelatina', (2.2, 2.2, 2.2), (0, 0, 0), mat('gel', (0.2, 0.95, 0.4), emis=0.8, rug=0.1)), (0, 0, 1.9)); fr, oz = 1.1, 2.3
    if oz: olhos(r0, 0.45, -fr, oz, 0.38)
    for s in (-1, 1):
        filho(r0, cilindro('perna', 0.14, 0.9, (0, 0, 0), perna, v=8), (s * 0.5, 0, 0.45))
    return r0

def cena_esteira():
    limpar(); random.seed(2)
    mundo((0.35, 0.6, 1.0), (0.85, 0.92, 1.0), 0.8); sol((R(55), 0, R(-25)), 4.5, (1, 0.95, 0.85))
    chao((0.35, 0.62, 0.3), 700)
    caixa('esteira', (300, 6, 0.6), (0, 0, 0.3), mat('tapete', (0.7, 0.08, 0.1)))
    for x in (-150, 150):
        pass
    amarelo = mat('ripa', (1, 0.8, 0.1))
    v = 40 / N
    for i in range(60):
        r_ = caixa('ripa', (0.4, 6.05, 0.62), (-120 + i * 4, 0, 0.31), amarelo)
        chave(r_, 1, location=(-120 + i * 4, 0, 0.31)); chave(r_, N, location=(-120 + i * 4 + 40, 0, 0.31)); linear(r_)
    # nossa base (azul) e a base do rival (verde)
    for (x, cor) in ((0, (0.2, 0.45, 1.0)), (34, (0.25, 0.85, 0.35))):
        caixa('base', (14, 12, 0.3), (x, -16, 0.15), mat('baseM', cor))
        for sx in (-7, 7):
            caixa('muro', (0.6, 12, 2), (x + sx, -16, 1), mat('muroM', (0.85, 0.85, 0.9)))
        caixa('fundo', (14, 0.6, 2), (x, -22, 1), mat('muroM2', (0.85, 0.85, 0.9)))
        cilindro('pedestal', 1.4, 1.5, (x, -17, 0.75), mat('ped', (1, 0.8, 0.25), metal=0.6, rug=0.3))
    # esquisitos na esteira (o abacaxi de óculos é o que vamos comprar)
    def x_esteira(f, x1):
        return x1 + v * (f - 1)
    alvo = None
    for k, tipo in enumerate((0, 2, 1, 3, 4, 0, 2)):
        e = esquisito(tipo); x1 = -6.9 + (k - 2) * 12
        if tipo == 1 and k == 2:
            alvo = e; continue
        chave(e, 1, location=(x_esteira(1, x1), 0, 0.6)); chave(e, N, location=(x_esteira(N, x1), 0, 0.6)); linear(e)
    e = alvo
    chave(e, 1, location=(-6.9, 0, 0.6)); chave(e, 34, location=(0, 0, 0.6))
    chave(e, 37, location=(0, -2, 3)); chave(e, 40, location=(0, -4, 0))
    chave(e, 70, location=(0, -17, 1.5)); chave(e, 118, location=(0, -17, 1.5))
    chave(e, 124, location=(1.5, -15.5, 5.6)); chave(e, 165, location=(30, -5, 5.6))
    chave(e, 172, location=(29, -5.5, 5.6)); chave(e, N, location=(23, -9, 5.6))  # o herói pega de volta
    linear(e)
    for j in range(7):  # moedas saindo do esquisito no pedestal
        f0 = 74 + j * 6; m = cilindro('moeda', 0.5, 0.12, (0, -17, 4.5), mat('moedaM', (1, 0.8, 0.2), emis=3), rot=(R(90), 0, 0), v=16)
        vis(m, f0, f0 + 12); chave(m, f0, location=(0, -17, 4.5)); chave(m, f0 + 11, location=(random.uniform(-2, 2), -17, 8))
    heroi, ph = boneco((3, -13, 0), (0.2, 0.45, 1.0), R(180))
    chave(heroi, 1, location=(3, -13, 0)); chave(heroi, 30, location=(0, -5, 0))
    chave(heroi, 34, location=(0, -5, 0), rotation_euler=(0, 0, R(180))); chave(heroi, 40, rotation_euler=(0, 0, 0))
    chave(heroi, 68, location=(-3, -12, 0)); chave(heroi, 80, location=(-3, -12, 0), rotation_euler=(0, 0, 0))
    chave(heroi, 84, rotation_euler=(0, 0, R(160))); chave(heroi, 110, location=(-9, -5, 0))
    chave(heroi, 122, location=(-9, -5, 0), rotation_euler=(0, 0, R(160))); chave(heroi, 126, rotation_euler=(0, 0, R(-70)))
    chave(heroi, 168, location=(28.5, -5.5, 0)); chave(heroi, 172, location=(28.5, -5.5, 0), rotation_euler=(0, 0, R(-70)))
    chave(heroi, 176, rotation_euler=(0, 0, R(120))); chave(heroi, N, location=(23, -9, 0))
    for b in (ph[2], ph[3]):  # braços para cima segurando o abacaxi recuperado
        chave(b, 170, rotation_euler=(0, 0, 0)); chave(b, 173, rotation_euler=(R(180), 0, 0)); chave(b, N, rotation_euler=(R(180), 0, 0))
    passos(ph, 1, 30); passos(ph, 40, 68); passos(ph, 84, 110); passos(ph, 126, 168, 0.9, 0.8)
    rival, pr = boneco((34, -6, 0), (0.25, 0.85, 0.35), R(110))
    chave(rival, 1, location=(40, -6, 0)); chave(rival, 90, location=(40, -6, 0)); chave(rival, 118, location=(1.5, -14, 0))
    chave(rival, 122, rotation_euler=(0, 0, R(110))); chave(rival, 126, rotation_euler=(0, 0, R(-80))); chave(rival, 165, location=(30, -5, 0))
    chave(rival, 170, location=(30.5, -5, 0), rotation_euler=(0, 0, R(-80))); chave(rival, 174, location=(32, -4.5, 0.6), rotation_euler=(R(-90), 0, R(-80)))  # derrubado
    passos(pr, 90, 118, 0.7, 0.7); passos(pr, 126, 165, 0.9, 0.8)
    for b in (pr[2], pr[3]):  # braços para cima segurando o roubo
        chave(b, 120, rotation_euler=(0, 0, 0)); chave(b, 124, rotation_euler=(R(180), 0, 0)); chave(b, 168, rotation_euler=(R(180), 0, 0)); chave(b, 172, rotation_euler=(0, 0, 0))
    c, t = camera((14, -36, 15), (1, -8, 1.5), 30)
    chave(c, 1, location=(13, -36, 16)); chave(t, 1, location=(0, -8, 1.5)); chave(c, 120, location=(14, -35, 15)); chave(t, 120, location=(4, -9, 2))
    chave(c, 168, location=(24, -27, 17)); chave(t, 168, location=(28, -5, 1.5)); chave(c, N, location=(23, -26, 16)); chave(t, N, location=(27, -6, 1.5))
    render('j2_esteira', N)

# ================= 3. VILA MARÉ (cidade para viver papéis, como Brookhaven) =================
def casa(x, y, cor, teto):
    caixa('casa', (8, 7, 5), (x, y, 2.5), mat('parede', cor))
    cone('telhado', 6, 0, 3.4, (x, y, 6.7), mat('telhaM', teto), rot=(0, 0, R(45)), v=4)
    caixa('porta', (1.6, 0.2, 3), (x, y + 3.55, 1.5), mat('portaC', (0.45, 0.28, 0.18)))
    luz = mat('janela', (1, 0.8, 0.45), emis=3)
    for s in (-1, 1):
        caixa('janela', (1.6, 0.2, 1.4), (x + s * 2.6, y + 3.55, 2.9), luz)

def palmeira(x, y, h=8):
    cilindro('tronco', 0.4, h, (x, y, h / 2), mat('troncoP', (0.55, 0.4, 0.25)), rot=(R(8), 0, 0), v=10)
    for k in range(6):
        a = k / 6 * 6.28
        f = bola('folha', 2.2, (x + math.cos(a) * 1.8, y + math.sin(a) * 1.8 + 0.6, h - 0.2), mat('folhaP', (0.15, 0.6, 0.25)))
        f.scale = (1, 0.45, 0.18); f.rotation_euler = (0, R(-20), a)

def carro(cor):
    r0 = vazio()
    filho(r0, caixa('lataria', (3.2, 6.4, 1.4), (0, 0, 0), mat('lat', cor, metal=0.4, rug=0.3)), (0, 0, 1.2))
    filho(r0, caixa('cabine', (2.9, 3.2, 1.2), (0, 0, 0), mat('vidro', (0.1, 0.15, 0.25), rug=0.1)), (0, -0.4, 2.4))
    for sx in (-1, 1):
        for sy in (-1, 1):
            filho(r0, cilindro('roda', 0.7, 0.5, (0, 0, 0), mat('pneu', (0.03, 0.03, 0.03)), rot=(0, R(90), 0), v=16), (sx * 1.65, sy * 2.1, 0.7))
        filho(r0, caixa('farol', (0.7, 0.1, 0.4), (0, 0, 0), mat('farolM', (1, 0.95, 0.7), emis=6)), (sx * 1.1, 3.22, 1.3))
    return r0

def cena_vila():
    limpar(); random.seed(3)
    mundo((0.35, 0.3, 0.65), (1.0, 0.55, 0.35), 0.8); sol((R(-72), 0, R(10)), 3.2, (1, 0.7, 0.45))
    caixa('chaoV', (400, 220, 1), (0, -94, -0.5), mat('chaoVM', (0.4, 0.65, 0.3), rug=0.9))
    caixa('areia', (400, 26, 1), (0, 29, -0.35), mat('areiaM', (0.95, 0.85, 0.6)))
    caixa('mar', (800, 600, 1), (0, 342, -0.6), mat('marM', (0.08, 0.42, 0.7), rug=0.08))
    bola('sol', 40, (0, 700, 30), mat('solM', (1, 0.55, 0.2), emis=6))
    caixa('rua', (400, 7, 0.1), (0, 10, 0.05), mat('asfalto', (0.12, 0.12, 0.13)))
    faixa = mat('faixa', (1, 0.85, 0.2))
    for i in range(-40, 40):
        caixa('faixa', (2.5, 0.25, 0.12), (i * 5, 10, 0.07), faixa)
    caixa('calcada', (400, 3, 0.3), (0, 5, 0.15), mat('calc', (0.8, 0.8, 0.78)))
    cores = [((1, 0.75, 0.6), (0.8, 0.3, 0.2)), ((0.6, 0.85, 1), (0.2, 0.3, 0.6)), ((1, 0.95, 0.6), (0.7, 0.4, 0.2)),
             ((0.8, 1, 0.7), (0.3, 0.5, 0.3)), ((1, 0.7, 0.85), (0.6, 0.2, 0.4))]
    for k, x in enumerate(range(-70, 85, 14)):
        casa(x, -1, *cores[k % 5])
        bola('arbusto', 1.2, (x + 5.5, 2.2, 0.8), mat('arb', (0.2, 0.55, 0.25)))
    for x in range(-80, 90, 16):
        palmeira(x + 4, 19 + (x % 3), 7 + (x % 4))
    # farol da praia
    for k in range(6):
        cilindro('farol', 2.2 - k * 0.15, 2.4, (40, 32, 1.2 + k * 2.4), mat('farolC%d' % k, (0.95, 0.95, 0.95) if k % 2 else (0.85, 0.15, 0.15)))
    cilindro('topo', 1.4, 1.6, (40, 32, 15.4), mat('lanterna', (1, 0.9, 0.5), emis=8))
    luz_ponto((40, 32, 15.4), (1, 0.85, 0.5), 4000, 1)
    car = carro((0.9, 0.15, 0.2)); car.rotation_euler = (0, 0, R(-90))
    def cx(f): return -90 + f * 0.8
    chave(car, 1, location=(cx(1), 8.5, 0)); chave(car, N, location=(cx(N), 8.5, 0)); linear(car)
    car2 = carro((0.2, 0.5, 0.95)); car2.rotation_euler = (0, 0, R(-90))  # mesmo sentido, à frente: nunca cruza a câmera
    chave(car2, 1, location=(-60, 11.8, 0)); chave(car2, N, location=(-60 + 0.7 * N, 11.8, 0)); linear(car2)
    for k, (x0, cor) in enumerate(((-30, (0.95, 0.6, 0.1)), (-6, (0.5, 0.3, 0.9)), (18, (0.2, 0.75, 0.55)))):
        h, p = boneco((x0, 4.8, 0), cor, R(-90) if k != 1 else R(90))
        d = 0.08 if k != 1 else -0.08
        chave(h, 1, location=(x0, 4.8, 0.3)); chave(h, N, location=(x0 + d * N, 4.8, 0.3)); linear(h); passos(p, 1, N, 0.5, 0.5)
    c, t = camera((0, 90, 30), (0, 0, 3), 26)
    chave(c, 1, location=(-6, 70, 22)); chave(c, 80, location=(10, 34, 11)); chave(t, 1, location=(0, 0, 3)); chave(t, 80, location=(4, 4, 3))
    for f in range(81, N + 1, 6):
        chave(c, f, location=(cx(f) - 13, 15.5, 5.5)); chave(t, f, location=(cx(f) + 2, 5, 2.5))  # entre a rua e as palmeiras: nada na frente
    for o in (c, t):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if kp.co[0] == 80: kp.interpolation = 'CONSTANT'
    render('j3_vila', N)

# ================= 4. MARES DE ÂMBAR (aventura de piratas com poderes, como Blox Fruits) =================
def ilha(x, y, r):
    cilindro('praia', r, 1, (x, y, 0.2), mat('areiaI', (0.95, 0.85, 0.55)), v=32)
    cilindro('mato', r * 0.72, 3, (x, y, 1.2), mat('matoI', (0.25, 0.65, 0.3)), v=32)
    for k in range(3):
        a = k * 2.1; palmeira(x + math.cos(a) * r * 0.4, y + math.sin(a) * r * 0.4, 6 + k)

def cena_mares():
    limpar(); random.seed(4)
    mundo((0.25, 0.5, 0.95), (0.85, 0.92, 1.0), 0.8); sol((R(50), 0, R(-30)), 4.5, (1, 0.93, 0.8))
    caixa('mar', (900, 900, 1), (0, 0, -0.5), mat('marA', (0.04, 0.32, 0.52), rug=0.08))
    ilha(-30, 20, 12); ilha(34, 46, 9); ilha(-60, 80, 16)
    navio = vazio((0, -40, 0)); madeira, clara = mat('casco', (0.4, 0.24, 0.12)), mat('deck', (0.72, 0.55, 0.35))
    filho(navio, caixa('casco', (5, 14, 2.4), (0, 0, 0), madeira), (0, 0, 1.2))
    filho(navio, cone('proa', 3.6, 0, 4, (0, 0, 0), madeira, rot=(R(-90), 0, R(45)), v=4), (0, 8.9, 1.4))
    filho(navio, caixa('deck', (4.6, 13.6, 0.3), (0, 0, 0), clara), (0, 0, 2.5))
    filho(navio, cilindro('mastro', 0.3, 15, (0, 0, 0), madeira, v=10), (0, 1, 9.5))
    vela = mat('vela', (0.97, 0.95, 0.88))
    filho(navio, caixa('vela1', (8, 0.25, 5), (0, 0, 0), vela), (0, 1.3, 9))
    filho(navio, caixa('vela2', (6, 0.25, 3.5), (0, 0, 0), vela), (0, 1.3, 14))
    filho(navio, caixa('bandeira', (0.1, 2, 1.2), (0, 0, 0), mat('band', (0.9, 0.15, 0.1))), (0, 2, 17.3))
    for f in range(1, N + 1, 4):
        y = -40 + 34 * min(1, f / 80) ** 0.7
        navio.location = (0, y, math.sin(f * 0.15) * 0.25); navio.rotation_euler = (math.sin(f * 0.12) * 0.03, math.sin(f * 0.1) * 0.04, 0)
        navio.keyframe_insert('location', frame=f); navio.keyframe_insert('rotation_euler', frame=f)
    heroi, ph = boneco((0, 0, 0), (0.95, 0.75, 0.15))
    heroi.parent = navio; heroi.location = (0, -3, 2.65)
    fruta = bola('fruta', 0.6, (0, 0, 0), mat('ambar', (1, 0.5, 0.05), emis=4)); filho(heroi, fruta, (1.5, -1.0, 2.2))
    filho(fruta, cone('folhaF', 0.25, 0, 0.6, (0, 0, 0), mat('folhaF', (0.2, 0.7, 0.2)), v=8), (0, 0, 0.75))
    pop(fruta, 56, 1.0)
    chave(fruta, 74, location=(1.5, -1.0, 2.2)); chave(fruta, 84, location=(0.2, -0.9, 4.5)); chave(fruta, 86, scale=(1, 1, 1)); chave(fruta, 88, scale=(0.01,) * 3)
    chave(ph[3], 70, rotation_euler=(0, 0, 0)); chave(ph[3], 80, rotation_euler=(R(-130), 0, 0)); chave(ph[3], 90, rotation_euler=(0, 0, 0))
    chave(ph[2], 130, rotation_euler=(0, 0, 0)); chave(ph[3], 130, rotation_euler=(0, 0, 0))
    chave(ph[2], 138, rotation_euler=(R(-90), 0, 0)); chave(ph[3], 138, rotation_euler=(R(-90), 0, 0))
    lz = luz_ponto((0, -9, 5), (1, 0.55, 0.1), 0, 1)
    chave(lz.data, 1, energy=0); chave(lz.data, 86, energy=0); chave(lz.data, 88, energy=3500); chave(lz.data, 104, energy=400)
    chave(lz.data, 138, energy=600); chave(lz.data, 142, energy=6000); chave(lz.data, 150, energy=800)
    for k in range(3):  # anéis da aura
        an = toro('aura', 1, 0.12, (0, -9, 3 + k * 1.5), mat('auraM%d' % k, (1, 0.6, 0.1), emis=8)); vis(an, 88, 112)
        chave(an, 88, scale=(0.3, 0.3, 1)); chave(an, 110, scale=(7 + k, 7 + k, 1))
    # o Leviatã sobe do mar
    lev = vazio((0, 0, -30)); verde = mat('escama', (0.1, 0.6, 0.55), rug=0.35)
    for k in range(16):
        filho(lev, bola('gomo', 2.3 - k * 0.07, (0, 0, 0), verde), (math.sin(k * 0.6) * 3, 34 + k * 1.1, 18 - k * 1.6))
    olhoA = mat('olhoA', (1, 0.95, 0.1), emis=8)
    for s in (-1, 1):
        filho(lev, bola('olhoL', 0.5, (0, 0, 0), olhoA), (s * 1.0, 32.2, 18.8))
        filho(lev, cone('chifre', 0.5, 0, 2.4, (0, 0, 0), mat('chifre', (0.9, 0.9, 0.8)), rot=(R(-20), R(s * 25), 0), v=10), (s * 1.2, 34.5, 20.8))
    chave(lev, 1, location=(0, 0, -30)); chave(lev, 100, location=(0, 0, -30)); chave(lev, 128, location=(0, 0, 0))
    for f in range(128, 156, 4):
        lev.rotation_euler = (0, 0, math.sin(f * 0.2) * 0.05); lev.keyframe_insert('rotation_euler', frame=f)
    chave(lev, 156, location=(0, 0, 0)); chave(lev, N, location=(0, 4, -32), rotation_euler=(R(-25), 0, 0.2))
    # rajada de âmbar: bola de fogo com rastro
    fogo = mat('rajada', (1, 0.55, 0.08), emis=12)
    for i in range(7):
        b = bola('rajada', 1.6 - i * 0.18, (0, -9, 4.5), fogo); vis(b, 139 + i, 153 + i)
        chave(b, 139 + i, location=(0, -7, 4.5)); chave(b, 151 + i, location=(0, 32, 18)); linear(b)
    explosao((0, 32, 18), (1, 0.6, 0.1), 152, 26, 10, 0.7, 2)
    le = luz_ponto((0, 30, 18), (1, 0.6, 0.1), 0, 2)
    chave(le.data, 151, energy=0); chave(le.data, 153, energy=60000); chave(le.data, 175, energy=0)
    c, t = camera((18, -62, 12), (0, -38, 4), 28)
    chave(c, 1, location=(18, -62, 12)); chave(t, 1, location=(0, -36, 4))
    chave(c, 70, location=(8, -20, 7)); chave(t, 70, location=(0, -8, 4.5))
    chave(c, 84, location=(5, -15, 7.5)); chave(t, 84, location=(0, -9, 6.3)); chave(c, 98, location=(5, -15, 7.5)); chave(t, 98, location=(0, -9, 6.3))
    chave(c, 108, location=(7, -26, 12)); chave(t, 108, location=(0, 18, 10)); chave(c, N, location=(10, -30, 13)); chave(t, N, location=(0, 25, 8))
    render('j4_mares', N)

# ================= 5. QUEM APAGOU A LUZ? (dedução social, como Murder Mystery 2) =================
def cena_luz():
    limpar(); random.seed(5)
    mundo((0.02, 0.02, 0.05), (0.02, 0.02, 0.05), 0.3)
    bpy.ops.object.light_add(type='SUN', rotation=(R(60), 0, R(70))); lua = bpy.context.active_object.data; lua.energy = 0.25; lua.color = (0.5, 0.6, 1)
    caixa('piso', (22, 34, 1), (0, 0, -0.5), mat('tacos', (0.35, 0.2, 0.12), rug=0.5))
    papel = mat('papelP', (0.45, 0.08, 0.12), rug=0.9)
    for (x, y, sx, sy) in ((-11, 0, 1, 34), (11, 0, 1, 34), (0, 17, 22, 1), (0, -17, 22, 1)):
        caixa('parede', (sx, sy, 11), (x, y, 5.5), papel)
    caixa('lambri', (22, 0.3, 3), (0, 16.4, 1.5), mat('lambriM', (0.25, 0.14, 0.08)))
    caixa('janela', (0.2, 4, 5), (10.4, 6, 6), mat('lua', (0.55, 0.65, 1), emis=2))
    caixa('quadro', (6, 0.2, 4), (0, 16.4, 6.5), mat('moldura', (0.85, 0.65, 0.2), metal=0.8, rug=0.3))
    caixa('pintura', (5.2, 0.15, 3.2), (0, 16.3, 6.5), mat('pintura', (0.2, 0.25, 0.4)))
    caixa('mesa', (4.4, 17, 0.4), (0, 0, 3.0), mat('toalha', (0.95, 0.95, 0.92)))
    for (x, y) in ((-1.8, -7.8), (1.8, -7.8), (-1.8, 7.8), (1.8, 7.8)):
        caixa('pe', (0.4, 0.4, 2.8), (x, y, 1.4), mat('peM', (0.3, 0.18, 0.1)))
    luzes = []
    chama = mat('chama', (1, 0.7, 0.3), emis=8)
    for y in (-6, 0, 6):
        cilindro('vela', 0.18, 1.2, (0, y, 3.8), mat('velaM', (0.95, 0.92, 0.8)), v=10)
        bola('chama', 0.16, (0, y, 4.55), chama)
        luzes.append((luz_ponto((0, y, 4.8), (1, 0.7, 0.35), 600, 0.2), 600))
    toro('lustre', 2.2, 0.15, (0, 0, 9), mat('ouroL', (0.9, 0.7, 0.25), metal=0.9, rug=0.3))
    lamp = mat('lampada', (1, 0.9, 0.7), emis=6)
    for k in range(6):
        a = k / 6 * 6.28; bola('lamp', 0.3, (math.cos(a) * 2.2, math.sin(a) * 2.2, 9.3), lamp)
    luzes.append((luz_ponto((0, 0, 8.5), (1, 0.88, 0.7), 7000, 1.5), 7000))
    for f in range(1, N + 1):
        if f < 70: k = 1
        elif f < 82: k = random.choice((0, 0.2, 1))
        elif f < 112: k = 0
        elif f < 120: k = 1
        else: k = 0.55
        for l, e in luzes:
            l.data.energy = e * k; l.data.keyframe_insert('energy', frame=f)
        emis_chave(lamp, f, 6 * k); emis_chave(chama, f, 8 * k)
    for l, e in luzes: constante(l.data)
    constante(lamp.node_tree); constante(chama.node_tree)
    camisas = [(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), (0.95, 0.8, 0.2), (0.3, 0.75, 0.35), (0.6, 0.3, 0.8), (1, 0.55, 0.15)]
    convidados = []
    for i, (x, y) in enumerate(((-4.2, -5), (-4.2, 0), (-4.2, 5), (4.2, -5), (4.2, 0), (4.2, 5))):
        h, p = boneco((x, y, 0), camisas[i], R(-90) if x < 0 else R(90)); convidados.append((h, p))
    # o convidado da cadeira do meio vira estátua de pedra durante o apagão
    h1, p1 = convidados[1]; vis(h1, None, 112)
    est, pe = boneco((-4.2, 0, 0), (0.55, 0.55, 0.55), R(-90))
    pedra = mat('pedra', (0.55, 0.55, 0.55), rug=1)
    for q in pe:
        q.data.materials.clear(); q.data.materials.append(pedra)
    pe[2].rotation_euler = (R(-150), 0, 0); pe[3].rotation_euler = (R(-150), 0, 0); est.rotation_euler = (0, R(-8), R(-90))
    vis(est, 112)
    explosao((-4.2, 0, 3), (0.85, 0.85, 0.9), 112, 16, 4, 0.3, 2)  # poeira de pedra
    for i, (h, p) in enumerate(convidados):
        if i == 1: continue
        for b in (p[2], p[3]):
            chave(b, 112, rotation_euler=(0, 0, 0)); chave(b, 118, rotation_euler=(R(-160), 0, R(15 * (1 if b == p[3] else -1))))
        chave(h, 112, location=h.location.copy()); chave(h, 116, location=h.location + V((0, 0, 1.2))); chave(h, 120, location=h.location.copy())
    # holofote vermelho procurando o culpado
    bpy.ops.object.light_add(type='SPOT', location=(0, -6, 10.5)); hol = bpy.context.active_object
    hol.data.color = (1, 0.15, 0.1); hol.data.spot_size = R(26); hol.data.spot_blend = 0.3
    alvoH = vazio((4.2, -5, 3)); k_ = hol.constraints.new('TRACK_TO'); k_.target = alvoH; k_.track_axis = 'TRACK_NEGATIVE_Z'; k_.up_axis = 'UP_Y'
    chave(hol.data, 1, energy=0); chave(hol.data, 122, energy=0); chave(hol.data, 126, energy=9000)
    for j, (x, y) in enumerate(((4.2, -5), (-4.2, -5), (4.2, 5), (-4.2, 5), (4.2, 0))):
        chave(alvoH, 126 + j * 12, location=(x, y, 3)); chave(alvoH, 132 + j * 12, location=(x, y, 3))
    c, t = camera((8.5, -14, 11), (0, 0, 3), 24)
    chave(c, 1, location=(0, -16, 13)); chave(c, 70, location=(0, -7, 12)); chave(t, 1, location=(0, 0, 3)); chave(t, 70, location=(0, 6, 3))
    chave(c, 71, location=(0, -15.5, 8.5)); chave(t, 71, location=(0, 0, 3)); chave(c, 112, location=(0, -15.5, 8.5)); chave(t, 112, location=(0, 0, 3))
    chave(c, 120, location=(0.5, -6, 8)); chave(t, 120, location=(-4.2, 0, 3.2)); chave(c, 146, location=(0.5, -6, 8)); chave(t, 146, location=(-4.2, 0, 3.2))  # close na estátua
    chave(c, 175, location=(1, -13, 6.5)); chave(t, 175, location=(2.5, 0, 3.5)); chave(c, N, location=(3, -9, 5.5)); chave(t, N, location=(4.2, 0, 4.2))
    for o in (c, t):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if kp.co[0] == 70: kp.interpolation = 'CONSTANT'
    render('j5_luz', N)

# ================= 6. MINA DOS BICHINHOS (coleção de pets, como Pet Simulator 99) =================
def bichinho(cor, s=1.0):
    r0 = vazio(); m = mat('pelo', cor)
    filho(r0, bola('corpo', 0.9 * s, (0, 0, 0), m), (0, 0, 0.9 * s))
    for sx in (-1, 1):
        filho(r0, cone('orelha', 0.32 * s, 0, 0.8 * s, (0, 0, 0), m, rot=(0, R(sx * 20), 0), v=10), (sx * 0.45 * s, 0, 1.75 * s))
    olhos(r0, 0.32 * s, -0.75 * s, 1.0 * s, 0.2 * s)
    return r0

def cena_mina():
    limpar(); random.seed(6)
    mundo((0.45, 0.7, 1.0), (1.0, 0.9, 0.8), 0.85); sol((R(55), 0, R(-35)), 4.5)
    chao((0.55, 0.85, 0.5))
    cores = [(0.3, 0.8, 1), (1, 0.4, 0.8), (0.6, 0.4, 1), (0.3, 1, 0.6), (1, 0.75, 0.2)]
    blocos = {}
    for i, x in enumerate(range(-12, 13, 4)):
        for j, y in enumerate(range(2, 19, 4)):
            blocos[(x, y)] = caixa('cristal', (2.6, 2.6, 2.6), (x, y, 1.3), mat('cr', cores[(i + j) % 5], emis=0.6, rug=0.15))
    heroi, ph = boneco((0, -7, 0), (0.95, 0.35, 0.2), 0)
    ouro = mat('moedaO', (1, 0.8, 0.2), emis=3)
    def quebra(bx, by, fp):
        b = blocos[(bx, by)]
        chave(b, fp - 8, scale=(1, 1, 1)); chave(b, fp - 2, scale=(1.15, 1.15, 0.9)); chave(b, fp + 3, scale=(0.01,) * 3)
        explosao((bx, by, 1.3), cores[(bx + by) % 5], fp, 10, 4, 0.25, 1)
        for q in range(6):
            m = cilindro('moeda', 0.45, 0.12, (bx, by, 1.5), ouro, rot=(R(90), 0, 0), v=16); vis(m, fp, fp + 15)
            chave(m, fp, location=(bx, by, 1.5)); chave(m, fp + 6, location=((bx + 0) / 2 + random.uniform(-2, 2), (by - 7) / 2, 6 + q))
            chave(m, fp + 14, location=(0, -7, 4), scale=(0.3, 0.3, 0.3))
    pets = []
    for i, cor in enumerate(((1, 0.6, 0.2), (0.6, 0.85, 1), (1, 0.7, 0.85), (0.7, 0.55, 0.4), (0.85, 0.95, 0.4))):
        p = bichinho(cor); pets.append(p)
        x = (i - 2) * 4
        chave(p, 1, location=((i - 2) * 1.8, -4, 0)); chave(p, 18 + i * 2, location=(x, -0.6, 0))
        fp = 44 + i * 5
        for f in range(18 + i * 2, fp, 4):
            p.location = (x, -0.6, abs(math.sin((f - 18) * 0.4)) * 1.2); p.keyframe_insert('location', frame=f)
        quebra(x, 2, fp)
        chave(p, fp + 4, location=(x, 2, 0)); chave(p, 86 + i * 2, location=(x, 3.4, 0))
        fp2 = 98 + i * 4
        for f in range(88 + i * 2, fp2, 4):
            p.location = (x, 3.4, abs(math.sin(f * 0.4)) * 1.2); p.keyframe_insert('location', frame=f)
        quebra(x, 6, fp2)
        chave(p, fp2 + 6, location=(x, 5, 0)); chave(p, 140, location=(x * 1.6, -1, 0))
    ovo = bola('ovoOuro', 2.4, (0, 5, 40), mat('ovoO', (1, 0.8, 0.2), emis=1.2, metal=0.7, rug=0.25)); ovo.scale = (1, 1, 1.3)
    chave(ovo, 118, location=(0, 5, 40)); chave(ovo, 128, location=(0, 5, 3.1))
    for f in range(130, 150, 2):
        ovo.rotation_euler = (0, math.sin(f * 1.2) * 0.3, 0); ovo.keyframe_insert('rotation_euler', frame=f)
    vis(ovo, None, 150)
    explosao((0, 5, 3), (1, 0.85, 0.3), 150, 24, 9, 0.4, 3)
    giga = bichinho((1, 0.78, 0.15), 3.0); giga.location = (0, 6, 0)
    for o in giga.children:
        if o.name.startswith('corpo') or o.name.startswith('orelha'):
            o.data.materials.clear(); o.data.materials.append(mat('ouroG', (1, 0.78, 0.15), emis=1.5, metal=0.6, rug=0.3))
    pop(giga, 150, 1.0)
    for f in range(160, N, 6):
        giga.location = (0, 6, abs(math.sin((f - 160) * 0.2)) * 1.5); giga.keyframe_insert('location', frame=f)
    for q in range(40):
        m = cilindro('chuva', 0.5, 0.12, (0, 0, 0), ouro, rot=(R(90), 0, random.uniform(0, 3)), v=16)
        f0 = 152 + random.randint(0, 34); x, y = random.uniform(-14, 14), random.uniform(-8, 14)
        vis(m, f0, f0 + 14); chave(m, f0, location=(x, y, 20)); chave(m, f0 + 13, location=(x, y, 0.2))
    lz = luz_ponto((0, 2, 8), (1, 0.85, 0.4), 0, 2)
    chave(lz.data, 149, energy=0); chave(lz.data, 151, energy=8000); chave(lz.data, 170, energy=3000)
    for b in (ph[2], ph[3]):
        chave(b, 150, rotation_euler=(0, 0, 0)); chave(b, 156, rotation_euler=(R(180), 0, 0))
    c, t = camera((12, -22, 12), (0, 3, 2), 30)
    chave(c, 1, location=(12, -22, 12)); chave(t, 1, location=(0, 3, 1.5)); chave(c, 118, location=(10, -21, 11))
    chave(c, N, location=(9, -22, 11)); chave(t, N, location=(0, 5, 5))
    render('j6_mina', N)

# ================= 7. JARDIM EM GUERRA (defesa de torre, como Anime Crusaders X) =================
def gnomo(x, y):
    cilindro('caule', 0.6, 2, (x, y, 1), mat('caule', (0.95, 0.92, 0.85)))
    ch = bola('chapeuC', 1.7, (x, y, 2.5), mat('cogumelo', (0.9, 0.15, 0.12))); ch.scale = (1, 1, 0.55)
    for k in range(5):
        a = k / 5 * 6.28; bola('pinta', 0.25, (x + math.cos(a) * 1.1, y + math.sin(a) * 1.1, 3.1), mat('pintaB', (1, 1, 1)))
    r0 = vazio((x, y, 3.2))
    filho(r0, cone('corpoG', 0.8, 0.3, 1.6, (0, 0, 0), mat('azulG', (0.2, 0.35, 0.85))), (0, 0, 0.8))
    filho(r0, bola('rosto', 0.5, (0, 0, 0), mat('peleG', (1, 0.75, 0.6))), (0, 0, 1.9))
    filho(r0, cone('barba', 0.45, 0, 0.9, (0, 0, 0), mat('barba', (1, 1, 1)), rot=(R(180), 0, 0), v=12), (0, -0.35, 1.5))
    filho(r0, cone('gorro', 0.55, 0, 1.5, (0, 0, 0), mat('gorro', (0.9, 0.1, 0.15)), v=12), (0, 0, 2.8))
    return r0

def besouro(s=1.0, coroa=False):
    r0 = vazio(); m = mat('casca', (0.25, 0.12, 0.35), rug=0.3)
    c = filho(r0, bola('casco', 1.0 * s, (0, 0, 0), m), (0, 0, 0.9 * s)); c.scale = (0.85, 1.2, 0.7)
    filho(r0, bola('cab', 0.5 * s, (0, 0, 0), m), (0, -1.2 * s, 0.8 * s))
    vd = mat('olhoV', (0.4, 1, 0.3), emis=5)
    for sx in (-1, 1):
        filho(r0, bola('olhoB', 0.16 * s, (0, 0, 0), vd), (sx * 0.25 * s, -1.6 * s, 0.95 * s))
        for k in (-1, 0, 1):
            filho(r0, caixa('pata', (1.2 * s, 0.15 * s, 0.15 * s), (0, 0, 0), m, rot=(0, R(sx * 30), 0)), (sx * 0.9 * s, k * 0.6 * s, 0.35 * s))
    if coroa:
        filho(r0, cilindro('coroa', 0.6 * s, 0.6 * s, (0, 0, 0), mat('coroaO', (1, 0.8, 0.2), emis=2, metal=0.8), v=8), (0, -1.1 * s, 1.5 * s))
    return r0

def cena_jardim():
    limpar(); random.seed(7)
    mundo((0.4, 0.65, 1.0), (0.9, 0.95, 1.0), 0.8); sol((R(55), 0, R(-30)), 4.5)
    chao((0.3, 0.68, 0.28), 700)
    P = [(-36, -18), (-18, -18), (-18, 2), (2, 2), (2, -12), (20, -12), (20, 10), (36, 10)]
    terra = mat('trilha', (0.6, 0.45, 0.3), rug=0.95)
    seg = []
    for (a, b) in zip(P, P[1:]):
        cx_, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
        caixa('trilha', (dx + 5, dy + 5, 0.2), (cx_, cy, 0.1), terra); seg.append((a, b, math.hypot(b[0] - a[0], b[1] - a[1])))
    def pos(s):
        for a, b, L in seg:
            if s <= L:
                u = s / L; return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), math.atan2(b[1] - a[1], b[0] - a[0])
            s -= L
        return P[-1], 0
    # horta no fim da trilha
    for k in range(5):
        cone('cenoura', 0.5, 0, 2, (36 + (k % 3) * 2, 14 + (k // 3) * 2, 1), mat('cen', (1, 0.5, 0.1)), rot=(R(180), 0, 0), v=10)
    torres = [(-26, -10), (-10, 9), (-8, -6), (11, -4), (28, 2)]
    gs = [gnomo(x, y) for x, y in torres]
    semente = mat('semente', (1, 0.9, 0.2), emis=6)
    def tiro(f, alvo_xy, z=1.2):
        i = min(range(len(torres)), key=lambda k: math.dist(torres[k], alvo_xy))
        tx, ty = torres[i]
        b = bola('tiro', 0.35, (tx, ty, 5), semente); vis(b, f - 5, f + 1)
        chave(b, f - 5, location=(tx, ty, 5)); chave(b, f, location=(alvo_xy[0], alvo_xy[1], z)); linear(b)
        g = gs[i]; chave(g, f - 6, scale=(1, 1, 1)); chave(g, f - 4, scale=(1.2, 1.2, 0.85)); chave(g, f - 1, scale=(1, 1, 1))
    vel = 0.5
    for i in range(10):
        bz = besouro(); f0 = 2 + i * 8; d_pop = min(28 + (i % 4) * 14, (170 - f0) * vel)  # todos caem antes da vitória
        fp = f0 + int(d_pop / vel)
        for f in range(f0, fp + 1, 3):
            (x, y), ang = pos((f - f0) * vel)
            bz.location = (x, y, 0.2 + abs(math.sin(f * 0.6)) * 0.2); bz.rotation_euler = (0, 0, ang + R(90))
            bz.keyframe_insert('location', frame=f); bz.keyframe_insert('rotation_euler', frame=f)
        vis(bz, f0, fp + 1)
        (x, y), _ = pos((fp - f0) * vel); tiro(fp, (x, y)); explosao((x, y, 1), (0.5, 1, 0.3), fp, 10, 3, 0.25, 1)
    rei = besouro(2.6, True); f0 = 96; vR = 0.32; s0 = 40  # o chefe entra já no meio da trilha, dentro do quadro
    for f in range(f0, 177, 3):
        (x, y), ang = pos(s0 + (f - f0) * vR)
        rei.location = (x, y, 0.3); rei.rotation_euler = (0, 0, ang + R(90))
        rei.keyframe_insert('location', frame=f); rei.keyframe_insert('rotation_euler', frame=f)
    vis(rei, f0, 177)
    for fh in (128, 138, 146, 154, 161, 167, 172, 176):
        (x, y), _ = pos(s0 + (fh - f0) * vR); tiro(fh, (x, y), 2.5)
    (x, y), _ = pos(s0 + (176 - f0) * vR)
    explosao((x, y, 2), (0.6, 1, 0.3), 176, 30, 10, 0.5, 3); explosao((x, y, 2), (1, 0.85, 0.2), 177, 20, 8, 0.4, 5)
    lz = luz_ponto((x, y, 6), (0.8, 1, 0.5), 0, 2); chave(lz.data, 175, energy=0); chave(lz.data, 177, energy=6000); chave(lz.data, N, energy=0)
    c, t = camera((0, -64, 58), (0, -3, 0), 30)
    chave(c, 1, location=(-14, -36, 28)); chave(t, 1, location=(-16, -6, 0)); chave(c, 96, location=(-4, -34, 27)); chave(t, 96, location=(-4, -3, 0))
    chave(c, 150, location=(-2, -26, 20)); chave(t, 150, location=(-1, 0, 0)); chave(c, 176, location=(2, -24, 18)); chave(t, 176, location=(2, -4, 0))
    chave(c, N, location=(4, -22, 16)); chave(t, N, location=(2, -4, 0))
    render('j7_jardim', N)

# ================= 8. DUELO RELÂMPAGO (tiro 1 contra 1 com tinta, como RIVALS) =================
def cena_duelo():
    limpar(); random.seed(8)
    mundo((0.02, 0.0, 0.06), (0.08, 0.02, 0.12), 0.5)
    bpy.ops.object.light_add(type='SUN', rotation=(R(45), 0, R(20))); s = bpy.context.active_object.data; s.energy = 1.4; s.color = (0.7, 0.75, 1)
    caixa('piso', (60, 60, 1), (0, 0, -0.5), mat('pisoD', (0.03, 0.03, 0.06), rug=0.3))
    ciano, magenta = mat('neonC', (0.1, 0.9, 1), emis=4), mat('neonM', (1, 0.15, 0.8), emis=5)
    for i in range(-5, 6):
        caixa('grade', (0.12, 60, 0.04), (i * 6, 0, 0.02), ciano); caixa('grade', (60, 0.12, 0.04), (0, i * 6, 0.02), ciano)
    for (x, y, sx, sy) in ((-30, 0, 1, 60), (30, 0, 1, 60), (0, 30, 60, 1), (0, -30, 60, 1)):
        caixa('muro', (sx, sy, 10), (x, y, 5), mat('muroD', (0.06, 0.05, 0.1)))
        caixa('faixa', (sx + 0.1, sy + 0.1, 0.4), (x, y, 4), magenta)
    blocos = [(4, -8), (-6, -6), (5, 8), (-5, 7), (0, 0)]
    for (x, y) in blocos:
        caixa('bloco', (4, 1.6, 4), (x, y, 2), mat('blocoD', (0.75, 0.75, 0.8)))
        caixa('borda', (4.1, 1.7, 0.2), (x, y, 4.05), ciano)
    azul, ph = boneco((0, -18, 0), (0.15, 0.45, 1.0), R(180))
    verm, pv = boneco((0, 18, 0), (1.0, 0.2, 0.2), 0)
    for p, cor in ((ph, (0.1, 0.6, 1)), (pv, (1, 0.2, 0.2))):
        arma = caixa('lancador', (0.6, 1.8, 0.6), (0, 0, 0), mat('arma', cor, emis=2)); filho(p[3], arma, (0, -0.4, -0.9))
        p[3].rotation_euler = (R(-90), 0, 0)
    def pa(f):  # posição do azul
        if f <= 60: return V((-6 + 10 * f / 60, -18, 0))
        if f <= 76: u = (f - 60) / 16; return V((4, -18 + 8 * u, 0))
        if f <= 110: return V((4, -10, 0))
        if f <= 124: u = (f - 110) / 14; return V((4 + 4 * u, -10 - 2 * u, 3 * math.sin(u * math.pi)))
        return V((8, -12, 0))
    def pr(f):
        if f <= 60: return V((6 - 10 * f / 60, 18, 0))
        return V((-4, 14 - 0 * f, 0)) if f > 70 else V((-4, 18 - 4 * (f - 60) / 10, 0))
    for f in range(1, N + 1, 2):
        azul.location = pa(f); azul.keyframe_insert('location', frame=f)
        if f < 132: verm.location = pr(f); verm.keyframe_insert('location', frame=f)
    passos(ph, 1, 76, 0.5, 0.6); passos(pv, 1, 70, 0.5, 0.6)
    def disparo(f0, de, para, cor, splat=None):
        m = mat('tinta', cor, emis=6); b = bola('bala', 0.4, de, m); vis(b, f0, f0 + 7)
        chave(b, f0, location=de); chave(b, f0 + 6, location=para); linear(b)
        if splat:
            sp = bola('respingo', 1.1, splat[0], mat('resp', cor, emis=1.5)); vis(sp, f0 + 6)
            sx, sy, sz = splat[1]
            chave(sp, f0 + 6, scale=(sx * 0.1, sy, sz * 0.1)); chave(sp, f0 + 9, scale=(sx * 1.3, sy, sz * 1.3)); chave(sp, f0 + 12, scale=(sx, sy, sz))
    disparo(30, pa(30) + V((0.8, 1.5, 3.2)), V((5, 7.3, 2.6)), (0.1, 0.6, 1), ((5, 7.15, 2.6), (1, 0.08, 1)))
    disparo(46, pa(46) + V((0.8, 1.5, 3.2)), V((-5, 6.3, 2.2)), (0.1, 0.6, 1), ((-5, 6.15, 2.2), (1, 0.08, 1)))
    for k, f0 in enumerate((64, 80, 94)):
        alvo = V((4 + (k - 1) * 1.2, -7.25, 2 + k * 0.6))
        disparo(f0, pr(f0) + V((-0.8, -1.5, 3.2)), alvo, (1, 0.2, 0.2), (tuple(alvo + V((0, 0.08, 0))), (1, 0.08, 1)))
    disparo(126, pa(126) + V((0.8, 1.5, 3.2)), pr(126) + V((0, 0, 3)), (0.1, 0.6, 1))
    vis(verm, None, 133)
    explosao(tuple(pr(132) + V((0, 0, 3))), (0.1, 0.6, 1), 132, 26, 7, 0.45, 2)
    poca = bola('poca', 2.6, tuple(pr(132)), mat('pocaA', (0.1, 0.6, 1), emis=1.5)); poca.scale = (1, 1, 0.05); vis(poca, 134)
    for b in (ph[2], ph[3]):
        chave(b, 150, rotation_euler=b.rotation_euler.copy()); chave(b, 156, rotation_euler=(R(180), 0, 0))
    chave(azul, 150, rotation_euler=(0, 0, R(180))); chave(azul, 156, rotation_euler=(0, 0, R(0)))
    c, t = camera((0, -26, 6), (0, 0, 3), 26)
    for f in range(1, 101, 4):
        p = pa(f); c.location = p + V((4, -11, 9)); t.location = p + V((0, 10, 1))  # terceira pessoa alta: vê a arena, não as costas
        c.keyframe_insert('location', frame=f); t.keyframe_insert('location', frame=f)
    chave(c, 104, location=(12, -2, 11)); chave(t, 104, location=(-2, 10, 2.5)); chave(c, 126, location=(3, 5, 7.5)); chave(t, 126, location=(-4, 14, 3))
    chave(c, 148, location=(2.5, 6, 7)); chave(t, 148, location=(-4, 14, 2.5))  # close no acerto
    chave(c, 152, location=(8, -1, 6.5)); chave(t, 152, location=(8, -12, 3)); chave(c, N, location=(8, -2.5, 6)); chave(t, N, location=(8, -12, 3.2))
    lv = luz_ponto((8, -6, 7), (0.6, 0.85, 1), 0, 1); chave(lv.data, 149, energy=0); chave(lv.data, 152, energy=1500)  # luz da vitória
    for o in (c, t):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if kp.co[0] in (101, 148): kp.interpolation = 'CONSTANT'
    render('j8_duelo', N)

# ================= 9. LADEIRA LOUCA (corrida morro abaixo com capotagem, Sports & Racing) =================
def cena_ladeira():
    limpar(); random.seed(9)
    mundo((0.3, 0.55, 1.0), (0.85, 0.92, 1.0), 0.85); sol((R(50), 0, R(-40)), 4.5)
    A = R(10); tg = math.tan(A)
    def zr(y): return -y * tg
    caixa('pista', (12, 240, 1), (0, 110, zr(110) - 0.5 / math.cos(A)), mat('asfaltoL', (0.15, 0.15, 0.17)), rot=(-A, 0, 0))
    caixa('morro', (200, 240, 1), (0, 110, zr(110) - 0.62), mat('gramaL', (0.35, 0.68, 0.3)), rot=(-A, 0, 0))
    branco, verm = mat('zebraB', (1, 1, 1)), mat('zebraV', (0.9, 0.1, 0.1))
    for i in range(48):
        y = -5 + i * 5
        for sx in (-1, 1):
            caixa('zebra', (0.8, 5, 0.3), (sx * 6.4, y, zr(y) + 0.1), branco if i % 2 else verm, rot=(-A, 0, 0))
    for y in range(0, 230, 18):
        for sx in (-1, 1):
            cilindro('arvT', 0.5, 4, (sx * 22 + random.uniform(-4, 4), y, zr(y) + 2), mat('troncoL', (0.45, 0.3, 0.2)), v=8)
            bola('arvC', 3, (sx * 22, y, zr(y) + 6), mat('copaL', (0.2, 0.55, 0.25)))
    # rampa de pulo
    caixa('rampa', (11, 6.4, 0.5), (0, 103, zr(103) + 1.05), mat('rampaM', (1, 0.6, 0.1)), rot=(R(19.3) - A, 0, 0))
    # barreira onde o amarelo capota, e o monte de feno
    caixa('barreira', (4, 1, 1.6), (3.5, 71, zr(71) + 0.8), mat('barM', (1, 0.45, 0.1)), rot=(-A, 0, 0))
    for k in range(6):
        cilindro('feno', 1.3, 2.2, (11 + (k % 3) * 2.4, 90 + (k // 3) * 2.6, zr(90) + 1.1 + (k // 3) * 0.2), mat('fenoM', (0.95, 0.8, 0.35)), rot=(0, R(90), 0), v=16)
    # chegada xadrez
    for sx in (-1, 1):
        cilindro('poste', 0.4, 10, (sx * 7, 190, zr(190) + 5), mat('posteM', (0.9, 0.9, 0.9)), v=10)
    for k in range(14):
        for l in range(2):
            caixa('xadrez', (1, 0.3, 1), (-6.5 + k, 190, zr(190) + 9 + l), branco if (k + l) % 2 else mat('preto', (0.02, 0.02, 0.02)))
    def kart(cor):
        r0 = vazio()
        filho(r0, caixa('chassi', (2.6, 4, 0.7), (0, 0, 0), mat('kart', cor, metal=0.3, rug=0.35)), (0, 0, 0.7))
        filho(r0, caixa('bico', (1.8, 1.2, 0.6), (0, 0, 0), mat('kart2', cor)), (0, 2.3, 0.6))
        for sx in (-1, 1):
            for sy in (-1, 1):
                filho(r0, cilindro('roda', 0.55, 0.5, (0, 0, 0), mat('pneuK', (0.03, 0.03, 0.03)), rot=(0, R(90), 0), v=14), (sx * 1.5, sy * 1.4, 0.55))
        return r0
    def piloto(cor):
        h, p = boneco((0, 0, 0), cor, R(180)); h.scale = (0.55, 0.55, 0.55)
        filho(h, bola('capacete', 0.95, (0, 0, 0), mat('capac', cor, metal=0.5, rug=0.2)), (0, 0, 4.7))
        return h, p
    def yk(y0, v, a, f): return y0 + v * f + a * f * f
    def salto(y):
        if 100 <= y <= 106.2: return (y - 100) * 0.34
        if 106.2 < y < 124:
            u = (y - 106.2) / 17.8; return 2.1 * (1 - u) + 12 * u * (1 - u)
        return 0
    def pitch(y):
        if 100 <= y <= 106.2: return R(19.3) - A
        if 106.2 < y < 124: u = (y - 106.2) / 17.8; return R(19.3) * (1 - 2 * u) - A
        return -A
    karts = [((0.9, 0.15, 0.15), -3, (0, 0.6, 0.002)), ((0.15, 0.4, 0.95), 0, (2, 0.58, 0.0019)), ((1, 0.85, 0.1), 3.5, (4, 0.62, 0.002))]
    pos_verm = {}
    for cor, x, (y0, v, a) in karts:
        k = kart(cor); h, p = piloto(cor)
        amarelo = cor[1] > 0.8
        fim = 84 if amarelo else N
        for f in range(1, fim + 1, 2):
            y = yk(y0, v, a, f)
            k.location = (x, y, zr(y) + salto(y)); k.rotation_euler = (pitch(y), 0, 0)
            k.keyframe_insert('location', frame=f); k.keyframe_insert('rotation_euler', frame=f)
            h.location = V((x, y, zr(y) + salto(y))) + V((0, -0.2, 0.25)); h.rotation_euler = (pitch(y), 0, R(180))
            h.keyframe_insert('location', frame=f); h.keyframe_insert('rotation_euler', frame=f)
            if not amarelo and cor[0] > 0.8: pos_verm[f] = V((x, y, zr(y) + salto(y)))
        if amarelo:  # bate na barreira: o kart gira e o piloto voa como boneco de pano até o feno
            yb = yk(y0, v, a, 84)
            chave(k, 96, location=(5.5, yb + 4, zr(yb + 4) + 0.6), rotation_euler=(-A, R(70), R(200)))
            chave(k, 110, location=(6, yb + 5, zr(yb + 5) + 0.3), rotation_euler=(-A, R(180), R(250)))
            for f in range(84, 131, 2):
                u = (f - 84) / 46
                pt = V((3.5 + 9 * u, yb + 20 * u, zr(yb + 20 * u) + 0.3 + 16 * u * (1 - u) + (1.6 * u if u > 0.9 else 0)))
                h.location = pt; h.rotation_euler = (u * 14, u * 5, R(180) + u * 3)
                h.keyframe_insert('location', frame=f); h.keyframe_insert('rotation_euler', frame=f)
                for q, s in ((p[2], 1), (p[3], -1), (p[4], 1), (p[5], -1)):
                    q.rotation_euler = (math.sin(f * 0.8) * 1.2 * s, math.cos(f * 0.7) * 0.8, 0); q.keyframe_insert('rotation_euler', frame=f)
    c, t = camera((0, -16, 8), (0, 10, 0), 30)
    for f in range(1, N + 1, 2):
        p = pos_verm.get(f) or pos_verm[f - 1]
        w = math.sin(math.pi * min(1, max(0, (f - 76) / 64)))  # 76-140: vira para o capotamento do amarelo
        c.location = p + V((2.5 + 5 * w, -15, 7.5 + 2 * w)); t.location = p + V((9 * w, 14, -1))
        c.keyframe_insert('location', frame=f); t.keyframe_insert('location', frame=f)
    render('j9_ladeira', N)

{'ninho': cena_ninho, 'esteira': cena_esteira, 'vila': cena_vila, 'mares': cena_mares, 'luz': cena_luz,
 'mina': cena_mina, 'jardim': cena_jardim, 'duelo': cena_duelo, 'ladeira': cena_ladeira}[CENA]()

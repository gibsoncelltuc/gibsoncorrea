# Capas dos 19 jogos (Blender): uma imagem 1920x1080 por jogo, sem texto. O texto e o selo de lançamento entram depois (montar_capas.py).
# Uso: blender -b -P capas_19.py -- <jogo>
#   jogos novos (usam a cena da prévia num quadro bom): ninho esteira vila mares luz mina jardim duelo ladeira borrao
#   jogos 1 a 9: alfa kraken aura bairro flop filhote lendas resgate pequenas
import bpy, math, os, sys, random
from mathutils import Vector as V
AQUI = os.path.dirname(os.path.abspath(__file__))
JOGO = sys.argv[sys.argv.index('--') + 1]
fonte = open(os.path.join(AQUI, 'previas_9_jogos.py')).read()
sys.argv[sys.argv.index('--') + 1] = 'nada'
exec(fonte.split("{'ninho': cena_ninho")[0])   # todas as peças e cenas, sem rodar nenhuma
SAIDA = os.path.join(AQUI, 'capas_cruas')

def still(nome, quadro, expo=-0.6):
    s = bpy.context.scene
    s.render.engine = 'BLENDER_EEVEE'; s.eevee.use_bloom = True; s.eevee.bloom_intensity = 0.04; s.eevee.bloom_threshold = 1.0
    s.eevee.use_soft_shadows = True; s.eevee.taa_render_samples = 24; s.eevee.use_gtao = True
    s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = expo
    s.render.resolution_x, s.render.resolution_y = 1920, 1080
    s.frame_set(quadro); s.render.filepath = os.path.join(SAIDA, nome + '.png')
    bpy.ops.render.render(write_still=True)

# As cenas das prévias chamam render(); aqui render() vira "não faça nada" e a capa escolhe o quadro e a câmera.
def render(nome, quadros): pass

def cam(pos, alvo, lente=30):
    c = bpy.context.scene.camera
    if c is None:
        c, t = camera(pos, alvo, lente); return c
    c.animation_data_clear(); c.location = pos; c.data.lens = lente
    t = c.constraints['Track To'].target; t.animation_data_clear(); t.location = alvo
    c.data.animation_data_clear() if c.data.animation_data else None
    return c

NOVOS = {  # jogo: (função da cena, quadro, câmera, alvo, lente, exposição)
    'ninho': ('cena_ninho', 120, (9, -12, 5), (0, 0, 2.4), 32, -0.7),
    'esteira': ('cena_esteira', 132, (10, -27, 8.5), (6, -10, 4), 26, -0.7),
    'vila': ('cena_vila', 150, (18, 36, 31), (2, 2, 1), 28, -0.4),  # alto, acima das palmeiras da praia
    'mares': ('cena_mares', 146, (12, -13, 6), (0, 14, 8), 22, -0.7),
    'luz': ('cena_luz', 125, (6, -12, 8.5), (-1, 0, 3.6), 22, -0.3),
    'mina': ('cena_mina', 160, (10, -18, 8), (0, 4, 4), 26, -1.6),
    'jardim': ('cena_jardim', 150, (2, -30, 18), (6, -6, 1), 28, -0.8),
    'duelo': ('cena_duelo', 129, (29, 14, 7.5), (2, 1, 2.5), 31, 0.1),  # perpendicular à linha azul-vermelho: os dois no quadro
    'ladeira': ('cena_ladeira', 96, None, None, 30, -0.6),
}

def capa_nova(j):
    fn, q, pos, alvo, lente, expo = NOVOS[j]
    globals()[fn]()
    if pos:
        cam(pos, alvo, lente)
    else:
        bpy.context.scene.camera.data.lens = lente
    still(j, q, expo)

def capa_borrao():
    exec(open(os.path.join(AQUI, 'fazer_previa.py')).read().split('# ---------------- E: terror')[1].split('\n', 1)[1].split("{'terror'")[0], globals())
    globals()['render'] = lambda n, q: None
    cena_terror()
    still('borrao', 232, 0.0)

# ---------------- jogos 1 a 9 (cenas só para a capa) ----------------
def ceu_dia(): mundo((0.3, 0.55, 1.0), (0.9, 0.95, 1.0), 0.8); sol((R(50), 0, R(-35)), 4.2)

def capa_alfa():  # Raise an Alpha: lobo alfa gigante no lote, filhotes e moedas
    limpar(); random.seed(11); mundo((0.12, 0.25, 0.8), (0.95, 0.6, 0.85), 0.8); sol((R(40), 0, R(-50)), 4, (1, 0.8, 0.6))
    chao((0.3, 0.55, 0.25))
    caixa('lote', (22, 16, 0.3), (0, 4, 0.15), mat('terraL', (0.55, 0.42, 0.3)))
    for (x, y, sx, sy) in ((11, 4, 0.4, 16), (-11, 4, 0.4, 16), (0, 12, 22, 0.4)):
        caixa('cerca', (sx, sy, 1.2), (x, y, 0.8), mat('madL', (0.5, 0.33, 0.2)))
    lobo = bichinho((0.36, 0.4, 0.5), 3.2); lobo.location = (0, 6, 0)
    brilho = mat('olhoAlfa', (0.3, 0.85, 1), emis=12)
    for o in lobo.children:
        if o.name.startswith('pup'):
            o.data.materials.clear(); o.data.materials.append(brilho)
    for k in range(3):
        toro('auraAlfa', 3.6 + k * 1.3, 0.12, (0, 6, 0.6 + k * 1.8), mat('auraAl%d' % k, (0.3, 0.8, 1), emis=3))
    luz_ponto((0, 10, 6), (0.4, 0.8, 1), 1500, 2)
    filho(lobo, cone('focinho', 0.9, 0.3, 1.6, (0, 0, 0), mat('focinho', (0.75, 0.77, 0.8)), rot=(R(90), 0, 0)), (0, -3.2, 2.2))
    filho(lobo, bola('nariz', 0.35, (0, 0, 0), mat('nariz', (0.05, 0.05, 0.05))), (0, -4.0, 2.3))
    for (x, y, cor) in ((-6, 0, (0.8, 0.8, 0.85)), (-3.5, -2, (0.45, 0.45, 0.5)), (4, -1.5, (0.9, 0.75, 0.55)), (7, 1, (0.6, 0.62, 0.7))):
        b = bichinho(cor, 0.9); b.location = (x, y, 0)
    ouro = mat('moedaA', (1, 0.8, 0.2), emis=3)
    for k in range(18):
        cilindro('moeda', 0.6, 0.15, (random.uniform(-9, 9), random.uniform(-2, 10), random.uniform(5, 12)), ouro, rot=(R(90), 0, random.uniform(0, 3)), v=16)
    boneco((-8, -1, 0), (0.95, 0.4, 0.15), R(-30))
    luz_ponto((0, 2, 9), (1, 0.85, 0.5), 3000, 2)
    camera((5, -19, 5), (0, 4, 5.2), 28); still('alfa', 1, -0.9)

def capa_kraken():  # Catch the Kraken: barco, vara e os tentáculos saindo do mar
    limpar(); random.seed(12); mundo((0.15, 0.25, 0.55), (0.65, 0.75, 0.95), 0.7); sol((R(35), 0, R(-30)), 4)
    caixa('mar', (900, 900, 1), (0, 0, -0.5), mat('marK', (0.03, 0.25, 0.45), rug=0.08))
    barco = vazio((0, -6, 0))
    filho(barco, caixa('casco', (4, 9, 1.8), (0, 0, 0), mat('cascoK', (0.75, 0.25, 0.15))), (0, 0, 0.6))
    filho(barco, caixa('borda', (4.2, 9.2, 0.3), (0, 0, 0), mat('bordaK', (0.95, 0.95, 0.9))), (0, 0, 1.6))
    h, p = boneco((0, 0, 0), (0.2, 0.6, 0.95), R(180)); h.parent = barco; h.location = (0, 1, 1.6)
    p[3].rotation_euler = (R(-120), 0, 0)
    cilindro('vara', 0.08, 7, (0.6, -2.5, 8.2), mat('vara', (0.3, 0.2, 0.1)), rot=(R(-40), 0, 0), v=8)
    cilindro('linha', 0.02, 14, (0.6, 6, 5), mat('linhaK', (1, 1, 1), emis=1), rot=(R(-70), 0, 0), v=6)
    roxo, ventosa = mat('kraken', (0.55, 0.15, 0.6), rug=0.35), mat('ventosa', (1, 0.6, 0.75))
    for k, (bx, by, curva) in enumerate(((-9, 14, 1), (-3, 18, -1), (5, 16, 1), (11, 12, -1), (0, 24, 1))):
        for i in range(14):
            t = i / 13; r = 1.6 * (1 - t) + 0.35
            x = bx + curva * math.sin(t * 3.2) * 3; z = -1 + t * (14 + k % 2 * 4); y = by - math.sin(t * 2.5) * 2
            bola('tent', r, (x, y, z), roxo)
            if i % 2 == 0 and i < 12: bola('vent', r * 0.35, (x - curva * r * 0.7, y - r * 0.6, z), ventosa)
    cab = bola('cabecaK', 6, (0, 30, 3), roxo); cab.scale = (1, 0.9, 1.2)
    olhoK = mat('olhoK', (1, 0.9, 0.1), emis=6)
    for s in (-1, 1): bola('olhoK', 1.3, (s * 2.6, 25, 5), olhoK)
    espuma = mat('espuma', (1, 1, 1), emis=0.5)
    for k in range(40):
        a = random.uniform(0, 6.28); d = random.uniform(4, 16)
        bola('gota', random.uniform(0.2, 0.6), (math.cos(a) * d, 18 + math.sin(a) * d * 0.6, random.uniform(0, 8)), espuma)
    camera((8, -22, 6), (0, 12, 8), 26); still('kraken', 1, -0.7)

def capa_aura():  # +1 Aura Legends: herói com aura enorme de anime
    limpar(); random.seed(13); mundo((0.05, 0.02, 0.15), (0.25, 0.1, 0.4), 0.6); sol((R(50), 0, R(20)), 1.5, (0.7, 0.6, 1))
    chao((0.12, 0.1, 0.18))
    h, p = boneco((0, 0, 0), (1, 0.5, 0.1), 0)
    p[2].rotation_euler = (0, 0, R(-30)); p[3].rotation_euler = (0, 0, R(30))
    azul, roxo = mat('auraA', (0.3, 0.6, 1), emis=4), mat('auraR', (0.8, 0.3, 1), emis=3.5)
    for k in range(5):
        toro('anel', 3 + k * 1.4, 0.12, (0, 0, 0.5 + k * 1.6), azul if k % 2 else roxo, rot=(R(random.uniform(-15, 15)), R(random.uniform(-15, 15)), 0))
    for k in range(26):
        a = 0.35 + k / 26 * 2.44; r_ = random.uniform(2.2, 3.2)  # só atrás do herói
        cone('chama', 0.45, 0, random.uniform(3, 7), (math.cos(a) * r_, math.sin(a) * r_, 3.5), azul if k % 3 else roxo, rot=(math.sin(a) * 0.3, -math.cos(a) * 0.3, 0), v=8)
    for k in range(6):  # raios
        x = random.uniform(-10, 10); cilindro('raio', 0.1, 30, (x, 8, 15), mat('raioA', (0.8, 0.9, 1), emis=15), rot=(0, R(random.uniform(-10, 10)), 0), v=6)
    luz_ponto((0, -6, 5), (1, 0.9, 0.8), 1200, 1); luz_ponto((0, 3, 4), (0.4, 0.6, 1), 1500, 1)
    camera((0, -15, 2.6), (0, 0, 0.9), 26); still('aura', 1, -0.8)

def capa_bairro():  # Rei do Bairro: rua de barracas de comida, fila e coroa
    limpar(); random.seed(14); mundo((0.3, 0.55, 1.0), (1, 0.85, 0.65), 0.8); sol((R(45), 0, R(-40)), 4.5, (1, 0.9, 0.75))
    chao((0.55, 0.55, 0.55))
    cores = [(0.95, 0.2, 0.2), (0.15, 0.6, 0.95), (1, 0.75, 0.1), (0.2, 0.8, 0.35)]
    for k, x in enumerate((-12, -4, 4, 12)):
        caixa('balcao', (6, 3, 2.4), (x, 4, 1.2), mat('balc', (0.95, 0.9, 0.8)))
        for i in range(6):
            caixa('toldo', (1, 3.6, 0.3), (x - 2.5 + i, 3.4, 5.2), mat('toldo%d' % (i % 2), cores[k] if i % 2 else (1, 1, 1)), rot=(R(-18), 0, 0))
        for sx in (-1, 1): cilindro('poste', 0.12, 3, (x + sx * 2.8, 2.6, 3.6), mat('posteB', (0.4, 0.4, 0.45)), v=8)
        bola('comida', 0.7, (x, 3, 2.8), mat('pastel', (1, 0.75, 0.35)))
    rei, pr = boneco((0, -2, 0), (0.95, 0.45, 0.1), 0)
    filho(rei, cilindro('coroa', 0.9, 0.9, (0, 0, 0), mat('coroaB', (1, 0.8, 0.2), emis=1.5, metal=0.8), v=8), (0, 0, 5.6))
    pr[2].rotation_euler = (R(-160), 0, 0)
    for k in range(8):
        lado = -1 if k % 2 else 1; boneco((lado * (5 + (k // 2) * 2.6), -3 - (k // 2) * 0.8, 0), cores[k % 4], R(90 * lado + 180))
    ouro = mat('moedaB', (1, 0.8, 0.2), emis=3)
    for k in range(16):
        cilindro('moeda', 0.5, 0.12, (random.uniform(-6, 6), random.uniform(-4, 2), random.uniform(6, 11)), ouro, rot=(R(90), 0, random.uniform(0, 3)), v=16)
    camera((4, -21, 9), (0, 0, 3.2), 26); still('bairro', 1, -0.6)

def capa_flop():  # Flop Fighters: bonecos voando com o golpe e a onda de choque
    limpar(); random.seed(15); mundo((0.25, 0.5, 0.95), (0.7, 0.82, 1.0), 0.7); sol((R(50), 0, R(30)), 4.5)
    chao((0.12, 0.3, 0.65))
    caixa('ringue', (30, 30, 1), (0, 0, 0.5), mat('ringue', (0.95, 0.95, 0.95)))
    h, p = boneco((0, -3, 1), (0.9, 0.2, 0.25), 0); p[3].rotation_euler = (R(-90), 0, 0)
    toro('choque', 5, 0.25, (0, 2, 4), mat('choque', (1, 0.9, 0.4), emis=8), rot=(R(90), 0, 0))
    toro('choque2', 8, 0.15, (0, 4, 4), mat('choque2', (1, 0.6, 0.2), emis=6), rot=(R(90), 0, 0))
    for k, (x, z, ang) in enumerate(((-6, 9, 40), (2, 13, -70), (7, 7, 120), (-2, 6, 200))):
        b, pb = boneco((x, 8 + k * 2, z), [(0.2, 0.7, 0.3), (0.95, 0.75, 0.1), (0.6, 0.3, 0.85), (0.2, 0.5, 1)][k], 0)
        b.rotation_euler = (R(ang), R(ang * 0.6), R(ang * 0.3))
        for q in pb[2:]: q.rotation_euler = (random.uniform(-1.5, 1.5), random.uniform(-1, 1), 0)
    explosao_fixa = mat('faisca', (1, 0.85, 0.3), emis=10)
    for k in range(30):
        a = random.uniform(0, 6.28); d = random.uniform(1, 6)
        bola('faisca', random.uniform(0.1, 0.3), (math.cos(a) * d, 2 + math.sin(a) * d * 0.3, 4 + math.sin(a) * d), explosao_fixa)
    camera((14, -18, 7), (0, 4, 6), 26); still('flop', 1, -0.6)

def capa_filhote():  # Cub to King: leão rei no rochedo ao pôr do sol e o filhote embaixo
    limpar(); random.seed(16); mundo((0.4, 0.25, 0.5), (1, 0.55, 0.25), 0.9); sol((R(-75), 0, R(20)), 3.5, (1, 0.65, 0.35))
    chao((0.75, 0.6, 0.3))
    bola('sol', 30, (0, 400, 40), mat('solF', (1, 0.6, 0.2), emis=6))
    rocha = mat('rochaF', (0.5, 0.38, 0.3), rug=0.9)
    r_ = bola('rochedo', 6, (0, 8, 0), rocha); r_.scale = (1.4, 1, 0.9)
    leao = bichinho((0.95, 0.65, 0.25), 2.2); leao.location = (0, 7, 4.8)
    filho(leao, toro('juba', 1.7, 0.75, (0, 0, 0), mat('juba', (0.6, 0.3, 0.1)), rot=(R(90), 0, 0)), (0, -0.4, 2.2))
    cub = bichinho((1, 0.75, 0.4), 0.9); cub.location = (-3, -3, 0)
    for k in range(10):
        x = random.choice((-1, 1)) * random.uniform(14, 40); y = random.uniform(10, 80)
        cilindro('acacia', 0.4, 5, (x, y, 2.5), mat('troncoF', (0.35, 0.22, 0.15)), v=8)
        c_ = bola('copaF', 3.5, (x, y, 5.6), mat('copaF', (0.3, 0.4, 0.15))); c_.scale = (1.4, 1.4, 0.35)
    camera((6, -16, 3.5), (0, 6, 6), 26); still('filhote', 1, -0.3)

def capa_lendas():  # Noites das Lendas: fogueira na mata à noite, olhos no escuro e a serpente de fogo
    limpar(); random.seed(17); mundo((0.0, 0.01, 0.04), (0.02, 0.03, 0.08), 0.4)
    bpy.ops.object.light_add(type='SUN', rotation=(R(60), 0, R(70))); l = bpy.context.active_object.data; l.energy = 0.3; l.color = (0.4, 0.5, 1)
    chao((0.1, 0.15, 0.08))
    for k in range(8):
        a = k / 8 * 6.28; cilindro('lenha', 0.25, 3, (math.cos(a) * 0.8, math.sin(a) * 0.8, 0.5), mat('lenha', (0.3, 0.18, 0.1)), rot=(R(70), 0, a), v=8)
    fogo = mat('fogoL', (1, 0.45, 0.1), emis=12)
    for k in range(7):
        cone('chama', 0.9 - k * 0.08, 0, 2.5 + k * 0.3, (random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4), 1.5), fogo, v=10)
    luz_ponto((0, 0, 2.5), (1, 0.55, 0.2), 6000, 1)
    for k, a in enumerate((-2.2, -1.2, -0.3, 0.6, 1.5)):
        h, p = boneco((math.cos(a) * 5, math.sin(a) * 5, 0), [(0.9, 0.2, 0.2), (0.2, 0.5, 0.95), (0.95, 0.8, 0.2), (0.3, 0.8, 0.4), (0.7, 0.3, 0.8)][k], a + R(90))
    for k in range(30):
        x = random.uniform(-30, 30); y = random.uniform(8, 40)
        cilindro('arvore', 0.6, 14, (x, y, 7), mat('arvL', (0.05, 0.06, 0.04)), v=8)
        cone('pinheiro', 3, 0, 10, (x, y, 12), mat('pinL', (0.04, 0.09, 0.05)), v=10)
    olho = mat('olhoL', (1, 0.15, 0.05), emis=15)
    for (x, y, z) in ((-8, 14, 3), (9, 18, 4), (-2, 26, 6)):
        for s in (-1, 1): bola('olhoL', 0.18, (x + s * 0.45, y, z), olho)
    boi = mat('boitata', (0.2, 0.7, 1), emis=10)
    for i in range(22):
        t = i / 21; bola('boitata', 1.1 - t * 0.7, (-14 + t * 26, 20 + math.sin(t * 6) * 3, 9 + math.sin(t * 3.5) * 3), boi)
    camera((3, -14, 5), (0, 8, 4), 24); still('lendas', 1, 0.2)

def capa_resgate():  # Roubo Selvagem: bicho raro na jaula, jogador correndo com o ovo, laser
    limpar(); random.seed(18); ceu_dia(); chao((0.35, 0.65, 0.3))
    grade = mat('grade', (0.75, 0.75, 0.8), metal=0.8, rug=0.3)
    caixa('base_jaula', (7, 7, 0.5), (0, 10, 0.25), grade); caixa('teto_jaula', (7, 7, 0.4), (0, 10, 7), grade)
    for i in range(8):
        for (x, y) in ((-3.3 + i * 0.94, 6.7), (-3.3 + i * 0.94, 13.3)): cilindro('barra', 0.12, 6.6, (x, y, 3.6), grade, v=8)
    raro = bichinho((0.6, 0.3, 1), 1.8); raro.location = (0, 10, 0.5)
    luz_ponto((0, 10, 5), (0.7, 0.4, 1), 2500, 1)
    h, p = boneco((-4, -2, 0), (0.95, 0.35, 0.2), R(150)); h.rotation_euler = (R(-12), 0, R(150))
    p[4].rotation_euler = (R(50), 0, 0); p[5].rotation_euler = (R(-50), 0, 0); p[2].rotation_euler = (R(180), 0, 0); p[3].rotation_euler = (R(180), 0, 0)
    ovo = bola('ovoR', 1.2, (-4, -2.2, 7.8), mat('ovoRM', (0.4, 0.9, 1), emis=1.5)); ovo.scale = (1, 1, 1.3)
    lz = mat('laser', (1, 0.1, 0.1), emis=12)
    for z in (1, 2.2, 3.4):
        caixa('laser', (14, 0.12, 0.12), (6, -8, z), lz)
    camera((10, -20, 6), (-1, 2, 4), 26); still('resgate', 1, -0.7)

def capa_pequenas():  # Pequenas Lendas: dragãozinho, raposa de 3 caudas e casa se montando
    limpar(); random.seed(19); mundo((0.45, 0.7, 1.0), (1, 0.85, 0.9), 0.85); sol((R(50), 0, R(-35)), 4)
    chao((0.4, 0.78, 0.4))
    caixa('casa', (9, 7, 5.5), (2, 12, 2.75), mat('casaP', (1, 0.85, 0.6)))
    cone('telhadoP', 7, 0, 3.6, (2, 12, 7.3), mat('telhaP', (0.9, 0.35, 0.35)), rot=(0, 0, R(45)), v=4)
    ouro = mat('ouroP', (1, 0.8, 0.3), emis=3)
    for k in range(8):
        caixa('peca', (1.5, 1.5, 0.4), (2 + random.uniform(-6, 6), 8 + random.uniform(-2, 2), 9 + k * 1.2), ouro, rot=(random.uniform(0, 3), random.uniform(0, 3), 0))
    drag = bichinho((0.35, 0.8, 0.45), 1.6); drag.location = (-4, 0, 0)
    for s in (-1, 1):
        filho(drag, cone('asa', 1.2, 0, 2.2, (0, 0, 0), mat('asa', (0.2, 0.6, 0.35)), rot=(0, R(s * 70), 0), v=3), (s * 1.6, 0.6, 2.2))
    rap = bichinho((1, 0.55, 0.2), 1.4); rap.location = (3.5, -1, 0)
    for k in (-1, 0, 1):
        c_ = filho(rap, bola('cauda', 0.6, (0, 0, 0), mat('caudaR', (1, 0.95, 0.9), emis=0.5)), (k * 0.9, 1.6, 1.8 + abs(k) * -0.3)); c_.scale = (0.8, 0.8, 1.8)
    boneco((0, -4, 0), (0.6, 0.35, 0.9), 0)
    camera((8, -18, 5), (0, 2, 3), 28); still('pequenas', 1, -0.7)

ANTIGOS = {'alfa': capa_alfa, 'kraken': capa_kraken, 'aura': capa_aura, 'bairro': capa_bairro, 'flop': capa_flop,
           'filhote': capa_filhote, 'lendas': capa_lendas, 'resgate': capa_resgate, 'pequenas': capa_pequenas}
os.makedirs(SAIDA, exist_ok=True)
if JOGO in NOVOS: capa_nova(JOGO)
elif JOGO == 'borrao': capa_borrao()
else: ANTIGOS[JOGO]()

# Cenarios COMPLETOS em Blender para o short da sala de expulsao (Gibson 03/12: "o cenario todo modelado em 3D no Blender")
# blender -b --python blender/cenarios_toquio.py -> kit/room_rua_toquio.glb, kit/room_tribunal.glb (e o teto do escritorio em objetos_escritorio.py)
# Convencao de sala (igual a room_escritorio): chao em y=0, parede do fundo em z=zb, frente aberta para a camera (z+).
import sys, os, math as m, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
R = random.Random(7)

SO = os.environ.get('SO', '')
# ================= RUA DE TOQUIO =================
if SO != 'tribunal':
  novo('room_rua_toquio')
  W, D, zb = 44.0, 18.0, -6.0
  ASF, FAIXA, CALC, GUIA = '#4a4e57', '#f2f2ee', '#b9bcc2', '#8d9098'
  caixa((0, 0.0, zb + D / 2 + 2), (W, 0.1, D + 8), ASF)   # topo em y=0.05: acima do chao do motor (sem tremido)                                         # asfalto
  for x in range(-20, 21, 4): caixa((x, 0.055, zb + 9.0), (2.0, 0.01, 0.18), FAIXA)               # faixa tracejada do meio
  for i in range(9): caixa((-2.4 + i * 0.6, 0.056, zb + 12.5), (0.36, 0.01, 2.6), FAIXA)           # faixa de pedestres
  caixa((0, 0.056, zb + 4.6), (W, 0.01, 0.12), '#e8c94a')                                          # linha amarela junto a calcada
  caixa((0, 0.08, zb + 2.0), (W, 0.16, 4.0), CALC); caixa((0, 0.09, zb + 4.02), (W, 0.18, 0.12), GUIA)   # calcada + guia
  for i in range(int(W / 0.8)): caixa((-W / 2 + i * 0.8 + 0.4, 0.165, zb + 2.0), (0.02, 0.005, 4.0), '#a6a9b0')   # juntas do piso
  # predios do fundo: larguras e alturas variadas, janelas em grade, placas verticais com cor
  PRED = ['#d9d2c3', '#c4c8ce', '#e9e6df', '#b7a493', '#9fa7b1', '#d6c7a9', '#c9b8b0']
  x = -W / 2
  while x < W / 2 - 2:
      w = R.choice((4.5, 5.5, 6.5, 7.5)); h = R.choice((11, 14, 17, 20, 24, 28)); c = R.choice(PRED); cx = x + w / 2
      caixa((cx, h / 2, zb - 1.5), (w - 0.15, h, 3.0), c)
      caixa((cx, h + 0.2, zb - 1.5), (w - 0.05, 0.4, 3.1), '#8b8f96')                              # platibanda
      for fy in range(1, int(h / 2.2)):
          for fx in range(int((w - 1) / 1.3)):
              caixa((x + 0.9 + fx * 1.3, 2.6 + fy * 2.2 - 1.1, zb + 0.02), (0.8, 1.1, 0.06), '#3f5f86' if R.random() > 0.15 else '#c9b77a')
      # loja no terreo com vitrine iluminada e toldo
      caixa((cx, 1.35, zb + 0.03), (w - 1.0, 1.9, 0.05), R.choice(('#c9d8e4', '#d8cdb4', '#b8c9d6')))   # vitrine SEM brilho (o brilho estourava e apagava os personagens)
      caixa((cx, 2.55, zb + 0.5), (w - 0.6, 0.35, 1.0), R.choice(('#1f8a4c', '#d8282f', '#2a5fb0', '#f0a020')), rot=(0.25, 0, 0))   # toldo
      if R.random() > 0.35:                                                                         # placa vertical (tipo letreiro japones)
          sc = R.choice(('#d8282f', '#f0c020', '#2a5fb0', '#ffffff')); sx = cx + R.choice((-1, 1)) * (w / 2 - 0.6)
          caixa((sx, 7.0, zb + 0.35), (0.9, 5.0, 0.3), sc)
          for k in range(4): caixa((sx, 5.2 + k * 1.15, zb + 0.52), (0.5, 0.5, 0.04), '#26282d' if sc != '#26282d' else '#ffffff')
      x += w
  # predios das laterais (fecham a rua)
  for sx in (-1, 1):
      for k in range(3):
          h = (16, 22, 13)[k]; caixa((sx * (W / 2 + 2.5), h / 2, zb + 2 + k * 6), (5.0, h, 5.8), PRED[(k + (sx > 0) * 2) % len(PRED)])
          for fy in range(1, int(h / 2.2)):
              for fz in range(4): caixa((sx * (W / 2 - 0.02), 1.5 + fy * 2.2, zb + 0.2 + k * 6 + fz * 1.3), (0.06, 1.1, 0.8), '#3f5f86')
  # maquinas de venda (vermelha/azul/branca) na calcada
  for i, (vx, vc) in enumerate(((-9.6, '#d8282f'), (-8.7, '#2a5fb0'), (6.2, '#f4f4f0'), (13.4, '#d8282f'))):
      caixa((vx, 0.97, zb + 0.75), (0.85, 1.6, 0.75), vc); luz(True); caixa((vx, 1.25, zb + 1.14), (0.7, 0.8, 0.02), '#e6f2ff'); luz(False)
      for r_ in range(3): caixa((vx, 1.0 + r_ * 0.25, zb + 1.16), (0.6, 0.08, 0.02), '#ffcc33')
  # postes com fios (classicos de Toquio)
  for px in (-14.0, -3.5, 7.0, 17.5):
      cil((px, 4.6, zb + 3.6), 0.13, 9.2, '#9a9ea6'); caixa((px, 8.6, zb + 3.6), (1.8, 0.12, 0.12), '#8a8e96'); caixa((px, 7.9, zb + 3.6), (1.3, 0.1, 0.1), '#8a8e96')
      cil((px + 0.5, 7.4, zb + 3.6), 0.22, 0.6, '#7c8088')                                         # transformador
  for py in (8.68, 7.98):
      for a, b in zip((-14.0, -3.5, 7.0), (-3.5, 7.0, 17.5)):
          tubo([(a + 0.8, py, zb + 3.6), ((a + b) / 2, py - 0.5, zb + 3.6), (b - 0.8, py, zb + 3.6)], 0.025, '#26282d')
  # semaforo e placa de pedestre
  cil((-4.6, 2.2, zb + 11.0), 0.08, 4.4, '#9a9ea6'); caixa((-4.6, 4.1, zb + 11.0), (0.4, 1.0, 0.3), '#3a3d42')
  luz(True); bola((-4.6, 4.4, zb + 11.17), 0.11, '#3ad060'); luz(False); bola((-4.6, 4.08, zb + 11.17), 0.11, '#6b5a20'); bola((-4.6, 3.76, zb + 11.17), 0.11, '#5a2020')
  # arvores em canteiros
  for tx in (-17.0, 12.5):
      caixa((tx, 0.3, zb + 3.2), (1.1, 0.3, 1.1), '#8d9098'); cil((tx, 1.4, zb + 3.2), 0.12, 2.2, '#6b4a2a')
      bola((tx, 3.0, zb + 3.2), 1.1, '#4f8f4a', achata=0.85); bola((tx + 0.4, 3.5, zb + 3.0), 0.7, '#5ea356')
  # ceu ao fundo (painel grande, sem buraco nenhum atras dos predios)
  caixa((0, 30, zb - 14), (140, 70, 0.2), '#a9d3ee'); caixa((0, 6, zb - 13.8), (140, 12, 0.2), '#d9ecf7')
  for cx_, cy_ in ((-30, 36), (-8, 42), (18, 34), (40, 40)): bola((cx_, cy_, zb - 13.5), 3.0, '#ffffff', achata=0.45, esc=(2.5, 1, 1))
  fim(0.004)

# ================= TRIBUNAL (sala de audiencia em Toquio) =================
novo('room_tribunal')
W, D, H, zb = 24.0, 13.0, 7.5, -4.2
MAD, MAD2, MADE, PAR = '#b98a5a', '#a87a4c', '#6e4524', '#e9dfcc'
for i in range(int(W / 0.6)): caixa((-W / 2 + i * 0.6 + 0.3, -0.03, zb + D / 2), (0.58, 0.06, D), (MAD, MAD2)[i % 2])   # piso de tabua
caixa((0, H / 2, zb - 0.15), (W, H, 0.3), PAR)                                                    # parede do fundo
for i in range(int(W / 0.8)): caixa((-W / 2 + i * 0.8 + 0.4, 1.6, zb + 0.02), (0.74, 3.2, 0.04), (MAD, MAD2)[i % 2])   # lambri
caixa((0, 3.25, zb + 0.05), (W, 0.12, 0.08), MADE)
for sx in (-1, 1): caixa((sx * (W / 2 + 0.15), H / 2, zb + D / 2), (0.3, H, D), PAR)
caixa((0, H + 0.1, zb + D / 2), (W + 0.6, 0.2, D), '#f4f2ec')                                    # teto
luz(True)
for lx in (-7, 0, 7):
    for lz in (2.5, 7.0): caixa((lx, H - 0.02, zb + lz), (3.0, 0.04, 0.8), '#fffaf0')            # luminarias
luz(False)
# emblema dourado na parede atras dos juizes
torno((0, 5.6, zb + 0.06), [(0.0, 0), (0.75, 0), (0.75, 0.08), (0.0, 0.08)], '#d8b04a'); bola((0, 5.6, zb + 0.16), 0.22, '#f0d070')
for k in range(8): a = k * m.pi / 4; bola((0.48 * m.cos(a), 5.6 + 0.48 * m.sin(a), zb + 0.14), 0.16, '#e8c45a', achata=0.4)
# estrado e bancada dos juizes
caixa((0, 0.3, zb + 1.6), (10.0, 0.6, 2.8), MADE)
caixa((0, 1.25, zb + 2.75), (9.0, 1.3, 0.5), MADE); caixa((0, 1.92, zb + 2.6), (9.2, 0.06, 0.9), '#5a3820')
for jx in (-2.6, 0, 2.6): caixa((jx, 1.6, zb + 1.1), (0.9, 2.0, 0.25), '#3a2416'); caixa((jx, 0.95, zb + 1.45), (0.8, 0.15, 0.7), '#3a2416')   # cadeiras de encosto alto
# bancada da testemunha (centro) e mesas das partes (laterais, viradas para o centro)
for sx in (-1, 1):
    caixa((sx * 5.8, 0.75, zb + 5.0), (0.9, 0.05, 3.2), MADE); [caixa((sx * 5.8 + dx, 0.37, zb + 5.0 + dz), (0.05, 0.74, 0.05), MADE) for dx in (-0.4, 0.4) for dz in (-1.5, 1.5)]
    for dz in (-0.8, 0.8): caixa((sx * 6.6, 0.48, zb + 5.0 + dz), (0.5, 0.06, 0.5), '#3a3d42'); caixa((sx * 6.85, 0.8, zb + 5.0 + dz), (0.06, 0.6, 0.5), '#3a3d42')
    caixa((sx * 5.8 - sx * 0.1, 0.79, zb + 4.6), (0.3, 0.02, 0.22), '#f4f4f0')                   # papeis
# grade da plateia + bancos
caixa((0, 0.9, zb + 8.0), (W - 2, 0.08, 0.08), MADE)
for i in range(-11, 12): cil((i * 1.0, 0.45, zb + 8.0), 0.03, 0.9, MADE)
for sx in (-1, 1):
    for r_ in range(2): caixa((sx * 6.0, 0.45, zb + 9.2 + r_ * 1.3), (8.0, 0.08, 0.5), MAD); caixa((sx * 6.0, 0.8, zb + 9.45 + r_ * 1.3), (8.0, 0.6, 0.06), MAD)
fim(0.004)
print('OK cenarios toquio')

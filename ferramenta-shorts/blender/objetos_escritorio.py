# Escritorio japones moderno (short da "sala de expulsao"): sala + moveis e objetos. blender -b --python blender/objetos_escritorio.py
# Saida: web/assets/library/kit/{room_escritorio, mesa_trabalho, mesa_vazia, cadeira_escritorio, caixa_papelao, livro_lei, relogio_parede}.glb
import sys, os, math as m; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *

PAR, PAR2, PISO_A, PISO_B, JUNTA, ROD = '#e6e2d8', '#d6d1c4', '#8e99a6', '#7f8a97', '#5d6670', '#6b6f78'
CINZA, PRETO, BRANCO, AZUL = '#9aa0a8', '#26282d', '#f4f4f0', '#5a8fd0'

def relogio(c, r=0.55):
    cil((c[0], c[1], c[2]), r, 0.1, PRETO, rot=(m.pi / 2, 0, 0), lados=32)                     # aro
    cil((c[0], c[1], c[2] + 0.04), r * 0.88, 0.04, BRANCO, rot=(m.pi / 2, 0, 0), lados=32)      # mostrador
    for k in range(12):
        a = k * m.pi / 6; caixa((c[0] + r * 0.74 * m.sin(a), c[1] + r * 0.74 * m.cos(a), c[2] + 0.07), (0.05, 0.13 if k % 3 == 0 else 0.07, 0.02), PRETO, rot=(0, 0, 0))
    caixa((c[0] + 0.12, c[1] + 0.12, c[2] + 0.09), (0.05, 0.4, 0.02), PRETO, rot=(0, -m.radians(45), 0))   # ponteiros (3h40)
    caixa((c[0] - 0.05, c[1] - 0.18, c[2] + 0.1), (0.035, 0.5, 0.02), '#d8282f', rot=(0, m.radians(160), 0))
    bola((c[0], c[1], c[2] + 0.11), 0.04, PRETO)

# ---------------- sala ----------------
novo('room_escritorio')
W, D, H, zb = 30.0, 12.0, 9.0, -4.2
caixa((0, -0.05, zb + D / 2), (W, 0.1, D), JUNTA)
for i in range(int(W / 1.2)):                                   # carpete em placas
    for j in range(int(D / 1.2)):
        caixa((-W / 2 + (i + 0.5) * 1.2, 0.0, zb + (j + 0.5) * 1.2), (1.16, 0.04, 1.16), (PISO_A, PISO_B)[(i + j) % 2])
caixa((0, H / 2, zb - 0.15), (W, H, 0.3), PAR); caixa((0, 0.25, zb + 0.03), (W, 0.5, 0.08), ROD)
caixa((0, 4.6, zb + 0.02), (W, 0.1, 0.06), ROD); caixa((0, (4.6 + H) / 2, zb + 0.01), (W, H - 4.6, 0.04), PAR2)
for sx in (-1, 1): caixa((sx * (W / 2 + 0.15), H / 2, zb + D / 2), (0.3, H, D), PAR2)
# janela com persiana e predios ao longe
wx = -5.2; caixa((wx, 3.0, zb + 0.05), (3.4, 2.8, 0.12), CINZA); caixa((wx, 3.0, zb + 0.09), (3.1, 2.5, 0.08), '#a9d3ee')
for k, (bx, bh) in enumerate(((-6.3, 1.2), (-5.6, 1.9), (-4.9, 1.4), (-4.2, 2.1))): caixa((bx, 1.75 + bh / 2, zb + 0.11), (0.6, bh, 0.04), '#7f98b0')
for k in range(9): caixa((wx, 4.1 - k * 0.27, zb + 0.16), (3.1, 0.07, 0.04), '#eef0f2')
# relogio grande, porta, quadro branco vazio, cartaz
relogio((0.2, 5.4, zb + 0.05))
dx = 7.2; caixa((dx, 2.1, zb + 0.05), (2.2, 4.2, 0.12), CINZA); caixa((dx, 2.05, zb + 0.1), (1.8, 3.9, 0.1), '#b8bec6'); caixa((dx - 0.65, 2.0, zb + 0.2), (0.3, 0.07, 0.1), PRETO)
caixa((3.4, 3.2, zb + 0.05), (2.6, 1.6, 0.08), CINZA); caixa((3.4, 3.2, zb + 0.09), (2.4, 1.4, 0.06), BRANCO); caixa((2.6, 2.5, zb + 0.14), (0.6, 0.08, 0.12), PRETO)
caixa((-1.9, 3.5, zb + 0.05), (1.2, 1.6, 0.06), '#d8282f'); caixa((-1.9, 3.5, zb + 0.08), (0.5, 0.5, 0.04), BRANCO)
# divisorias de baia nas laterais
for sx in (-1, 1): caixa((sx * 11.5, 0.75, zb + 3.0), (0.1, 1.5, 4.0), '#9fb4c8'); caixa((sx * 11.5, 1.52, zb + 3.0), (0.14, 0.06, 4.0), CINZA)
# teto com luminarias (sala fechada: nada de ceu aparecendo)
caixa((0, H + 0.1, zb + D / 2), (W + 0.6, 0.2, D), '#eeeeea')
luz(True)
for lx in (-10, -5, 0, 5, 10):
    for lz in (2.0, 6.0, 10.0): caixa((lx, H - 0.02, zb + lz), (2.4, 0.04, 0.5), '#fbfbff')
luz(False)
fim(0.01)

# ---------------- mesa com computador ----------------
novo('mesa_trabalho')
caixa((0, 0.74, 0), (1.6, 0.05, 0.8), '#c9b48f'); [caixa((sx * 0.74, 0.36, sz * 0.34), (0.05, 0.72, 0.05), CINZA) for sx in (-1, 1) for sz in (-1, 1)]
caixa((0.45, 0.45, 0), (0.5, 0.55, 0.7), '#b8bec6')                                   # gaveteiro
caixa((0, 1.13, -0.2), (0.75, 0.46, 0.04), PRETO); caixa((0, 1.13, -0.177), (0.68, 0.39, 0.02), '#3d7cc9')   # monitor
caixa((0, 0.86, -0.22), (0.06, 0.2, 0.05), PRETO); caixa((0, 0.775, -0.22), (0.26, 0.02, 0.18), PRETO)
caixa((0, 0.775, 0.12), (0.5, 0.025, 0.16), '#3a3d42')                                 # teclado
cil((-0.55, 0.82, 0.1), 0.05, 0.12, BRANCO); cil((-0.55, 0.88, 0.1), 0.042, 0.01, '#6a3a1a')   # caneca de cafe
caixa((-0.5, 0.775, -0.2), (0.3, 0.03, 0.22), BRANCO); caixa((-0.5, 0.8, -0.2), (0.3, 0.03, 0.22), '#f2ecd8')  # papeis
fim(0.006)

# ---------------- mesa vazia (a mesa da sala de expulsao) ----------------
novo('mesa_vazia')
caixa((0, 0.74, 0), (1.4, 0.05, 0.7), '#b9b2a6'); [caixa((sx * 0.64, 0.36, sz * 0.29), (0.05, 0.72, 0.05), CINZA) for sx in (-1, 1) for sz in (-1, 1)]
caixa((0.35, 0.775, -0.1), (0.24, 0.02, 0.3), BRANCO)                                  # uma folha em branco
tubo([(-0.4, 0.77, -0.25), (-0.2, 0.77, -0.1), (-0.25, 0.77, 0.1), (-0.05, 0.77, 0.2)], 0.012, PRETO)   # cabo solto, sem computador
fim(0.006)

# ---------------- cadeira ----------------
novo('cadeira_escritorio')
caixa((0, 0.5, 0), (0.55, 0.08, 0.52), PRETO); caixa((0, 0.92, -0.24), (0.52, 0.7, 0.07), PRETO, rot=(-0.08, 0, 0))
cil((0, 0.27, 0), 0.03, 0.42, CINZA)
for k in range(5): a = k * 2 * m.pi / 5; caixa((0.17 * m.cos(a), 0.06, 0.17 * m.sin(a)), (0.34, 0.04, 0.05), CINZA, rot=(0, 0, a)); bola((0.32 * m.cos(a), 0.03, 0.32 * m.sin(a)), 0.035, PRETO)
fim(0.008)

# ---------------- caixa de papelao com as coisas da mesa ----------------
novo('caixa_papelao')
caixa((0, 0.2, 0), (0.6, 0.4, 0.42), '#b8894f'); caixa((0, 0.41, 0.2), (0.6, 0.02, 0.06), '#a07440')
caixa((-0.1, 0.48, 0), (0.25, 0.2, 0.03), '#3a3d42'); caixa((-0.1, 0.48, 0.018), (0.19, 0.14, 0.01), '#9cc7e8')    # porta-retrato
cil((0.17, 0.47, 0.05), 0.05, 0.14, BRANCO); bola((0.15, 0.56, -0.1), 0.08, '#4a9a5a', achata=0.8)                 # caneca e plantinha
fim(0.006)

# ---------------- livro da lei trabalhista ----------------
novo('livro_lei')
caixa((0, 0.12, 0), (0.9, 0.24, 0.65), '#7a1f2b'); caixa((0.02, 0.12, 0), (0.86, 0.2, 0.63), '#f2ecd8'); caixa((-0.44, 0.12, 0), (0.05, 0.25, 0.66), '#5a1520')
caixa((0, 0.245, 0), (0.5, 0.01, 0.2), '#e8c45a'); caixa((0, 0.245, 0.17), (0.3, 0.01, 0.05), '#e8c45a')
fim(0.006)

# ---------------- relogio de parede (objeto solto, para close) ----------------
novo('relogio_parede')
caixa((0, 1.2, -0.08), (1.6, 2.4, 0.08), PAR)                                           # pedaco de parede atras
relogio((0, 1.4, 0.0), 0.6)
fim(0.005)

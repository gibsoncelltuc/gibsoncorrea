# Canal E SE, piloto "meia tonelada de ferro": blender -b --python blender/objetos_whatif_pesos.py
# Saida: web/assets/library/kit/{argola_ferro, bigorna, poste_cais, barco_pesca, room_forja}.glb
import sys, os, math as m; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *

FERRO, FERRO2, REBITE, MAD, MAD2, CORDA = '#3b3d42', '#55585f', '#7c7f86', '#7a5233', '#5e3d25', '#c9a66b'

def argola(c, r=0.5, alt=0.42):   # argola grossa de ferro com rebites e solda (elo de ancora derretido)
    torno(c, [(r, -alt / 2), (r * 1.06, -alt / 2 + 0.05), (r * 1.06, alt / 2 - 0.05), (r, alt / 2)], FERRO, lados=28, tampa=False)
    torno(c, [(r * 0.72, -alt / 2), (r * 0.72, alt / 2)], FERRO2, lados=28, tampa=False)
    for y in (-alt / 2, alt / 2):   # tampas em coroa (anel cheio)
        for k in range(28):
            a = k * 2 * m.pi / 28; caixa((c[0] + r * 0.86 * m.cos(a), c[1] + y, c[2] + r * 0.86 * m.sin(a)), (r * 0.36, 0.03, r * 0.2), FERRO, rot=(0, -a, 0))
    for k in range(10):
        a = k * 2 * m.pi / 10
        for y in (-alt / 3.2, alt / 3.2): bola((c[0] + r * 1.07 * m.cos(a), c[1] + y, c[2] + r * 1.07 * m.sin(a)), 0.035, REBITE)
    caixa((c[0] + r * 1.08, c[1], c[2]), (0.06, alt * 0.9, 0.12), FERRO2)   # costura da solda

# ---------- argola (objeto heroi) ----------
novo('argola_ferro'); argola((0, 0.21, 0)); fim()

# ---------- bigorna ----------
def bigorna(c, s=1.0):
    x, y, z = c
    caixa((x, y + 0.35 * s, z), (0.9 * s, 0.7 * s, 0.7 * s), MAD2)                       # toco de madeira
    caixa((x, y + 0.78 * s, z), (0.45 * s, 0.18 * s, 0.4 * s), FERRO)                     # pe
    caixa((x, y + 0.92 * s, z), (0.3 * s, 0.14 * s, 0.26 * s), FERRO)                     # cintura
    caixa((x, y + 1.06 * s, z), (1.0 * s, 0.16 * s, 0.36 * s), FERRO2)                    # mesa
    cil((x + 0.62 * s, y + 1.06 * s, z), 0.13 * s, 0.32 * s, FERRO2, raio_topo=0.02 * s, rot=(0, 0, -m.pi / 2))   # chifre
    caixa((x - 0.56 * s, y + 1.06 * s, z), (0.16 * s, 0.14 * s, 0.32 * s), FERRO2)
novo('bigorna'); bigorna((0, 0, 0)); fim()

# ---------- poste de amarracao do cais ----------
novo('poste_cais')
torno((0, 0, 0), [(0.32, 0), (0.34, 0.08), (0.24, 0.2), (0.22, 0.7), (0.34, 0.82), (0.34, 0.92), (0.0, 0.96)], FERRO, lados=24)
for k in range(3): torno((0, 0.32 + k * 0.12, 0), [(0.245, -0.05), (0.25, 0.05)], CORDA, lados=24, tampa=False)   # tres voltas de corda
tubo([(0.24, 0.44, 0), (0.8, 0.4, 0.1), (1.6, 0.3, 0.3), (2.6, 0.15, 0.5)], 0.045, CORDA)
fim()

# ---------- barco de pesca ----------
novo('barco_pesca')
L = 6.0
for i in range(12):   # casco de madeira em fatias (proa fina)
    t = i / 11; x = -L / 2 + t * L; w = 1.1 * (1 - max(0, t - 0.65) / 0.35 * 0.85)
    caixa((x, 0.45, 0), (L / 11 + 0.02, 0.9, w * 2), ('#b23a2e' if i % 2 else '#a5342a'))
    caixa((x, 0.95, 0), (L / 11 + 0.02, 0.12, w * 2 + 0.06), '#f1ece0')
caixa((0, 0.15, 0), (L * 0.95, 0.3, 1.4), '#2a3a52')
caixa((-1.2, 1.55, 0), (1.6, 1.1, 1.3), '#f1ece0'); caixa((-1.2, 2.15, 0), (1.8, 0.12, 1.5), '#2f5d8a')   # cabine
for dz in (-0.66, 0.66): caixa((-0.9, 1.65, dz), (0.5, 0.4, 0.02), '#a9d3ee')
cil((0.9, 2.4, 0), 0.06, 3.0, MAD); caixa((1.9, 1.2, 0), (0.6, 0.5, 1.0), '#6f8a5a')   # mastro e caixa de rede
tubo([(2.9, 1.0, 0), (3.6, 0.6, 0), (4.6, 0.1, 0.2)], 0.04, CORDA)
fim()

# ---------- oficina do ferreiro (sala; chao y=0, parede ao fundo z=zb, frente aberta) ----------
novo('room_forja')
W, D, H, zb = 26.0, 12.0, 8.0, -4.2
caixa((0, -0.05, zb + D / 2), (W, 0.1, D), '#4a3f36')
for i in range(int(W / 1.3)):
    for j in range(int(D / 1.3)): caixa((-W / 2 + (i + 0.5) * 1.3, 0.0, zb + (j + 0.5) * 1.3), (1.26, 0.04, 1.26), ('#6b5d50', '#5f5246')[(i + j) % 2])
for k in range(int(H / 0.6)):   # parede de pedra em fiadas
    for i in range(int(W / 1.4) + 1): caixa((-W / 2 + i * 1.4 + (0.7 if k % 2 else 0), 0.3 + k * 0.6, zb - 0.15), (1.36, 0.56, 0.3), ('#8a8178', '#7d746b', '#968c82')[(i + k) % 3])
for sx in (-1, 1): caixa((sx * (W / 2 + 0.15), H / 2, zb + D / 2), (0.3, H, D), '#7d746b')
caixa((0, H + 0.1, zb + D / 2), (W + 0.6, 0.2, D), MAD2)
for x in range(-12, 13, 3): caixa((x, H - 0.2, zb + D / 2), (0.3, 0.3, D), MAD)   # vigas
# forja de tijolo com brasa
fx = -6.5; caixa((fx, 0.6, zb + 1.2), (3.2, 1.2, 2.0), '#8c4a32'); caixa((fx, 1.25, zb + 1.2), (2.6, 0.1, 1.5), '#2a2120')
luz(True); caixa((fx, 1.33, zb + 1.2), (1.8, 0.08, 1.0), '#ff7a1c'); bola((fx, 1.4, zb + 1.2), 0.35, '#ffb347', achata=0.35); luz(False)
caixa((fx, 4.6, zb + 0.6), (1.6, 6.8, 1.2), '#7a4430', afina=0.6)   # chamine
caixa((fx + 2.3, 1.0, zb + 1.0), (0.6, 0.5, 0.6), '#5a3a26')        # fole
bigorna((-2.6, 0, zb + 3.0), 1.1)
# bancada, ferramentas penduradas, correntes de ancora
caixa((4.5, 1.0, zb + 0.9), (5.0, 0.12, 1.4), MAD); [caixa((4.5 + sx * 2.3, 0.5, zb + 0.9), (0.15, 1.0, 1.2), MAD2) for sx in (-1, 1)]
for k in range(6): cil((2.6 + k * 0.7, 3.4, zb + 0.08), 0.04, 1.0, FERRO2); caixa((2.6 + k * 0.7, 2.85, zb + 0.08), (0.25, 0.18, 0.06), FERRO)
for k in range(9): torno((9.5, 0.2 + k * 0.32, zb + 1.2), [(0.18, -0.06), (0.2, 0.06)], FERRO, lados=12, tampa=False) if k % 2 else caixa((9.5, 0.2 + k * 0.32, zb + 1.2), (0.42, 0.06, 0.14), FERRO)
argola((3.2, 1.27, zb + 0.9), r=0.36, alt=0.3); argola((4.4, 1.27, zb + 0.9), r=0.36, alt=0.3)
caixa((-10.5, 0.6, zb + 2.0), (1.4, 1.2, 1.4), '#5c6f7d'); caixa((-10.5, 1.21, zb + 2.0), (1.2, 0.02, 1.2), '#7fb3d0')   # tina de agua
luz(True)
for x in (-6, 0, 6): bola((x, H - 0.8, zb + 5.0), 0.25, '#ffd9a0')
luz(False)
fim()
print('OK objetos whatif pesos')

# OBJETOS EM DESTAQUE do video ww1en, com formas.py (liso e redondo, sem cara de caixote)
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
# biplano Sopwith Camel (1917): fuselagem fusiforme, 2 asas finas com pontas arredondadas, montantes, cocares RAF, helice, rodas
novo('v_ww1en_biplano')
bola((0, 1.2, 0), 1.0, '#7d7a4a', esc=(2.9, 0.46, 0.46))   # fuselagem DEITADA ao longo de x (frente = +x)
for y in (1.75, 0.8):
    bola((0.5, y, 0), 1.0, '#8c8a58', esc=(0.75, 0.05, 4.2))
for z in (-3.2, -1.1, 1.1, 3.2): cil((0.5, 1.27, z), 0.035, 0.95, '#5a4330', lados=6)
for z in (-2.7, 2.7):
    for r, c in ((0.52, '#26397a'), (0.36, '#f4f4f0'), (0.19, '#c8282f')): cil((0.5, 1.8 + (0.55 - r) * 0.03, z), r, 0.02, c, lados=18)
bola((-2.6, 1.35, 0), 0.5, '#8c8a58', esc=(0.6, 0.06, 1.6)); bola((-2.7, 1.7, 0), 0.45, '#7d7a4a', esc=(0.7, 1.0, 0.06))
bola((2.92, 1.2, 0), 0.16, '#b08a3c')
for z in (-0.65, 0.65): cil((1.3, 0.32, z), 0.3, 0.1, '#1b1b1b', rot=(math.pi / 2, 0, 0)); tubo([(1.3, 0.35, z * 0.9), (1.1, 0.85, z * 0.5)], 0.035, '#5a4330')
bola((0.9, 1.72, 0), 0.28, '#4a3426', esc=(1, 0.6, 1))
import bmesh as _bm; from mathutils import Matrix as _Mx
import formas as _fo; _gr = lambda: _bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-90), 3, 'Z'))   # nariz para +Z do motor
_gr(); peca('corpo')
bola((3.0, 1.2, 0), 1.25, '#5a4330', esc=(0.03, 0.1, 1.0)); _gr(); peca('propeller')   # helice separada: o motor gira
fim()
# tanque Mark I (objeto em destaque, liso): casco losangular feito de pecas chanfradas, esteira em volta, sponsons com canhao, rodas de direcao atras
novo('v_ww1en_tanque_heroi')
for z in (-1.2, 1.2):
    caixa((0, 0.55, z), (7.0, 0.9, 0.42), '#4f4e36'); caixa((0, 2.35, z), (5.8, 0.5, 0.42), '#4f4e36')
    caixa((3.55, 1.45, z), (1.0, 2.1, 0.42), '#4f4e36', rot=(0, 0, -0.45)); caixa((-3.45, 1.45, z), (0.9, 1.9, 0.42), '#4f4e36', rot=(0, 0, 0.35))
    caixa((0, 1.45, z), (6.4, 1.5, 0.4), '#6b6a4a')
    for i in range(13): cil((-3.0 + i * 0.5, 0.18, z), 0.12, 0.46, '#2f2f24', rot=(math.pi / 2, 0, 0), lados=8)
caixa((0, 1.5, 0), (5.6, 1.9, 2.0), '#625f42'); caixa((1.4, 2.7, 0), (1.4, 0.5, 1.5), '#6b6a4a')
for z in (-1.75, 1.75):
    caixa((0.3, 1.35, z), (2.0, 1.1, 0.7), '#6b6a4a', afina=0.85); cil((1.6, 1.5, z * 1.1), 0.09, 1.2, '#2e2e2a', rot=(0, 0, math.pi / 2), lados=10)
for z in (-0.5, 0.5): cil((-4.9, 0.55, z), 0.55, 0.18, '#2e2e2a', rot=(math.pi / 2, 0, 0), lados=16)
tubo([(-3.6, 0.7, 0), (-4.9, 0.6, 0)], 0.07, '#2e2e2a')
fim()

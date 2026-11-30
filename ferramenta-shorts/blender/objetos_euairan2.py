# 30/11: comboio de Soleimani destruido na estrada do aeroporto de Bagda (03/01/2020): sedan (Toyota Avalon) e van (Hyundai Starex) queimados -- lataria carbonizada, vidros estourados, teto amassado, rodas sem pneu
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
import formas as _fo, bmesh as _bm; from mathutils import Matrix as _Mx
def _gira(): _bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-90), 3, 'Z'))
CARV, FER, CINZA, BRASA = '#2a2624', '#4a3a30', '#6a625a', '#ff7a2a'
def _rodas(xs, z, r=0.34):
    for x in xs:
        for s in (-1, 1): cil((x, r, s * z), r, 0.22, '#3a3632', rot=(math.pi / 2, 0, 0)); cil((x, r, s * (z + 0.06)), r * 0.55, 0.1, FER, rot=(math.pi / 2, 0, 0))
novo('v_euairan_sedan_queimado')   # sedan de 4,9 m: capo, cabine baixa amassada, porta-malas aberto
caixa((0, 0.62, 0), (4.9, 0.55, 1.8), CARV, afina=0.96); caixa((1.7, 0.95, 0), (1.3, 0.12, 1.7), FER, rot=(0, 0, -0.06))
caixa((-0.2, 1.22, 0), (2.4, 0.5, 1.6), CARV, afina=0.78); caixa((-0.25, 1.5, 0), (1.9, 0.08, 1.4), CINZA, rot=(0.05, 0, 0.04))
for s in (-1, 1): caixa((-0.2, 1.2, s * 0.8), (2.0, 0.34, 0.02), '#151312')   # janelas estouradas (buraco preto)
caixa((-2.2, 1.05, 0), (0.5, 0.06, 1.6), FER, rot=(0, 0, 0.7))   # tampa do porta-malas levantada pela explosao
luz(True); bola((0.3, 1.05, 0), 0.4, BRASA, esc=(2.2, 0.35, 1.5)); luz(False)
_rodas((1.5, -1.5), 0.86); _gira(); fim()
novo('v_euairan_van_queimada')   # van Starex de 5,1 m: caixa alta, frente curta, teto rasgado
caixa((0, 1.05, 0), (5.1, 1.5, 1.9), CARV, afina=0.94); caixa((2.3, 0.8, 0), (0.7, 0.9, 1.85), FER, afina=0.8)
caixa((-0.3, 1.86, 0), (3.8, 0.1, 1.7), CINZA, rot=(0.08, 0, -0.05)); caixa((0.6, 1.95, 0.3), (1.0, 0.1, 0.8), FER, rot=(0.5, 0, 0.3))
for s in (-1, 1):
    for x in (-1.6, -0.3, 1.0): caixa((x, 1.35, s * 0.96), (1.0, 0.5, 0.02), '#151312')
luz(True); bola((-0.4, 1.4, 0), 0.5, BRASA, esc=(3.0, 0.6, 1.6)); luz(False)
_rodas((1.7, -1.7), 0.9); _gira(); fim()

# OBJETOS EM DESTAQUE do video euairan (formas.py, frente em +Z do motor): drone MQ-9 Reaper, caca F-15E, missil balistico
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
import formas as _fo, bmesh as _bm; from mathutils import Matrix as _Mx
def _gira(): _bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-90), 3, 'Z'))
novo('v_euairan_reaper')   # drone MQ-9: fuselagem fina com nariz bulboso, asa longa e reta, cauda em V, helice atras
bola((0, 1.0, 0), 1.0, '#9aa0a6', esc=(2.6, 0.34, 0.34)); bola((2.1, 1.1, 0), 0.45, '#9aa0a6', esc=(1.2, 0.8, 0.8))
caixa((0.2, 1.0, 0), (0.9, 0.06, 9.5), '#8a9096', afina=0.95)
for z in (-0.6, 0.6): caixa((-2.3, 1.3, z), (0.6, 0.05, 1.2), '#8a9096', rot=(0.6 if z > 0 else -0.6, 0, 0))
cil((-2.75, 1.0, 0), 0.06, 0.1, '#3a3a3a', rot=(0, 0, math.pi / 2)); bola((-2.8, 1.0, 0), 0.9, '#3a3a3a', esc=(0.03, 0.08, 1.0))
bola((1.4, 0.7, 0), 0.18, '#2a2a2a'); _gira(); fim()
novo('v_euairan_jato')   # caca F-15E: fuselagem, 2 derivas, asa em delta, entradas de ar
bola((0, 1.2, 0), 1.0, '#7a8288', esc=(3.6, 0.42, 0.55)); bola((2.2, 1.55, 0), 0.4, '#3a5a6a', esc=(1.4, 0.6, 0.7))
caixa((-0.4, 1.15, 0), (2.8, 0.08, 6.8), '#6f777d', afina=0.4); caixa((-2.8, 1.15, 0), (1.2, 0.06, 3.2), '#6f777d', afina=0.5)
for z in (-0.55, 0.55): caixa((-2.6, 1.9, z), (1.3, 1.3, 0.06), '#6f777d', afina=0.5); caixa((0.8, 1.0, z * 1.4), (2.0, 0.5, 0.4), '#5f676d')
cil((-3.6, 1.2, -0.3), 0.25, 0.4, '#3a3a3a', rot=(0, 0, math.pi / 2)); cil((-3.6, 1.2, 0.3), 0.25, 0.4, '#3a3a3a', rot=(0, 0, math.pi / 2))
_gira(); fim()
novo('v_euairan_missil')   # missil balistico subindo: corpo cilindrico, ogiva, aletas, chama
torno((0, 0, 0), [(0.01, 6.4), (0.3, 5.6), (0.42, 4.8), (0.42, 0.6), (0.38, 0.0)], '#e8e4da')
for a in range(4): t = a * math.pi / 2; caixa((math.cos(t) * 0.55, 0.5, math.sin(t) * 0.55), (0.5, 0.9, 0.06), '#5a6a4a', rot=(0, 0, t))
luz(True); bola((0, -0.8, 0), 0.5, '#ffb030', esc=(1, 2.2, 1)); bola((0, -1.6, 0), 0.35, '#ff6a20', esc=(1, 2, 1)); luz(False)
_bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-65), 3, 'X'))   # inclinado: voa com o nariz para a frente (+Z do motor)
fim()

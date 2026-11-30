# OBJETOS EM DESTAQUE do video ruaen (com formas.py, frente em +Z do motor): drone de ataque, drone naval, caminhao do comboio, tanque com "Z"
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
import formas as _fo, bmesh as _bm; from mathutils import Matrix as _Mx
def _gira(): _bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-90), 3, 'Z'))
novo('v_ruaen_drone')   # quadricoptero FPV
bola((0, 1.0, 0), 0.35, '#3a3d3a', esc=(1.4, 0.5, 1.0))
for dx, dz in ((0.6, 0.6), (0.6, -0.6), (-0.6, 0.6), (-0.6, -0.6)):
    tubo([(0, 1.0, 0), (dx, 1.02, dz)], 0.04, '#2a2a2a'); cil((dx, 1.08, dz), 0.08, 0.12, '#2a2a2a'); cil((dx, 1.16, dz), 0.34, 0.015, '#9aa0a0')
bola((0.42, 0.98, 0), 0.08, '#c8282f'); _gira(); fim()
novo('v_ruaen_drone_naval')   # lancha-drone (Magura): casco baixo e pontudo cinza, antena
bola((0, 0.3, 0), 1.0, '#6a7478', esc=(2.8, 0.32, 0.55)); bola((1.6, 0.45, 0), 0.3, '#5a6468', esc=(1.2, 0.5, 0.7)); cil((-1.2, 0.9, 0), 0.03, 0.9, '#2a2a2a')
_gira(); fim()
novo('v_ruaen_caminhao')   # caminhao militar do comboio (lona verde, cabine)
caixa((2.4, 1.5, 0), (2.0, 1.9, 2.4), '#55603f', afina=0.9); caixa((-1.3, 1.8, 0), (5.0, 2.2, 2.5), '#6b7350', afina=0.96); caixa((0.2, 0.75, 0), (7.6, 0.3, 2.2), '#2c2f24')
caixa((3.42, 1.8, 0), (0.05, 0.7, 1.9), '#9fb8c8'); _gira(); peca('corpo')
for k, x in enumerate((2.6, -0.6, -2.6)):
    for j, z in enumerate((-1.1, 1.1)): cil((x, 0.55, z), 0.55, 0.4, '#1f1f1f', rot=(math.pi / 2, 0, 0)); cil((x, 0.55, z * 1.1), 0.25, 0.05, '#6a6a5a', rot=(math.pi / 2, 0, 0)); _gira(); peca(f'wheel_{k}{j}')   # rodas giram no motor
fim()
novo('v_ruaen_tanque')   # T-72 com o "Z" branco
caixa((0, 1.0, 0), (6.6, 1.0, 3.4), '#4f5a3c', afina=0.92); torno((-0.4, 1.5, 0), [(1.5, 0), (1.45, 0.4), (1.1, 0.8)], '#56603f')
tubo([(0.9, 2.0, 0), (5.6, 2.05, 0)], 0.12, '#3a4230')
for z in (-1.6, 1.6):
    caixa((0, 0.55, z), (6.8, 0.9, 0.5), '#2c2f24')
    pass
for (x, y), (w, h, r) in (((-0.4, 2.15), (0.9, 0.08, 0)), ((-0.4, 1.75), (0.9, 0.08, 0)), ((-0.4, 1.95), (0.08, 0.5, 0.9))): caixa((x, y, -1.52), (w, h, 0.05), '#f4f4f0', rot=(0, 0, 0))
_gira(); peca('casco')
for z in (-1.6, 1.6):
    for i in range(6): cil((-2.6 + i * 1.05, 0.5, z * 1.01), 0.38, 0.52, '#3a3d30', rot=(math.pi / 2, 0, 0)); cil((-2.6 + i * 1.05, 0.5, z * 1.12), 0.16, 0.04, '#6a6a5a', rot=(math.pi / 2, 0, 0)); _gira(); peca(f'wheel_{int(z > 0)}{i}')   # rodas da lagarta giram
fim()

# OBJETOS EM DESTAQUE do video ww2en (avioes que voam pela cena), com formas.py -- nariz em +Z do motor (o motor vira o objeto na direcao do movimento)
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
import formas as _fo, bmesh as _bm; from mathutils import Matrix as _Mx
def _gira(): _bm.ops.rotate(_fo._S['bm'], verts=_fo._S['bm'].verts[:], cent=(0, 0, 0), matrix=_Mx.Rotation(math.radians(-90), 3, 'Z'))
def aviao(nome, corpo, asa, marca, kind):   # construido ao longo de x (frente = +x) e girado no fim
    novo(nome)
    bola((0, 1.2, 0), 1.0, corpo, esc=(3.2, 0.5, 0.5))
    if kind == 'spitfire': bola((0.4, 1.05, 0), 1.0, asa, esc=(0.95, 0.05, 5.4))   # asa eliptica
    elif kind == 'zero': bola((0.5, 1.05, 0), 1.0, asa, esc=(0.85, 0.05, 5.8))
    elif kind == 'stuka':   # Ju 87 Stuka: asa de gaivota invertida, trem fixo com carenagens, cabine comprida envidracada
        for sz in (-1, 1):
            caixa((0.4, 0.85, sz * 1.0), (1.3, 0.1, 2.1), asa, rot=(sz * 0.38, 0, 0)); caixa((0.35, 1.05, sz * 3.2), (1.1, 0.1, 2.7), asa, afina=0.8, rot=(-sz * 0.12, 0, 0))
            bola((0.9, 0.35, sz * 1.5), 0.32, corpo, esc=(1.6, 2.0, 0.7)); tubo([(0.9, 0.8, sz * 1.4), (0.9, 0.45, sz * 1.5)], 0.08, corpo)
        bola((0.2, 1.6, 0), 0.4, '#bcd3e0', esc=(3.0, 0.55, 0.7))
    else:   # He 111: bombardeiro bimotor com o nariz todo envidracado
        caixa((0.3, 1.1, 0), (1.6, 0.12, 10.5), asa, afina=0.9); [bola((0.9, 1.0, z), 0.4, corpo, esc=(1.8, 1, 1)) for z in (-2.6, 2.6)]; bola((3.0, 1.2, 0), 0.5, '#bcd3e0', esc=(0.9, 0.95, 0.95))
    bola((-2.9, 1.3, 0), 0.6, asa, esc=(0.6, 0.06, 2.0)); bola((-3.0, 1.75, 0), 0.5, asa, esc=(0.7, 1.0, 0.06))
    bola((0.7, 1.62, 0), 0.38, '#bcd3e0', esc=(1.4, 0.6, 0.7))
    bola((3.25, 1.2, 0), 0.18, '#3a3a3a')
    for z in (-2.4, 2.4):
        if marca == 'raf':
            for r, c in ((0.5, '#26397a'), (0.34, '#f4f4f0'), (0.17, '#c8282f')): cil((0.4, 1.12 + (0.5 - r) * 0.02, z), r, 0.02, c, lados=18)
        elif marca == 'jp': cil((0.5, 1.12, z), 0.48, 0.02, '#c8282f', lados=18)
        else: caixa((0.3, 1.14, z), (0.7, 0.02, 0.18), '#1a1a1a'); caixa((0.3, 1.14, z), (0.18, 0.02, 0.7), '#1a1a1a')
    for z in (-0.7, 0.7): cil((1.0, 0.35, z), 0.25, 0.1, '#1b1b1b', rot=(math.pi / 2, 0, 0)); tubo([(1.0, 0.4, z * 0.9), (0.9, 1.0, z * 0.5)], 0.04, '#3a3a3a')
    _gira(); peca('corpo'); bola((3.32, 1.2, 0), 1.3, '#3a3a3a', esc=(0.03, 0.08, 1.0)); _gira(); peca('propeller')   # helice separada: o motor gira
    fim()
aviao('v_ww2en_spitfire', '#6f7a4a', '#7d8656', 'raf', 'spitfire')
aviao('v_ww2en_zero', '#d8d4c4', '#cfcab8', 'jp', 'zero')
aviao('v_ww2en_bombardeiro', '#6a7068', '#5f655e', 'ger', 'bomb')
aviao('v_ww2en_stuka', '#5f6a5a', '#56604f', 'ger', 'stuka')

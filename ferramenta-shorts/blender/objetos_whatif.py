# OBJETOS EM DESTAQUE da serie WHAT IF (formas.py = formas redondas e chanfradas; x = comprimento, y = altura, z = profundidade; camera em +z)
# blender -b --python blender/objetos_whatif.py   (substitui as versoes de caixas de blender/v_whatif.py com o mesmo nome)
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
BLK, RED, WHT, BUFF, GOLD = '#1a1a1c', '#8a2a22', '#f2efe6', '#d9a54a', '#c9a04a'
novo('v_wif_titanic_navio')   # RMS Titanic (1912): casco preto afinando na proa, faixa dourada, fundo vermelho, superestrutura branca, 4 chamines amarelo-palha com topo preto, 2 mastros
caixa((0, 2.4, 0), (56, 4.4, 6.6), BLK, afina=0.96); cil((29.9, 2.4, 0), 3.81, 4.4, BLK, lados=3); cil((-28, 2.6, 0), 3.3, 4.0, BLK, lados=20)   # proa em cunha (prisma triangular), popa redonda
caixa((0, 0.4, 0), (57, 0.8, 6.4), RED); caixa((0, 4.62, 0), (58, 0.12, 6.8), GOLD)
caixa((-1, 5.6, 0), (42, 2.0, 6.0), WHT); caixa((-3, 7.3, 0), (32, 1.4, 5.4), WHT); caixa((15, 8.5, 0), (4, 1.0, 4.4), WHT)
for i in range(28): caixa((-19 + i * 1.4, 5.8, 3.02), (0.5, 0.45, 0.04), '#e8d8a0')
for x in (12, 3, -6, -15): cil((x, 11.3, 0), 1.5, 6.6, BUFF); cil((x, 14.9, 0), 1.56, 0.9, BLK)
for x, h in ((24, 14), (-24, 12)): cil((x, 4.6 + h / 2, 0), 0.16, h, '#6a5a48')
bola((24, 13.0, 0), 0.55, '#6a5a48')   # cesto da gavea (onde estava o vigia)
for i in range(8):
    for s in (-1, 1): bola((-14 + i * 4, 8.7, s * 2.6), 0.5, WHT, esc=(2.6, 0.7, 0.9))
fim()
novo('v_wif_titanic_sino')   # sino do cesto da gavea (objeto-heroi: "the lookout rang the bell")
torno((0, 0, 0), [(0.42, 0.0), (0.44, 0.06), (0.36, 0.2), (0.27, 0.45), (0.24, 0.62), (0.16, 0.7), (0.01, 0.72)], GOLD)
cil((0, 0.8, 0), 0.05, 0.16, '#6a5a48'); arco((0, 0.9, 0), 0.12, '#6a5a48', esp=0.03); bola((0, 0.05, 0), 0.08, '#8a6a2a')
fim()
novo('v_wif_hole_pa')   # pa de jardim (objeto-heroi): cabo de madeira com punho em D, lamina de aco curva
cil((0, 1.0, 0), 0.045, 1.4, '#a8784a'); arco((0, 1.74, 0), 0.14, '#a8784a', esp=0.035); cil((0, 1.74, 0), 0.03, 0.26, '#a8784a', rot=(0, 0, math.pi / 2))
bola((0, 0.2, 0), 0.22, '#9aa2a8', esc=(1.0, 1.35, 0.18)); cil((0, 0.42, 0), 0.06, 0.14, '#9aa2a8', raio_topo=0.045)
fim()
novo('v_wif_hole_buraco')   # buraco redondo com borda de terra e monte de terra ao lado
cil((0, -0.01, 0), 1.2, 0.04, '#0e0a08', lados=28); torno((0, 0, 0), [(1.2, 0.0), (1.35, 0.14), (1.55, 0.1), (1.7, 0.0)], '#6a4a2a', tampa=False)
for k, (x, z, r) in enumerate(((2.2, -0.3, 0.7), (2.6, 0.4, 0.55), (1.9, 0.6, 0.45))): bola((x, r * 0.35, z), r, '#7a5a3a', esc=(1.0, 0.6, 1.0))
fim()
novo('v_wif_humans_garrafa')   # garrafa PET de agua (objeto-heroi): corpo com gomos, rotulo vermelho, tampa azul
torno((0, 0, 0), [(0.05, 0.0), (0.07, 0.02), (0.075, 0.08), (0.07, 0.12), (0.075, 0.2), (0.072, 0.24), (0.05, 0.3), (0.03, 0.33), (0.028, 0.35)], '#a8d8ec')
cil((0, 0.15, 0), 0.077, 0.06, '#e83a3a'); cil((0, 0.365, 0), 0.032, 0.03, '#2f6fd0')
fim()
novo('v_wif_humans_lixeira')   # lixeira de rua (alvo da garrafa jogada fora): cesto verde com tampa e boca
torno((0, 0, 0), [(0.26, 0.0), (0.3, 0.05), (0.32, 0.8), (0.34, 0.86), (0.34, 0.9)], '#2f6a3a'); torno((0, 0.9, 0), [(0.34, 0.0), (0.3, 0.08), (0.12, 0.16), (0.01, 0.18)], '#24552e')
caixa((0, 0.78, 0.3), (0.3, 0.12, 0.06), '#1a1a1a')
fim()
novo('v_wif_moon_lua')   # a Lua no ceu (sem suporte): esfera cinza-clara com mares escuros e crateras, um pouco brilhante
luz(True); bola((0, 0, 0), 1.0, '#e8e6dc', seg=28)
for (x, y, r) in ((-0.3, 0.35, 0.28), (0.25, 0.1, 0.22), (-0.1, -0.3, 0.18), (0.4, -0.35, 0.12), (-0.5, -0.05, 0.1)): bola((x, y, 0.93), r, '#b8b6ac', esc=(1, 1, 0.25))
luz(False); fim()

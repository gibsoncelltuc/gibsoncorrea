"""E SE #02 - E Se a Lua Desaparecesse?   blender -b -P eps/ese_lua.py -- export"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import ese_lib as L
from ese_lib import M, make, toon, key, vis, ss, lerp, Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
E = L.Ep('ese_lua', 2)
WT = E.WT; F = E.F

# ---------------- cenarios
CN = L.set_campo((0, 0), mood='night', seed=5, cerca=True)          # campo a noite (lua no ceu)
ES = L.set_espaco((400, 0))                                          # espaco: Terra e Lua
EX = L.set_explica((-400, 0))                                        # estudio de explicacao
PR = L.set_mar((0, 400), mood='dusk')                                # praia ao entardecer (mare)
MOON_POS = (3.0, 62.0, 30.0)
LUA = L.moon(MOON_POS, 3.2, 'lua_ceu')
# Terra e Lua no espaco
TERRA = L.globe(ES.p(0, 0, 3.0), 1.8, 'terra_esp')
L.spin(TERRA, 0, E.NF, turns=0.6)
LUA_ORB = M.empty('lua_orb', ES.p(0, 0, 3.0))
LUA_E = L.moon(ES.p(3.6, 0, 3.0), 0.5, 'lua_esp', glow=False); LUA_E.parent = LUA_ORB; LUA_E.location = (3.6, 0, 0)
key(LUA_ORB, 'rotation_euler', 2, [(0, 0.2), (E.NF, 4.2)])
EIXO = make('cylcap', ES.p(0, 0, 3.0), (0.035, 0.035, 2.5), mat=toon('eixo', '#ffd23a', flat=True), name='eixo_esp')
EIXO.rotation_euler = (math.radians(23), 0, 0)
# estudio: Terra com a agua puxada pela Lua (mare) e o eixo que balanca
GX = EX.p(0.15, 1.6, 3.15)
TERRA_X = L.globe(GX, 0.85, 'terra_ex', nuvens=False, seed=7)
BOJO = M.empty('bojo', GX)
for X in (1, -1): make('sphere', (GX[0] + 0.5 * X, GX[1], GX[2]), (0.52, 0.6, 0.6), mat=toon('bojo', '#5fb6ff', shade=0.7), ol=0.01, parent=BOJO, segs=24)
LUA_X = L.moon((GX[0] + 1.55, GX[1] - 0.2, GX[2] + 0.1), 0.3, 'lua_ex', glow=False)
EIXO_X = make('cylcap', GX, (0.025, 0.025, 1.3), mat=toon('eixo', '#ffd23a', flat=True), parent=TERRA_X, name='eixo_ex')
# praia: barco do pescador na areia
BARCO = L.lifeboat(PR.p(2.6, 1.6, 0), 0.9, 'barco_pesc', rz=0.5)
make('cylcap', PR.p(2.6, 1.6, 1.4), (0.04, 0.04, 1.2), mat=toon('mastro', '#6e4528', shade=0.6), segs=8)
for i in range(5): make('sphere', PR.p(1.2 + i * 0.25, 0.4, 0.05), (0.18, 0.12, 0.06), mat=toon('rede', '#2f8f55', shade=0.6), segs=8)

# ---------------- elenco
VT = E.hero(); AM = E.person('amiga', 'AM'); PF = E.person('prof', 'PF'); AV = E.person('avo', 'AV')
E.hat(AV, 'boina', '#3a4a6a')
E.hand_prop(PF, 'paper', 'L')

# b0: "Hoje a noite, a Lua desaparece do ceu."   (campo, lua cheia; some com um clarao)
b = 0; a0, a1 = F[b]; fd = WT('desaparece', b)
E.S(VT, b, 'point_up', (-0.5, 0, 0), expr=[(0, 'happy'), (fd - a0 + 4, 'shocked')], face=AM, tocam=0.5, f1=fd + 4)
E.S(VT, b, 'shocked', (-0.5, 0, 0), expr='shocked', face='cam', f0=fd + 4)
E.S(AM, b, 'lookup', (0.5, 0.1, 0), expr=[(0, 'happy'), (fd - a0 + 6, 'scared')], face=VT, tocam=0.6)
E.cam(b, (0.4, -4.8, 0.55), (0.0, 2.0, 2.3), (0.3, -4.3, 0.6), (0.2, 6.0, 3.4), 22, 23, evk=0.0)
key(LUA, 'scale', 0, [(0, 1), (fd + 2, 1), (fd + 5, 1.15), (fd + 10, 0.0), (F[7][0] - 1, 0.0), (F[7][0], 0.2), (F[7][0] + 6, 1.1), (F[7][0] + 10, 1.0)])
for _i in (1, 2): key(LUA, 'scale', _i, [(0, 1), (fd + 2, 1), (fd + 5, 1.15), (fd + 10, 0.0), (F[7][0] - 1, 0.0), (F[7][0], 0.2), (F[7][0] + 6, 1.1), (F[7][0] + 10, 1.0)])
fx = E.fxobj(); fx.flash_at(fd + 5, MOON_POS, R=6.0, life=10)
E.sfx += [(fd + 4, 'boom_reveal')]; E.events.append(fd + 4)

# b1: "O pior nao viria na hora. Viria devagar."   (espaco: a Terra girando sozinha)
b = 1; a0, a1 = F[b]
E.cam(b, ES.p(-2.5, -10.5, 4.6), ES.p(0, 0, 3.0), ES.p(-1.2, -7.6, 3.9), ES.p(0, 0, 3.0), 30, 30, arc=False)
vis(LUA_ORB, [(0, 0)]); vis(LUA_E, [(0, 0), (F[5][0], 1), (F[5][1], 0)])
E.sfx += [(a0, 'whoosh_low')]

# b2: "Primeiro, a escuridao: lua cheia, preta como uma caverna."   (campo escuro, os dois com medo)
b = 2; a0, a1 = F[b]
E.S(VT, b, 'scared', (-0.55, 0, 0), expr='scared', face=AM, tocam=0.6, ph=0.0)
E.S(AM, b, 'scared', (0.55, 0.15, 0), expr='scared', face=VT, tocam=0.6, ph=1.7)
E.two(b, (-0.55, 0, 0), (0.55, 0.15, 0), d=3.3, h=1.25, side=0.25, l=28)

# b3: "Depois, o mar: quem mais puxa as mares e' a Lua."   (estudio: a agua do planeta esticada na direcao da Lua)
b = 3; a0, a1 = F[b]; fm = WT('marés', b); fl = WT('lua', b)
E.S(PF, b, 'point_up', EX.p(-0.55, 0.2, 0), expr=[(0, 'happy'), (fl - a0, 'grin')], face='cam', off=-20, side='L')
E.S(VT, b, 'think', EX.p(0.6, -0.2, 0), expr='curioso', face=PF, tocam=0.5)
E.cam(b, EX.p(0.1, -6.3, 1.7), EX.p(0.1, 0.6, 2.15), EX.p(0.2, -5.6, 1.75), EX.p(0.15, 0.6, 2.25), 24, 25)
E.pop(BOJO, fm, F[b][1], s=1.0); E.pop(LUA_X, fl - 2, F[b][1])
vis(TERRA_X, [(0, 0), (a0, 1), (a1, 0), (F[6][0], 1), (F[6][1], 0)])
E.label('MARÉ', EX.p(0.15, 0.9, 4.45), 0.36, '#5fb6ff', f0=fm, f1=a1)
E.sfx += [(fm, 'whoosh_mid'), (fl, 'pop')]; E.events.append(fl)

# b4: "Sem ela, as mares perderiam mais da metade da forca."   (praia: o pescador olha o mar que quase nao sobe)
b = 4; a0, a1 = F[b]; fh = WT('metade', b)
E.S(AV, b, 'cross', PR.p(1.0, 0.2, 0), expr='worried', face=VT, tocam=0.55)
E.S(VT, b, 'talk', PR.p(-0.5, -0.1, 0), expr=[(0, 'curioso'), (fh - a0, 'shocked')], face=AV, tocam=0.5)
E.cam(b, PR.p(-1.6, -4.4, 1.4), PR.p(0.6, 2.0, 1.3), PR.p(-0.8, -3.6, 1.35), PR.p(0.4, 1.4, 1.3), 26, 28)
E.label('-50%', PR.p(0.3, 1.4, 2.7), 0.5, '#ff6b5b', f0=fh, f1=a1)
E.sfx += [(fh, 'impact_soft')]; E.events.append(fh)

# b5: "Acontece que a Lua mantem a Terra girando firme."   (espaco: Lua em orbita, eixo firme)
b = 5; a0, a1 = F[b]
E.cam(b, ES.p(1.5, -11.5, 8.0), ES.p(0, 0, 2.6), ES.p(3.0, -10.5, 6.5), ES.p(0, 0, 2.8), 24, 24, arc=False)
vis(LUA_ORB, [(0, 0), (a0, 1), (a1, 0)]); vis(EIXO, [(0, 0), (a0, 1), (a1, 0)])
E.sfx += [(a0, 'whoosh_low')]

# b6: "Sem ela, o eixo balancaria, e as estacoes ficariam extremas."   (estudio: o planeta balanca; calor e gelo)
b = 6; a0, a1 = F[b]; fb = WT('balançaria', b); fe = WT('extremas', b)
E.S(PF, b, 'talk', EX.p(-0.6, 0.2, 0), expr='worried', face=VT, tocam=0.6)
E.S(VT, b, 'shocked', EX.p(0.6, -0.2, 0), expr=[(0, 'curioso'), (fe - a0, 'shocked')], face='cam', off=20)
E.cam(b, EX.p(-0.2, -6.0, 1.6), EX.p(0.1, 0.6, 2.1), EX.p(0.1, -5.4, 1.7), EX.p(0.15, 0.6, 2.2), 24, 25)
key(TERRA_X, 'rotation_euler', 0, [(0, 0.0), (fb, 0.0)] + [(f, math.radians(28) * math.sin((f - fb) * 0.16) * ss(fb, fb + 15, f)) for f in range(fb + 2, a1 + 2, 2)] + [(a1 + 3, 0.0)])
E.label('CALOR', EX.p(-0.95, 1.2, 3.9), 0.28, '#ff6b3a', f0=fe, f1=a1)
E.label('GELO', EX.p(1.25, 1.2, 2.4), 0.28, '#8fd8ff', f0=fe + 6, f1=a1)
E.sfx += [(fb, 'whoosh_mid'), (fe, 'impact_soft')]; E.events.append(fe); E.shake.append((fb, 20, 0.02))

# b7: "Boa noticia: ela so' se afasta quatro centimetros por ano."   (campo: a lua volta; festa)
b = 7; a0, a1 = F[b]; f4 = WT('quatro', b)
E.S(VT, b, 'cheer', (-0.8, 0, 0), expr='laugh', face='cam', off=-15, ph=0.0)
E.S(AM, b, 'cheer', (0.1, 0.35, 0), expr='grin', face='cam', ph=1.3)
E.S(PF, b, 'cheer', (0.95, 0.1, 0), expr='happy', face='cam', off=20, ph=2.4)
E.cam(b, (0.4, -4.6, 0.75), (0.3, 2.0, 2.2), (0.15, -4.2, 0.8), (0.1, 6.0, 3.2), 22, 22, arc=False, evk=0.0)
fx.flash_at(a0 + 3, MOON_POS, R=5.0, life=8)
E.label('4 CM', (-0.6, 1.2, 3.12), 0.34, '#ffd23a', f0=f4, f1=a1)
E.label('POR ANO', (-0.6, 1.2, 2.8), 0.22, '#ffd23a', f0=f4 + 4, f1=a1)
E.sfx += [(a0 + 2, 'pop'), (f4, 'chaching')]; E.events.append(f4)

# b8: "Olha para cima e agradece. Agora imagina que..."   (o heroi olha a lua e sorri)
b = 8; a0, a1 = F[b]
E.S(VT, b, 'lookup', (-0.2, 0, 0), expr='happy', face='cam', off=25)
E.cam(b, (0.7, -2.3, 1.15), (-0.15, 0.2, 1.9), (0.5, -2.0, 1.0), MOON_POS, 26, 30, arc=False)

E.finish(argv[0] if argv else 'export', {0: 'night', 1: 'space', 2: 'dark', 3: 'explica', 4: 'dusk', 5: 'space', 6: 'explica', 7: 'night', 8: 'night'})

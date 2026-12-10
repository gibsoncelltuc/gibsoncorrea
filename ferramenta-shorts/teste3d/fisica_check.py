import os
import bisect
"""Medidor de fisica do episodio (roda dentro do Blender depois de montar a cena: `blender -b -P ep_pesos3d.py -- check`).
Para cada personagem visivel, quadro a quadro: pe flutuando / afundando no chao real (raio para baixo no cenario),
parte do corpo enterrada (joelho, quadril, mao, cabeca) e inclinacao lateral do corpo. Sai uma tabela por cena."""
import bpy, math, json, os
from mathutils import Vector

def run(actors, NF, beats, out, step=2, HIDE=None):
    _sem_contorno()
    sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
    skip = set()
    for _, A in actors:
        st = [A.J['root']]
        while st:
            o = st.pop(); skip.add(o.name); st.extend(o.children)
    for o in bpy.data.objects:   # efeitos, argolas soltas, chuva, papel picado: nao sao chao
        if o.animation_data is not None and o.type == 'MESH' and o.name not in skip:
            if o.data.shape_keys is None: skip.add(o.name)
    def ground(x, y, ztop):
        org = Vector((x, y, ztop)); d = Vector((0, 0, -1))
        for _ in range(12):
            hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, org, d, distance=50)
            if not hit: return None
            if ob.name in skip or (ob.original and ob.original.name in skip) or nrm.z < 0.3: org = loc + d * 0.002; continue
            GOB[0] = ob.name; return loc.z
        return None
    rows = {}; GOB = [None]
    def beat_of(f):
        for b, (a, e) in beats.items():
            if a <= f < e: return b
        return -1
    for f in range(0, NF, step):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for nm, A in actors:
            J = A.J; rt = J['root'].matrix_world.translation
            if HIDE is not None and (rt - Vector(HIDE)).length < 5: continue
            if J['root'].scale[0] < 0.01: continue
            def W(j, q=(0, 0, 0)):
                mw = J[j].matrix_world; return mw @ Vector(q)
            soles = []
            for s, X in (('L', 1), ('R', -1)):
                for q in ((0, 0.04, -0.09), (0, -0.17, -0.084), (0, -0.06, -0.09)): soles.append(W('an' + s, q))
            lo = min(soles, key=lambda v: v.z)
            gz = ground(lo.x, lo.y, max(p.z for p in soles) + 0.9)
            r = rows.setdefault((beat_of(f), nm), dict(n=0, flut=0, afund=0, ent=0, incl=0, wflut=0.0, wafund=0.0, went=0.0, wincl=0.0, ex=[]))
            r['n'] += 1
            if gz is not None:
                gap = lo.z - gz
                if gap > 0.04:
                    r['flut'] += 1; r['wflut'] = max(r['wflut'], gap)
                    if len(r['ex']) < 3: r['ex'].append((f, 'flut', GOB[0], round(gz, 2), round(lo.z, 2)))
                if gap < -0.03: r['afund'] += 1; r['wafund'] = max(r['wafund'], -gap)
                for j in ('hips', 'kn' + 'L', 'knR', 'wrL', 'wrR', 'head', 'hipL', 'hipR'):
                    p = W(j); g2 = ground(p.x, p.y, p.z + 0.6)
                    if g2 is not None and p.z < g2 - 0.03 and p.z > g2 - 1.5:
                        r['ent'] += 1; r['went'] = max(r['went'], g2 - p.z)
                        if len(r['ex']) < 3: r['ex'].append((f, j, round(g2 - p.z, 3)))
                        break
            nk = W('neck'); mid = (W('anL') + W('anR')) / 2; v = nk - mid
            rz = J['root'].matrix_world.to_3x3(); side = rz @ Vector((1, 0, 0)); fwd = rz @ Vector((0, -1, 0))
            up = rz @ Vector((0, 0, 1))
            if up.z > 0.85 and v.length > 0.5:   # so' de pe (deitado/rolando nao conta)
                lat = math.degrees(math.atan2(v.dot(side), max(1e-6, v.dot(up))))
                if abs(lat) > 6: r['incl'] += 1; r['wincl'] = max(r['wincl'], abs(lat))
    rep = []
    for (b, nm), r in sorted(rows.items()):
        bad = r['flut'] + r['afund'] + r['ent'] + r['incl']
        rep.append(dict(beat=b, ator=nm, **r, ruim=bad))
    json.dump(rep, open(out, 'w'), indent=0)
    tot = sum(r['n'] for r in rep); ruins = {k: sum(r[k] for r in rep) for k in ('flut', 'afund', 'ent', 'incl')}
    print('FISICA quadros-ator', tot, ruins)
    for r in rep:
        if r['ruim']: print('b%-3d %-3s n=%-3d flut=%-3d(%.2f) afund=%-3d(%.2f) enterr=%-3d(%.2f) incl=%-3d(%.0f) %s' % (
            r['beat'], r['ator'], r['n'], r['flut'], r['wflut'], r['afund'], r['wafund'], r['ent'], r['went'], r['incl'], r['wincl'], r['ex']))

# ---------------------------------------------------------------------------------------------
# TRAVA DE COLISAO E DE ENQUADRAMENTO (pedido do Gibson: nada atravessa nada, ninguem some atras de ninguem)
import re
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
def _sem_contorno():
    # o contorno preto e' uma casca de normais invertidas (SOLIDIFY 'ol'): para medir, so' a malha real
    for o in bpy.data.objects:
        for m in getattr(o, 'modifiers', []):
            if m.name == 'ol': m.show_viewport = False
FX2 = re.compile(r'^(ember|blob|cube_|cone_|sphere_|cyl|ico|torus_|part|wind|stream)', re.I)
FXRX = re.compile(r'(rain|chuva|puff|dust|poeira|spark|faisca|confet|debris|caco|crack|racha|smoke|fuma|splash|gota|drop|ring_fx|shock|onda_fx|glow|halo|txt|text|label|seta|arrow|xray|ghost|trail|rastro|bolha|bubble|star|estrela|sky|ceu|water|agua|sea|mar|wave|crowd|torcida|cloud|nuvem|fog|light|lamp|sun|hud|flash|beam)', re.I)
SEGS = [('hips', 'neck', 0.15, 'tronco'), ('hipL', 'knL', 0.08, 'coxa'), ('hipR', 'knR', 0.08, 'coxa'), ('knL', 'anL', 0.06, 'canela'), ('knR', 'anR', 0.06, 'canela'),
        ('shL', 'elL', 0.06, 'braco'), ('shR', 'elR', 0.06, 'braco'), ('elL', 'wrL', 0.05, 'antebraco'), ('elR', 'wrR', 0.05, 'antebraco')]
def _segd(p1, q1, p2, q2):
    d1 = q1 - p1; d2 = q2 - p2; r = p1 - p2; a = d1.dot(d1); e = d2.dot(d2); f = d2.dot(r)
    if a < 1e-9 and e < 1e-9: return (p1 - p2).length
    if a < 1e-9: s = 0.0; t = max(0, min(1, f / e))
    else:
        c = d1.dot(r)
        if e < 1e-9: t = 0.0; s = max(0, min(1, -c / a))
        else:
            b = d1.dot(d2); den = a * e - b * b; s = max(0, min(1, (b * f - c * e) / den)) if den > 1e-9 else 0.0
            t = (b * s + f) / e
            if t < 0: t = 0.0; s = max(0, min(1, -c / a))
            elif t > 1: t = 1.0; s = max(0, min(1, (b - c) / a))
    return ((p1 + d1 * s) - (p2 + d2 * t)).length
def _anim(o):
    while o is not None:
        if o.animation_data is not None and o.animation_data.action is not None: return True
        o = o.parent
    return False
def colisao(actors, NF, beats, out, step=6, HIDE=None):
    _sem_contorno()
    sc = bpy.context.scene; cam = sc.camera
    actset = set(); OWNER = {}
    for nm_, A in actors:
        st = [A.J['root']]
        while st:
            o = st.pop(); actset.add(o.name); OWNER[o.name] = nm_; st.extend(o.children)
    for qn in os.environ.get('QUEM', '').split(','):
        if qn in bpy.data.objects: qo = bpy.data.objects[qn]; print('QUEM', qn, tuple(round(x, 2) for x in qo.matrix_world.translation), tuple(round(x, 2) for x in qo.dimensions), qo.parent.name if qo.parent else '-', [m.name for m in qo.data.materials] if qo.data else '')
    dyn, stat = [], []
    for o in bpy.data.objects:
        if o.type not in ('MESH', 'CURVE') or o.name in actset or FXRX.search(o.name) or o.hide_render: continue
        if FX2.search(o.name) and _anim(o): continue
        (dyn if _anim(o) else stat).append(o)
    print('COLISAO dinamicos:', len(dyn), sorted(o.name for o in dyn)[:60])
    dg = bpy.context.evaluated_depsgraph_get()
    V, P = [], []; big = []; PST = []
    for o in stat:
        if o.type != 'MESH': continue
        oe = o.evaluated_get(dg); me = oe.to_mesh(); mw = o.matrix_world
        if len(me.vertices) > 150000 or len(me.vertices) == 0: big.append(o.name); oe.to_mesh_clear(); continue
        PST.append((len(P), o.name)); b = len(V); V.extend(mw @ v.co for v in me.vertices); P.extend([b + i for i in pl.vertices] for pl in me.polygons); oe.to_mesh_clear()
    STAT = BVHTree.FromPolygons(V, P, epsilon=0.0); PSTK = [a for a, _ in PST]; OWN = {}
    print('COLISAO estatico: verts', len(V), 'fora:', big[:8])
    def inside_static(p, r):
        loc, nrm, idx, dist = STAT.find_nearest(p, r + 0.3)
        if loc is None: return 0.0
        dv = p - loc
        LASTOB[0] = PST[bisect.bisect_right(PSTK, idx) - 1][1] if idx is not None else '?'
        if dv.dot(nrm) < 0: return dist + r            # ponto dentro do objeto
        return max(0.0, r - dist)
    LASTOB = ['?']
    rows = {}
    def beat_of(f):
        for b, (a, e) in beats.items():
            if a <= f < e: return b
        return -1
    def R(b, k):
        return rows.setdefault((b, k), dict(n=0, worst=0.0, ex=[]))
    def hit(b, k, depth, info):
        r = R(b, k); r['n'] += 1; r['worst'] = max(r['worst'], depth)
        if len(r['ex']) < 3: r['ex'].append(info)
    for f in range(0, NF, step):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); b = beat_of(f)
        vis = []
        for nm, A in actors:
            J = A.J; rt = J['root'].matrix_world.translation
            if (HIDE is not None and (rt - Vector(HIDE)).length < 5) or J['root'].scale[0] < 0.01: continue
            W = {j: J[j].matrix_world.translation.copy() for j in ('hips', 'neck', 'head', 'shL', 'shR', 'elL', 'elR', 'wrL', 'wrR', 'hipL', 'hipR', 'knL', 'knR', 'anL', 'anR')}
            _hs = bpy.data.objects.get(A.P + 'hdS'); W['hc'] = (_hs or J['head']).matrix_world @ Vector((0, 0, 1.66 - 1.43)); sc_ = J['root'].scale[0] * (_hs.scale[0] if _hs else 1.0)
            vis.append((nm, A, W, sc_))
            # corpo dentro de objeto do cenario (banco, barco, cabine, poste, parede)
            worst = 0.0; what = None
            for a, c, r, part in SEGS:
                for t in (0.15, 0.5, 0.85):
                    p = W[a].lerp(W[c], t); d_ = inside_static(p, r * sc_ * 0.8)
                    if d_ > worst: worst, what = d_, part + '@' + LASTOB[0]
            d_ = inside_static(W['hc'], 0.22 * sc_)
            if d_ > worst: worst, what = d_, 'cabeca@' + LASTOB[0]
            if worst > 0.04: hit(b, nm + ' corpo-dentro-objeto', worst, (f, what, round(worst, 2)))
        # personagem dentro de personagem (tronco, cabeca, pernas)
        for i in range(len(vis)):
            for k in range(i + 1, len(vis)):
                n1, _, W1, s1 = vis[i]; n2, _, W2, s2 = vis[k]
                if (W1['hips'] - W2['hips']).length > 2.5: continue
                worst = 0.0
                for a, c, r, part in SEGS[:5] + [('hc', 'hc', 0.22, 'cabeca')]:
                    for a2, c2, r2, part2 in SEGS[:5] + [('hc', 'hc', 0.22, 'cabeca')]:
                        d_ = (r * s1 + r2 * s2) - _segd(W1[a], W1[c], W2[a2], W2[c2])
                        if d_ > worst: worst = d_; ww = (part, part2)
                if worst > 0.05: hit(b, n1 + '-' + n2 + ' personagem-dentro-personagem', worst, (f, ww, round(worst, 2)))
        # objeto que se mexe (argola, corda, barco) atravessando cenario ou corpo
        for o in dyn:
            if o.type != 'MESH': continue
            mw = o.matrix_world
            if mw.to_scale().length < 0.02: continue
            oe = o.evaluated_get(dg); me = oe.to_mesh(); vs = me.vertices; n = len(vs)
            if n == 0: oe.to_mesh_clear(); continue
            stp = max(1, n // 120); worst = 0.0; wa = None; pts = [mw @ vs[i].co for i in range(0, n, stp)]; oe.to_mesh_clear()
            if (cam.matrix_world.translation - pts[0]).length > 60: continue
            for p in pts:
                d_ = inside_static(p, 0.0)
                if d_ > worst: worst = d_; wa = 'cenario@' + LASTOB[0]
                for nm, A, W, s_ in vis:
                    if min((W['wrL'] - p).length, (W['wrR'] - p).length) < 0.16: continue   # objeto na mao: pegar e' encostar
                    for a, c, r, part in SEGS[:5] + [('hc', 'hc', 0.22, 'cabeca')]:
                        d2 = r * s_ * 0.8 - _segd(W[a], W[c], p, p)
                        if d2 > worst: worst = d2; wa = nm + ':' + part
            if worst > 0.04: hit(b, o.name + ' atravessa', worst, (f, wa, round(worst, 2)))
        # ninguem escondido: raio da camera ate cabeca e peito de cada personagem no quadro
        cp = cam.matrix_world.translation
        for nm, A, W, s_ in vis:
            pv = world_to_camera_view(sc, cam, W['hc'])
            if not (0.02 < pv.x < 0.98 and 0.0 < pv.y < 1.05 and pv.z > 0): continue
            tot = 0; occ = 0; by = None
            for q in (W['hc'], W['neck'].lerp(W['hips'], 0.4)):
                tot += 1; d = q - cp; L = d.length
                hit_, loc, nrm, idx, ob, mx = sc.ray_cast(dg, cp, d.normalized(), distance=L - 0.3)
                if hit_ and ob is not None:
                    on = ob.original.name if ob.original else ob.name
                    if OWNER.get(on) not in (None, nm): occ += 1; by = OWNER[on]
            if occ == tot: hit(b, nm + ' escondido-atras-de-' + str(by), 1.0, (f,))
    rep = [dict(beat=b, item=k, **r) for (b, k), r in sorted(rows.items(), key=lambda x: (x[0][0], x[0][1]))]
    json.dump(rep, open(out, 'w'), indent=0)
    print('COLISAO itens', len(rep))
    for r in rep: print('b%-3d %-55s n=%-3d pior=%.2f %s' % (r['beat'], r['item'][:55], r['n'], r['worst'], r['ex']))

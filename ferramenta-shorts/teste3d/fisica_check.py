"""Medidor de fisica do episodio (roda dentro do Blender depois de montar a cena: `blender -b -P ep_pesos3d.py -- check`).
Para cada personagem visivel, quadro a quadro: pe flutuando / afundando no chao real (raio para baixo no cenario),
parte do corpo enterrada (joelho, quadril, mao, cabeca) e inclinacao lateral do corpo. Sai uma tabela por cena."""
import bpy, math, json, os
from mathutils import Vector

def run(actors, NF, beats, out, step=2, HIDE=None):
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

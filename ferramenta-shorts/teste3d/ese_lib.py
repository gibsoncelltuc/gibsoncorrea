"""Motor generico da serie E SE... (boneco palito 3D, padrao aprovado no EP01).
Cada episodio e' um arquivo eps/<id>.py curto que monta cenarios, elenco, atuacao e camera com estas pecas.
Blender = modelagem e montagem; animacao vira curvas exportadas para o player Three.js (web3d)."""
import bpy, os, sys, json, math, random, re, subprocess
import time as _t
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import motor3d as M
import props3d as P3
from motor3d import ss, lerp, lerpv, make, empty, toon, text3d, vis, key, Ator, FX, Vector
ROOT = os.path.join(HERE, '..')
_T0 = _t.time()
def MARK(s): print('MARK %6.1f %s' % (_t.time() - _T0, s), flush=True)
def norm(s): return re.sub(r'[^a-z0-9à-ú]', '', s.lower())

# ------------------------------------------------------------------ figurinos (todos palito, rosto branco)
SK = '#f6cfa8'
COST = {
    'heroi': dict(shirt='#2f6fd6', pants='#1d2b4d', hair='#2b2330', iris='#7a4a26', shoe='#1f1f24', hairstyle='spiky', sleeves='long', legs='long', stripe='#ffffff'),
    'prof': dict(shirt='#f4f4f4', pants='#4a4f5a', hair='#8a8580', iris='#3a5a7a', shoe='#1f1f24', hairstyle='avo', glasses=True, mustache='#8a8580', stripe='#9fc4e8'),
    'amiga': dict(shirt='#e85d9a', pants='#2a3550', hair='#5a3a22', iris='#2f8f55', shoe='#1f1f24', hairstyle='pony', stripe='#ffd23a'),
    'rafa': dict(shirt='#e2382f', pants='#7a1b22', hair='#f2b93b', iris='#2f8f55', shoe='#1f1f24', hairstyle='topete', stripe='#ffd23a'),
    'avo': dict(shirt='#8a7a62', pants='#4a3d30', hair='#b8b2aa', brow='#bdb7af', iris='#5a4632', shoe='#3a2a1e', hairstyle='avo', mustache='#c4beb6', bushy=True, apron='#6b4a2e', belly=1.12),
    'povo1': dict(shirt='#3cae5a', pants='#2a3550', hair='#1a1a1a', iris='#3a2a1e', shoe='#1f1f24', hairstyle='short', stripe='#ffffff'),
    'povo2': dict(shirt='#f07f2a', pants='#3a3a3a', hair='#a33a1e', iris='#3a2a1e', shoe='#1f1f24', hairstyle='pony', stripe='#ffffff'),
    'povo3': dict(shirt='#9b4fd0', pants='#1f2a44', hair='#5a3a22', iris='#3a2a1e', shoe='#1f1f24', hairstyle='topete', stripe='#f2c230'),
    'povo4': dict(shirt='#22a7a0', pants='#5a4632', hair='#2b2330', iris='#3a2a1e', shoe='#1f1f24', hairstyle='spiky', stripe='#ffffff'),
}

# ------------------------------------------------------------------ chao / ceu
def plane(x0, x1, y0, y1, z, mat):
    return make('plane', ((x0 + x1) / 2, (y0 + y1) / 2, z), ((x1 - x0) / 2, (y1 - y0) / 2, 1), mat=mat, smooth=False, segs=4)

class Set:
    """cenario num lugar proprio do mundo (longe dos outros); spot = onde a cena acontece; mood = luz"""
    def __init__(self, name, origin, mood='day', front=-1):
        self.name = name; self.o = Vector((origin[0], origin[1], 0)); self.mood = mood
    def p(self, x=0.0, y=0.0, z=0.0): return (self.o.x + x, self.o.y + y, z)

MOODS_SUN = {'dark': 1.1, 'day': 3.2, 'dusk': 2.3, 'night': 2.0, 'space': 3.4, 'explica': 3.0, 'interior': 2.4, 'storm': 1.8}
GRADE = {'dark': ((0.42, 0.48, 0.78), 0.7), 'day': ((1, 1, 1), 1.0), 'dusk': ((1.04, 0.88, 0.78), 0.95), 'night': ((0.62, 0.7, 1.0), 0.82), 'space': ((0.95, 0.97, 1.05), 1.05),
         'explica': ((1, 1, 1), 1.0), 'interior': ((1.03, 0.96, 0.88), 1.0), 'storm': ((0.72, 0.78, 0.88), 0.65)}


class Ep:
    def __init__(self, sid, epnum, title=None):
        self.sid = sid; self.ep = epnum
        self.ST = os.path.join(ROOT, 'stories', sid)
        self.W = json.load(open(os.path.join(self.ST, 'work', 'words.json')))
        self.B = json.load(open(os.path.join(ROOT, 'videos', sid, 'beats.json')))
        self.title = title or self.B['title']
        i = 0; self.BT = []
        for b in self.B['beats']:
            n = len(b['say'].split()); ws = self.W[i:i + n]; i += n
            self.BT.append((int(round(ws[0]['s'] * 30)), int(round(ws[-1]['e'] * 30))))
        assert i == len(self.W), ('palavras', i, len(self.W))
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(self.ST, 'voice.mp3')], capture_output=True, text=True).stdout)
        self.NF = int(math.ceil(dur * 30)) + 18
        self.nb = len(self.BT)
        self.sc = M.reset(self.NF); random.seed(7)
        self.F = {b: (self.B0(b), self.B1(b)) for b in range(self.nb)}
        self.set_of = {}; self.cams = {}; self.events = []; self.sfx = []; self.extra_cuts = set(); self.actors = []
        self.shake = []; self.texts = []; self.notext = set()
        M.CUTS = set(self.B0(b) for b in range(self.nb))
        self.fx = None
        MARK('ep %s NF %d beats %d' % (sid, self.NF, self.nb))

    # ---------------------------------------------------------- tempo
    def B0(self, b): return 0 if b == 0 else (self.BT[b - 1][1] + self.BT[b][0]) // 2
    def B1(self, b): return self.NF if b == self.nb - 1 else self.B0(b + 1)
    def WT(self, word, b, k=0):
        a, e = self.B0(b), self.B1(b); w0 = norm(word); n = 0
        for w in self.W:
            f = int(round(w['s'] * 30))
            if a <= f < e and norm(w['w']).startswith(w0):
                if n == k: return f
                n += 1
        raise KeyError((word, b))
    def beat_at(self, f):
        for b in range(self.nb):
            if self.B0(b) <= f < self.B1(b): return b
        return self.nb - 1

    # ---------------------------------------------------------- elenco
    def person(self, kind, name=None, **over):
        cfg = dict(COST[kind] if isinstance(kind, str) else kind); cfg.update(over); cfg['palito'] = True; cfg.setdefault('skin', SK)
        cfg['exmap'] = M.HERO_EXMAP if kind == 'heroi' else M.OTHER_EXMAP
        P = name or ('P%d' % len(self.actors))
        a = Ator(P, cfg); a.kind = kind; self.actors.append(a)
        if len(self.actors) == 1: M.palito_contato()
        return a
    def hero(self): return self.person('heroi', 'VT')

    def head(self, a): return bpy.data.objects.get(a.P + 'hdS') or a.J['head']
    def hat(self, a, kind, col='#1a1a1a', col2='#d9b54a'):
        """chapeu preso na cabeca (antes do bake: coordenadas de repouso)"""
        hd = self.head(a); m = toon(a.P + 'hat' + kind, col, shade=0.65); m2 = toon(a.P + 'hat2' + kind, col2, shade=0.7)
        z = 1.93; hd0 = hd; hd = empty('%s_hat_%s' % (a.P, kind), (0, 0, z), hd0)   # grupo do chapeu (vis() so' nele, nunca na cabeca)
        if kind == 'bicorne':
            make('sphere', (0, 0.0, z), (0.42, 0.13, 0.16), mat=m, ol=0.012, parent=hd, segs=20, cut=lambda c: c.z < -0.1)
            make('sphere', (0.0, -0.02, z + 0.02), (0.3, 0.14, 0.1), mat=m, ol=0.01, parent=hd, segs=16)
            make('sphere', (0.12, -0.12, z + 0.05), (0.04, 0.02, 0.04), mat=toon('cocar', '#2a5bd7', shade=0.7), parent=hd, segs=10)
        elif kind == 'shako':
            make('cylcap', (0, 0.0, z + 0.06), (0.2, 0.2, 0.16), mat=m, ol=0.012, parent=hd, segs=18)
            make('cylcap', (0, -0.16, z - 0.07), (0.15, 0.1, 0.012), mat=m, ol=0.006, parent=hd, segs=14)
            make('sphere', (0, -0.18, z + 0.08), (0.05, 0.02, 0.05), mat=m2, parent=hd, segs=10)
        elif kind == 'capitao':
            make('cylcap', (0, 0.0, z - 0.02), (0.27, 0.27, 0.07), mat=m, ol=0.012, parent=hd, segs=24)
            make('cylcap', (0, -0.2, z - 0.07), (0.18, 0.12, 0.012), mat=toon('visor', '#1a1a1a', shade=0.6), ol=0.006, parent=hd, segs=16)
            make('cylcap', (0, -0.255, z - 0.01), (0.07, 0.01, 0.03), mat=m2, parent=hd, segs=10)
        elif kind == 'chef':
            make('cylcap', (0, 0.0, z + 0.06), (0.22, 0.22, 0.14), mat=m, ol=0.012, parent=hd, segs=20)
            make('sphere', (0, 0.0, z + 0.22), (0.27, 0.27, 0.12), mat=m, ol=0.012, parent=hd, segs=20)
        elif kind == 'palha':
            make('cylcap', (0, 0.0, z - 0.04), (0.42, 0.42, 0.015), mat=m, ol=0.01, parent=hd, segs=28)
            make('sphere', (0, 0.0, z + 0.0), (0.24, 0.24, 0.16), mat=m, ol=0.012, parent=hd, segs=20, cut=lambda c: c.z < 0)
            make('cylcap', (0, 0.0, z + 0.0), (0.245, 0.245, 0.03), mat=m2, parent=hd, segs=20)
        elif kind == 'abas':   # chapeu de aba larga (seculo XVII)
            make('cylcap', (0, 0.0, z - 0.04), (0.45, 0.45, 0.015), mat=m, ol=0.01, parent=hd, segs=28)
            make('cylcap', (0, 0.0, z + 0.08), (0.22, 0.22, 0.13), mat=m, ol=0.012, parent=hd, segs=20)
            make('sphere', (0.2, 0.05, z + 0.16), (0.04, 0.04, 0.16), rot=(0.4, -0.6, 0), mat=toon('pluma', '#f4f4f4', shade=0.8), parent=hd, segs=10)
        elif kind == 'boina':
            make('sphere', (0, 0.0, z - 0.02), (0.29, 0.29, 0.1), mat=m, ol=0.012, parent=hd, segs=20)
        elif kind == 'capacete':
            make('sphere', (0, 0.0, z - 0.12), (0.3, 0.3, 0.24), mat=m, ol=0.012, parent=hd, segs=20, cut=lambda c: c.z < 0)
            make('cylcap', (0, -0.05, z - 0.12), (0.34, 0.34, 0.012), mat=m, ol=0.008, parent=hd, segs=20)
        elif kind == 'touca':   # touca de dormir
            make('cone', (0.08, 0.04, z + 0.02), (0.2, 0.2, 0.2), rot=(0.25, -0.55, 0), mat=m, ol=0.012, parent=hd, segs=18)
            make('sphere', (0.24, 0.1, z + 0.12), (0.055, 0.055, 0.055), mat=m2, parent=hd, segs=10)
        return hd   # o grupo do chapeu

    def hand_prop(self, a, kind, side='R', col=None):
        """objeto preso na mao (repouso: palito com mao em (0.245X, -0.004, 0.748))"""
        X = 1 if side == 'L' else -1; hx, hy, hz = 0.245 * X, -0.03, 0.70
        self._hp = getattr(self, '_hp', 0) + 1
        w = empty('%s_hp%d' % (a.P, self._hp), (hx, hy, hz), a.J['wr' + side])
        if kind == 'phone':
            o = make('cube', (hx, hy - 0.03, hz + 0.02), (0.045, 0.008, 0.085), mat=toon('phone', col or '#1f2329', shade=0.6), ol=0.006, parent=w, smooth=False, bevel=0.006)
            make('cube', (hx, hy - 0.04, hz + 0.02), (0.038, 0.002, 0.074), mat=toon('screen', '#7fd0ff', flat=True, emit=1.3), parent=w, smooth=False)
        elif kind == 'paper':
            o = make('cube', (hx, hy - 0.05, hz + 0.05), (0.1, 0.004, 0.13), rot=(0.25, 0, 0), mat=toon('paper', col or '#f6f1e2', shade=0.85), ol=0.005, parent=w, smooth=False)
            for k in range(4): make('cube', (hx, hy - 0.056, hz + 0.1 - k * 0.03), (0.07, 0.001, 0.004), rot=(0.25, 0, 0), mat=toon('ink', '#3a3a5a', flat=True), parent=w, smooth=False)
        elif kind == 'scroll':
            o = make('cylcap', (hx, hy - 0.04, hz + 0.02), (0.035, 0.035, 0.14), rot=(0, math.pi / 2, 0), mat=toon('scroll', '#efe0b8', shade=0.8), ol=0.006, parent=w, segs=12)
        elif kind == 'shovel':
            o = make('cylcap', (hx, hy - 0.02, hz + 0.25), (0.02, 0.02, 0.55), mat=toon('wood2', '#9a6a40', shade=0.6, tex='wood'), ol=0.006, parent=w, segs=8)
            make('cube', (hx, hy - 0.02, hz - 0.38), (0.1, 0.02, 0.13), mat=toon('steel', '#9aa0a8', shade=0.5, spec=True), ol=0.008, parent=w, smooth=False, bevel=0.01)
        elif kind == 'coin':
            o = make('cylcap', (hx, hy - 0.05, hz + 0.02), (0.05, 0.05, 0.008), rot=(math.pi / 2, 0, 0), mat=toon('gold', '#f2c230', shade=0.55, spec=True), ol=0.006, parent=w, segs=20)
        elif kind == 'flower':
            o = make('cylcap', (hx, hy - 0.04, hz + 0.1), (0.008, 0.008, 0.12), mat=toon('stem', '#3a8a2a', shade=0.6), parent=w, segs=6)
            make('sphere', (hx, hy - 0.04, hz + 0.24), (0.04, 0.04, 0.05), mat=toon('petal', col or '#e2382f', shade=0.65), ol=0.006, parent=w, segs=10)
        elif kind == 'bread':
            o = make('sphere', (hx, hy - 0.06, hz + 0.0), (0.12, 0.06, 0.05), mat=toon('bread', '#d89a4a', shade=0.6), ol=0.008, parent=w, segs=14)
        elif kind == 'spyglass':
            o = make('cylcap', (hx, hy - 0.08, hz + 0.02), (0.025, 0.025, 0.16), rot=(math.pi / 2, 0, 0), mat=toon('brass', '#c9a24a', shade=0.55, spec=True), ol=0.006, parent=w, segs=10)
        elif kind == 'sword':
            o = make('cube', (hx, hy - 0.02, hz - 0.35), (0.012, 0.004, 0.38), mat=toon('steel', '#c9ced6', shade=0.5, spec=True), ol=0.005, parent=w, smooth=False)
            make('cube', (hx, hy - 0.02, hz + 0.03), (0.06, 0.01, 0.012), mat=toon('brass', '#c9a24a', shade=0.55, spec=True), parent=w, smooth=False)
        elif kind == 'cup':
            o = make('cylcap', (hx, hy - 0.06, hz + 0.02), (0.04, 0.04, 0.05), mat=toon('cup', col or '#f4f4f4', shade=0.75), ol=0.006, parent=w, segs=14)
        elif kind == 'chicken':
            o = chicken((hx, hy - 0.12, hz - 0.02), parent=w, s=0.55)
        elif kind == 'lantern':
            o = make('cylcap', (hx, hy - 0.05, hz - 0.12), (0.06, 0.06, 0.08), mat=toon('lantg', '#ffe9a8', shade=0.95, emit=2.2), ol=0.006, parent=w, segs=12)
            make('cylcap', (hx, hy - 0.05, hz - 0.02), (0.07, 0.07, 0.015), mat=toon('lantm', '#3a3a44', shade=0.6), ol=0.005, parent=w, segs=12)
            make('cylcap', (hx, hy - 0.05, hz - 0.21), (0.07, 0.07, 0.015), mat=toon('lantm', '#3a3a44', shade=0.6), ol=0.005, parent=w, segs=12)
            make('torus:0.12', (hx, hy - 0.05, hz + 0.02), (0.04, 0.04, 0.04), rot=(math.pi / 2, 0, 0), mat=toon('lantm', '#3a3a44', shade=0.6), parent=w, segs=10)
        elif kind == 'turtle':
            o = turtle((hx, hy - 0.09, hz - 0.02), s=0.5, parent=w)
        elif kind == 'icecream':
            o = make('cone', (hx, hy - 0.05, hz + 0.06), (0.04, 0.04, 0.09), rot=(math.pi, 0, 0), mat=toon('cone_ice', '#d9a25a', shade=0.6, tex='wood'), ol=0.006, parent=w, segs=12)
            make('sphere', (hx, hy - 0.05, hz + 0.17), (0.05, 0.05, 0.045), mat=toon('icecr', col or '#f7a8c4', shade=0.7), ol=0.006, parent=w, segs=12)
            make('sphere', (hx, hy - 0.05, hz + 0.23), (0.04, 0.04, 0.035), mat=toon('icecr2', '#fff3dc', shade=0.75), ol=0.006, parent=w, segs=10)
        elif kind == 'coconut':
            o = make('sphere', (hx, hy - 0.08, hz + 0.06), (0.1, 0.1, 0.11), mat=toon('cocov', '#5f9a3a', shade=0.62), ol=0.008, parent=w, segs=14)
            make('cylcap', (hx, hy - 0.08, hz + 0.17), (0.035, 0.035, 0.008), mat=toon('cocob', '#f2eccd', shade=0.8), parent=w, segs=10)
            make('cylcap', (hx + 0.02, hy - 0.08, hz + 0.24), (0.008, 0.008, 0.09), rot=(0, 0.3, 0), mat=toon('canudo', '#ff5a8a', shade=0.7), parent=w, segs=6)
        elif kind == 'flashlight':
            o = make('cylcap', (hx, hy - 0.09, hz + 0.0), (0.025, 0.025, 0.09), rot=(math.pi / 2, 0, 0), mat=toon('flsh', col or '#2a2f3a', shade=0.6), ol=0.006, parent=w, segs=10)
            make('cylcap', (hx, hy - 0.185, hz + 0.0), (0.034, 0.034, 0.012), rot=(math.pi / 2, 0, 0), mat=toon('flens', '#fff6d0', flat=True, emit=2.6), parent=w, segs=12)
            bm = make('cone', (hx, hy - 0.85, hz + 0.0), (0.32, 0.32, 0.65), rot=(-math.pi / 2, 0, 0), mat=toon('fbeam', '#fff1b0', shade=1.0, emit=1.4, flat=True, alpha=0.28), parent=w, segs=16)
        else: raise KeyError(kind)
        return w

    # ---------------------------------------------------------- atuacao
    def S(self, a, b, act, at, expr='neutral', f0=None, f1=None, rz=0.0, **kw):
        """segmento: act = nome curto ('talk', 'point'...) ou funcao; at = posicao ou funcao; face=outro ator/ponto"""
        a0, a1 = self.F[b]
        fn = getattr(M, 'A_' + act) if isinstance(act, str) else act
        if 'face' in kw and isinstance(kw['face'], Ator):
            o = kw['face']; kw['face'] = (lambda f, o=o: self.rootp(o, f))
        return a.seg(f0 if f0 is not None else a0, f1 if f1 is not None else a1, fn, at, rz, expr, **kw)
    def rootp(self, ac, f):
        for d in ac.segs:
            if d['f0'] <= f < d['f1']:
                at = d['at'](f) if callable(d['at']) else d['at']; return Vector(at)
        return Vector((0, 0, 0))
    def walk(self, p0, p1, g0, g1):
        def at(f): return lerpv(p0, p1, ss(g0, g1, f))
        return at

    # ---------------------------------------------------------- camera
    def mv(self, c0, t0, c1, t1, l0=30, l1=None):
        def fn(g, f, n):
            t = ss(0, n, g); return lerpv(c0, c1, t), lerpv(t0, t1, t), lerp(l0, l1 or l0, t)
        return fn
    def cam(self, b, c0, t0, c1=None, t1=None, l0=30, l1=None, arc=True, fn=None, evk=0.12):
        self.cams[b] = (fn or self.mv(c0, t0, c1 or c0, t1 or t0, l0, l1), arc, evk)
    def two(self, b, A, B, d=3.4, h=1.35, side=0.0, l=30, push=0.35, z=1.25):
        """plano medio dos dois personagens (A e B posicoes) visto da frente (-Y)"""
        m = (Vector(A) + Vector(B)) / 2; sep = (Vector(A) - Vector(B)).length; dd = d + 0.55 * sep
        c0 = (m.x + side, m.y - dd, h); c1 = (m.x + side * 0.6, m.y - dd * (1 - push * 0.35), h - 0.05)
        self.cam(b, c0, (m.x, m.y, z), c1, (m.x, m.y, z), l, l)
    def close(self, b, P, d=2.1, side=0.5, l=32, z=1.62, h=1.62):
        c0 = (P[0] + side, P[1] - d, h); c1 = (P[0] + side * 0.7, P[1] - d * 0.86, h)
        self.cam(b, c0, (P[0], P[1], z), c1, (P[0], P[1], z), l, l)

    def fxobj(self):
        if self.fx is None: self.fx = FX()
        return self.fx

    # ---------------------------------------------------------- texto 3D que aparece na cena
    def label(self, txt, pos, size, col, b=None, f0=None, f1=None, rot=(math.pi / 2, 0, 0), pop=True):
        t = text3d(txt, pos, size, col, rot=rot, extrude=0.02)
        R_ = M.Euler(rot).to_matrix(); n = R_ @ Vector((0, 0, 1)); rx = R_ @ Vector((1, 0, 0)); ry = R_ @ Vector((0, 1, 0))
        sh = text3d(txt, tuple(Vector(pos) - n * 0.03 + rx * 0.05 * size - ry * 0.07 * size), size, '#1d1418', rot=rot, extrude=0.02)
        sh2 = text3d(txt, tuple(Vector(pos) - n * 0.05), size, '#1d1418', rot=rot, extrude=0.02)
        a0, a1 = (self.F[b] if b is not None else (f0, f1))
        if f0 is not None: a0 = f0
        if f1 is not None: a1 = f1
        pr = [(0, 0.0)]
        if pop: pr += [(a0, 0.0), (a0 + 1, 0.2), (a0 + 6, 1.15), (a0 + 10, 1.0)]
        else: pr += [(a0, 1.0)]
        pr = [(f, v) for f, v in pr if f < a1 - 1]   # rotulo curto: nada depois do fim (senao fica para sempre)
        pr += [(a1 - 1, 1.0), (a1, 0.0)]
        for o, k in ((t, 1.0), (sh, 1.0), (sh2, 1.08)):
            for i in range(3): key(o, 'scale', i, [(f, v * (k if i != 1 else 1.0)) for f, v in pr])
        self._last_label = (t, sh, sh2)
        return t
    def label_on(self, parent, *a, **k):
        """rotulo preso a um objeto que se move (anda junto com ele)"""
        t = self.label(*a, **k)
        bpy.context.view_layer.update()
        for o in self._last_label:
            mw = o.matrix_world.copy(); o.parent = parent; o.matrix_parent_inverse = M.Matrix.Identity(4); o.matrix_world = mw
        return t
    def label_cam(self, txt, b, size, col, f0=None, f1=None, dist=2.0, up=0.5, **k):
        """rotulo de close: posto na frente da camera (no quadro), virado para ela e
        com tamanho limitado pela largura do quadro -> nunca sai cortado nas bordas"""
        a0, a1 = self.F[b]; fl = f0 if f0 is not None else a0
        fn = self.cams[b][0]; gm = max(fl - a0, (a1 - a0) // 2); cc, t, l = fn(gm, a0 + gm, a1 - a0)   # ancora na camera do meio do plano (camera que se move nao leva o rotulo para fora)
        cc = Vector(cc); d = (Vector(t) - cc); d.z = 0; d.normalize()
        hh = dist * 12.0 / l                       # meia altura do quadro (sensor vertical 24 mm)
        w = 2 * hh * 9 / 16                         # largura do quadro na distancia
        size = min(size, 0.82 * w / (0.68 * max(3, len(txt))))
        p = cc + d * dist; p.z = cc.z + (Vector(t).z - cc.z) * dist / max(0.1, (Vector(t) - cc).length) + up * hh
        rz = math.atan2(-d.x, d.y); phi = math.atan2(p.z - cc.z, dist)   # vira para a camera (tambem na vertical: sem sombra 'dupla')
        return self.label(txt, tuple(p), size, col, f0=f0, f1=f1, rot=(math.pi / 2 + phi, 0, rz), **k)
    def show(self, o, pairs):
        vis(o, pairs)
    def pop(self, o, f0, f1=None, s=1.0):
        pr = [(0, 0.0), (f0, 0.0), (f0 + 5, 1.12 * s), (f0 + 9, s)]
        if f1: pr += [(f1 - 1, s), (f1, 0.0)]
        for i in range(3): key(o, 'scale', i, pr)

    # ---------------------------------------------------------- luz, camera final, exportacao
    def finish(self, mode, sets_mood):
        """sets_mood: {beat: mood}"""
        sc = self.sc; NF = self.NF
        cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); M.COL.objects.link(cam); sc.camera = cam
        cam_d.clip_start = 0.05; cam_d.clip_end = 900; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24
        tgt = bpy.data.objects.new('tgt', None); M.COL.objects.link(tgt)
        c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
        def camf(f):
            b = self.beat_at(f); a0, a1 = self.B0(b), self.B1(b); fn = self.cams[b][0]
            return fn(f - a0, f, a1 - a0)
        M.CAMPOS = lambda f: camf(f)[0]
        MARK('bake')
        for i, ac in enumerate(self.actors): ac.bake(seed=i + 1)
        if self.fx: self.fx.bake()
        sc.frame_set(0)
        MARK('camera')
        CX = [[], [], []]; TX = [[], [], []]; LN = []
        EVT = sorted(self.events)
        for f in range(NF):
            b = self.beat_at(f); a0, a1 = self.B0(b), self.B1(b)
            cc, t, l = camf(f); arc = self.cams[b][1]; evk = self.cams[b][2]
            if arc:
                T = (f - a0) / max(1, a1 - a0); sg = 1 if b % 2 else -1
                ang = sg * math.radians(8) * (2 * ss(0, 1, T) - 1)
                d = Vector(cc) - Vector(t); d = Vector((d.x * math.cos(ang) - d.y * math.sin(ang), d.x * math.sin(ang) + d.y * math.cos(ang), d.z))
                k = 1.0
                for e in EVT:
                    if a0 <= e < a1 and -12 <= f - e < 44:
                        gg = f - e; w = ss(-12, -2, gg) * (1 - ss(16, 44, gg)); k *= 1 - evk * w
                if d.length * k < min(1.5, d.length): k = min(1.5, d.length) / max(0.01, d.length)
                cc = tuple(Vector(t) + d * k)
            hh = 0.012
            cc = (cc[0] + hh * (math.sin(f / 31.0) + 0.6 * math.sin(f / 13.0 + 1.3)), cc[1] + hh * 0.5 * math.sin(f / 41.0 + 2.0), cc[2] + hh * (math.sin(f / 37.0 + 0.7) + 0.5 * math.sin(f / 17.0)))
            sh = [0.0, 0.0, 0.0]
            for sf, dur, amp in self.shake:
                if sf <= f < sf + dur + 8:
                    g = f - sf; e = amp * math.exp(-g / (dur * 0.45))
                    sh = [sh[0] + e * math.sin(g * 1.9 + 0.3), sh[1] + e * 0.5 * math.sin(g * 2.3 + 1.1), sh[2] + e * math.sin(g * 2.7 + 2.0)]
            cc = (cc[0] + sh[0], cc[1] + sh[1], cc[2] + sh[2])
            for j in range(3): CX[j].append((f, cc[j])); TX[j].append((f, t[j]))
            LN.append((f, l))
        self._autoframe(CX, TX, LN)
        for j in range(3): key(cam, 'location', j, CX[j]); key(tgt, 'location', j, TX[j])
        key(cam_d, 'lens', 0, LN)
        # luz e cor por clima
        MOODS = [(self.B0(b), sets_mood[b]) for b in range(self.nb)]
        bpy.ops.object.light_add(type='SUN', location=(0, 0, 50)); sun = bpy.context.object
        sun.rotation_euler = (math.radians(52), 0, math.radians(-68)); sun.data.angle = math.radians(2)
        key(sun.data, 'energy', 0, [(f, MOODS_SUN[m]) for f, m in MOODS], 'CONSTANT')
        sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True
        sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.32, 0.38, 0.48, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.5
        sc.use_nodes = True; nt = sc.node_tree; N = nt.nodes; N.clear()
        rl = N.new('CompositorNodeRLayers'); cb = N.new('CompositorNodeColorBalance'); cb.name = 'CB'; cb.correction_method = 'LIFT_GAMMA_GAIN'
        hs = N.new('CompositorNodeHueSat'); hs.name = 'HS'; comp = N.new('CompositorNodeComposite')
        nt.links.new(rl.outputs['Image'], cb.inputs['Image']); nt.links.new(cb.outputs[0], hs.inputs['Image']); nt.links.new(hs.outputs[0], comp.inputs[0])
        nt_ad = nt.animation_data_create(); nt_ad.action = bpy.data.actions.new('gradeA')
        for j in range(3):
            pr = [(f, GRADE[m][0][j]) for f, m in MOODS]
            fcv = nt_ad.action.fcurves.new('nodes["CB"].gain', index=j); fcv.keyframe_points.add(len(pr)); fcv.keyframe_points.foreach_set('co', [c for p in pr for c in p]); fcv.keyframe_points.foreach_set('interpolation', [0] * len(pr)); fcv.update()
        pr = [(f, GRADE[m][1]) for f, m in MOODS]
        fcv = nt_ad.action.fcurves.new('nodes["HS"].inputs[2].default_value'); fcv.keyframe_points.add(len(pr)); fcv.keyframe_points.foreach_set('co', [c for p in pr for c in p]); fcv.keyframe_points.foreach_set('interpolation', [0] * len(pr)); fcv.update()
        sc.render.engine = 'BLENDER_EEVEE'; sc.render.fps = 30
        sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
        # eventos de som para a mixagem
        json.dump(dict(notext=sorted(self.notext), NF=NF, cuts=[self.B0(b) for b in range(self.nb)], sfx=sorted(self.sfx), moods=MOODS, BT=[(b, self.B0(b), self.B1(b)) for b in range(self.nb)]),
                  open(os.path.join(self.ST, 'work', 'ese3d_events.json'), 'w'))
        print('BUILD_OK', len(bpy.data.objects))
        out = os.path.join(HERE, 'web3d', 'data_' + self.sid)
        if mode == 'export':
            import exp3d
            exp3d.run(out, NF, cam, tgt)
        elif mode == 'check':
            import fisica_check
            ats = [(a.P, a) for a in self.actors]
            fisica_check.colisao(ats, NF, self.F, '/tmp/fisica_%s.col.json' % self.sid, step=6, HIDE=M.HIDE)

    def _raycast(self, o, d, dist):
        """distancia ate a primeira malha de cenario (ignora bonecos e rotulos) ou None"""
        if not hasattr(self, '_dg'):
            self._dg = bpy.context.evaluated_depsgraph_get()
            self._skip = tuple(ac.P for ac in M.ATORES)
        p = o.copy(); tot = 0.0
        for _ in range(6):
            ok, loc, nrm, idx, ob, mx = self.sc.ray_cast(self._dg, p, d, distance=dist - tot)
            if not ok: return None
            tot += (loc - p).length
            nm = ob.name
            if nm.startswith(self._skip) or ob.type == 'FONT' or nm.startswith(('txt', 'Text', 'lab')) or ob.hide_render:
                p = loc + d * 0.02; tot += 0.02; continue
            return tot
        return None
    def _autoframe(self, CX, TX, LN):
        """cabeca que esta no quadro nunca sai cortada (calculo direto, suave dentro da cena)"""
        sc = self.sc; NF = self.NF; _t0 = _t.time(); STF = 2; UPV = Vector((0, 0, 1)); OFF = {}
        HD_ = [(ac, bpy.data.objects.get(ac.P + 'hdS')) for ac in M.ATORES]
        for f in range(0, NF, STF):
            sc.frame_set(f)
            c = Vector([CX[j][f][1] for j in range(3)]); t = Vector([TX[j][f][1] for j in range(3)]); tv = 12.0 / LN[f][1]; th = tv * 9 / 16
            fw = (t - c).normalized(); rt = fw.cross(UPV).normalized(); up = rt.cross(fw)
            hv = []
            for ac, hs in HD_:
                R_ = ac.J['root']
                if R_.matrix_world.to_scale()[0] < 0.01 or (R_.matrix_world.translation - Vector(M.HIDE)).length < 5: continue
                o = hs or ac.J['head']; hc = o.matrix_world @ Vector((0, 0, 0.23)); rad = 0.255 * o.matrix_world.to_scale()[0] + 0.07
                v = hc - c; z = v.dot(fw)
                if z < 0.4 or z > 14: continue
                x = v.dot(rt) / (z * th); y = v.dot(up) / (z * tv)
                if abs(x) - rad / (z * th) > 1.0 or abs(y) > 1.1: continue
                hv.append((v.dot(rt), v.dot(up), z, rad))
            upw = side = back = 0.0
            for bk in [0.25 * k for k in range(14)]:
                lo, hi = -1e9, 1e9; un = 0.0
                for vx, vy, z, rad in hv:
                    zz = z + bk; lo = max(lo, vx + rad - 0.92 * zz * th); hi = min(hi, vx - rad + 0.92 * zz * th)
                    un = max(un, vy + rad + 0.1 - 0.88 * zz * tv)
                if lo <= hi or bk >= 3.25:
                    side = min(max(0.0, lo), hi) if lo <= hi else (lo + hi) / 2; back = bk; upw = max(0.0, un); break
            OFF[f] = (upw, side, back, rt.copy(), fw.copy())
        segs_ = sorted(set([self.B0(b) for b in range(self.nb)] + [NF]))
        for i in range(len(segs_) - 1):
            a, e = segs_[i], segs_[i + 1]; ks = [f for f in range(a - a % STF, e, STF) if a <= f < e and f in OFF]
            if not ks: continue
            def win(f, idx):
                vals = [OFF[k][idx] for k in ks if abs(k - f) <= 18]
                return max(vals, key=abs) if vals else 0.0
            sm = {k: [win(k, 0), win(k, 1), win(k, 2)] for k in ks}
            for f in range(a, e):
                ws = [(k, max(0.0, 1 - abs(k - f) / 14.0)) for k in ks if abs(k - f) < 14]
                tw = sum(w for _, w in ws) or 1.0
                o = [sum(sm[k][q] * w for k, w in ws) / tw for q in range(3)]
                if max(abs(x) for x in o) < 1e-4: continue
                k0 = min(ks, key=lambda k: abs(k - f)); rt, fw = OFF[k0][3], OFF[k0][4]
                dc = UPV * o[0] + rt * o[1] - fw * o[2]; dt = UPV * o[0] + rt * o[1]
                # recuo nunca atravessa parede/movel: para antes do obstaculo e compensa abrindo a lente
                c0 = Vector([CX[j][f][1] for j in range(3)]); L_ = dc.length
                if L_ > 0.05:
                    hit = self._raycast(c0, dc / L_, L_ + 0.35)
                    if hit is not None:
                        ok = max(0.0, hit - 0.35); falta = L_ - ok
                        d_ = (Vector([TX[j][f][1] for j in range(3)]) - c0).length
                        dc = dc * (ok / L_); LN[f] = (f, LN[f][1] * d_ / (d_ + falta))
                for j in range(3):
                    CX[j][f] = (f, CX[j][f][1] + dc[j]); TX[j][f] = (f, TX[j][f][1] + dt[j])
        print('AUTOFRAME %.0fs quadros corrigidos %d' % (_t.time() - _t0, sum(1 for v in OFF.values() if max(abs(v[0]), abs(v[1]), abs(v[2])) > 0.005)))


# ================================================================== ACOES EXTRAS (pose = funcao do quadro)
def A_lookup(g, f, d):   # olha para o ceu
    p = M.idle(M.base(), f); k = ss(0, 10, g); p['head'][0] -= 0.42 * k; p['neck'][0] -= 0.12 * k; p['spine'][0] -= 0.05 * k; return p
def A_point_up(g, f, d):   # aponta para o ceu
    p = M.idle(M.base(), f); s = d.get('side', 'R'); k = ss(0, 8, g); X = 1 if s == 'L' else -1
    p['sh' + s][0] = -2.55 * k; p['sh' + s][1] = 0.92 * X * k; p['el' + s][0] = -0.12; p['head'][0] -= 0.35 * k; p['neck'][0] -= 0.1 * k; return p
def A_cheer(g, f, d):   # comemora com os bracos em V (palito: fora da cabeca grande)
    p = M.base(); r = math.sin(f * 0.6 + d.get('ph', 0)); k = ss(0, 6, g)
    p['shL'][0] = p['shR'][0] = -2.3 * k; p['shL'][1] = (0.88 + 0.06 * r) * k; p['shR'][1] = (-0.88 - 0.06 * r) * k
    p['elL'][0] = p['elR'][0] = -0.25; p['spine'][0] = -0.12; p['head'][0] = -0.2; p['dz'] = 0.09 * abs(r); return p
def A_wave(g, f, d):   # acena
    p = M.idle(M.base(), f); k = ss(0, 6, g); w = math.sin(f * 0.45)
    p['shR'][0] = -2.0 * k; p['shR'][1] = -0.9 * k; p['elR'][0] = -0.6 * k; p['elR'][2] = 0.5 * w * k; return p
def A_scared(g, f, d):   # encolhido, olhando em volta
    p = M.idle(M.base(), f, 0.6); k = ss(0, 8, g); lk = math.sin(f * 0.09 + d.get('ph', 0))
    for s, X in (('L', 1), ('R', -1)): p['sh' + s][0] = -0.8 * k; p['sh' + s][1] = 0.35 * X * k; p['el' + s][0] = -1.9 * k
    p['spine'][0] += 0.15 * k; p['head'][2] += 0.5 * lk * k; p['knL'][0] += 0.15 * k; p['knR'][0] += 0.15 * k; p['dz'] = -0.03 * k; return p
def A_think(g, f, d):   # mao no queixo
    p = M.idle(M.base(), f); k = ss(0, 10, g)
    p['shR'][0] = -0.9 * k; p['shR'][1] = 0.45 * k; p['elR'][0] = -2.2 * k; p['shL'][0] = -0.4 * k; p['shL'][1] = -0.5 * k; p['elL'][0] = -1.4 * k
    p['head'][0] += 0.05 * math.sin(f * 0.05); p['head'][2] += 0.12 * k; return p
def A_present(g, f, d):   # apresenta algo ao lado (palma aberta)
    p = M.idle(M.base(), f); s = d.get('side', 'R'); X = 1 if s == 'L' else -1; k = ss(0, 10, g); b = math.sin(f * 0.11)
    p['sh' + s][0] = -1.0 * k; p['sh' + s][1] = 0.75 * X * -1 * k + 0.05 * b; p['el' + s][0] = -0.35 * k; p['head'][2] += 0.25 * X * -1 * k; return p
def A_facepalm(g, f, d):
    p = M.idle(M.base(), f); k = ss(0, 8, g)
    p['shR'][0] = -1.3 * k; p['shR'][1] = 0.6 * k; p['elR'][0] = -2.3 * k; p['head'][0] += 0.25 * k; p['spine'][0] += 0.08 * k; return p
def A_yawn(g, f, d):   # boceja e espreguica
    p = M.idle(M.base(), f); k = ss(0, 12, g) * (1 - ss(40, 60, g))
    for s, X in (('L', 1), ('R', -1)): p['sh' + s][0] = -2.4 * k; p['sh' + s][1] = 0.9 * X * k; p['el' + s][0] = -0.5 * k
    p['head'][0] -= 0.3 * k; p['spine'][0] -= 0.12 * k; return p
def A_dig(g, f, d):   # cava com a pa
    p = M.base(); c = math.sin(f * 0.16 + d.get('ph', 0)); u = max(0.0, c)
    p['spine'][0] = 0.35 + 0.25 * u; p['hips'][0] = 0.1 + 0.1 * u; p['knL'][0] = p['knR'][0] = 0.35 + 0.2 * u
    for s in ('L', 'R'): p['sh' + s][0] = -0.9 + 0.7 * c; p['el' + s][0] = -0.5 - 0.3 * u
    p['head'][0] = -0.25; return p
def A_jumpup(g, f, d):   # pulo no lugar (agacha, sobe, cai)
    p = M.base(); per = d.get('per', 30); t = (g % per) / per; air = math.sin(min(1, max(0, (t - 0.25) / 0.6)) * math.pi)
    cr = max(0.0, 1 - abs(t - 0.15) / 0.15) + max(0.0, 1 - abs(t - 0.92) / 0.1)
    p['dz'] = 0.55 * air - 0.12 * cr; p['knL'][0] = p['knR'][0] = 0.9 * cr; p['hipL'][0] = p['hipR'][0] = -0.6 * cr; p['spine'][0] = 0.2 * cr
    for s, X in (('L', 1), ('R', -1)): p['sh' + s][0] = -2.3 * air + 0.4 * cr; p['sh' + s][1] = 0.85 * X * air
    return p
def A_sleep_stand(g, f, d):   # cochila em pe (cabeca caindo)
    p = M.idle(M.base(), f, 0.5); n = abs(math.sin(f * 0.04)); p['head'][0] += 0.45 * n; p['spine'][0] += 0.08 * n
    p['shL'][0] = p['shR'][0] = 0.05; return p
for _n, _f in list(globals().items()):
    if _n.startswith('A_'): setattr(M, _n, _f)

# ================================================================== CENARIOS
def set_rua(origin, mood='day', vazia=False, verde=0.0, seed=3, noite_luzes=True, arv_frente=True):
    """rua de cidade (calcada, lojas, postes); verde>0 = mato e arvores tomando a rua"""
    S_ = Set('rua', origin, mood); ox, oy = origin; r = random.Random(seed)
    plane(ox - 60, ox + 60, oy - 4, oy + 4, 0, toon('asphalt', '#4b4f57' if not verde else '#55594f', shade=0.7, tex='asphalt'))
    for i in range(-60, 60, 6): plane(ox + i, ox + i + 3, oy - 0.08, oy + 0.08, 0.003, toon('dash', '#f2e3a0', flat=True))
    for Y in (-1, 1):
        plane(ox - 60, ox + 60, oy + (4 if Y > 0 else -7), oy + (7 if Y > 0 else -4), 0.12, toon('sidewalk', '#c9c4ba', shade=0.7, tex='concrete'))
        for i in range(16):
            hx = ox - 55 + i * 7.4 + r.uniform(-0.5, 0.5); hh = r.uniform(4, 9)
            P3.shop(hx, oy + 10 * Y, 6.6, max(5.0, hh + 1.5), ['#f2e3c6', '#d98b6a', '#9fc4c9', '#f0c75e', '#b9d98a'][i % 5], rz=0 if Y > 0 else math.pi, d=6.0,
                    awn=(['#e2382f', '#2f6fd6', '#3cae5a'][i % 3], '#ffffff'))
        for i in range(0, 120, 15):
            if Y < 0 and abs(i - 60) < 20: continue   # nada entre a camera e a cena
            make('cylcap', (ox - 60 + i, oy + 4.6 * Y, 2.2), (0.07, 0.07, 2.2), mat=toon('pole', '#8a8f99', shade=0.6), segs=8)
    for i in range(8): P3.tree(ox - 50 + i * 14 + r.uniform(-2, 2), oy + 5.6, h=r.uniform(4.5, 6.5), seed=i + seed)
    if verde:
        G = toon('mato', '#4f9a35', shade=0.7, tex='grass'); G2 = toon('mato2', '#6db84a', shade=0.7, tex='grass')
        for i in range(int(160 * verde)):
            x = ox + r.uniform(-40, 40); y = oy + r.uniform(-6.5, 6.5)
            make('sphere', (x, y, 0.1), (r.uniform(0.3, 1.1), r.uniform(0.3, 1.1), r.uniform(0.25, 0.6)), mat=G if i % 2 else G2, ol=0.012, segs=10)
        for i in range(int(26 * verde)):
            x = ox + r.uniform(-40, 40); y = oy + (r.choice((-1, 1)) if arv_frente else 1) * r.uniform(1.5, 6.5)
            if abs(x - ox) < 3 and abs(y - oy) < 3: continue
            P3.tree(x, y, h=r.uniform(4, 8), seed=i + 40)
    S_.sky = M.sky_dome((ox, oy, 0), 140, '#4a9be8', '#cfeaff', 'sky_rua%d' % seed)[0] if mood != 'night' else M.sky_dome((ox, oy, 0), 140, '#0d1a3d', '#2a3d6e', 'sky_ruan%d' % seed, stars=True)[0]
    return S_

def set_explica(origin, col='#14325e', line='#2d5d9c', rico=True):
    S_ = Set('explica', origin, 'explica'); ox, oy = origin
    if rico:   # ordem do Gibson 11/12: cenario cheio de detalhe (sala de ciencia em volta)
        import decor; decor.estudio(origin)
    plane(ox - 30, ox + 30, oy - 30, oy + 30, 0, toon('gridF' + col, col, shade=0.75))
    for i in range(-15, 16):
        plane(ox - 30, ox + 30, oy + i * 2 - 0.02, oy + i * 2 + 0.02, 0.003, toon('gridL' + line, line, flat=True))
        plane(ox + i * 2 - 0.02, ox + i * 2 + 0.02, oy - 30, oy + 30, 0.003, toon('gridL' + line, line, flat=True))
    M.sky_dome((ox, oy, 0), 40, '#0d1e3d', '#2a5596', 'sky_ex%d' % int(ox))
    return S_

def set_espaco(origin, rico=True):
    S_ = Set('espaco', origin, 'space'); ox, oy = origin
    if rico:
        import decor; decor.espaco(origin)
    M.sky_dome((ox, oy, 0), 160, '#02040c', '#0a1230', 'sky_esp%d' % int(ox), stars=True)
    return S_

def set_campo(origin, mood='day', seed=5, arvores=18, cerca=True, grama='#5aa83c'):
    S_ = Set('campo', origin, mood); ox, oy = origin; r = random.Random(seed)
    G1 = toon('grassc' + grama, grama, shade=0.7, tex='grass')
    make('grid:60', (ox, oy, 0), (120, 120, 1), mat=G1, smooth=True, name='chao%d' % seed)
    for i in range(arvores):
        a = r.uniform(0, 2 * math.pi); d = r.uniform(16, 60)
        P3.tree(ox + math.cos(a) * d, oy + abs(math.sin(a)) * d * 1.0 + 6, h=r.uniform(5, 9), seed=i + seed)
    for i in range(40):
        make('sphere', (ox + r.uniform(-40, 40), oy + r.uniform(-10, 40), 0.05), (r.uniform(0.3, 0.9), r.uniform(0.3, 0.9), 0.18), mat=toon('bush', '#3f8a2c', shade=0.7, tex='grass'), ol=0.01, segs=10)
    if cerca:
        W_ = toon('fence', '#9a6a40', shade=0.6, tex='wood')
        for i in range(-20, 21):
            make('cube', (ox + i * 1.6, oy + 9, 0.5), (0.05, 0.05, 0.5), mat=W_, ol=0.01, smooth=False)
        for z in (0.35, 0.75): make('cube', (ox, oy + 9, z), (32, 0.03, 0.05), mat=W_, ol=0.01, smooth=False)
    for i in range(5):   # colinas ao fundo
        make('sphere', (ox - 80 + i * 40, oy + 90 + r.uniform(-10, 10), -8), (35, 20, 18), mat=toon('hill%d' % i, ['#6db84a', '#5aa83c'][i % 2], shade=0.7, tex='grass'), segs=24)
    if mood == 'night': S_.sky = M.sky_dome((ox, oy, 0), 140, '#0d1a3d', '#2a3d6e', 'sky_cn%d' % seed, stars=True)[0]
    elif mood == 'dusk': S_.sky = M.sky_dome((ox, oy, 0), 140, '#3a5a9a', '#f2a65a', 'sky_cd%d' % seed)[0]
    else: S_.sky = M.sky_dome((ox, oy, 0), 140, '#4a9be8', '#dff0ff', 'sky_cd%d' % seed)[0]
    return S_

def set_mar(origin, mood='day', areia=True, seed=9):
    """praia/mar: areia na frente (y<0), mar com ondas a partir de y=+6"""
    S_ = Set('mar', origin, mood); ox, oy = origin; r = random.Random(seed)
    if areia:
        plane(ox - 60, ox + 60, oy - 30, oy + 8, 0, toon('sand', '#e8cf98', shade=0.7, tex='sand'))
        for i in range(30):
            make('sphere', (ox + r.uniform(-40, 40), oy + r.uniform(-25, 6), 0), (r.uniform(0.3, 1.2), r.uniform(0.3, 1.2), 0.06), mat=toon('sand2', '#d9bd85', shade=0.7, tex='sand'), segs=10)
    sea = make('grid:200', (ox, oy + 48 if areia else oy, -0.1), (90, 60 if areia else 120, 1), mat=toon('sea', '#2b6f9e' if mood != 'night' else '#1d3f66', shade=0.62, spec=True), name='sea%d' % seed, smooth=True)
    wv = sea.modifiers.new('wave', 'WAVE'); wv.height = 0.18; wv.width = 3.5; wv.speed = 0.08; wv.narrowness = 1.2
    wv2 = sea.modifiers.new('wave2', 'WAVE'); wv2.height = 0.1; wv2.width = 2.2; wv2.speed = 0.06; wv2.start_position_x = 30; wv2.start_position_y = 12
    if areia:
        for i in range(18): make('sphere', (ox + r.uniform(-40, 40), oy + 6.3 + r.uniform(-0.3, 0.3), 0.02), (r.uniform(0.6, 1.8), 0.12, 0.03), mat=toon('foam', '#f2f8ff', shade=0.85), segs=10)
    if mood == 'night':
        S_.sky = M.sky_dome((ox, oy, 0), 160, '#0b1633', '#253a66', 'sky_mn%d' % seed, stars=True)[0]
    elif mood == 'dusk':
        S_.sky = M.sky_dome((ox, oy, 0), 160, '#3a5a9a', '#f2a65a', 'sky_md%d' % seed)[0]
    else:
        S_.sky = M.sky_dome((ox, oy, 0), 160, '#5fa8e8', '#dff0ff', 'sky_m%d' % seed)[0]
    S_.sea = sea
    return S_

def set_sala(origin, parede='#e9dcc6', chao='#b07a4a', mood='interior', janela_noite=True, seed=2):
    """sala/quarto: chao de madeira, parede no fundo (y=+3) e nas laterais (x=+-4.5); frente aberta para a camera"""
    S_ = Set('sala', origin, mood); ox, oy = origin
    plane(ox - 5, ox + 5, oy - 6, oy + 3.2, 0, toon('floorw' + chao, chao, shade=0.7, tex='wood'))
    WAL = toon('wall' + parede, parede, shade=0.72, tex='plaster')
    make('cube', (ox, oy + 3.25, 2.6), (5, 0.08, 2.6), mat=WAL, ol=0.015, smooth=False)
    for X in (-1, 1): make('cube', (ox + 5.0 * X, oy - 1.4, 2.6), (0.08, 4.7, 2.6), mat=WAL, ol=0.015, smooth=False)
    make('cube', (ox, oy + 3.17, 0.08), (5, 0.03, 0.08), mat=toon('rodape', '#7a5030', shade=0.65), smooth=False)
    P3.window(ox - 2.4, oy + 3.18, 1.75, night=janela_noite)
    P3.picture(ox + 1.6, oy + 3.18, 1.9); P3.shelf(ox + 3.4, oy + 3.0, 1.5)
    P3.rug(ox, oy - 0.2, 3.0, 2.0)
    bpy.ops.object.light_add(type='POINT', location=(ox, oy - 0.5, 3.0)); L = bpy.context.object; L.data.energy = 300; L.data.color = (1.0, 0.88, 0.7); L.data.shadow_soft_size = 1.2
    S_.lamp = L
    return S_

# ================================================================== OBJETOS
def globe(pos, R=1.0, name='globe', parent=None, nuvens=True, seed=4):
    """planeta Terra: oceano + continentes (manchas verdes) + calotas + nuvens; gira no proprio eixo"""
    e = empty(name, pos, parent)
    make('sphere', pos, (R, R, R), mat=toon('ocean', '#2f78c8', shade=0.62, spec=True), ol=0.02 * R, parent=e, segs=40)
    r = random.Random(seed); LAND = toon('land', '#4fae4a', shade=0.7); LAND2 = toon('land2', '#c9b06a', shade=0.7)
    conts = [(0.3, 0.9, 0.55), (0.7, -0.4, 0.5), (2.2, 0.5, 0.6), (2.6, -0.3, 0.45), (3.9, 0.7, 0.5), (4.3, -0.5, 0.4), (5.4, 0.2, 0.35)]
    for lon, lat, s in conts:
        for k in range(4):
            lo = lon + r.uniform(-0.25, 0.25); la = lat + r.uniform(-0.2, 0.2); ss_ = s * r.uniform(0.5, 0.9) * R
            d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
            make('sphere', tuple(Vector(pos) + d * R * 0.985), (ss_, ss_, ss_ * 0.2), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=LAND if k % 3 else LAND2, parent=e, segs=14)
    for Z in (1, -1): make('sphere', (pos[0], pos[1], pos[2] + Z * R * 0.96), (R * 0.3, R * 0.3, R * 0.08), mat=toon('ice', '#f4f8ff', shade=0.85), parent=e, segs=20)
    if nuvens:
        CL = toon('cloudw', '#ffffff', shade=0.85, alpha=False)
        for k in range(10):
            lo = r.uniform(0, 6.28); la = r.uniform(-1.0, 1.0); d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
            make('sphere', tuple(Vector(pos) + d * R * 1.03), (R * 0.22, R * 0.12, R * 0.03), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=CL, parent=e, segs=10)
    T = empty(name + '_tilt', pos, parent)   # eixo inclinado de lado (calotas nas bordas, nao no meio da tela); gira no proprio eixo
    e.parent = T; e.location = (0, 0, 0); T.rotation_euler = (0, math.radians(-23), 0)
    return e

def spin(o, f0, f1, turns=0.25, axis=2):
    key(o, 'rotation_euler', axis, [(f0, o.rotation_euler[axis]), (f1, o.rotation_euler[axis] + turns * 2 * math.pi)])

def moon(pos, R=1.0, name='moon', glow=True):
    e = empty(name, pos)
    make('sphere', pos, (R, R, R), mat=toon('moonm', '#efe9d2', shade=0.7, emit=1.15 if glow else 1.0, flat=glow), ol=0.0 if glow else 0.02 * R, parent=e, segs=40)
    r = random.Random(11); CR = toon('crater', '#cfc6a8', shade=0.7, flat=glow)
    for k in range(12):
        lo = r.uniform(-1.2, 1.2) - math.pi / 2; la = r.uniform(-1.0, 1.0); s = r.uniform(0.08, 0.22) * R
        d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
        make('sphere', tuple(Vector(pos) + d * R * 0.99), (s, s, s * 0.15), rot=tuple(d.to_track_quat('Z', 'Y').to_euler()), mat=CR, parent=e, segs=12)
    return e

def chicken(pos, parent=None, s=1.0, name=None):
    e = empty(name or 'chk%d' % random.randint(0, 10**6), pos, parent)
    W_ = toon('chkw', '#fbfaf5', shade=0.75); R_ = toon('chkr', '#e2382f', shade=0.7); Y_ = toon('chky', '#f2b43a', shade=0.7)
    x, y, z = pos
    make('sphere', (x, y, z + 0.22 * s), (0.17 * s, 0.22 * s, 0.17 * s), mat=W_, ol=0.008, parent=e, segs=16)
    make('sphere', (x, y - 0.17 * s, z + 0.4 * s), (0.09 * s, 0.09 * s, 0.1 * s), mat=W_, ol=0.008, parent=e, segs=14)
    make('sphere', (x, y - 0.17 * s, z + 0.51 * s), (0.03 * s, 0.06 * s, 0.04 * s), mat=R_, parent=e, segs=10)
    make('cone', (x, y - 0.27 * s, z + 0.4 * s), (0.03 * s, 0.03 * s, 0.05 * s), rot=(math.pi / 2, 0, 0), mat=Y_, parent=e, segs=8)
    make('sphere', (x, y + 0.2 * s, z + 0.3 * s), (0.1 * s, 0.06 * s, 0.12 * s), rot=(-0.5, 0, 0), mat=W_, ol=0.008, parent=e, segs=12)
    for X in (-1, 1):
        make('sphere', (x + 0.05 * X, y - 0.24 * s, z + 0.43 * s), (0.015 * s, 0.01 * s, 0.018 * s), mat=toon('ink', '#1d1418', flat=True), parent=e, segs=8)
        make('cylcap', (x + 0.06 * X, y, z + 0.05 * s), (0.012 * s, 0.012 * s, 0.06 * s), mat=Y_, parent=e, segs=6)
    return e

def iceberg(pos, s=1.0, name='iceberg'):
    e = empty(name, pos); r = random.Random(5); IC = toon('icem', '#e8f6ff', shade=0.78); IC2 = toon('icem2', '#bfe3f5', shade=0.7)
    x, y, z = pos
    for k in range(9):
        make('sphere', (x + r.uniform(-1.2, 1.2) * s, y + r.uniform(-0.8, 0.8) * s, z + r.uniform(0.3, 2.6) * s), (r.uniform(1.0, 2.0) * s, r.uniform(0.9, 1.6) * s, r.uniform(1.0, 2.2) * s),
             rot=(r.uniform(0, 1), r.uniform(0, 1), r.uniform(0, 3)), mat=IC if k % 3 else IC2, ol=0.03 * s, parent=e, segs=7, smooth=False)
    make('cone', (x + 0.3 * s, y, z + 3.6 * s), (1.0 * s, 0.9 * s, 1.6 * s), mat=IC, ol=0.03 * s, parent=e, segs=6, smooth=False)
    return e

def liner(pos, s=1.0, name='liner', funnels=4, hull='#1a1a1a', rz=0.0):
    """transatlantico de 4 chamines (casco preto, faixa vermelha, superestrutura branca): comprimento 40*s m"""
    e = empty(name, pos); x, y, z = pos
    H = toon('hullL', hull, shade=0.55); RED = toon('hullR', '#a8322c', shade=0.6); WH = toon('supW', '#f2efe6', shade=0.75); FN = toon('funnel', '#d9a23a', shade=0.65)
    L, Wd = 20 * s, 2.4 * s
    make('cube', (x, y, z + 1.0 * s), (L, Wd, 1.6 * s), mat=H, ol=0.03 * s, parent=e, smooth=False, bevel=0.2 * s)
    make('cone', (x - L - 1.6 * s, y, z + 1.0 * s), (Wd * 1.0, 1.6 * s, 1.8 * s), rot=(math.pi / 2, 0, -math.pi / 2), mat=H, ol=0.03 * s, parent=e, segs=4, smooth=False)
    make('cube', (x, y, z - 0.45 * s), (L, Wd * 1.001, 0.25 * s), mat=RED, parent=e, smooth=False)
    make('cube', (x + 1.0 * s, y, z + 3.1 * s), (L * 0.78, Wd * 0.85, 0.5 * s), mat=WH, ol=0.02 * s, parent=e, smooth=False)
    make('cube', (x + 1.0 * s, y, z + 3.9 * s), (L * 0.6, Wd * 0.7, 0.35 * s), mat=WH, ol=0.02 * s, parent=e, smooth=False)
    WIN = toon('winL', '#ffd46b', flat=True, emit=1.4)
    for i in range(30):
        for zz in (1.7, 2.3):
            make('cube', (x - L * 0.9 + i * L * 1.8 / 30, y - Wd - 0.01, z + zz * s), (0.12 * s, 0.01, 0.1 * s), mat=WIN, parent=e, smooth=False)
    for k in range(funnels):
        fx_ = x + L * 0.5 - k * L * 0.33
        make('cylcap', (fx_, y, z + 5.6 * s), (0.75 * s, 0.75 * s, 1.6 * s), rot=(0, -0.12, 0), mat=FN, ol=0.02 * s, parent=e, segs=16)
        make('cylcap', (fx_ - 0.2 * s, y, z + 7.2 * s), (0.77 * s, 0.77 * s, 0.25 * s), rot=(0, -0.12, 0), mat=toon('funtop', '#1a1a1a', shade=0.6), parent=e, segs=16)
    for X in (-1, 1): make('cylcap', (x + X * L * 0.8, y, z + 6.5 * s), (0.08 * s, 0.08 * s, 3.5 * s), mat=toon('mast', '#6e4528', shade=0.6), parent=e, segs=6)
    e.rotation_euler[2] = rz
    return e

def lifeboat(pos, s=1.0, name='bote', rz=0.0):
    e = empty(name, pos); x, y, z = pos
    make('sphere', (x, y, z + 0.25 * s), (0.75 * s, 2.0 * s, 0.5 * s), mat=toon('boteW', '#f2efe6', shade=0.7, tex='wood'), ol=0.02 * s, parent=e, segs=20, cut=lambda c: c.z > 0.4)
    make('cylcap', (x, y, z + 0.44 * s), (0.7 * s, 1.9 * s, 0.02 * s), mat=toon('boteI', '#9a6a40', shade=0.6, tex='wood'), parent=e, segs=20)
    e.rotation_euler[2] = rz
    return e

def galleon(pos, s=1.0, name='galeao', rz=0.0, flag=('#f07f2a', '#ffffff', '#2f6fd6')):
    """navio a vela do seculo XVII (casco de madeira, 3 mastros, velas, bandeira de 3 faixas)"""
    e = empty(name, pos); x, y, z = pos
    WD = toon('galW', '#7a4a26', shade=0.6, tex='wood'); WD2 = toon('galW2', '#5a3418', shade=0.6, tex='wood'); SAIL = toon('sail', '#f2ead2', shade=0.78, tex='fabric')
    make('sphere', (x, y, z + 0.6 * s), (5.0 * s, 1.5 * s, 1.6 * s), mat=WD, ol=0.03 * s, parent=e, segs=24, cut=lambda c: c.z > 0.55)
    make('cube', (x - 4.0 * s, y, z + 1.9 * s), (1.2 * s, 1.2 * s, 0.7 * s), mat=WD2, ol=0.03 * s, parent=e, smooth=False)
    make('cube', (x + 3.6 * s, y, z + 1.6 * s), (0.9 * s, 1.1 * s, 0.4 * s), mat=WD2, ol=0.03 * s, parent=e, smooth=False)
    for k, mx in enumerate((-2.4, 0.4, 3.0)):
        hm = (6.5, 7.5, 5.5)[k] * s
        make('cylcap', (x + mx * s, y, z + 1.2 * s + hm / 2), (0.1 * s, 0.1 * s, hm / 2), mat=WD2, parent=e, segs=8)
        for j, (zz, w) in enumerate(((0.35, 1.1), (0.7, 0.85))):
            make('cube', (x + mx * s, y - 0.05 * s, z + 1.2 * s + hm * zz), (0.06 * s, w * 1.6 * s, hm * 0.16), mat=SAIL, ol=0.015 * s, parent=e, smooth=False)
    for j, c in enumerate(flag):
        make('cube', (x - 2.4 * s - 0.7 * s, y, z + 1.2 * s + 6.5 * s + 0.35 * s - j * 0.22 * s), (0.6 * s, 0.01, 0.11 * s), mat=toon('flag%s' % c, c, shade=0.7), parent=e, smooth=False)
    e.rotation_euler[2] = rz
    return e

def cannon(pos, rz=0.0, s=1.0, name='canhao'):
    e = empty(name, pos); x, y, z = pos
    IR = toon('cannonI', '#2b2d33', shade=0.5, spec=True); WD = toon('cannonW', '#7a4a26', shade=0.6, tex='wood')
    make('cylcap', (x, y - 0.4 * s, z + 0.72 * s), (0.16 * s, 0.16 * s, 1.0 * s), rot=(math.pi / 2 - 0.12, 0, 0), mat=IR, ol=0.012 * s, parent=e, segs=14)
    make('cube', (x, y + 0.2 * s, z + 0.45 * s), (0.25 * s, 0.6 * s, 0.15 * s), mat=WD, ol=0.012 * s, parent=e, smooth=False)
    for X in (-1, 1): make('cylcap', (x + 0.32 * X * s, y, z + 0.45 * s), (0.45 * s, 0.45 * s, 0.05 * s), rot=(0, math.pi / 2, 0), mat=WD, ol=0.012 * s, parent=e, segs=16)
    e.rotation_euler[2] = rz
    return e

def crown(pos, s=1.0, name='coroa'):
    e = empty(name, pos); x, y, z = pos; G = toon('crownG', '#f2c230', shade=0.55, spec=True)
    make('cylcap', (x, y, z), (0.25 * s, 0.25 * s, 0.1 * s), mat=G, ol=0.01 * s, parent=e, segs=24)
    for k in range(6):
        a = k * math.pi / 3; make('cone', (x + 0.23 * s * math.cos(a), y + 0.23 * s * math.sin(a), z + 0.2 * s), (0.06 * s, 0.06 * s, 0.12 * s), mat=G, ol=0.008 * s, parent=e, segs=6)
        make('sphere', (x + 0.255 * s * math.cos(a), y + 0.255 * s * math.sin(a), z), (0.03 * s,) * 3, mat=toon('gem', ['#e2382f', '#2f6fd6'][k % 2], shade=0.5, spec=True), parent=e, segs=8)
    return e

def coin_pile(pos, n=12, seed=1, s=1.0):
    r = random.Random(seed); G = toon('gold', '#f2c230', shade=0.55, spec=True); out = []
    for k in range(n):
        out.append(make('cylcap', (pos[0] + r.uniform(-0.3, 0.3) * s, pos[1] + r.uniform(-0.3, 0.3) * s, pos[2] + 0.01 + k * 0.012 * s), (0.08 * s, 0.08 * s, 0.01 * s), rot=(r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2), 0), mat=G, ol=0.005, segs=18))
    return out

def big_coin(pos, R=0.6, name='moeda', txt='$'):
    e = empty(name, pos); G = toon('goldB', '#f2c230', shade=0.55, spec=True)
    make('cylcap', pos, (R, R, R * 0.12), rot=(math.pi / 2, 0, 0), mat=G, ol=0.02 * R, parent=e, segs=36)
    make('torus:0.08', (pos[0], pos[1] - R * 0.13, pos[2]), (R * 0.82, R * 0.82, R * 0.82), rot=(math.pi / 2, 0, 0), mat=toon('goldD', '#d9a520', shade=0.55), parent=e, segs=36)
    text3d(txt, (pos[0], pos[1] - R * 0.14, pos[2]), R * 0.9, '#b8860b', parent=e, extrude=0.02 * R)
    return e

def phone_big(pos, s=1.0, name='celular', screen='#7fd0ff'):
    e = empty(name, pos); x, y, z = pos
    make('cube', pos, (0.45 * s, 0.05 * s, 0.9 * s), mat=toon('phoneB', '#1f2329', shade=0.6), ol=0.02 * s, parent=e, smooth=False, bevel=0.08 * s)
    scr = make('cube', (x, y - 0.052 * s, z), (0.4 * s, 0.002, 0.8 * s), mat=toon('screenB' + screen, screen, flat=True, emit=1.4), parent=e, smooth=False)
    return e, scr

def bed_in(S_, x, y, rz=0.0): P3.bed(S_.o.x + x, S_.o.y + y, rz=rz)

def pyramid(pos, s=10.0, name='piramide'):
    e = empty(name, pos)
    make('cone', (pos[0], pos[1], pos[2] + s * 0.32), (s * 0.7, s * 0.7, s * 0.64), rot=(0, 0, math.pi / 4), mat=toon('pyr', '#e3c07a', shade=0.7, tex='stone'), ol=0.04, parent=e, segs=4, smooth=False)
    return e

def wolf(pos, s=1.0, rz=0.0, name='lobo'):
    e = empty(name, pos); x, y, z = pos; G = toon('wolfG', '#7d7a78', shade=0.65); G2 = toon('wolfL', '#c9c4bc', shade=0.7)
    make('sphere', (x, y, z + 0.55 * s), (0.2 * s, 0.5 * s, 0.2 * s), mat=G, ol=0.01, parent=e, segs=14)
    make('sphere', (x, y - 0.55 * s, z + 0.72 * s), (0.15 * s, 0.17 * s, 0.14 * s), mat=G, ol=0.01, parent=e, segs=14)
    make('cone', (x, y - 0.76 * s, z + 0.68 * s), (0.07 * s, 0.07 * s, 0.12 * s), rot=(math.pi / 2, 0, 0), mat=G2, ol=0.008, parent=e, segs=10)
    for X in (-1, 1):
        make('cone', (x + 0.08 * X, y - 0.5 * s, z + 0.88 * s), (0.04 * s, 0.03 * s, 0.07 * s), mat=G, ol=0.006, parent=e, segs=6)
        make('sphere', (x + 0.06 * X * s, y - 0.68 * s, z + 0.77 * s), (0.02 * s, 0.01, 0.02 * s), mat=toon('wolfE', '#f2c230', flat=True), parent=e, segs=8)
        for Y in (-1, 1): make('cylcap', (x + 0.1 * X * s, y + 0.32 * Y * s, z + 0.22 * s), (0.04 * s, 0.04 * s, 0.22 * s), mat=G, ol=0.006, parent=e, segs=8)
    make('cone', (x, y + 0.6 * s, z + 0.6 * s), (0.07 * s, 0.07 * s, 0.25 * s), rot=(-1.9, 0, 0), mat=G, ol=0.006, parent=e, segs=8)
    e.rotation_euler[2] = rz
    return e

# ================================================================== MULTIDAO (figurinhas em poucos objetos)
def crowd(x0, x1, y0, rows=3, ytier=1.2, s=1.9, seed=11, fill=0.92, spacing=0.95):
    """multidao em pe no chao, virada para -Y (camera). s = escala (figura base ~1 m)."""
    objs = M.build_crowd_merged(x0 / s, x1 / s, y0 / s, ytier / s, 0.0, rows, side=1, spacing=spacing, seed=seed, ngroups=4, rows_per=1, fill=fill, z0=0.0)
    for o in objs: o.scale = (s, s, s)
    return objs

def crowd_anim(objs, nf, jumps=(), cheer=(), clap=(), seed=0, hide=None):
    """jumps: quadros de pulo (todos juntos); cheer/clap: [(f0, f1)] bracos para cima / palmas; hide: [(f, 0/1)] visibilidade"""
    for gi, o in enumerate(objs):
        cg = o.get('cg', gi); ph = cg * 1.3 + seed; dl = (cg * 3) % 7
        Z = []; UP = []; CL = []
        for f in range(0, nf, 1):
            z = 0.012 * math.sin(f / 9 + ph); up = 0.0; cl = 0.0
            for jf in jumps:
                g = f - jf - dl * 0.4
                if -8 <= g <= 26:
                    cr = max(0.0, 1 - abs(g + 3) / 5) * 0.06; air = math.sin(min(1, max(0, g / 18)) * math.pi) if 0 <= g <= 18 else 0.0
                    z += 0.32 * air - cr; up = max(up, ss(-4, 2, g) * (1 - ss(20, 26, g)))
            for a, b in cheer:
                if a <= f < b: up = max(up, ss(a, a + 6, f) * (1 - ss(b - 6, b, f)) * (0.7 + 0.3 * abs(math.sin(f / 4.6 + ph)))); z += 0.05 * abs(math.sin(f / 4.6 + ph)) * ss(a, a + 6, f) * (1 - ss(b - 6, b, f))
            for a, b in clap:
                if a <= f < b: cl = max(cl, (0.72 + 0.28 * (0.5 + 0.5 * math.sin(f * 0.75 + ph))) * ss(a, a + 6, f) * (1 - ss(b - 6, b, f)))
            Z.append((f, z)); UP.append((f, up)); CL.append((f, cl))
        key(o, 'location', 2, Z)
        sk = o.data.shape_keys
        key(sk, 'key_blocks["up"].value', 0, UP); key(sk, 'key_blocks["clap"].value', 0, CL)
        if hide: vis(o, hide)

def weight_block(pos, w=1.2, h=0.9, txt='', col='#4a4e57', name='peso'):
    e = M.empty(name, pos); x, y, z = pos
    make('cube', (x, y, z + h / 2), (w / 2, w / 2 * 0.8, h / 2), mat=toon('iron' + col, col, shade=0.5, spec=True, tex='metal'), ol=0.02, parent=e, smooth=False, bevel=0.04)
    make('cube', (x, y, z + h + 0.06), (w * 0.18, 0.06, 0.08), mat=toon('iron' + col, col, shade=0.5, spec=True, tex='metal'), ol=0.01, parent=e, smooth=False)
    if txt: text3d(txt, (x, y - w / 2 * 0.8 - 0.02, z + h / 2), min(0.3, w * 0.9 / max(3, len(txt)) * 1.6), '#ffd23a', parent=e)
    return e

def atom(pos, R=0.6, name='atomo'):
    e = M.empty(name, pos); x, y, z = pos
    make('sphere', pos, (R * 0.22,) * 3, mat=toon('nucleo', '#e2382f', shade=0.6), ol=0.01, parent=e, segs=16)
    for k in range(3):
        make('torus:0.03', pos, (R, R, R), rot=(math.pi / 2 + 0.6 * (k - 1), 0, k * 1.05), mat=toon('orb', '#7fd0ff', flat=True, emit=1.2), parent=e, segs=40)
        a = k * 2.1; make('sphere', (x + R * math.cos(a), y, z + R * math.sin(a) * 0.4), (R * 0.07,) * 3, mat=toon('elet', '#ffd23a', flat=True, emit=1.3), parent=e, segs=10)
    return e

def tv(pos, w=1.3, h=0.8, col='#5fb6ff', name='tv', rz=0.0):
    e = M.empty(name, pos); x, y, z = pos
    make('cube', pos, (w / 2, 0.06, h / 2), mat=toon('tvb', '#1f2329', shade=0.6), ol=0.012, parent=e, smooth=False, bevel=0.02)
    make('cube', (x, y - 0.065, z), (w / 2 - 0.05, 0.005, h / 2 - 0.05), mat=toon('tvs' + col, col, flat=True, emit=1.4), parent=e, smooth=False)
    make('cylcap', (x, y + 0.05, z - h / 2 - 0.25), (0.04, 0.04, 0.25), mat=toon('tvb', '#1f2329', shade=0.6), parent=e, segs=8)
    make('cube', (x, y + 0.05, z - h / 2 - 0.5), (0.3, 0.15, 0.03), mat=toon('tvb', '#1f2329', shade=0.6), ol=0.008, parent=e, smooth=False)
    e.rotation_euler[2] = rz
    return e

def calendar(pos, txt, w=0.9, name=None, col='#e2382f'):
    e = M.empty(name or 'cal_' + txt, pos); x, y, z = pos
    make('cube', pos, (w / 2, 0.02, w * 0.6), mat=toon('calp', '#fbfaf5', shade=0.85), ol=0.012, parent=e, smooth=False)
    make('cube', (x, y - 0.005, z + w * 0.48), (w / 2, 0.022, w * 0.12), mat=toon('calh' + col, col, shade=0.7), parent=e, smooth=False)
    text3d(txt, (x, y - 0.03, z - w * 0.08), w * 0.42, '#1d1418', parent=e)
    return e

def brain(pos, R=1.0, name='cerebro'):
    """cerebro visto de lado (frente do cerebro para -x da tela): lobo grande com sulcos, lobo temporal, cerebelo listrado e tronco"""
    e = M.empty(name, pos); x, y, z = pos; P_ = toon('brainp', '#f4a3b8', shade=0.68); P2 = toon('brainp2', '#c95f7e', flat=True); P3_ = toon('brainp3', '#e98aa4', shade=0.66)
    make('sphere', (x, y, z), (1.0 * R, 0.62 * R, 0.66 * R), mat=P_, ol=0.025 * R, parent=e, segs=32)
    make('sphere', (x + 0.05 * R, y - 0.02 * R, z - 0.42 * R), (0.62 * R, 0.5 * R, 0.3 * R), mat=P_, ol=0.02 * R, parent=e, segs=24)
    make('sphere', (x + 0.72 * R, y + 0.05 * R, z - 0.52 * R), (0.36 * R, 0.4 * R, 0.24 * R), mat=P3_, ol=0.02 * R, parent=e, segs=20)
    for k in range(4): make('cylcap', (x + 0.72 * R, y - 0.36 * R, z - 0.42 * R - k * 0.08 * R), (0.26 * R * (1 - 0.12 * k), 0.006 * R, 0.008 * R), mat=P2, parent=e, segs=6)
    make('cylcap', (x + 0.42 * R, y + 0.05 * R, z - 0.78 * R), (0.12 * R, 0.12 * R, 0.3 * R), rot=(0, -0.3, 0), mat=P3_, ol=0.012 * R, parent=e, segs=12)
    r = random.Random(3)
    for k in range(34):   # sulcos: arcos escuros na face voltada para a camera
        u = r.uniform(-0.85, 0.85); v = r.uniform(-0.5, 0.85)
        if (u / 0.95) ** 2 + (v / 0.72) ** 2 > 0.92: continue
        yy = y - 0.62 * R * math.sqrt(max(0.05, 1 - (u / 1.0) ** 2 - (v / 0.66) ** 2)) - 0.01 * R
        make('torus:0.1', (x + u * R, yy, z + v * R), (0.13 * R, 0.13 * R, 0.13 * R), rot=(math.pi / 2, r.uniform(0, 3), 0), mat=P2, parent=e, segs=10)
    make('cylcap', (x - 0.05 * R, y - 0.6 * R, z + 0.12 * R), (0.75 * R, 0.008 * R, 0.012 * R), rot=(0, 0.35, 0), mat=P2, parent=e, segs=6)
    return e

def sofa(pos, rz=0.0, col='#3c6fb0', name='sofa'):
    e = M.empty(name, pos); x, y, z = pos; C = toon('sofa' + col, col, shade=0.66, tex='fabric')
    make('cube', (x, y, z + 0.25), (1.0, 0.45, 0.2), mat=C, ol=0.015, parent=e, smooth=False, bevel=0.06)
    make('cube', (x, y + 0.38, z + 0.6), (1.0, 0.12, 0.35), mat=C, ol=0.015, parent=e, smooth=False, bevel=0.06)
    for X in (-1, 1): make('cube', (x + 0.95 * X, y, z + 0.45), (0.12, 0.45, 0.2), mat=C, ol=0.015, parent=e, smooth=False, bevel=0.05)
    e.rotation_euler[2] = rz
    return e

# ================================================================== VIDA NO CENARIO (aves, nuvens, barcos, vila) - player anima por quadro
_NB = [0]
def birds(center, n=7, R=14.0, z=9.0, s=1.0, seed=1, col='#f4f4f4', wing='#d9dde3', speed=0.012, spread=6.0, dark=False):
    """bando de aves (gaivotas) voando em circulo largo sobre o cenario; asas batem e planam (player: fly/flap)"""
    r = random.Random(seed); out = []
    if dark: col, wing = '#2b2b33', '#3a3a44'
    B = toon('bird' + col, col, shade=0.75); W = toon('birdw' + wing, wing, shade=0.7); K = toon('beak', '#f2b93b', shade=0.7); E = toon('beye', '#1a1a1a', flat=True)
    for i in range(n):
        _NB[0] += 1; nm = 'bird%d' % _NB[0]
        g = empty(nm, (0, 0, 0))
        make('sphere', (0, 0, 0), (0.09 * s, 0.26 * s, 0.09 * s), mat=B, ol=0.01 * s, parent=g, segs=10)
        make('sphere', (0, 0.25 * s, 0.05 * s), (0.07 * s, 0.08 * s, 0.07 * s), mat=B, ol=0.01 * s, parent=g, segs=10)
        make('cone', (0, 0.35 * s, 0.04 * s), (0.025 * s, 0.025 * s, 0.05 * s), rot=(-math.pi / 2, 0, 0), mat=K, parent=g, segs=6)
        make('cone', (0, -0.27 * s, 0.0), (0.07 * s, 0.02 * s, 0.09 * s), rot=(math.pi / 2, 0, 0), mat=W, parent=g, segs=6)
        for X, sx in ((-1, 'wl'), (1, 'wr')):
            wp = empty('%s_%s' % (nm, sx), (0.06 * s * X, 0.02 * s, 0.02 * s), g)
            make('sphere', (0.42 * s * X, 0.0, 0.02 * s), (0.4 * s, 0.13 * s, 0.025 * s), mat=W, ol=0.008 * s, parent=wp, segs=10)
            make('sphere', (0.78 * s * X, -0.05 * s, 0.02 * s), (0.12 * s, 0.08 * s, 0.022 * s), mat=toon('wtip', '#3a3a44', shade=0.7), parent=wp, segs=8)
        rx = R * r.uniform(0.75, 1.25); ry = R * r.uniform(0.5, 0.9); w = speed * r.uniform(0.8, 1.2) * r.choice((1, -1))
        cx = center[0] + r.uniform(-spread, spread); cy = center[1] + r.uniform(-spread, spread)
        g['fly'] = '%.2f,%.2f,%.2f,%.2f,%.2f,%.4f,%.2f' % (cx, cy, z + r.uniform(-2, 2), rx, ry, w, r.uniform(0, 6.28))
        g['flap'] = r.uniform(0.45, 0.65)
        out.append(g)
    return out

def clouds(center, n=6, spread=70.0, z=(28, 40), y=(40, 90), seed=2, col='#ffffff', drift=0.006, dark=False):
    """nuvens fofas (bolas agrupadas) que andam devagar no ceu"""
    r = random.Random(seed); out = []
    if dark: col = '#5a6170'
    C = toon('cloud' + col, col, shade=0.86)
    for i in range(n):
        cx = center[0] + r.uniform(-spread, spread); cy = center[1] + r.uniform(*y); cz = r.uniform(*z)
        g = empty('cloud%d_%d' % (seed, i), (cx, cy, cz))
        for j in range(r.randint(4, 6)):
            k = r.uniform(2.2, 4.2); make('sphere', (cx + j * 2.6 - 6 + r.uniform(-0.6, 0.6), cy + r.uniform(-1, 1), cz + r.uniform(-0.6, 1.4) + (k - 3) * 0.3), (k * 1.25, k, k * 0.8), mat=C, parent=g, segs=12)
        g['drift'] = '%.4f,0' % (drift * r.uniform(0.6, 1.4)); out.append(g)
    return out

def boat_bob(o, A=0.12, spd=0.07, ph=0.0):
    """barco ancorado subindo e descendo na onda (player)"""
    o['bob'] = '%.3f,%.3f,%.2f' % (A, spd, ph); return o

def fishing_boat(pos, s=1.0, rz=0.0, col='#e2382f', name=None):
    """barco de pesca de madeira: casco, faixa, cabine, mastro"""
    _NB[0] += 1; g = empty(name or 'barcop%d' % _NB[0], pos)
    g.rotation_euler = (0, 0, rz)
    H = toon('bhull' + col, col, shade=0.65, tex='wood'); Wd = toon('bwood', '#f2e3c6', shade=0.7, tex='wood'); D = toon('bdark', '#3a2a1e', shade=0.6)
    x, y, z = pos
    make('sphere', (x, y, z + 0.35 * s), (0.9 * s, 2.4 * s, 0.55 * s), mat=H, ol=0.02 * s, parent=g, segs=20, cut=lambda c: c.z > 0.3)
    make('cube', (x, y, z + 0.52 * s), (0.78 * s, 2.0 * s, 0.03 * s), mat=Wd, parent=g, smooth=False)
    make('cube', (x, y - 0.5 * s, z + 0.95 * s), (0.5 * s, 0.55 * s, 0.42 * s), mat=Wd, ol=0.015 * s, parent=g, smooth=False, bevel=0.03 * s)
    make('cube', (x, y - 0.5 * s, z + 1.42 * s), (0.6 * s, 0.68 * s, 0.05 * s), mat=D, ol=0.012 * s, parent=g, smooth=False)
    make('cylcap', (x, y + 0.8 * s, z + 1.7 * s), (0.04 * s, 0.04 * s, 1.2 * s), mat=D, parent=g, segs=8)
    return g

def palm(x, y, h=6.0, seed=1, lean=0.25):
    """coqueiro: tronco curvo em gomos + folhas compridas caidas + cocos"""
    r = random.Random(seed); T = toon('palmt', '#8a6a44', shade=0.62, tex='wood'); Lf = toon('palml', '#3f9a3c', shade=0.65); Lf2 = toon('palml2', '#5ab84a', shade=0.65)
    a = r.uniform(0, 2 * math.pi); px, py = x, y
    for k in range(9):
        t = k / 8.0; px = x + math.cos(a) * lean * h * t * t; py = y + math.sin(a) * lean * h * t * t
        make('sphere', (px, py, h * t), (0.2 - 0.06 * t, 0.2 - 0.06 * t, h / 14.0), mat=T, ol=0.012, segs=10)
    top = (px, py, h)
    for k in range(8):
        b = k * 2 * math.pi / 8 + r.uniform(-0.2, 0.2); L_ = h * 0.38
        for j in range(4):
            t = (j + 1) / 4.0; d = L_ * t
            make('sphere', (top[0] + math.cos(b) * d, top[1] + math.sin(b) * d, top[2] + 0.4 * math.sin(t * 2.2) - 1.1 * t * t), (0.55 * (1.1 - t * 0.5), 0.55 * (1.1 - t * 0.5), 0.07), rot=(0, 0, b), mat=Lf if (k + j) % 2 else Lf2, ol=0.01, segs=8)
    for k in range(3): make('sphere', (top[0] + 0.18 * math.cos(k * 2.1), top[1] + 0.18 * math.sin(k * 2.1), top[2] - 0.25), (0.14, 0.14, 0.16), mat=toon('coco', '#5a3a22', shade=0.6), ol=0.01, segs=8)

def lighthouse(x, y, h=9.0):
    """farol listrado sobre pedras"""
    R_ = toon('lhred', '#e2382f', shade=0.68); Wt = toon('lhwh', '#f4f4f4', shade=0.75); Rk = toon('rock', '#7a7f88', shade=0.6, tex='concrete')
    for i in range(6): make('sphere', (x + math.cos(i) * 2.0, y + math.sin(i) * 1.6, 0.2), (1.8, 1.5, 1.2), mat=Rk, ol=0.02, segs=10)
    for k in range(6): make('cylcap', (x, y, 1.0 + h * (k + 0.5) / 6.0), (0.95 - 0.05 * k, 0.95 - 0.05 * k, h / 12.0), mat=R_ if k % 2 == 0 else Wt, ol=0.02, segs=20)
    make('cylcap', (x, y, h + 1.4), (0.6, 0.6, 0.4), mat=toon('lhglass', '#ffe9a8', shade=0.9, emit=1.5), ol=0.015, segs=16)
    make('cone', (x, y, h + 2.1), (0.75, 0.75, 0.4), mat=R_, ol=0.015, segs=16)

def vila_praia(S_, seed=3, casas=True, barcos=True, aves=True, nuvens=True, farol=True, coqueiros=True, cais=True, mood=None, evita=()):
    """enche a praia do set_mar: casinhas atras, coqueiros, cais de madeira, barcos ancorados que balancam, farol, ilhas, aves e nuvens"""
    r = random.Random(seed); ox, oy = S_.o.x, S_.o.y; mood = mood or S_.mood
    if casas:
        cols = ['#f2e3c6', '#9fc4c9', '#f0c75e', '#d98b6a', '#b9d98a', '#e9b8c8']
        for i in range(9):
            hx = ox - 32 + i * 8 + r.uniform(-1, 1)
            if abs(hx - ox) < 6: continue
            P3.house(hx, oy - 16 + r.uniform(-1.5, 1.5), r.uniform(4, 5.5), r.uniform(3.2, 4.2), cols[i % len(cols)], rz=math.pi, lit=(mood in ('night', 'dusk')))
    if coqueiros:
        for i in range(10):
            x = ox + r.choice((-1, 1)) * r.uniform(7, 30); y = oy + r.uniform(-10, 3)
            if any(math.hypot(x - ox - ex, y - oy - ey) < er for ex, ey, er in evita): continue
            palm(x, y, h=r.uniform(5, 7.5), seed=i + seed)
    if cais:
        Wd = toon('pier', '#9a6a40', shade=0.65, tex='wood')
        px = ox + 9
        make('cube', (px, oy + 14, 0.9), (1.1, 9.0, 0.08), mat=Wd, ol=0.02, smooth=False)
        for j in range(10):
            for X in (-1, 1): make('cylcap', (px + 1.0 * X, oy + 6 + j * 1.8, 0.3), (0.1, 0.1, 0.9), mat=toon('pierp', '#6e4528', shade=0.6, tex='wood'), ol=0.012, segs=8)
    if barcos:
        for i, (bx, by, c) in enumerate([(ox + 12.5, oy + 18, '#e2382f'), (ox - 10, oy + 22, '#2f6fd6'), (ox + 3, oy + 34, '#f0c75e'), (ox - 22, oy + 30, '#3cae5a')]):
            b = fishing_boat((bx, by, -0.25), s=1.0 if i < 2 else 1.3, rz=r.uniform(-0.6, 0.6), col=c); boat_bob(b, 0.1, 0.06 + 0.01 * i, i * 1.7)
    if farol: lighthouse(ox - 30, oy + 44, 10)
    for i in range(3):   # ilhas no horizonte
        make('sphere', (ox - 60 + i * 55 + r.uniform(-8, 8), oy + 120, -6), (r.uniform(18, 30), 10, r.uniform(9, 14)), mat=toon('island%d' % i, ['#4f8a3c', '#5a9a48'][i % 2], shade=0.7, tex='grass'), segs=20)
    if aves: birds((ox, oy + 18), n=8, R=16, z=10 if mood != 'night' else 14, seed=seed, dark=(mood == 'night'))
    if nuvens and mood != 'night': clouds((ox, oy), n=7, seed=seed, dark=(mood == 'storm'))


# ================================================================== objetos do EP Lua (e reuso)
def turtle(pos, s=1.0, parent=None, name=None, rz=0.0):
    """filhote de tartaruga marinha (casco escuro com gomos, nadadeiras, cabecinha); fica de pe' no chao em z=pos.z"""
    _NB[0] += 1; e = empty(name or 'tart%d' % _NB[0], pos, parent); x, y, z = pos
    C = toon('tcasco', '#3d4a36', shade=0.6); C2 = toon('tcasco2', '#56664a', shade=0.6); P_ = toon('tpele', '#6a7a5c', shade=0.65); E_ = toon('teye', '#111111', flat=True)
    make('sphere', (x, y, z + 0.05 * s), (0.11 * s, 0.14 * s, 0.05 * s), mat=C, ol=0.008 * s, parent=e, segs=14)
    for k in range(3): make('sphere', (x, y - 0.06 * s + k * 0.06 * s, z + 0.093 * s), (0.04 * s, 0.03 * s, 0.012 * s), mat=C2, parent=e, segs=8)
    make('sphere', (x, y + 0.17 * s, z + 0.05 * s), (0.045 * s, 0.05 * s, 0.04 * s), mat=P_, ol=0.007 * s, parent=e, segs=10)
    for X in (-1, 1):
        make('sphere', (x + 0.025 * s * X, y + 0.2 * s, z + 0.07 * s), (0.012 * s, 0.012 * s, 0.012 * s), mat=E_, parent=e, segs=6)
        fp = empty('%s_f%s' % (e.name, 'l' if X < 0 else 'r'), (x + 0.09 * s * X, y + 0.06 * s, z + 0.04 * s), e)
        make('sphere', (x + 0.17 * s * X, y + 0.05 * s, z + 0.035 * s), (0.09 * s, 0.035 * s, 0.012 * s), rot=(0, 0, -0.5 * X), mat=P_, ol=0.006 * s, parent=fp, segs=8)
        make('sphere', (x + 0.08 * s * X, y - 0.13 * s, z + 0.03 * s), (0.05 * s, 0.025 * s, 0.01 * s), rot=(0, 0, 0.6 * X), mat=P_, parent=e, segs=8)
    e.rotation_euler = (0, 0, rz)
    return e

def turtle_crawl(t, path, f0, f1, s=1.0):
    """tartaruga andando por uma lista de pontos entre f0 e f1 (gingado, nadadeiras remando)"""
    n = len(path) - 1
    def P(f):
        u = min(1.0, max(0.0, (f - f0) / max(1, f1 - f0))) * n; i = min(n - 1, int(u)); k = u - i
        return Vector(path[i]).lerp(Vector(path[i + 1]), k), Vector(path[i + 1]) - Vector(path[i])
    LX = []; LY = []; RZ = []
    for f in range(max(0, f0 - 2), f1 + 3, 2):
        p, d = P(f); LX.append((f, p.x)); LY.append((f, p.y)); RZ.append((f, math.atan2(d.y, d.x) - math.pi / 2 + 0.12 * math.sin(f * 0.5)))
    key(t, 'location', 0, LX); key(t, 'location', 1, LY); key(t, 'rotation_euler', 2, RZ)
    for side, sg in (('l', 1), ('r', -1)):
        fp = bpy.data.objects.get('%s_f%s' % (t.name, side))
        if fp: key(fp, 'rotation_euler', 2, [(f, sg * 0.5 * math.sin(f * 0.5)) for f in range(max(0, f0 - 2), f1 + 3, 2)])

def crab(pos, s=1.0, name=None, col='#e2563a'):
    _NB[0] += 1; e = empty(name or 'caran%d' % _NB[0], pos); x, y, z = pos
    C = toon('crab' + col, col, shade=0.62); E_ = toon('teye', '#111111', flat=True)
    make('sphere', (x, y, z + 0.08 * s), (0.16 * s, 0.11 * s, 0.06 * s), mat=C, ol=0.01 * s, parent=e, segs=12)
    for X in (-1, 1):
        make('cylcap', (x + 0.05 * s * X, y - 0.07 * s, z + 0.17 * s), (0.01 * s, 0.01 * s, 0.05 * s), mat=C, parent=e, segs=6)
        make('sphere', (x + 0.05 * s * X, y - 0.07 * s, z + 0.23 * s), (0.022 * s,) * 3, mat=E_, parent=e, segs=6)
        make('sphere', (x + 0.22 * s * X, y - 0.1 * s, z + 0.12 * s), (0.07 * s, 0.05 * s, 0.04 * s), mat=C, ol=0.008 * s, parent=e, segs=10)
        for k in range(3): make('cylcap', (x + 0.17 * s * X, y + (k - 1) * 0.06 * s, z + 0.04 * s), (0.012 * s, 0.012 * s, 0.07 * s), rot=(0, 0.9 * X, 0), mat=C, parent=e, segs=6)
    return e

def mussels(pos, n=9, seed=1, s=1.0):
    r = random.Random(seed); M_ = toon('mexil', '#1f2236', shade=0.6, spec=True); Rk = toon('rock', '#7a7f88', shade=0.6, tex='concrete')
    x, y, z = pos; make('sphere', (x, y, z), (0.7 * s, 0.5 * s, 0.35 * s), mat=Rk, ol=0.015, segs=12)
    for k in range(n):
        a = r.uniform(0, 6.28); make('sphere', (x + math.cos(a) * 0.45 * s, y + math.sin(a) * 0.32 * s, z + r.uniform(0.15, 0.3) * s), (0.11 * s, 0.05 * s, 0.04 * s), rot=(0, 0, a), mat=M_, ol=0.006, segs=8)

def nest(pos, n=12, seed=3, s=1.0, name='ninho'):
    """ninho de tartaruga na areia: buraco com ovos brancos"""
    r = random.Random(seed); e = empty(name, pos); x, y, z = pos
    make('torus:0.35', (x, y, z + 0.02), (0.55 * s, 0.55 * s, 0.35 * s), mat=toon('sand2', '#d9bd85', shade=0.7, tex='sand'), ol=0.01, parent=e, segs=16)
    for k in range(n):
        a = r.uniform(0, 6.28); d = r.uniform(0, 0.28) * s
        make('sphere', (x + math.cos(a) * d, y + math.sin(a) * d, z + 0.05 * s + r.uniform(0, 0.05)), (0.06 * s,) * 3, mat=toon('egg', '#f6f1e2', shade=0.8), ol=0.006, parent=e, segs=10)
    return e

def spinning_top(pos, s=1.0, name='piao'):
    e = empty(name, pos); x, y, z = pos
    make('cone', (x, y, z + 0.35 * s), (0.4 * s, 0.4 * s, 0.35 * s), rot=(math.pi, 0, 0), mat=toon('piaoR', '#e2382f', shade=0.65), ol=0.015 * s, parent=e, segs=24)
    make('cylcap', (x, y, z + 0.73 * s), (0.4 * s, 0.4 * s, 0.05 * s), mat=toon('piaoY', '#f2c230', shade=0.65), ol=0.012 * s, parent=e, segs=24)
    make('cone', (x, y, z + 0.92 * s), (0.3 * s, 0.3 * s, 0.15 * s), mat=toon('piaoB', '#2f6fd6', shade=0.65), ol=0.012 * s, parent=e, segs=24)
    make('cylcap', (x, y, z + 1.15 * s), (0.04 * s, 0.04 * s, 0.12 * s), mat=toon('piaoW', '#f4f4f4', shade=0.7), parent=e, segs=10)
    return e

def sun(pos, R=1.0, name='sol'):
    e = empty(name, pos)
    make('sphere', pos, (R, R, R), mat=toon('sunm', '#ffd23a', shade=1.0, emit=2.4, flat=True), parent=e, segs=32)
    make('sphere', pos, (R * 1.25,) * 3, mat=toon('sung', '#ffb03a', shade=1.0, emit=1.2, flat=True, alpha=True), parent=e, segs=24)
    return e

def reflector(pos, s=1.0, name='espelho', rz=0.0):
    """retrorrefletor da Apollo: placa inclinada com 100 prismas sobre pes"""
    e = empty(name, pos); x, y, z = pos
    F_ = toon('reflf', '#c9ced6', shade=0.5, spec=True); P_ = toon('reflp', '#7fc8ff', shade=0.9, spec=True, emit=1.1)
    make('cube', (x, y, z + 0.45 * s), (0.45 * s, 0.05 * s, 0.32 * s), rot=(0.6, 0, 0), mat=F_, ol=0.01 * s, parent=e, smooth=False, bevel=0.01)
    for i in range(6):
        for j in range(4): make('cylcap', (x - 0.36 * s + i * 0.145 * s, y - 0.045 * s - (j - 1.5) * 0.08 * s * math.sin(0.6), z + 0.45 * s + (j - 1.5) * 0.12 * s * math.cos(0.6)), (0.05 * s, 0.05 * s, 0.01 * s), rot=(0.6 + math.pi / 2, 0, 0), mat=P_, parent=e, segs=8)
    for X in (-1, 1): make('cylcap', (x + 0.35 * s * X, y, z + 0.15 * s), (0.02 * s, 0.02 * s, 0.17 * s), mat=F_, parent=e, segs=6)
    e.rotation_euler = (0, 0, rz); return e

def set_lua(origin, seed=4):
    """superficie da Lua: chao cinza com crateras, ceu preto estrelado, a Terra no ceu"""
    S_ = Set('lua', origin, 'space'); ox, oy = origin; r = random.Random(seed)
    make('grid:80', (ox, oy, 0), (90, 90, 1), mat=toon('regolito', '#9a9890', shade=0.62, tex='concrete'), smooth=True, name='chaolua%d' % seed)
    for i in range(26):
        x = ox + r.uniform(-30, 30); y = oy + r.uniform(-5, 45); R_ = r.uniform(0.8, 4.0)
        make('torus:0.25', (x, y, 0.02), (R_, R_, R_ * 0.5), mat=toon('cratb', '#86847c', shade=0.62, tex='concrete'), ol=0.01, segs=20)
        make('cylcap', (x, y, 0.005), (R_ * 0.85, R_ * 0.85, 0.01), mat=toon('cratf', '#7a7870', shade=0.62), segs=20)
    for i in range(30): make('sphere', (ox + r.uniform(-25, 25), oy + r.uniform(-3, 30), 0.05), (r.uniform(0.1, 0.5),) * 3, mat=toon('pedra_l', '#8a887f', shade=0.6), ol=0.008, segs=8)
    M.sky_dome((ox, oy, 0), 160, '#000005', '#05060f', 'sky_lua%d' % seed, stars=True)
    S_.terra = globe((ox - 14, oy + 70, 26), 7.0, 'terra_ceu_lua%d' % seed)
    return S_

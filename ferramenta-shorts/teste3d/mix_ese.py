"""Mix do episodio E SE 3D: voz + trilha (abaixa sob a voz) + efeitos nos eventos + whoosh nos cortes.
uso (de ferramenta-shorts/): python3 teste3d/mix_ese.py <id> [emocao|competicao|ambos]"""
import numpy as np, subprocess, wave, json, sys, os
SID = sys.argv[1]; TRK = sys.argv[2] if len(sys.argv) > 2 else 'emocao'
SR = 48000; W = f'stories/{SID}/work/'; EV = json.load(open(W + 'ese3d_events.json')); NF = EV['NF']; N = int(NF / 30 * SR)
def load(path):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy(); return a
def fit(a):
    o = np.zeros(N, np.float32); o[:min(N, len(a))] = a[:N]; return o
def save(name, x):
    x = np.clip(x, -1, 1); w = wave.open(name, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
def S(fr): return int(fr / 30 * SR)
def grms(x):
    w = int(0.4 * SR); fr = x[: len(x) // w * w].reshape(-1, w); r = np.sqrt((fr ** 2).mean(1)); ok = r > 0.05 * r.max(); return r[ok].mean() if ok.any() else 1e-9
def env(x, a_ms, r_ms):
    step = 240; xs = np.abs(x[: len(x) // step * step]).reshape(-1, step).max(1); ys = np.empty_like(xs); y = 0.0
    a = np.exp(-step / (SR * a_ms / 1000)); r = np.exp(-step / (SR * r_ms / 1000))
    for i, v in enumerate(xs): y = a * y + (1 - a) * v if v > y else r * y + (1 - r) * v; ys[i] = y
    o = np.repeat(ys, step); return np.pad(o, (0, len(x) - len(o)), mode='edge')
voice = fit(load(f'stories/{SID}/voice.mp3'))
LIB = {'whoosh_low': 'whoosh-short-low-01', 'whoosh_mid': 'whoosh-short-mid-01', 'swish': 'whoosh-air-swish-compact-01', 'pop': 'whoosh-air-swish-compact-01',
       'boom_reveal': 'boom-dramatic-reveal-01', 'boom': 'boom-explosive-impact-01', 'impact_soft': 'boom-soft-impact-heavy-01', 'impact': 'boom-heavy-drawer-impact-01',
       'chaching': 'fun-cha-ching-01', 'gasp': 'reaction-crowd-gasp-01', 'ooh': 'reaction-crowd-ooh-01', 'laugh': 'reaction-crowd-laughter-01',
       'thunder': 'nature-thunder-clap-storm-01', 'rumble': 'nature-thunder-rumble-01', 'whip': 'fun-whip-crack-01', 'glass': 'boom-glass-impact-heavy-01', 'clink': 'foley-ceramic-cup-clink-01'}
GAIN = {'gasp': 0.6, 'ooh': 0.6, 'laugh': 0.55, 'whoosh_low': 0.7, 'whoosh_mid': 0.7, 'swish': 0.6, 'pop': 0.5, 'thunder': 0.8, 'rumble': 0.8}
def synth(nm):   # efeitos que nao estao na biblioteca, feitos aqui (deterministico)
    rng = np.random.default_rng(7); t = np.arange(int(0.9 * SR)) / SR
    if nm == 'splash':
        n = rng.standard_normal(len(t)).astype(np.float32); k = np.ones(18) / 18; n = n - np.convolve(n, k, 'same')
        return (n * np.exp(-t * 5.5) * np.minimum(1, t * 60)).astype(np.float32)
    if nm == 'ding':
        return (np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 4) + 0.4 * np.sin(2 * np.pi * 3136 * t) * np.exp(-t * 7)).astype(np.float32)
    if nm == 'dig':
        n = rng.standard_normal(len(t)).astype(np.float32); k = np.ones(60) / 60; n = np.convolve(n, k, 'same')
        return (n * np.exp(-t * 18) + 0.6 * np.sin(2 * np.pi * 90 * t) * np.exp(-t * 20)).astype(np.float32)
    raise KeyError(nm)
GAIN.update({'splash': 0.7, 'ding': 0.45, 'dig': 0.6})
sfx = np.zeros(N, np.float32); cache = {}
evs = list(EV['sfx']) + [(c, 'swish_cut') for c in EV['cuts'][1:]]
for f, nm in evs:
    g = 0.28 if nm == 'swish_cut' else GAIN.get(nm, 1.0); nm = 'swish' if nm == 'swish_cut' else nm
    if nm not in cache: cache[nm] = load(f'sfx_lib/{LIB[nm]}.wav') if nm in LIB else synth(nm)
    a = cache[nm] / (np.abs(cache[nm]).max() + 1e-9); s0 = max(0, S(f) - (int(0.12 * SR) if 'whoosh' in nm or nm == 'swish' else 0))
    n = min(len(a), N - s0); sfx[s0:s0 + n] += a[:n] * g
tr = {k: load(f'musica_lib/{k}.mp3') for k in ('emocao', 'competicao')}
def loop(a, n, xf=int(2.0 * SR)):
    """repete a trilha ate' n amostras, com fusao de 2 s entre as voltas (video longo > trilha)"""
    if len(a) >= n: return a[:n]
    o = a.copy(); body = a[int(4 * SR):]   # nas voltas seguintes pula a introducao
    while len(o) < n:
        r = np.linspace(0, 1, xf, dtype=np.float32); o[-xf:] = o[-xf:] * (1 - r) + body[:xf] * r; o = np.concatenate([o, body[xf:]])
    return o[:n]
music = np.zeros(N, np.float32)
if TRK == 'ambos':
    half = S(EV['cuts'][len(EV['cuts']) // 2]); a = loop(tr['competicao'][int(6.5 * SR):], half); b = loop(tr['emocao'][int(20 * SR):], N - half)
    music[:half] = a[:half] / grms(a); m2 = b[: N - half] / grms(b); music[half:half + len(m2)] += m2
    xf = int(0.5 * SR); music[half - xf:half] *= np.linspace(1, 0.3, xf)
else:
    t = loop(tr[TRK][int((6.5 if TRK == 'competicao' else 4.0) * SR):], N); music[:min(N, len(t))] = t[:N] / grms(t)
fo = int(1.2 * SR); music[-fo:] *= np.linspace(1, 0, fo); music[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
vr = grms(voice); ve = env(voice, 30, 350); ve = np.clip(ve / (np.percentile(ve[ve > 0.01], 90) + 1e-9), 0, 1)
m = music * (vr * 0.4) * (1 - 0.55 * ve)
s = sfx * (vr * 0.5 / grms(sfx)); pk = np.abs(voice).max() * 0.85
if np.abs(s).max() > pk: s *= pk / np.abs(s).max()
mix = voice + m + s
save(W + 'mix_raw.wav', mix / max(1, np.abs(mix).max() / 0.95))
print('mix ok %.1fs  musica %.1f dB  sfx %.1f dB' % (len(mix) / SR, 20 * np.log10(grms(m) / vr), 20 * np.log10(grms(s) / vr)))

# Mix final do episodio E SE 3D (rodar de ferramenta-shorts/ depois de audio_story.py):
# voz + efeitos (sfx.wav) + tensao procedural (music.wav) + trilha de verdade por cenario (competicao/emocao)
# + torcida sintetizada (rugido, palmas, assobios) nas cenas de estadio. Musica abaixa sozinha sob a voz.
import numpy as np, subprocess, wave, json, sys
SR = 48000; STORY = 'whatif_pesos3d'; NF = 4380; N = int(NF / 30 * SR); rng = np.random.default_rng(7)
W = f'stories/{STORY}/work/'
def load(path):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
    out = np.zeros(N, np.float32); out[:min(N, len(a))] = a[:N]; return out, a
def save(name, x):
    x = np.clip(x, -1, 1); w = wave.open(name, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close()
def S(fr): return int(fr / 30 * SR)
def smooth(x, a_ms, r_ms):   # seguidor de envelope (ataque/soltura)
    a = np.exp(-1 / (SR * a_ms / 1000)); r = np.exp(-1 / (SR * r_ms / 1000)); y = 0.0
    step = 240; xs = x[: len(x) // step * step].reshape(-1, step).max(1); ys = np.empty_like(xs)
    a = a ** step; r = r ** step
    for i, v in enumerate(xs):
        y = a * y + (1 - a) * v if v > y else r * y + (1 - r) * v; ys[i] = y
    o = np.repeat(ys, step); return np.pad(o, (0, len(x) - len(o)), mode='edge')
def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)
def grms(x):
    w = int(0.4 * SR); fr = x[: len(x) // w * w].reshape(-1, w); r = np.sqrt((fr ** 2).mean(1)); ok = r > 0.05 * r.max(); return r[ok].mean() if ok.any() else 1e-9
def B0(b): return 0 if b == 0 else (BT[b - 1][1] + BT[b][0]) // 2
BT = {0: (0, 133), 1: (144, 267), 2: (278, 369), 3: (380, 448), 4: (459, 564), 5: (575, 666), 6: (677, 742), 7: (753, 851), 8: (863, 938), 9: (949, 1029),
      10: (1040, 1181), 11: (1192, 1301), 12: (1312, 1409), 13: (1421, 1514), 14: (1525, 1621), 15: (1632, 1725), 16: (1736, 1830), 17: (1842, 1929), 18: (1940, 2027),
      19: (2038, 2109), 20: (2121, 2169), 21: (2180, 2257), 22: (2268, 2362), 23: (2374, 2461), 24: (2473, 2570), 25: (2581, 2661), 26: (2672, 2740), 27: (2751, 2861),
      28: (2873, 2957), 29: (2968, 3012), 30: (3023, 3100), 31: (3111, 3230), 32: (3241, 3314), 33: (3325, 3409), 34: (3420, 3496), 35: (3507, 3591), 36: (3602, 3714),
      37: (3726, 3812), 38: (3823, 3948), 39: (3959, 4006), 40: (4017, 4128), 41: (4139, 4246), 42: (4257, 4362)}
WD = json.load(open(W + 'words.json'))
def Wf(tok, after=0): return next(int(round(w['s'] * 30)) for w in WD if w['w'].lower().strip('.,!?') == tok and w['s'] * 30 >= after)
RACHA, SIRENE = Wf('racha'), Wf('sirene')

voice, _ = load(f'stories/{STORY}/voice.mp3')
sfx, _ = load(W + 'sfx.wav'); tens, _ = load(W + 'music.wav')
_, comp = load('musica_lib/competicao.mp3'); _, emo = load('musica_lib/emocao.mp3')

# --- trilha: (quadro inicio, quadro fim, faixa, segundo de entrada na faixa, ganho)
SEC = [(0, B0(5), comp, 6.5, 1.0),                    # estadio: largada, gancho
       (B0(5), B0(14), emo, 0.0, 1.0),                 # forja, quarto, treino
       (B0(14), B0(18), comp, 35.0, 0.95),             # corrida de 19 s
       (B0(18), B0(27), emo, 30.0, 0.95),              # praia a noite, tempestade
       (B0(27), SIRENE, comp, 17.0, 0.8),              # dia da prova (ultimo de novo)
       (RACHA - 2, B0(40), comp, 37.0, 1.1),           # meia tonelada cai -> corrida -> pier
       (B0(40), NF, emo, 60.0, 1.0)]                   # final emocionado
music = np.zeros(N, np.float32); XF = int(0.6 * SR)
for f0, f1, tr, off, g in SEC:
    a, b = S(f0), min(N, S(f1)); o = int(off * SR); seg = tr[o: o + (b - a) + XF].copy()
    seg = np.pad(seg, (0, max(0, (b - a) + XF - len(seg))))[: min(N - a, (b - a) + XF)]
    n = len(seg); e = np.ones(n, np.float32); k = min(XF, n // 3)
    e[:k] = np.linspace(0, 1, k) ** 0.7
    if a + n < N: e[-k:] = np.linspace(1, 0, k) ** 0.7
    music[a: a + n] += seg * e * g / (grms(tr) + 1e-9)
# o comeco do fim da cena da sirene corta seco para a tensao; a racha entra em cima do baque
music[S(SIRENE): S(SIRENE) + int(0.25 * SR)] *= np.linspace(1, 0, int(0.25 * SR))[: len(music[S(SIRENE): S(SIRENE) + int(0.25 * SR)])]

# --- torcida: intensidade por quadro (0 = sem torcida)
I = np.zeros(NF + 1, np.float32)
def ramp(f0, f1, v0, v1): f0, f1 = int(f0), int(min(NF, f1)); I[f0:f1] = np.linspace(v0, v1, max(1, f1 - f0))
ramp(0, 270, 0.45, 0.5); ramp(270, 380, 0.85, 0.75); ramp(380, B0(5) - 10, 0.45, 0.4); ramp(B0(5) - 10, B0(5), 0.4, 0)
ramp(B0(14), B0(15), 0.8, 0.9); ramp(B0(15), B0(18) - 10, 0.5, 0.45); ramp(B0(18) - 10, B0(18), 0.45, 0)
ramp(B0(27), Wf('prova', B0(27)) + 40, 0.6, 1.0); ramp(Wf('prova', B0(27)) + 40, SIRENE, 0.6, 0.5); ramp(SIRENE, SIRENE + 40, 0.5, 0.15); ramp(SIRENE + 40, B0(30), 0.15, 0.12)
ramp(B0(31), RACHA, 0.12, 0.15); ramp(RACHA, RACHA + 30, 0.2, 0.35); ramp(RACHA + 30, B0(34), 0.4, 0.55); ramp(B0(34), B0(35) - 10, 1.0, 0.9); ramp(B0(35) - 10, B0(35), 0.9, 0)
ramp(B0(41), B0(42), 0.45, 0.4)
inten = np.interp(np.arange(N) / SR * 30, np.arange(NF + 1), I).astype(np.float32)
crowd = np.zeros(N, np.float32); t = np.arange(N) / SR
# rugido: muitas vozes (ruido em faixas de vogal) com silabas lentas
for k in range(18):
    c = rng.uniform(350, 1300); v = bp(rng.standard_normal(N).astype(np.float32), c * 0.7, c * 1.4)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * rng.uniform(0.15, 0.6) * t + rng.uniform(0, 6)) * np.sin(2 * np.pi * rng.uniform(2.5, 5) * t + rng.uniform(0, 6)) ** 2
    crowd += v * am.astype(np.float32)
crowd = crowd / (np.abs(crowd).max() + 1e-9) * inten ** 1.2
# palmas: impulsos aleatorios, densidade pela intensidade
clap_k = (bp(rng.standard_normal(int(0.012 * SR)).astype(np.float32), 900, 6000) * np.exp(-np.arange(int(0.012 * SR)) / SR * 380)).astype(np.float32)
imp = (rng.random(N) < inten * 26 / SR).astype(np.float32) * rng.uniform(0.4, 1.0, N).astype(np.float32)
claps = np.fft.irfft(np.fft.rfft(imp, N + len(clap_k)) * np.fft.rfft(clap_k, N + len(clap_k)), N + len(clap_k))[:N].astype(np.float32)
crowd += claps / (np.abs(claps).max() + 1e-9) * 0.35
# assobios nos picos
for fr in range(0, NF, 6):
    if I[fr] > 0.75 and rng.random() < 0.18:
        d = rng.uniform(0.35, 0.8); tt = np.arange(int(d * SR)) / SR; f0 = rng.uniform(1900, 2600)
        fq = f0 * (1 + 0.18 * np.minimum(1, tt / (d * 0.4))) + 25 * np.sin(2 * np.pi * 6 * tt)
        w = np.sin(2 * np.pi * np.cumsum(fq) / SR) * np.minimum(1, tt / 0.03) * np.minimum(1, (d - tt) / 0.08) * 0.12
        a = S(fr); crowd[a: a + len(w)] += w[: N - a].astype(np.float32)

# --- mixagem: musica e torcida abaixam sob a voz (sidechain)
vr = grms(voice); venv = np.array(smooth(np.abs(voice), 30, 350), np.float32); venv = np.clip(venv / (np.percentile(venv[venv > 0.01], 90) + 1e-9), 0, 1)
duck = 1 - 0.55 * venv
m = music * (vr * 0.42 / grms(music)) * duck
te = tens * (vr * 0.35 / grms(tens)) * (1 - 0.4 * venv)
cr = crowd * (vr * 0.38 / (grms(crowd) + 1e-9)) * (1 - 0.5 * venv)
s = sfx * (vr * 0.55 / grms(sfx)); pk = np.abs(voice).max() * 0.8
if np.abs(s).max() > pk: s *= pk / np.abs(s).max()
mix = voice + m + te + cr + s
for nm, x in (('music', m), ('crowd', cr), ('tensao', te), ('sfx_final', s)):
    save(W + 'stem_%s.wav' % nm, x); print(nm, '%.1f dB vs voz' % (20 * np.log10(grms(x) / vr)))
save(W + 'mix_raw.wav', mix / max(1, np.abs(mix).max() / 0.95)); print('ok', len(mix) / SR)

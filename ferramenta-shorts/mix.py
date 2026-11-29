"""MIXAGEM TRAVADA NA VOZ (skill cartoon-audio-short): musica a 50 % (-6 dB) do RMS com gate da voz; efeitos a 50 % com pico <= 0,7x o pico da voz.
Um so ganho linear por trilha + limitador de pico na soma. Sem ducking/compressao (a proporcao nunca muda).
uso: python3 mix.py voz.(mp3|wav) musica.wav sfx.wav saida.wav   (sfx.wav pode ser '-' se nao houver)"""
import sys, subprocess, numpy as np, wave
SR = 48000
def load(p):
    if p == '-': return None
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768
def gated_rms(x, win=.4, gate=-40):   # gate ABSOLUTO so para a voz; musica/efeitos usam gate relativo (senao a medida muda com o ganho)
    n = int(win * SR); fr = x[:len(x) // n * n].reshape(-1, n); r = np.sqrt((fr ** 2).mean(1) + 1e-12); db = 20 * np.log10(r)
    keep = r[db > max(gate, db.max() - 30)]; return float(np.sqrt((keep ** 2).mean())) if len(keep) else 1e-6
db = lambda v: 20 * np.log10(max(v, 1e-9))
voz, mus, sfx = load(sys.argv[1]), load(sys.argv[2]), load(sys.argv[3]); out = sys.argv[4]; N = len(voz)
fit = lambda x: None if x is None else (x[:N] if len(x) >= N else np.pad(x, (0, N - len(x))))
mus, sfx = fit(mus), fit(sfx); rv = gated_rms(voz); pv = np.abs(voz).max()
mix = voz.copy(); rep = [f'voz: RMS {db(rv):.1f} dBFS, pico {db(pv):.1f}']
if mus is not None:
    G = lambda y: gated_rms(y, gate=-200)
    g = .5 * rv / G(mus); mus *= g; mix += mus; rep.append(f'musica: {db(G(mus)) - db(rv):+.1f} dB vs voz (alvo -6.0)')
if sfx is not None and np.abs(sfx).max() > 0:
    G = lambda y: gated_rms(y, gate=-200)
    g = .5 * rv / G(sfx); sfx = sfx * g; pk = np.abs(sfx).max()
    if pk > .7 * pv: sfx *= .7 * pv / pk
    mix += sfx; rep.append(f'efeitos: {db(G(sfx)) - db(rv):+.1f} dB vs voz (alvo <= -6.0), pico {db(np.abs(sfx).max()) - db(pv):+.1f} dB vs pico da voz')
pk = np.abs(mix).max(); lim = 10 ** (-1 / 20)
if pk > lim: mix = np.tanh(mix / lim) * lim   # limitador suave so nos picos
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print('\n'.join(rep)); print('->', out)

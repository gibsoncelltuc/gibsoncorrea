"""ENGENHARIA REVERSA QUANTITATIVA (passos 2 e 3 do video LABS): transforma um video de referencia em NUMEROS.
uso: python3 analise_ref.py <video.mp4> [saida_dir] [--crop y0:y1]
Gera em saida_dir:
  folha60.jpg        60 quadros numa unica imagem (progressao de movimento)
  camera.csv         por quadro: zoom (escala), pan x/y (px), corte (0/1) -- fluxo otico (OpenCV)
  style_profile.json RGB medio, brilho, contraste, saturacao, temperatura (quente/frio), ritmo de cortes, % quadros parados
Tambem serve para AUDITAR os nossos proprios videos (mesmas medidas -> comparacao objetiva com a referencia)."""
import sys, os, json, subprocess, numpy as np, cv2
from PIL import Image

def frames(path, fps=30, w=270):
    cmd = ['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={fps},scale={w}:-2', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().split(',')
    W0, H0 = int(p[0]), int(p[1]); h = int(round(H0 * w / W0 / 2) * 2)
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)

def camera(F):
    """zoom/pan entre quadros por fluxo otico esparso + transformacao de similaridade; corte = diferenca de histograma alta"""
    rows, prev = [], None
    for i, f in enumerate(F):
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
        if prev is None: rows.append((i, 1.0, 0.0, 0.0, 0, 0.0)); prev = g; continue
        h1 = cv2.calcHist([prev], [0], None, [32], [0, 256]); h2 = cv2.calcHist([g], [0], None, [32], [0, 256])
        cut = int(cv2.compareHist(h1, h2, cv2.HISTCMP_BHATTACHARYYA) > .35)
        diff = float(np.mean(cv2.absdiff(prev, g)))
        s, dx, dy = 1.0, 0.0, 0.0
        if not cut:
            pts = cv2.goodFeaturesToTrack(prev, 300, .01, 6)
            if pts is not None and len(pts) >= 8:
                nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None)
                ok = st.ravel() == 1
                if ok.sum() >= 8:
                    M, _ = cv2.estimateAffinePartial2D(pts[ok], nxt[ok])
                    if M is not None: s = float(np.hypot(M[0, 0], M[1, 0])); dx, dy = float(M[0, 2]), float(M[1, 2])
        rows.append((i, s, dx, dy, cut, diff)); prev = g
    return rows

def fotometria(F):
    a = F.astype(np.float32) / 255; hsv = np.stack([cv2.cvtColor(x, cv2.COLOR_RGB2HSV) for x in F[::max(1, len(F) // 60)]]).astype(np.float32)
    lum = .2126 * a[..., 0] + .7152 * a[..., 1] + .0722 * a[..., 2]
    r, g, b = [float(a[..., k].mean()) for k in range(3)]
    return dict(rgb_medio=[round(r * 255), round(g * 255), round(b * 255)], brilho=round(float(lum.mean()), 3), contraste=round(float(lum.std()), 3),
                saturacao=round(float(hsv[..., 1].mean() / 255), 3), temperatura=round(r - b, 3), luz='quente' if r - b > .03 else 'fria' if r - b < -.03 else 'neutra')

def main():
    src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else os.path.splitext(src)[0] + '_analise'
    os.makedirs(out, exist_ok=True); F = frames(src)
    if '--crop' in sys.argv:   # gravacao de tela: corta barras/interface (fracoes 0-1 da altura)
        y0, y1 = map(float, sys.argv[sys.argv.index('--crop') + 1].split(':')); F = F[:, int(F.shape[1] * y0):int(F.shape[1] * y1)]
    n = len(F); idx = np.linspace(0, n - 1, 60).astype(int); h, w = F.shape[1:3]
    sheet = Image.new('RGB', (w * 10, h * 6))
    for k, i in enumerate(idx): sheet.paste(Image.fromarray(F[i]), ((k % 10) * w, (k // 10) * h))
    sheet.save(os.path.join(out, 'folha60.jpg'), quality=88)
    rows = camera(F)
    with open(os.path.join(out, 'camera.csv'), 'w') as f:
        f.write('quadro,zoom,pan_x,pan_y,corte,dif_media\n'); [f.write(','.join(str(round(v, 4) if isinstance(v, float) else v) for v in r) + '\n') for r in rows]
    z = np.array([r[1] for r in rows[1:]]); px = np.array([r[2] for r in rows[1:]]); cuts = []
    for r in rows:   # quadros de corte seguidos (flash/glitch) = 1 corte so (janela 0,3 s)
        if r[4] and (not cuts or r[0] - cuts[-1] > 9 and not any(rows[j][4] for j in range(max(0, r[0] - 9), r[0]))): cuts.append(r[0])
    dif = np.array([r[5] for r in rows[1:]])
    py_ = np.array([r[3] for r in rows[1:]]); mov = np.abs(px) + np.abs(py_) + np.abs(z - 1) * F.shape[2]
    parado = (dif < .6) & (mov < .1)   # quadro igual ao anterior E sem deslocamento de camera mensuravel (deriva lenta conta como movimento)
    maxrun, run = 0, 0
    for p in parado: run = run + 1 if p else 0; maxrun = max(maxrun, run)
    dur = n / 30
    prof = dict(fonte=os.path.basename(src), duracao_s=round(dur, 2), quadros=n, **fotometria(F),
                camera=dict(zoom_in_pct_quadros=round(float((z > 1.0015).mean()) * 100, 1), zoom_out_pct_quadros=round(float((z < .9985).mean()) * 100, 1),
                            pan_medio_px_q=round(float(np.abs(px).mean()), 2), zoom_por_s_medio=round(float((z.mean() - 1) * 30), 4)),
                cortes=dict(total=len(cuts), por_minuto=round(len(cuts) / dur * 60, 1), segundos=[round(c / 30, 2) for c in cuts], plano_medio_s=round(dur / (len(cuts) + 1), 2)),
                parados=dict(pct_quadros=round(float(parado.mean()) * 100, 1), maior_sequencia_q=int(maxrun)))
    json.dump(prof, open(os.path.join(out, 'style_profile.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(prof, ensure_ascii=False)[:900]); print('->', out)

if __name__ == '__main__': main()

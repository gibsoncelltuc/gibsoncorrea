# Globo de satelite (projecao ortografica) reaproveitado do geo.py, para fundos de cena do bolas2.
import math, numpy as np, cv2
W, H = 1080, 1920; CX, CY = W / 2, H * .47
TEX = []
def carregar():
    if TEX: return
    t8 = cv2.imread('dados/earth8k.jpg'); TEX.extend([(cv2.resize(t8, (2048, 1024), interpolation=cv2.INTER_AREA), 2048 / (2 * math.pi)), (t8, 8192 / (2 * math.pi))])
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(3); EST = np.zeros((H, W, 3), np.uint8)
for _ in range(900): x, y = rng.integers(0, W), rng.integers(0, H); b = int(rng.integers(60, 230)); EST[y, x] = (b, b, b)
EST = cv2.GaussianBlur(EST, (3, 3), 0) * 2
def km2s(km): return W / (km / 6371)
def terra(lat0, lon0, s):
    X = (XX - CX) / s; Y = -(YY - CY) / s; rho = np.sqrt(X * X + Y * Y); den = np.maximum(rho, 1e-9)
    dentro = rho < 1; c = np.arcsin(np.clip(rho, 0, 1)); sc, cc = np.sin(c), np.cos(c); f0 = math.radians(lat0); l0 = math.radians(lon0)
    lat = np.arcsin(np.clip(cc * math.sin(f0) + Y * sc * math.cos(f0) / den, -1, 1)); lon = l0 + np.arctan2(X * sc, rho * cc * math.cos(f0) - Y * sc * math.sin(f0))
    tex, tpr = TEX[-1]
    for tx, p in TEX:
        if p >= s * .9: tex, tpr = tx, p; break
    th, tw = tex.shape[:2]; mx = ((np.degrees(lon) + 180) % 360) / 360 * tw; my = (90 - np.degrees(lat)) / 180 * th
    img = cv2.remap(tex, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    if s < 3000: img = (img * np.clip(.45 + .55 * cc ** .6, 0, 1)[..., None]).astype(np.uint8)
    out = np.where(dentro[..., None], img, EST); atm = np.clip(np.exp(-(rho - 1) * s / 22), 0, 1) * (rho >= .985)
    out = (out * (1 - atm[..., None] * .8) + np.array([255, 170, 90], np.float32) * atm[..., None] * .8).astype(np.uint8)
    return cv2.cvtColor(out, cv2.COLOR_BGR2RGB)
def projetar(lon, lat, lat0, lon0, s):
    f, l = math.radians(lat), math.radians(lon); f0, l0 = math.radians(lat0), math.radians(lon0)
    return CX + s * math.cos(f) * math.sin(l - l0), CY - s * (math.cos(f0) * math.sin(f) - math.sin(f0) * math.cos(f) * math.cos(l - l0))

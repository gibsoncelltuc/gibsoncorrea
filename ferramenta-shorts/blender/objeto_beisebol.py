# bola de beisebol (canal E SE): blender -b --python blender/objeto_beisebol.py -> web/assets/library/kit/beisebol.glb
import sys, os, math as m; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from formas import *
novo('beisebol'); R = 0.5
bola((0, R, 0), R, '#f4f1e6', seg=32)
for sg in (1, -1):   # costura vermelha em "S" (curva de tenis/beisebol)
    pts = []
    for k in range(41):
        t = k / 40 * 2 * m.pi; x = 0.72 * m.cos(t); z = 0.72 * m.sin(t); y = sg * 0.32 * m.cos(2 * t)
        n = m.sqrt(x * x + y * y + z * z); pts.append((R * 1.01 * x / n * (1 if sg > 0 else -1), R + R * 1.01 * y / n, R * 1.01 * z / n))
    tubo(pts, 0.018, '#c8282f', passo=0.5)
    for k in range(0, 40, 2):
        p = pts[k]; bola(p, 0.022, '#c8282f')
fim(); print('OK beisebol')

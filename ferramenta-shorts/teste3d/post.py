"""Monta o teste 3D: frames -> 1080x1920 + legenda (ASS) + voz/musica/sfx."""
import json, subprocess, os, re
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'stories', 'teste3d')
W = json.load(open(os.path.join(S, 'work', 'words.json')))
KEY = re.compile(r'tonelada|meia|cento|vinte|cinco|quilos|argolas|último|prova|perde|racha|chão|ninguém|alcançar|dez|anos', re.I)
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return '%d:%02d:%05.2f' % (h, m, s)
cards = []; cur = []
for w in W:
    cur.append(w)
    if len(cur) >= 3 or re.search(r'[,.?!]$', w['w']):
        cards.append(cur); cur = []
if cur: cards.append(cur)
lines = []
for i, c in enumerate(cards):
    s = c[0]['s']; e = cards[i + 1][0]['s'] if i + 1 < len(cards) and cards[i + 1][0]['s'] - c[-1]['e'] < 0.5 else c[-1]['e'] + 0.15
    txt = ' '.join(('{\\c&H2ED6FF&}%s{\\c&HFFFFFF&}' % w['w'].upper()) if KEY.search(w['w']) else w['w'].upper() for w in c)
    lines.append('Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\fscx118\\fscy118\\t(0,90,\\fscx100\\fscy100)}%s' % (ts(s), ts(e), txt))
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(lines) + '\n'
open(os.path.join(H, 'legenda.ass'), 'w').write(ass)
out = os.path.join(H, 'teste3d_E_SE.mp4')
cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-start_number', '0', '-i', os.path.join(H, 'frames', 'f_%04d.jpg'), '-i', os.path.join(S, 'work', 'mix_raw.wav'),
       '-vf', 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,ass=' + os.path.join(H, 'legenda.ass'),
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out]
subprocess.run(cmd, check=True); print('OK', out)

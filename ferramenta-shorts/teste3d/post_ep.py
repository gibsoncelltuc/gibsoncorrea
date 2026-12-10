"""Monta o episodio 3D: trechos mp4 (ou frames) + legenda ASS + titulos + mix."""
import json, subprocess, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'stories', 'whatif_pesos3d')
W = json.load(open(os.path.join(S, 'work', 'words.json')))
B = json.load(open(os.path.join(H, '..', 'videos', 'whatif_pesos', 'beats.json')))
BT = json.load(open(os.path.join(H, 'beats_t.json')))
KEY = re.compile(r'tonelada|meia|cento|vinte|cinco|quilos|argolas?|último|prova|racha|ninguém|dez|anos|avô|trinta|dezenove|onze|osso|beisebol|dois|metros|explode|setenta|três|preto|sirene|seiscentos|toneladas|voltas|cem|atrito|pedras|sorri', re.I)
def ts(t): return '%d:%02d:%05.2f' % (int(t // 3600), int(t % 3600 // 60), t % 60)
cards = []; cur = []
for w in W:
    cur.append(w)
    if len(cur) >= 3 or re.search(r'[,.?!]$', w['w']): cards.append(cur); cur = []
if cur: cards.append(cur)
lines = []
for i, c in enumerate(cards):
    s = c[0]['s']; e = cards[i + 1][0]['s'] if i + 1 < len(cards) and cards[i + 1][0]['s'] - c[-1]['e'] < 0.5 else c[-1]['e'] + 0.15
    txt = ' '.join(('{\\c&H2ED6FF&}%s{\\c&HFFFFFF&}' % w['w'].upper()) if KEY.search(w['w']) else w['w'].upper() for w in c)
    lines.append('Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\fscx118\\fscy118\\t(0,90,\\fscx100\\fscy100)}%s' % (ts(s), ts(e), txt))
for (b, a0, a1) in BT:   # titulo da cena (texto na tela do roteiro)
    t = B['beats'][b].get('text')
    if t: lines.append('Dialogue: 1,%s,%s,Tit,,0,0,0,,{\\fad(120,200)\\fscx70\\fscy70\\t(0,160,\\fscx100\\fscy100)}%s' % (ts(a0 / 30), ts(min(a1 / 30, a0 / 30 + 2.6)), t))
lines.append('Dialogue: 1,0:00:00.00,0:00:04.00,Ser,,0,0,0,,{\\fad(0,300)}E SE... #01')
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1
Style: Tit,Inter Black,96,&H003AD2FF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,8,4,8,60,60,230,1
Style: Ser,Inter Black,54,&H00FFFFFF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,5,2,8,60,60,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(lines) + '\n'
open(os.path.join(H, 'legenda_ep.ass'), 'w').write(ass)
seg = os.path.join(H, 'segs_ep'); parts = sorted(f for f in os.listdir(seg) if f.endswith('.mp4'))
open(os.path.join(seg, 'list.txt'), 'w').write(''.join("file '%s'\n" % p for p in parts))
out = os.path.join(H, os.environ.get('OUTNAME', 'E_SE_01_meia_tonelada_3D.mp4'))
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(seg, 'list.txt'), '-i', os.path.join(S, 'work', 'mix_raw.wav'),
       '-vf', 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,ass=' + os.path.join(H, 'legenda_ep.ass'),
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', out]
subprocess.run(cmd, check=True); print('OK', out)

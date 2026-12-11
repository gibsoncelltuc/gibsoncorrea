"""Monta o episodio E SE 3D: trechos + legenda (palavras-chave em amarelo) + titulo + selo da serie + mix.
uso (de ferramenta-shorts/): python3 teste3d/post_ese.py <id> <ep> <saida.mp4> [palavras-chave regex]"""
import json, subprocess, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); SID, EP, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
ST = os.path.join(H, '..', 'stories', SID); W = json.load(open(os.path.join(ST, 'work', 'words.json')))
B = json.load(open(os.path.join(H, '..', 'videos', SID, 'beats.json'))); EV = json.load(open(os.path.join(ST, 'work', 'ese3d_events.json')))
NUM = r'\d|^(um|uma|dois|duas|tr[eê]s|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|vinte|trinta|quarenta|cinquenta|cem|cento|mil|milh[õo]es|bilh[õo]es|trilh[õo]es|metade|centímetros|anos?|dias?|horas?|quilômetros|graus|toneladas)\W*$'
KEY = re.compile(NUM + ('|' + sys.argv[4] if len(sys.argv) > 4 else ''), re.I)
def ts(t): return '%d:%02d:%05.2f' % (int(t // 3600), int(t % 3600 // 60), t % 60)
cards = []; cur = []
for w in W:
    cur.append(w)
    if len(cur) >= 3 or re.search(r'[,.?!:]$', w['w']): cards.append(cur); cur = []
if cur: cards.append(cur)
lines = []
for i, c in enumerate(cards):
    s = c[0]['s']; e = cards[i + 1][0]['s'] if i + 1 < len(cards) and cards[i + 1][0]['s'] - c[-1]['e'] < 0.5 else c[-1]['e'] + 0.15
    txt = ' '.join(('{\\c&H2ED6FF&}%s{\\c&HFFFFFF&}' % w['w'].upper()) if KEY.search(w['w'].strip('.,!?:')) else w['w'].upper() for w in c)
    lines.append('Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\fscx118\\fscy118\\t(0,90,\\fscx100\\fscy100)}%s' % (ts(s), ts(e), txt))
q = re.sub(r'^E Se\s+', '', B['title']).upper()
lines.append('Dialogue: 1,0:00:00.00,%s,Tit,,0,0,0,,{\\fad(80,200)\\fscx70\\fscy70\\t(0,160,\\fscx100\\fscy100)}%s' % (ts(min(3.2, EV['BT'][1][1] / 30)), q))
for (b, a0, a1) in EV['BT'][1:]:
    t = B['beats'][b].get('text')
    if t and not t.startswith('E SE') and b not in EV.get('notext', []):
        lines.append('Dialogue: 1,%s,%s,Tit,,0,0,0,,{\\fad(120,200)\\fscx70\\fscy70\\t(0,160,\\fscx100\\fscy100)}%s' % (ts(a0 / 30), ts(min(a1 / 30, a0 / 30 + 2.6)), t))
lines.append('Dialogue: 1,0:00:00.00,0:00:04.00,Ser,,0,0,0,,{\\fad(0,300)}E SE... #%02d' % EP)
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Black,84,&H00FFFFFF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1
Style: Tit,Inter Black,88,&H003AD2FF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,8,4,8,70,70,230,1
Style: Ser,Inter Black,54,&H00FFFFFF,&H00FFFFFF,&H00181014,&H64000000,1,0,0,0,100,100,0,0,1,5,2,8,60,60,120,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(lines) + '\n'
ap = os.path.join(H, 'legenda_%s.ass' % SID); open(ap, 'w').write(ass)
seg = os.path.join(H, 'segs_' + SID); parts = sorted(f for f in os.listdir(seg) if f.endswith('.mp4') and not f.endswith('.tmp.mp4'))
open(os.path.join(seg, 'list.txt'), 'w').write(''.join("file '%s'\n" % p for p in parts))
_tot = 0
for _p in parts:
    _tot += int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', os.path.join(seg, _p)], capture_output=True, text=True).stdout.strip() or 0)
_nf = json.load(open(os.path.join(ST, 'work', 'ese3d_events.json')))['NF']
if _tot != _nf: sys.exit('ERRO: trechos com %d quadros, roteiro pede %d (render incompleto)' % (_tot, _nf))
_mx = os.path.join(ST, 'work', 'mix_raw.wav'); _md = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', _mx], capture_output=True, text=True).stdout.strip() or 0)
if abs(_md - _nf / 30) > 0.5 or os.path.getmtime(_mx) < os.path.getmtime(os.path.join(ST, 'work', 'ese3d_events.json')): sys.exit('ERRO: mix_raw.wav (%.1f s) velho ou de outro tamanho que o video (%.1f s): rode mix_ese.py' % (_md, _nf / 30))
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(seg, 'list.txt'), '-i', os.path.join(ST, 'work', 'mix_raw.wav'),
       '-vf', 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,ass=' + ap,
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT]
subprocess.run(cmd, check=True); print('OK', OUT)

#!/usr/bin/env bash
# BATERIA DE TESTES v13 (cada modulo com caso BOM que deve passar e caso RUIM que deve reprovar). uso: ./teste_v13.sh
cd "$(dirname "$0")"; T=$(mktemp -d); OK=0; NG=0
ck() { if [ "$1" = "$2" ]; then echo "  PASSOU: $3"; OK=$((OK+1)); else echo "  FALHOU: $3 (esperado $2, veio $1)"; NG=$((NG+1)); fi; }
echo "1) roteiro_formula"; python3 roteiro_formula.py testes_v13/porco_bom.txt --dur 32 >/dev/null; ck $? 0 "roteiro do porco aprovado"
python3 roteiro_formula.py testes_v13/ruim.txt --dur 30 >/dev/null; ck $? 1 "roteiro ruim reprovado"
echo "2) mix.py (voz sintetica + musica CC0 + efeitos)"
python3 -c "
import numpy as np, wave
sr=48000; t=np.arange(sr*8)/sr; v=(np.sin(2*np.pi*180*t)*(np.sin(2*np.pi*3*t)>0)*.4); s=np.zeros_like(v); s[sr*2:sr*2+4000]=np.random.randn(4000)*.9
for n,x in (('voz',v),('sfx',s)):
    w=wave.open('$T/'+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()"
ffmpeg -v error -y -i assets_audio/backfootextended.ogg -t 8 $T/mus.wav
R=$(python3 mix.py $T/voz.wav $T/mus.wav $T/sfx.wav $T/mix.wav); echo "$R" | sed 's/^/    /'
echo "$R" | grep -q "musica: -6.0 dB"; ck $? 0 "musica travada em -6,0 dB"
python3 -c "import re,sys; t='''$R'''; m=re.search(r'efeitos: ([-+0-9.]+) dB',t); sys.exit(0 if m and float(m.group(1))<=-5.95 else 1)"; ck $? 0 "efeitos <= -6 dB"
echo "3) analise_ref (perfil numerico)"; ffmpeg -v error -y -f lavfi -i "testsrc2=s=540x960:r=30:d=3" -c:v libx264 -pix_fmt yuv420p $T/mov.mp4
python3 analise_ref.py $T/mov.mp4 $T/an >/dev/null 2>&1; [ -f $T/an/folha60.jpg ] && [ -f $T/an/camera.csv ] && [ -f $T/an/style_profile.json ]; ck $? 0 "folha60 + camera.csv + style_profile.json gerados"
echo "4) finish.sh (bom e congelado)"; ffmpeg -v error -y -f lavfi -i "testsrc2=s=1080x1920:r=30:d=6" -pix_fmt yuv420p $T/bom.mp4
ffmpeg -v error -y -i $T/bom.mp4 -vf "trim=0:2,setpts=PTS-STARTPTS" $T/a.mp4; ffmpeg -v error -y -i $T/bom.mp4 -vf "select='eq(n\,60)',loop=90:1:0,setpts=N/30/TB" -frames:v 90 $T/b.mp4
printf "file '$T/a.mp4'\nfile '$T/b.mp4'\n" > $T/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $T/l.txt -c:v libx264 -pix_fmt yuv420p $T/ruim.mp4
ffmpeg -v error -y -i $T/mix.wav -t 6 $T/m6.wav
./finish.sh $T/bom.mp4 $T/m6.wav $T/out_bom.mp4 >$T/f1.log 2>&1; ck $? 0 "video bom passa no QA"; grep -E "loudness|tamanho" $T/f1.log | tail -1 | sed 's/^/    /'
./finish.sh $T/ruim.mp4 $T/m6.wav $T/out_ruim.mp4 >$T/f2.log 2>&1; ck $? 1 "video congelado reprovado"
echo "5) empacotar.sh (< 30 MB)"; ./empacotar.sh $T/pk >$T/p.log 2>&1; ck $? 0 "todas as partes < 30 MB"; grep "MB" $T/p.log | sed 's/^/    /'
echo "6) motores carregam"; node render_cb.mjs ww1b $T/cb 300 >$T/c.log 2>&1; [ -f $T/cb/f0300.jpg ]; ck $? 0 "countryball renderiza"
python3 -c "import ast;[ast.parse(open(f).read()) for f in ('mkvideo.py','verificar_modo_acao.py','auditar_narracao.py','timing.py')]"; ck $? 0 "scripts principais compilam"
echo "== RESULTADO: $OK passaram, $NG falharam"; rm -rf $T; [ $NG -eq 0 ]

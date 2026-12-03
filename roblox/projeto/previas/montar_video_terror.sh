#!/bin/bash
# Junta os quadros do Blender (cena terror) no vídeo final com cara de filme antigo:
# preto e branco, contraste, granulado, vinheta, riscos de película e os textos do jogo (letra serifada).
# Uso: bash montar_video_terror.sh   (depois de: blender -b -P fazer_previa.py -- terror)
set -e
cd "$(dirname "$0")"
F=/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf
FB=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf
TXT="drawtext=fontfile=$F:fontcolor=white:borderw=2:bordercolor=black"
NUM=""
for k in 0 1 2 3 4; do
	ini=$(echo "3 + $k" | bc); fim=$(echo "4 + $k" | bc); n=$((5 - k))
	NUM="$NUM,drawtext=fontfile=$F:text='$n':fontsize=72:fontcolor=white@0.85:x=(w-tw)/2:y=150:enable='between(t,$ini,$fim)'"
done
ffmpeg -loglevel error -y -framerate 24 -i quadros/e_terror/q_%04d.png -vf "\
hue=s=0,eq=contrast=1.25:brightness=-0.02,\
noise=alls=16:allf=t+u,vignette=angle=PI/3.6,\
drawbox=x='mod(floor(t*24)*173,540)':y=0:w=1:h=ih:color=white@0.35:t=fill:enable='lt(mod(floor(t*24)*7,11),2)',\
drawbox=x='mod(floor(t*24)*311+90,540)':y=0:w=1:h=ih:color=black@0.5:t=fill:enable='lt(mod(floor(t*24)*5,13),2)',\
$TXT:text='chaves 0/3':fontsize=20:x=(w-tw)/2:y=40,\
$TXT:text='PRÉVIA (Blender) - jogo 10, Estúdio Borrão':fontsize=16:x=(w-tw)/2:y=h-40:enable='lt(t,3)',\
$TXT:text='VOCÊ TEM CINCO SEGUNDOS':fontsize=26:x=(w-tw)/2:y=h-170:enable='between(t,3,8)',\
$TXT:text='PARA SE ESCONDER.':fontsize=26:x=(w-tw)/2:y=h-135:enable='between(t,3,8)'\
$NUM,\
drawtext=fontfile=$FB:text='VOCÊ VIROU TINTA.':fontsize=34:fontcolor=white:x=(w-tw)/2:y=(h-th)/2:enable='gte(t,10.5)'" \
	-c:v libx264 -pix_fmt yuv420p -crf 27 -preset slow previa_terror.mp4
ls -la previa_terror.mp4

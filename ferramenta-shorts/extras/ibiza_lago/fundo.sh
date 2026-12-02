#!/usr/bin/env bash
# monta o fundo (imagens reais) de cada trecho em 1080x1920/30fps e junta em work/fundo.mp4
set -e; cd "$(dirname "$0")"; W=fontes/wellen.mov; D=fontes/drone.mov; P=fontes/praia.mov
ENC="-an -r 30 -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p"
UP="scale=1080:1920:flags=lanczos,unsharp=5:5:0.7,setsar=1"
# entrada com "soco" de zoom nos 9 primeiros quadros + aproximacao lenta
ZP="scale=eval=frame:w='2*trunc(540*(1.05+0.25*pow(max(0\,1-n/9)\,2)+0.04*n/170))':h='2*trunc(960*(1.05+0.25*pow(max(0\,1-n/9)\,2)+0.04*n/170))':flags=lanczos,crop=1080:1920,unsharp=5:5:0.8,eq=saturation=1.28:contrast=1.06,setsar=1"
her(){ ffmpeg -v error -y -ss $1 -t $2 -i $W -vf "fps=30,$UP" -frames:v $3 $ENC work/$4.mp4; }
drone(){ ffmpeg -v error -y -ss $1 -i $D -vf "setpts=PTS/1.6,fps=30,$ZP" -frames:v $2 $ENC work/$3.mp4; }
her 0 5.2 150 b0
drone 0 153 b1
drone 19 171 b2
drone 41 186 b3
# praia: fundo desfocado + cartao nitido (so a parte de cima do video, sem os adesivos do story)
ffmpeg -v error -y -ss 2 -i $P -filter_complex "[0:v]fps=30,split[a][b];[a]scale=1080:1937:flags=lanczos,crop=1080:1920,gblur=sigma=24,eq=brightness=-0.10:saturation=1.2[bg];[b]crop=464:500:0:28,scale=980:1056:flags=lanczos,unsharp=5:5:0.8,eq=saturation=1.2:contrast=1.05[fg];[bg][fg]overlay=50:400,setsar=1" -frames:v 195 $ENC work/b4.mp4
drone 51 78 b5
her 7.0 10.2 300 b6
ffmpeg -v error -y -ss 18 -t 6.4 -i $W -vf "setpts=PTS*1.25,fps=30,$UP,gblur=sigma=5" -frames:v 240 $ENC work/b7.mp4
for i in 0 1 2 3 4 5 6 7; do echo "file 'b$i.mp4'"; done > work/fundo.txt
ffmpeg -v error -y -f concat -safe 0 -i work/fundo.txt -c copy work/fundo.mp4
ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 work/fundo.mp4

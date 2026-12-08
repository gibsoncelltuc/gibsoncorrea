#!/bin/bash
# render do episodio 3D em trechos (retoma de onde parou). Uso: bash render_ep.sh [PCT] [SAMPLES]
cd "$(dirname "$0")"; PCT=${1:-50}; SAMPLES=${2:-6}; CH=240; NF=4380
export EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1
mkdir -p segs_ep logs_ep
for ((fs=0; fs<NF; fs+=CH)); do
  fe=$((fs+CH-1)); ((fe>=NF)) && fe=$((NF-1)); n=$(printf %04d $fs)
  [ -s segs_ep/$n.mp4 ] && continue
  rm -rf frames_ep; mkdir -p frames_ep
  OUT=$PWD/frames_ep FS=$fs FE=$fe PCT=$PCT SAMPLES=$SAMPLES blender -b -P ep_pesos3d.py -- render > logs_ep/$n.log 2>&1
  c=$(ls frames_ep/f_*.jpg 2>/dev/null | wc -l)
  if [ "$c" -ne $((fe-fs+1)) ]; then echo "FALHOU trecho $n ($c quadros)"; exit 1; fi
  ffmpeg -y -loglevel error -framerate 30 -start_number $fs -i frames_ep/f_%04d.jpg -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p segs_ep/$n.mp4 || { echo "FALHOU encode $n"; exit 1; }
  rm -rf frames_ep; echo "ok $n $(date +%H:%M)"
done
echo "RENDER_COMPLETO"

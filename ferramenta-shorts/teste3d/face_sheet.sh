#!/bin/bash
# folha de expressoes: renderiza o meio de cada emocao do face_test e monta grade 4x4
cd "$(dirname "$0")"; O=${1:-/tmp/claude-0/face}; mkdir -p $O
EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 blender -b -P face_test.py > $O/blender.log 2>&1 || { tail $O/blender.log; exit 1; }
for i in $(seq 0 15); do f=$((i * 30 + 22)); DATA=data_face/ node web3d/render3d.mjs $O $f-$f 400 400 0.9 > /dev/null 2>&1; done
ffmpeg -y -loglevel error -pattern_type glob -i "$O/f_*.jpg" -vf "tile=4x4" $O/sheet.jpg && echo $O/sheet.jpg

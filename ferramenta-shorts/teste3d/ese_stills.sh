#!/bin/bash
# uso: bash ese_stills.sh <id> "f1 f2 ..." [saida.jpg]  -> folha com os quadros pedidos (540x960)
cd "$(dirname "$0")/web3d"; ID=$1; S=/tmp/claude-0/-home-user-gibsoncorrea/21064144-2110-5e46-9487-922d115db8e4/scratchpad/st_$ID; rm -rf $S; mkdir -p $S
for f in $2; do DATA=data_$ID/ node render3d.mjs $S $f-$f 540 960 0.9 > /dev/null 2>&1 & while [ $(jobs -r | wc -l) -ge 6 ]; do wait -n; done; done; wait
N=$(ls $S | wc -l); C=$(( N < 7 ? N : 7 )); R=$(( (N + 6) / 7 ))
ffmpeg -v error -y -pattern_type glob -i "$S/f_*.jpg" -vf "scale=270:480,tile=${C}x${R}" -frames:v 1 ${3:-$S.jpg}; echo ${3:-$S.jpg}

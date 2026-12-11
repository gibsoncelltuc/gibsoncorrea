#!/bin/bash
# uso: bash render_ese.sh <id>   -> segs_<id>/NNNN.mp4 (player Three.js, trechos de 300 quadros, retoma)
cd "$(dirname "$0")/.."; H=teste3d; ID=$1
NF=$(python3 -c "import json;print(json.load(open('stories/$ID/work/ese3d_events.json'))['NF'])"); CH=300; J=${J:-3}
mkdir -p $H/segs_$ID $H/frames_$ID
run_chunk() {
  a=$1; b=$((a + CH - 1)); [ $b -ge $NF ] && b=$((NF - 1)); n=$(printf %04d $a)
  [ -f $H/segs_$ID/$n.mp4 ] && return
  d=$H/frames_$ID/$n; mkdir -p $d; find $d -name 'f_*.jpg' -size -2k -delete
  DATA=data_$ID/ RESUME=1 node $H/web3d/render3d.mjs $d $a-$b 1080 1920 92 > $H/frames_$ID/$n.log 2>&1 || return
  for ((k=a; k<=b; k++)); do [ -s $d/f_$(printf %04d $k).jpg ] || { echo "trecho $n FALTA quadro $k"; return; }; done
  ffmpeg -y -loglevel error -framerate 30 -start_number $a -i $d/f_%04d.jpg -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p $H/segs_$ID/$n.tmp.mp4 \
    && mv $H/segs_$ID/$n.tmp.mp4 $H/segs_$ID/$n.mp4 && rm -rf $d && echo "trecho $n ok"
}
export -f run_chunk; export H NF CH ID
seq 0 $CH $((NF - 1)) | xargs -P $J -I{} bash -c 'run_chunk {}'
echo "trechos: $(ls $H/segs_$ID/*.mp4 | wc -l) de $(( (NF + CH - 1) / CH ))"

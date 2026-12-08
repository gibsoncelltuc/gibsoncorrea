#!/bin/bash
# Render do episodio pelo player em codigo (Three.js): trechos de 300 quadros -> segs_ep/NNNN.mp4. Retoma de onde parou.
cd "$(dirname "$0")/.."; H=teste3d; NF=${NF:-4380}; CH=300; W=${W:-1080}; HH=${HH:-1920}; J=${J:-2}
mkdir -p $H/segs_ep $H/frames_web
run_chunk() {
  a=$1; b=$((a + CH - 1)); [ $b -ge $NF ] && b=$((NF - 1)); n=$(printf %04d $a)
  [ -f $H/segs_ep/$n.mp4 ] && return
  d=$H/frames_web/$n; mkdir -p $d
  RESUME=1 node $H/web3d/render3d.mjs $d $a-$b $W $HH 92 > $H/frames_web/$n.log 2>&1 || return
  ffmpeg -y -loglevel error -framerate 30 -start_number $a -i $d/f_%04d.jpg -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p $H/segs_ep/$n.tmp.mp4 \
    && mv $H/segs_ep/$n.tmp.mp4 $H/segs_ep/$n.mp4 && rm -rf $d && echo "trecho $n ok"
}
export -f run_chunk; export H NF CH W HH
seq 0 $CH $((NF - 1)) | xargs -P $J -I{} bash -c 'run_chunk {}'
ls $H/segs_ep/*.mp4 | wc -l

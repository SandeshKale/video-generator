#!/bin/bash
# Resumable Blender render in 150-frame chunks -> /tmp/p27c/cNN.webm (+labels). Usage: tools/render_blender.sh [samples]
# Each chunk is encoded to VP9 and its PNGs deleted (disk is tight). Re-running skips finished chunks.
R=$(cd "$(dirname "$0")/.." && pwd); S=${1:-4}; OUT=/tmp/p27c; mkdir -p $OUT
for i in $(seq 0 11); do
  F0=$((i*150)); F1=$((F0+149)); n=$(printf %02d $i)
  [ -f $OUT/c$n.webm ] && continue
  rm -rf /tmp/p27png; mkdir -p /tmp/p27png
  s=$(date +%s)
  /tmp/bpyenv/bin/python $R/blender/scene.py $F0 $F1 $S /tmp/p27png > $OUT/c$n.log 2>&1 || { echo "chunk $n FAILED"; exit 1; }
  ffmpeg -y -v error -framerate 30 -start_number $F0 -i /tmp/p27png/f%05d.png -c:v libvpx-vp9 -crf 22 -b:v 0 -g 6 -pix_fmt yuv420p -row-mt 1 -cpu-used 4 $OUT/c$n.tmp.webm && mv $OUT/c$n.tmp.webm $OUT/c$n.webm
  cp /tmp/p27png/labels-*.json $OUT/labels-$n.json
  echo "chunk $n done $(( $(date +%s)-s ))s"
done
echo ALLDONE

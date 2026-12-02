#!/bin/bash
# grade EXR frames into PNGs as the render produces them (low priority), then encode site/seg/film.webm when the render is done
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2
while true; do
  nice -n 19 python3 "$R/tools/post.py" $W/exr $W/png
  if grep -q RENDERDONE /tmp/art/film2_run.log 2>/dev/null; then nice -n 19 python3 "$R/tools/post.py" $W/exr $W/png; break; fi
  sleep 60
done
n=$(ls $W/png/f*.png | wc -l); echo "png frames $n"
ffmpeg -y -v error -framerate 24 -i $W/png/f%05d.png -c:v libvpx-vp9 -crf 24 -b:v 0 -pix_fmt yuv420p -row-mt 1 "$R/site/seg/film.webm" && ls -la "$R/site/seg/film.webm" && echo FILMDONE

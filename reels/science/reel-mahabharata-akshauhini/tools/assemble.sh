#!/bin/bash
# splice the film: local graded PNGs + cloud segments (site/seg/parts/<shot>_<first>.webm decoded at their frame numbers) -> site/seg/film.webm
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2; mkdir -p $W/png
nice -n 10 python3 "$R/tools/post.py" $W/exr $W/png
for f in "$R"/site/seg/parts/*.webm; do
  [ -f "$f" ] || continue; b=$(basename $f .webm); a=$((10#${b##*_})); ffmpeg -y -v error -i "$f" -start_number $a $W/png/f%05d.png; echo "spliced $b from $a"
done
for d in $W/exr_*; do case $d in *.png) continue;; esac; [ -d "$d" ] && nice -n 10 python3 "$R/tools/post.py" $d $d.png && cp $d.png/f*.png $W/png/ && echo "re-render override $d"; done   # local re-renders (exr_v2, exr_e3 ...) win over older cloud segments
bash "$R/tools/grok_hook.sh"                     # Grok hero clip owns the hook frames (Blender hook kept as fallback)
N=$(python3 -c "import json;print(int(round(json.load(open('$R/audio/words.json'))['end']*24)))"); n=$(ls $W/png/f*.png | wc -l); echo "frames $n of $N"
missing=$(python3 -c "import os;print([i for i in range($N) if not os.path.exists('$W/png/f%05d.png'%i)][:20])"); echo "missing (first 20): $missing"
ffmpeg -y -v error -framerate 24 -i $W/png/f%05d.png -frames:v $N -c:v libvpx-vp9 -crf 24 -b:v 0 -pix_fmt yuv420p -row-mt 1 "$R/site/seg/film.webm" && ls -la "$R/site/seg/film.webm" && echo FILMDONE

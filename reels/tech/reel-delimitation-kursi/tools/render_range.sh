#!/bin/bash
# Render frames [A,B) of the film at 15 fps and encode them as one segment (render/seg_<A>.mp4, 1080x1920, x264 crf 10, no audio).
# usage: bash reels/tech/reel-delimitation-kursi/tools/render_range.sh A B        (needs audio/timeline.json; resumable per frame)
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; A=$1; B=$2; W=/tmp/art/delfilm/$A; mkdir -p $W "$R/render"
/usr/bin/python3 -c "import bpy, PIL" 2>/dev/null || /usr/bin/python3 -m pip install -q bpy==5.3.0 pillow
/usr/bin/python3 "$R/blender/film.py" $A $B 15 $W 720 1280 16 2>&1 | grep -E "^frame|Error|Traceback" | tail -3
n=$(ls $W/f*.png | wc -l); [ "$n" -eq $((B - A)) ] || { echo "frames missing: $n of $((B - A))"; exit 1; }
ffmpeg -y -v error -framerate 15 -start_number $A -i $W/f%05d.png -frames:v $((B - A)) -c:v libx264 -crf 10 -preset medium -pix_fmt yuv420p "$R/render/seg_$(printf %05d $A).mp4"
rm -rf $W; echo "segment $A-$B done"

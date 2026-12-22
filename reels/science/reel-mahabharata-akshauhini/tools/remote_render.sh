#!/bin/bash
# Render some shots of the v2 film on a separate cloud machine, grade them, and encode one VP9 segment per shot
# (site/seg/parts/<shot>_<firstframe>.webm) so the main session can splice them in frame-exact.
# usage (repo root): bash reels/science/reel-mahabharata-akshauhini/tools/remote_render.sh SHOT [SHOT ...]
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2; mkdir -p $W/exr $W/png "$R/site/seg/parts"
/usr/bin/python3 -c "import bpy" 2>/dev/null || /usr/bin/python3 -m pip install -q bpy==5.3.0
python3 -c "import OpenEXR, scipy" 2>/dev/null || python3 -m pip install -q OpenEXR scipy
python3 "$R/tools/fetch_assets.py"
cd /tmp
for s in "$@"; do
  /usr/bin/python3 "$R/blender/film2.py" $s - - $W/exr 12 > $W/$s.log 2>&1 || { echo "render failed: $s"; tail -20 $W/$s.log; exit 1; }
  python3 "$R/tools/post.py" $W/exr $W/png
  read a b < <(/usr/bin/python3 - "$R" "$s" <<'PY' 2>/dev/null | tail -1
import sys, json
R, s = sys.argv[1], sys.argv[2]; TM = json.loads(open(R + '/site/timing.js').read()[len('window.TM='):-1]); S = {x['id']: x['t0'] for x in TM['sentences']}
O = [('hook','s1'),('adi','s2'),('patti','s3'),('ladder','s4'),('totals','s5'),('army','s6'),('stri','s8'),('toll','s9'),('clash','s11'),('epic','s12'),('eighteen','s14'),('ask','s15')]
st = [0] + [S[x] - .25 for _, x in O[1:]] + [TM['end']]; i = [n for n, _ in O].index(s); print(int(round(st[i] * 24)), int(round(st[i + 1] * 24)))
PY
)
  ffmpeg -y -v error -framerate 24 -start_number $a -i $W/png/f%05d.png -frames:v $((b - a)) -c:v libvpx-vp9 -crf 18 -b:v 0 -pix_fmt yuv420p -row-mt 1 "$R/site/seg/parts/${s}_$(printf %05d $a).webm"
  echo "segment $s $a-$b done"
done

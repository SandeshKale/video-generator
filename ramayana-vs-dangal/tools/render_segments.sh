#!/bin/bash
# renders the 12 video-only segments (frame-exact slices of the one timeline), 2 at a time; skips segments that already encoded
R="$(cd "$(dirname "$0")/.." && pwd)"; ROOT="$R/.."; cd "$ROOT"; mkdir -p "$R/segments" /tmp/art/rvd_logs
one() { i=$1; line=$(python3 -c "import json;s=json.load(open('$R/audio/shots.json'))[$i-1];print(s['name'],s['start'],s['end'])"); set -- $line; n=$1; a=$2; b=$3; f=$(printf "$R/segments/%02d-%s.mp4" $i $n)
  if ffprobe -v error -show_entries format=duration -of csv=p=0 "$f" >/dev/null 2>&1; then echo "seg $i ok"; return; fi
  rm -f "$f"; REEL_FPS=30 REEL_CRF=18 REEL_START=$a REEL_END=$b bun scripts/render.mjs ramayana-vs-dangal/site "$f" > /tmp/art/rvd_logs/seg$i.log 2>&1; echo "seg $i done"; }
export -f one; export R ROOT
seq 1 12 | xargs -P2 -I{} bash -c 'one {}'
echo ALLSEG

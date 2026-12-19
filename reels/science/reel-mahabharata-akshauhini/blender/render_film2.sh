#!/bin/bash
# resumable render of the v2 film: two queues of shots in parallel (each frame skipped if its EXR exists), then post -> PNG -> VP9 film.webm
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2; mkdir -p $W/exr $W/png; cd /tmp
q() { for s in "$@"; do /usr/bin/python3 "$R/blender/film2.py" $s - - $W/exr 12 > $W/$s.log 2>&1; echo "shot $s done $(grep -ac '^frame' $W/$s.log)"; done; }
q hook patti totals stri clash eighteen &
q adi ladder army toll epic ask &
wait; echo RENDERDONE

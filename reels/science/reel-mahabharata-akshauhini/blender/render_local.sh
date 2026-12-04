#!/bin/bash
# local share of the v2 render (the heavy shots run on cloud workers via tools/remote_render.sh)
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2; mkdir -p $W/exr; cd /tmp
q() { for s in "$@"; do /usr/bin/python3 "$R/blender/film2.py" $s - - $W/exr 12 > $W/$s.log 2>&1; echo "shot $s done $(grep -ac '^frame' $W/$s.log)"; done; }
q adi stri &
q epic &
wait; echo RENDERDONE

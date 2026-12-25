#!/bin/bash
# render the four overlapping 15 s slices, two at a time
cd "$(dirname "$0")/.."
export PW=/opt/node-tools/node_modules/playwright REEL_FPS=30 REEL_PRESET=veryfast
run() { REEL_START=$2 REEL_END=$3 node ../../../scripts/render.mjs site out/s$1.mp4 > out/r$1.log 2>&1; echo done$1 >> out/r$1.log; }
run 1 0 15 & run 2 14.5 30 & wait
run 3 29.5 45 & run 4 44.5 60 & wait
touch out/alldone

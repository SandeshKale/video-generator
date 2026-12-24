#!/bin/bash
cd "$(dirname "$0")/.."
r(){ PW=/opt/node-tools/node_modules/playwright REEL_FPS=30 REEL_START=$1 REEL_END=$2 REEL_PRESET=veryfast node ../../../scripts/render.mjs site out/s$3.mp4 > out/r$3.log 2>&1; echo done$3 >> out/r$3.log; }
r 0 15 1 & r 14.5 30 2 & wait
r 29.5 45 3 & r 44.5 60 4 & wait
echo ALLDONE > out/alldone

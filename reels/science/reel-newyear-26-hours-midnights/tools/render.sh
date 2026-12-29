#!/bin/bash
# two 30 s slices at 30 fps, joined into out/page.mp4 (no audio); then tools/mix.py muxes the score and voice
cd "$(dirname "$0")/.."; ROOT=../../..; mkdir -p out
REEL_FPS=30 REEL_START=0 REEL_END=30 bun $ROOT/scripts/render.mjs site/index.html out/p_a.mp4 > out/a.log 2>&1 &
REEL_FPS=30 REEL_START=30 REEL_END=60 bun $ROOT/scripts/render.mjs site/index.html out/p_b.mp4 > out/b.log 2>&1 &
wait
printf "file '%s'\nfile '%s'\n" "$PWD/out/p_a.mp4" "$PWD/out/p_b.mp4" > out/list.txt
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -c copy out/page.mp4 && echo joined

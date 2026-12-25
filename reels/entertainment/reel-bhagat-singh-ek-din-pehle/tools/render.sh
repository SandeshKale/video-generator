#!/usr/bin/env bash
# April 01: render the page in two 30 s slices (2 Chromiums, never 3), concat, then tools/mix.py muxes the audio.
# usage: bash tools/render.sh [workdir]   (needs the repo root at $REPO for scripts/render.mjs; defaults to /home/user/video-generator)
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"; REPO="${REPO:-/home/user/video-generator}"; W="${1:-/tmp/claude-0/s/697901682895/scratchpad/apr/render}"; mkdir -p "$W"
cd "$REPO"
REEL_FPS=30 REEL_START=0 REEL_END=30 bun scripts/render.mjs "$R/site" "$W/a.mp4" > "$W/a.log" 2>&1 &
PA=$!
REEL_FPS=30 REEL_START=30 REEL_END=60 bun scripts/render.mjs "$R/site" "$W/b.mp4" > "$W/b.log" 2>&1 &
PB=$!
wait $PA; wait $PB
printf "file '%s/a.mp4'\nfile '%s/b.mp4'\n" "$W" "$W" > "$W/list.txt"
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i "$W/list.txt" -c copy "$W/page.mp4"
echo done "$W/page.mp4"

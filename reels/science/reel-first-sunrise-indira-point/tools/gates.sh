#!/bin/bash
# delivered-file gates (run from anywhere): probe, loudness/true peak, clean decode, overlay-lint, Devanagari lint, earshot, motion windows
R="$(cd "$(dirname "$0")/.." && pwd)"; ROOT="$R/../../.."; cd "$ROOT"
echo "== probe"; ffprobe -v error -show_entries stream=codec_name,channels,width,height,r_frame_rate,duration,nb_frames -of csv=p=0 "$R/reel.mp4"; ls -la "$R/reel.mp4"
echo "== loudness (delivered file)"; ffmpeg -hide_banner -i "$R/reel.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
echo "== decode"; ffmpeg -v error -xerror -i "$R/reel.mp4" -f null - && echo DECODE_OK
echo "== overlay-lint"; bun scripts/overlay-lint.mjs "reels/science/$(basename $R)/site" 0.25 2>&1 | tail -3 | cut -c1-200
echo "== devanagari lint"; python3 tools/devanagari_lint.py "reels/science/$(basename $R)" 2>&1 | tail -2
echo "== earshot"; python3 scripts/earshot_gate.py "reels/science/$(basename $R)/reel.mp4" 2>&1 | tail -6 | cut -c1-260

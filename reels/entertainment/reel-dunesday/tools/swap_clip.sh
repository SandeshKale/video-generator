#!/usr/bin/env bash
# usage: tools/swap_clip.sh 07 /path/to/new.mp4   — converts a re-rolled Grok clip to the page's format and registers it in site/clips.js
set -e
NN="$1"; SRC="$2"; R="$(cd "$(dirname "$0")/.." && pwd)"; [ -f "$SRC" ] || { echo "no such file"; exit 1; }
ffmpeg -y -v error -i "$SRC" -an -t 6.04 -vf "scale=1080:-2:flags=lanczos,fps=24" -c:v libvpx-vp9 -crf 32 -b:v 0 "$R/site/clips/swap/shot$NN.webm"
sed -i "s#'$NN': null#'$NN': 'clips/swap/shot$NN.webm'#" "$R/site/clips.js"
echo "swapped slot $NN -> clips/swap/shot$NN.webm; now re-render and re-run gates (qa/clip-gates.md)"

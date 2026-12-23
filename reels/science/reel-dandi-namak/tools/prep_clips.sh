#!/bin/bash
# 480x854 24fps H.264 Grok clips -> 30fps (frame repeat, no blend: blending ghosted moving edges), lanczos upscale + light sharpen, VP9/WebM (headless Chromium cannot decode H.264). Audio dropped.
cd "$(dirname "$0")/.."
for n in 01 02 03 04 06 07 08 09 11 12; do
  [ -f site/v/s$n.webm ] && continue
  nice -n 19 ffmpeg -v error -y -threads 2 -i src/s$n.mp4 -an -vf "fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:5:5:0.0" -c:v libvpx-vp9 -crf 31 -b:v 0 -deadline good -cpu-used 4 -row-mt 1 -pix_fmt yuv420p site/v/s$n.webm
done
echo prep done

#!/bin/bash
# 480x854 24fps H.264 Grok clips -> 30 fps (frame blend), lanczos upscale to 1080x1920 + light sharpen, VP9/WebM
# (headless Chromium in this repo cannot decode H.264). The clips' AAC track is dropped here.
# shot09 is a KNOWN RE-ROLL (pixelated zebu artwork, garbled pseudo-glyphs). To swap it:
#   replace clips/samvidhan-shot09.mp4, delete site/v/s09.webm, run this again, re-render. Slot 8 is the only slot that uses it.
cd "$(dirname "$0")/.."
for n in 01 02 03 05 07 09 12 14 15 17 20 22; do
  [ -f site/v/s$n.webm ] && continue
  nice -n 10 ffmpeg -v error -y -threads 4 -i clips/samvidhan-shot$n.mp4 -an -vf "framerate=fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0.0" -c:v libvpx-vp9 -crf 30 -b:v 0 -deadline good -cpu-used 4 -row-mt 1 -pix_fmt yuv420p site/v/s$n.webm
  echo "s$n done"
done
echo prep done

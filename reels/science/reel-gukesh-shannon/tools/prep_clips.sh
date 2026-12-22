#!/bin/bash
# 480x854 24fps H.264 Grok clips -> 30fps (frame-blend), lanczos upscale + light sharpen, VP9/WebM (headless Chromium cannot decode H.264). Audio dropped.
cd "$(dirname "$0")/.."
for n in 01 02 03 05 07 09 12 14 15 22; do
  [ -f site/v/s$n.webm ] && continue
  nice -n 19 ffmpeg -v error -y -threads 2 -i clips/gukesh-shot$n.mp4 -an -vf "framerate=fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.8:5:5:0.0" -c:v libvpx-vp9 -crf 31 -b:v 0 -deadline good -cpu-used 4 -row-mt 1 -pix_fmt yuv420p site/v/s$n.webm
done
# shot 20: only the crisp upper part of the letterboxed picture (rows 264-576 hold picture at every time; the lower window grows during the push-in)
[ -f site/v/s20.webm ] || nice -n 19 ffmpeg -v error -y -threads 2 -i clips/gukesh-shot20.mp4 -an -vf "crop=480:312:0:264,framerate=fps=30,scale=960:624:flags=lanczos,unsharp=5:5:0.6:5:5:0.0" -c:v libvpx-vp9 -crf 31 -b:v 0 -deadline good -cpu-used 4 -pix_fmt yuv420p site/v/s20.webm
echo prep done

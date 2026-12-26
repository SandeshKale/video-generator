#!/bin/bash
# Mothers Day folder clips (416x736, 24 fps, small Grok mark bottom-right) -> crop the mark (bottom 36 px) + 11 px each side, 30 fps, lanczos to 1080x1920, VP9/WebM, no audio.
cd "$(dirname "$0")/.."; mkdir -p site/v
for n in "$@"; do
  [ -f site/v/m$n.webm ] && continue
  nice -n 10 ffmpeg -v error -y -threads 4 -i clips/mday-shot$n.mp4 -an -vf "crop=394:700:11:0,framerate=fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0.0" -c:v libvpx-vp9 -crf 31 -b:v 0 -deadline good -cpu-used 2 -row-mt 1 site/v/m$n.webm && echo "m$n done"
done

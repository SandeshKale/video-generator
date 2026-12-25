#!/bin/bash
# Grok clips (416x736, 24 fps, H.264, small bottom-right "Grok" mark) -> crop away the bottom 36 px (the mark) + 11 px each side,
# 30 fps frame blend, lanczos upscale to 1080x1920 + light sharpen, VP9/WebM (headless Chromium here cannot decode H.264). Audio dropped.
# Only the clips that passed the semantic gate AND fit the story are encoded (see qa/semantic-qc.md). usage: bash tools/prep_clips.sh 01 06 07 ...
cd "$(dirname "$0")/.."
mkdir -p site/v
for n in "$@"; do
  [ -f site/v/s$n.webm ] && continue
  nice -n 10 ffmpeg -v error -y -threads 4 -i clips/maa-shot$n.mp4 -an -vf "crop=394:700:11:0,framerate=fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0.0" -c:v libvpx-vp9 -crf 31 -b:v 0 -deadline good -cpu-used 2 -row-mt 1 site/v/s$n.webm
  echo "s$n done"
done
echo prep done

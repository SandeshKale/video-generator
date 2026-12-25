#!/bin/bash
# raw Drive clips (clips/shotNN.mp4, 416x736, 24 fps) -> site/clips/sNN.webm: 30 fps frame-repeat, lanczos upscale to 1080x1920, light unsharp + fine temporal grain (cohesive "shot" look), VP9 (headless Chromium cannot decode H.264)
cd "$(dirname "$0")/.."; mkdir -p site/clips
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do
  ffmpeg -v error -y -i clips/shot$n.mp4 -an -vf "fps=30:round=down,scale=1080:1920:flags=lanczos,unsharp=7:7:1.1:7:7:0.0,noise=alls=7:allf=t" -c:v libvpx-vp9 -crf 28 -b:v 0 -deadline good -cpu-used 5 -row-mt 1 site/clips/s$n.webm
done

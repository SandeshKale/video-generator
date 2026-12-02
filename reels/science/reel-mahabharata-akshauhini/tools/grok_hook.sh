#!/bin/bash
# Grok Imagine hero clip (creator-generated, AI) -> frames 0..(hook end) of the film: 1.35x from 0.8 s, Grok mark cropped,
# 9:16 centre crop, Lanczos upscale to 1080x1920, light sharpen + grain + vignette to sit with the Blender grade. No audio.
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/art/film2; mkdir -p $W/png $W/grok
N=$(/usr/bin/python3 -c "
import json; TM=json.loads(open('$R/site/timing.js').read()[len('window.TM='):-1]); s=[x for x in TM['sentences'] if x['id']=='s2'][0]['t0']-.25; print(int(round(s*24)))" 2>/dev/null)
rm -f $W/grok/*.png
ffmpeg -v error -y -ss 0.8 -i "$R/gen/grok/hero_intro.mp4" -an -vf "setpts=PTS/1.35,fps=24,crop=397:700:(iw-397)/2:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0,eq=contrast=1.04:saturation=1.05,noise=alls=5:allf=t,vignette=angle=PI/6" -frames:v $N -start_number 0 $W/grok/f%05d.png
n=$(ls $W/grok/*.png | wc -l); echo "grok hook frames $n of $N"
cp $W/grok/f*.png $W/png/

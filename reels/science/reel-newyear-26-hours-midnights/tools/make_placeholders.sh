#!/usr/bin/env bash
# PLACEHOLDER proxy clips (procedural motion, NOT footage, NOT QC-able, NOT final). One per owed shot: clips/placeholder/aprilNN.mp4 + site/v/aprilNN.webm.
cd "$(dirname "$0")/.."; F=$(fc-match -f '%{file}' "DejaVu Sans:bold")
declare -A COL=( [01]="255:140:40" [02]="230:180:60" [03]="240:120:90" [04]="250:190:60" [05]="90:150:200" [06]="200:60:60" [07]="240:200:120" [08]="120:140:255" [09]="230:150:70" [10]="170:190:255" [11]="250:170:50" [12]="255:120:40" )
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do IFS=: read r g b <<< "${COL[$n]}"
 ffmpeg -v error -y -f lavfi -i "color=c=0x101A24:s=480x854:r=24:d=6,format=rgb24" -vf "geq=r='clip(16+${r}*exp(-((X-240-60*sin(T*0.9+${n}))^2+(Y-500+90*sin(T*0.7)-40*T)^2)/9000)+20*Y/854,0,255)':g='clip(26+${g}*exp(-((X-240-60*sin(T*0.9+${n}))^2+(Y-500+90*sin(T*0.7)-40*T)^2)/9000)+10*Y/854,0,255)':b='clip(36+${b}*exp(-((X-240-60*sin(T*0.9+${n}))^2+(Y-500+90*sin(T*0.7)-40*T)^2)/9000),0,255)',drawtext=fontfile=$F:text='PLACEHOLDER · CLIP OWED · april${n}':fontcolor=white:fontsize=22:x=(w-text_w)/2:y=h-120:box=1:boxcolor=0x000000AA:boxborderw=8,format=yuv420p" -c:v libx264 -crf 22 clips/placeholder/april$n.mp4
 ffmpeg -v error -y -i clips/placeholder/april$n.mp4 -an -c:v libvpx-vp9 -crf 34 -b:v 0 -vf scale=480:854 site/v/april$n.webm
done; ls clips/placeholder | wc -l

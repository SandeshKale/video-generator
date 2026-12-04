#!/bin/bash
# Join render/seg_*.mp4 (15 fps) into /tmp/art/del/film15.mp4 and check the frame count against events.json
R="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p /tmp/art/del; ls "$R"/render/seg_*.mp4 | sort | sed "s/^/file '/; s/$/'/" > /tmp/art/del/list.txt
ffmpeg -y -v error -f concat -safe 0 -i /tmp/art/del/list.txt -c copy /tmp/art/del/film15.mp4 && ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 /tmp/art/del/film15.mp4

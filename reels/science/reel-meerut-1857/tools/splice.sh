#!/bin/bash
# splice the four overlapping slices (trim 0.5 s of overlap from each non-first slice), mux audio/final.wav, encode 1080x1920 30fps H.264 yuv420p, faststart, exactly 60.00 s
cd "$(dirname "$0")/.."; D=${1:-out/r1}; CRF=${CRF:-21}
ffmpeg -y -v error -i $D/r1.mp4 -i $D/r2.mp4 -i $D/r3.mp4 -i $D/r4.mp4 -i audio/final.wav -filter_complex \
"[0:v]trim=0:15,setpts=PTS-STARTPTS[a];[1:v]trim=0.5:15.5,setpts=PTS-STARTPTS[b];[2:v]trim=0.5:15.5,setpts=PTS-STARTPTS[c];[3:v]trim=0.5:15.5,setpts=PTS-STARTPTS[d];[a][b][c][d]concat=n=4:v=1:a=0[v]" \
-map "[v]" -map 4:a -c:v libx264 -preset slow -crf $CRF -pix_fmt yuv420p -r 30 -c:a aac -b:a 224k -ar 48000 -ac 2 -t 60 -movflags +faststart reel.mp4
ls -la reel.mp4; ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=nw=1 reel.mp4

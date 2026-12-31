#!/bin/bash
# re-mux the already rendered page chunks with the current audio/final.wav (no re-render)
R="$(cd "$(dirname "$0")/.." && pwd)"; W=/tmp/sunrise/chunks
ffmpeg -y -v error -f concat -safe 0 -i $W/list.txt -i "$R/audio/final.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$R/reel.mp4" && ls -la "$R/reel.mp4"

#!/usr/bin/env bash
# usage: tools/check_clips.sh   (run from reel folder; clips/ must hold eid-holi-calendar-shotNN.mp4)
set -e; cd "$(dirname "$0")/.."; mkdir -p qa/frames
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do f=clips/eid-holi-calendar-shot$n.mp4
  if ! ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$f" >/dev/null 2>&1; then echo "$n NOT A VIDEO (html/error?)"; continue; fi
  echo "$n $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $f)"
  ffmpeg -v error -y -i $f -vf "select='eq(n,0)+eq(n,75)+eq(n,150)+gte(n,170)*lt(n,172)',scale=270:-1,tile=4x1" -frames:v 1 qa/frames/s$n-strip.png
  ffmpeg -v error -y -i $f -vf "mpdecimate=hi=64*40,fps=10,scale=0:0" -f null - 2>/dev/null || true
done
ffmpeg -v error -y $(for n in 01 02 03 04 05 06 07 08 09 10 11 12; do echo -n "-i qa/frames/s$n-strip.png "; done) -filter_complex "vstack=inputs=12" qa/frames/contact.png 2>/dev/null || true
echo "Next: judge strips + fastest-second frames by eye -> write qa/semantic-qc.json {clip:{verdict:PASS|RE-ROLL|CROP,reasons}}"

#!/bin/bash
# resumable: renders frame blocks (12 fps, 720x1280 beauty + 1080x1920 text overlay), encodes each block to VP9, concatenates to site/seg/film.webm
cd "$(dirname "$0")"; R=$(cd .. && pwd); WK=${WK:-/tmp/sunrise/film}; mkdir -p $WK $R/site/seg
N=$(python3 -c "print(int(round(60*12)))"); BLK=${BLK:-120}; i=0
while [ $i -lt $N ]; do
  j=$((i+BLK)); [ $j -gt $N ] && j=$N; id=$(printf "%04d" $i)
  if [ ! -f $WK/b$id.webm ]; then
    rm -rf $WK/p$id; python3 film.py $i $j 12 $WK/p$id 720 1280 12 > $WK/b$id.log 2>&1
    ls $WK/p$id | wc -l | xargs -I{} echo "block $id frames {}"
    ffmpeg -y -loglevel error -framerate 12 -start_number $i -i $WK/p$id/f%05d.png -vf "scale=1080:1920:flags=lanczos,unsharp=3:3:.4" -c:v libvpx-vp9 -crf 28 -b:v 0 -pix_fmt yuv420p $WK/b$id.webm && rm -rf $WK/p$id
  fi
  i=$j
done
ls $WK/b*.webm | sed "s/^/file '/;s/$/'/" > $WK/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $WK/list.txt -c copy $R/site/seg/film.webm && echo FILM_DONE

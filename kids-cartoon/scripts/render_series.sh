#!/bin/bash
# Render a series episode in one-minute pieces (safe to re-run after a restart: finished pieces are kept),
# then join them with the mixed sound into videos/<id>.mp4.
# Usage: scripts/render_series.sh s01e01
set -e
cd "$(dirname "$0")/.."
ID=$1
BROWSER=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
DIR=out/$ID; mkdir -p $DIR
TOTAL=$(python3 -c "import json,math;print(math.ceil(json.load(open('src/series/$ID.timing.json'))['duration']*30))")
STEP=1800
i=0
for ((a=0; a<TOTAL; a+=STEP)); do
  b=$((a+STEP-1)); [ $b -ge $TOTAL ] && b=$((TOTAL-1))
  part=$(printf "$DIR/part_%03d.mp4" $i)
  if [ ! -f "$part" ]; then
    npx remotion render src/index.ts $ID "$DIR/tmp.mp4" --frames=$a-$b --muted --crf=22 --concurrency=4 \
      --browser-executable=$BROWSER --log=error
    mv "$DIR/tmp.mp4" "$part"
    echo "piece $i done ($a-$b of $TOTAL)"
  fi
  i=$((i+1))
done
ls $DIR/part_*.mp4 | sed "s|^|file '$PWD/|; s|$|'|" > $DIR/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $DIR/list.txt -i public/$ID/mix.wav -map 0:v -map 1:a -c:v copy \
  -c:a aac -b:a 160k -ac 2 -shortest -movflags +faststart videos/$ID.part.mp4
mv videos/$ID.part.mp4 videos/$ID.mp4
ls -la videos/$ID.mp4

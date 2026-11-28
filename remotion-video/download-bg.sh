#!/usr/bin/env bash
# Downloads the Pexels cooking clips used as the background into public/bg/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p public/bg
for id in \
  4253149/4253149-hd_1080_2048_25fps 35383190/14991823_1080_1920_30fps \
  4057975/4057975-hd_1080_2048_25fps 40909650/17489212_1080_1920_30fps \
  31242020/13343327_1080_1920_30fps 38008313/16130370_1080_1920_30fps \
  4057920/4057920-hd_1080_2048_25fps 34815528/14760448_1080_1920_30fps \
  7613583/7613583-hd_1080_1920_24fps; do
  f="public/bg/$(basename "$id").mp4"
  [ -f "$f" ] || curl -sfL -o "$f" "https://videos.pexels.com/video-files/$id.mp4"
done
echo "Background clips ready."

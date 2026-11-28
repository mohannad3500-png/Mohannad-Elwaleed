#!/usr/bin/env bash
# Packages rendered episodes for upload.
#   Usage: scripts/package.sh FIRST LAST COMPILATION_NAME
#   e.g.   scripts/package.sh 11 20 compilation_2
# Writes:
#   videos/epXX.mp4               phone-friendly copy of each Short (vertical)
#   videos/<COMPILATION_NAME>.mp4 those episodes joined in 16:9 for long-form YouTube
# Run after: npx remotion render epXX out/epXX.mp4 (for each episode in the range)
set -euo pipefail
cd "$(dirname "$0")/.."
FIRST=${1:-1}; LAST=${2:-10}; NAME=${3:-compilation_1}
mkdir -p videos
list=$(mktemp)
for n in $(seq "$FIRST" "$LAST"); do
  id=$(printf "ep%02d" "$n")
  f="out/$id.mp4"
  ffmpeg -y -v error -i "$f" -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p \
    -c:a aac -b:a 128k -movflags +faststart "videos/$id.mp4"
  # 16:9 version: the vertical video in the middle over a soft blurred copy of itself.
  ffmpeg -y -v error -i "$f" -filter_complex \
    "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,eq=brightness=0.04[bg];\
     [0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,format=yuv420p[v]" \
    -map "[v]" -map 0:a -c:v libx264 -preset fast -crf 22 -c:a aac -b:a 128k -ar 48000 \
    "out/${id}_wide.mp4"
  echo "file '$PWD/out/${id}_wide.mp4'" >> "$list"
done
ffmpeg -y -v error -f concat -safe 0 -i "$list" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart "videos/$NAME.mp4"
rm "$list"
ls -la videos

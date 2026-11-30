#!/usr/bin/env bash
# Render sing-along songs 7-14, make phone copies and a 16:9 "Sing-Along Songs 2" compilation.
set -euo pipefail
cd "$(dirname "$0")/../.."
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
list=$(mktemp)
for id in song07 song08 song09 song10 song11 song12 song13 song14; do
  npx remotion render $id out/$id.mp4 --browser-executable=$B --concurrency=4 --log=error
  ffmpeg -y -v error -i out/$id.mp4 -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart videos/$id.mp4
  ffmpeg -y -v error -i out/$id.mp4 -filter_complex \
    "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,eq=brightness=0.04[bg];[0:v]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,format=yuv420p[v]" \
    -map "[v]" -map 0:a -c:v libx264 -preset fast -crf 22 -c:a aac -b:a 160k -ar 48000 out/${id}_wide.mp4
  echo "file '$PWD/out/${id}_wide.mp4'" >> "$list"
done
ffmpeg -y -v error -f concat -safe 0 -i "$list" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart videos/songs_compilation_2.mp4
rm "$list" out/song*_wide.mp4
ls -la videos/song*

#!/bin/bash
# Re-encode a finished video so it fits under GitHub's 100 MB limit (target ~90 MB), two-pass, tuned for cartoons.
# Usage: scripts/shrink_video.sh videos/s01e01.mp4
set -e
IN=$1; TARGET_MB=${2:-90}
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
VK=$(python3 -c "print(int($TARGET_MB*8*1024*1024/$DUR/1000 - 128))")
TMP=$(mktemp -d)
ffmpeg -y -v error -i "$IN" -c:v libx264 -preset slow -tune animation -b:v ${VK}k -pass 1 -passlogfile $TMP/p -an -f mp4 /dev/null
ffmpeg -y -v error -i "$IN" -c:v libx264 -preset slow -tune animation -b:v ${VK}k -pass 2 -passlogfile $TMP/p \
  -c:a aac -b:a 128k -movflags +faststart "${IN%.mp4}.small.mp4"
mv "${IN%.mp4}.small.mp4" "$IN"; rm -rf $TMP
ls -la "$IN"

#!/usr/bin/env bash
# Narrates, renders and packages one batch of ten episodes plus its compilation and thumbnail.
#   Usage: scripts/make_batch.sh FIRST LAST COMPILATION_NUMBER     e.g. scripts/make_batch.sh 71 80 8
set -uo pipefail
cd "$(dirname "$0")/.."
FIRST=$1; LAST=$2; N=$3
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
for n in $(seq "$FIRST" "$LAST"); do
  python3 scripts/narrate.py "episodes/ep$n.json" >/dev/null 2>&1 && echo "narrated ep$n" || { echo "FAILED narrate ep$n"; exit 1; }
done
python3 scripts/gen_root.py
for n in $(seq "$FIRST" "$LAST"); do
  npx remotion render "ep$n" "out/ep$n.mp4" --browser-executable=$B --concurrency=4 --log=error >/dev/null 2>&1 && echo "rendered ep$n" || { echo "FAILED render ep$n"; exit 1; }
done
npx remotion still "thumb$N" "launch/thumb$N.png" --browser-executable=$B >/dev/null 2>&1 && echo "thumb$N done" || echo "FAILED thumb$N"
bash scripts/package.sh "$FIRST" "$LAST" "compilation_$N" >/dev/null && echo "packaged compilation_$N"
python3 scripts/remix_audio.py $(for n in $(seq "$FIRST" "$LAST"); do printf "ep%02d " $n; done) "compilation_$N" >/dev/null && echo "added music"
rm -f out/ep*_wide.mp4
echo "BATCH DONE $FIRST-$LAST"

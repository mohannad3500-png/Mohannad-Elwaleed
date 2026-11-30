#!/usr/bin/env bash
# Re-renders episodes and compilations with the upgraded look and sound (cold-open hook, camera, transitions, title and end cards,
# new music themes and sound effects), one batch of ten at a time, committing and pushing after each batch.
#   Usage: scripts/rerender_all.sh FIRST_BATCH LAST_BATCH      e.g. scripts/rerender_all.sh 1 28
set -uo pipefail
cd "$(dirname "$0")/.."
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
START=$1; END=$2
for c in $(seq "$START" "$END"); do
  FIRST=$(( (c - 1) * 10 + 1 )); LAST=$(( c * 10 ))
  for n in $(seq "$FIRST" "$LAST"); do
    id=$(printf "ep%02d" "$n")
    # re-voice an episode whose script changed (cold-open hook, wording fixes)
    if [ "episodes/$id.json" -nt "src/episodes/$id.timing.json" ]; then
      python3 scripts/narrate.py "episodes/$id.json" >/dev/null 2>&1 && echo "narrated $id" || { echo "STOPPED narrating $id"; exit 1; }
    fi
    npx remotion render "$id" "out/$id.mp4" --browser-executable=$B --concurrency=4 --log=error >/dev/null 2>&1 \
      && echo "rendered $id" || { echo "STOPPED at $id"; exit 1; }
  done
  bash scripts/package.sh "$FIRST" "$LAST" "compilation_$c" >/dev/null || { echo "STOPPED packaging $c"; exit 1; }
  ids=$(for n in $(seq "$FIRST" "$LAST"); do printf "ep%02d " "$n"; done)
  for i in $ids; do rm -f "out/mix/$i.wav"; done
  rm -f "out/mix/compilation_$c.wav" "out/mix/compilation_$c.txt"
  python3 scripts/remix_audio.py $ids "compilation_$c" >/dev/null || { echo "STOPPED mixing $c"; exit 1; }
  rm -f out/ep*_wide.mp4
  git add -A videos src launch public scripts episodes >/dev/null 2>&1
  git commit -qm "Upgraded look and sound: episodes $FIRST-$LAST and compilation $c (with hooks)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Czg1mMsGubSHQvPBwFSLzz" >/dev/null 2>&1
  for k in 1 2 3 4; do git push -q -u origin claude/relaxed-einstein-h9jl11 >/dev/null 2>&1 && break; sleep $((k * 10)); done
  echo "UPGRADED $FIRST-$LAST"
done
echo "ALL UPGRADED"

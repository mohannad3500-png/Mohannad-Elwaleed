#!/bin/bash
# Commit and push a finished series episode (video, voice, music, timing, draft text).
set -e
cd "$(dirname "$0")/.."
ID=$1
[ -f videos/$ID.mp4 ] && [ $(stat -c %s videos/$ID.mp4) -lt 100000000 ] || { echo "video missing or too big"; exit 1; }
python3 scripts/new_drafts.py >/dev/null
git add videos/$ID.mp4 public/$ID src/series/$ID.timing.json src/series/index.ts series/$ID.json launch/new_drafts.json
git commit -qm "Series episode $ID rendered: $(python3 -c "import json;print(json.load(open('series/$ID.json'))['title'])")

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Czg1mMsGubSHQvPBwFSLzz"
for i in 1 2 3 4; do git push -q origin claude/relaxed-einstein-h9jl11 2>&1 | grep -iv "warning\|lfs" && sleep $((i*5)) || break; done
echo "committed $ID"

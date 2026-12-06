#!/bin/bash
# Whole pipeline for one series episode, safe to re-run after a restart (each finished step is skipped).
# Usage: scripts/make_series.sh s01e02
set -e
cd "$(dirname "$0")/.."
ID=$1
python3 scripts/series_build.py series/$ID.txt
[ -f src/series/$ID.timing.json ] && [ src/series/$ID.timing.json -nt series/$ID.json ] || python3 scripts/voice_series.py series/$ID.json
grep -q "\"$ID\"\|$ID.json" src/series/index.ts || python3 - <<PY
from pathlib import Path
p = Path("src/series/index.ts"); s = p.read_text()
s = s.replace("\n// Add each", f'\nimport $ID from "../../series/$ID.json";\nimport ${ID}Timing from "./$ID.timing.json";\n\n// Add each', 1)
s = s.replace("];", f"  {{ script: $ID as unknown as SeriesScript, timing: ${ID}Timing as unknown as SeriesTiming }},\n];", 1)
p.write_text(s)
PY
[ -f public/$ID/mix.wav ] && [ public/$ID/mix.wav -nt src/series/$ID.timing.json ] || python3 scripts/mix_series.py $ID
if [ ! -f videos/$ID.mp4 ]; then
  bash scripts/render_series.sh $ID
  bash scripts/shrink_video.sh videos/$ID.mp4
  rm -rf out/$ID
fi
echo "DONE $ID"

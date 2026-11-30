#!/usr/bin/env bash
# Renders batches START..END (10 episodes + compilation each), committing and pushing each one.
# Waits for each batch's script (episodes/epNNN.json) to exist, so scripts can be written while rendering runs.
cd "$(dirname "$0")/.."
START=${START:-21}; END=${END:-30}
commit_push() {
  cd ..
  git add -A kids-cartoon && git commit -q -m "Add Poko & Tiki episodes $1-$2 and compilation $3

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Czg1mMsGubSHQvPBwFSLzz"
  for i in 1 2 3 4; do git push -q -u origin claude/relaxed-einstein-h9jl11 && break; sleep $((i * 10)); done
  cd kids-cartoon
  echo "PUSHED $1-$2"
}
for n in $(seq "$START" "$END"); do
  first=$(( (n - 1) * 10 + 1 )); last=$(( n * 10 ))
  while [ ! -f "episodes/ep$last.json" ]; do sleep 30; done
  bash scripts/make_batch.sh $first $last $n || { echo "STOPPED at batch $n"; exit 1; }
  python3 launch/build_kit.py >/dev/null
  commit_push $first $last $n
done
echo "ALL DONE"

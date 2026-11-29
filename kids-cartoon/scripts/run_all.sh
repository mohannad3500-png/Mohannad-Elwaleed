#!/usr/bin/env bash
# Renders batches 9-20 one after another (after batch 8 finishes), committing and pushing each one.
cd "$(dirname "$0")/.."
LOG=${LOG:-/tmp/run_all.log}
commit_push() {
  cd ..
  git add -A kids-cartoon && git commit -q -m "Add Poko & Tiki episodes $1-$2 and compilation $3

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Czg1mMsGubSHQvPBwFSLzz"
  for i in 1 2 3 4; do git push -q -u origin claude/relaxed-einstein-h9jl11 && break; sleep $((i * 10)); done
  cd kids-cartoon
  echo "PUSHED $1-$2"
}
START=${START:-9}
if [ "$START" -le 9 ]; then
  while ! grep -q "BATCH DONE" "$B08LOG"; do sleep 20; done
  python3 launch/build_kit.py >/dev/null
  commit_push 71 80 8
fi
for n in $(seq "$START" 20); do
  first=$(( (n - 1) * 10 + 1 )); last=$(( n * 10 ))
  bash scripts/make_batch.sh $first $last $n || { echo "STOPPED at batch $n"; exit 1; }
  python3 launch/build_kit.py >/dev/null
  commit_push $first $last $n
done
echo "ALL DONE"

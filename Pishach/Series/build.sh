#!/bin/bash
# Build whole parts: bash Series/build.sh 2 3 4
# Each part: hearing check, clock, voices, lips, score, mix, titles, review sheets, cover, film, checks. Logs go to PartN/Director/work.
# HEARD=1 skips the hearing check. DRY=1 stops before the full film. FAST=1 also skips the review sheets.
export PYTHONUTF8=1
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
for N in "$@"; do
 cd "$ROOT/Part$N/Director" || exit 1
 mkdir -p work/proof; PY=../../../.venv/Scripts/python.exe; S=../../Series
 step(){ local name=$1; shift; "$@" > "work/$name.log" 2>&1 || { echo "Part $N stopped at $name"; tail -5 "work/$name.log"; exit 1; }; }
 [ -n "$HEARD" ] || step hear py -3.14 ../../Part8/hear.py ..
 step timeline $PY $S/timeline.py -v
 step performance py -3.11 $S/performance.py
 step lips $PY $S/lips.py
 step score $PY $S/score.py
 step mix $PY $S/mix.py; step titles $PY $S/titles.py
 if [ -z "$FAST" ]; then
  step review node $S/render.mjs review 1
  for i in 1 2 3 4; do [ -f work/proof/page$i.jpg ] && cp work/proof/page$i.jpg work/review$i.jpg; done
 fi
 step cover node $S/render.mjs -1
 step coverart ffmpeg -v error -y -i work/cover-frame.jpg -vf "ass=work/Cover.ass:shaping=complex" -frames:v 1 -q:v 2 Cover.jpg
 [ -n "$DRY" ] && { echo "Part $N ready to film"; continue; }
 step full node $S/render.mjs full
 step picture $PY $S/finish.py picture
 step finish $PY $S/finish.py
 step verify $PY $S/verify.py
 echo "Part $N built"
done

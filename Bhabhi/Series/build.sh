#!/bin/bash
# Build whole parts once their voice takes exist: bash build.sh 3 4 5
# Each part: hearing check, clock, voices, lips, score, mix, titles, review sheets, cover, film, checks. Logs go to PartN/work.
export PYTHONUTF8=1
cd "$(dirname "$0")"; ROOT=$PWD
for N in "$@"; do
 cd "$ROOT/../Part$N" || exit 1
 PY=../../.venv/Scripts/python.exe
 until $PY ../Series/timeline.py > work/timeline.log 2>&1; do sleep 20; done
 step(){ local name=$1; shift; "$@" > "work/$name.log" 2>&1 || { echo "Part $N stopped at $name"; tail -5 "work/$name.log"; exit 1; }; }
 [ -n "$HEARD" ] || step hear py -3.14 ../../Pishach/Part8/hear.py .
 step performance py -3.11 ../Series/performance.py
 for s in lips score mix titles; do step $s $PY ../Series/$s.py; done
 step review node ../Series/render.mjs review 1
 cp work/proof/page1.jpg work/review1.jpg; cp work/proof/page2.jpg work/review2.jpg; cp work/proof/page3.jpg work/review3.jpg
 step cover node ../Series/render.mjs -1
 step coverart ffmpeg -v error -y -i work/cover-frame.jpg -vf "ass=work/Cover.ass:shaping=complex" -frames:v 1 -q:v 2 Cover.jpg
 [ -n "$DRY" ] && continue
 step full node ../Series/render.mjs full
 step picture $PY ../Series/finish.py picture
 step finish $PY ../Series/finish.py
 step verify $PY ../Series/verify.py
 echo "Part $N built"
done

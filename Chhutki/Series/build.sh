#!/bin/bash
# Build a part from its script: bash Chhutki/Series/build.sh 2 3. SOUND=1 renews only the sound on the finished picture.
export PYTHONUTF8=1
cd "$(dirname "$0")/.." || exit 1; PY=../../.venv/Scripts/python.exe; S=../Series
for N in "$@"; do
 step(){ local name=$1; shift; "$@" > "Part$N/work/$name.log" 2>&1 || { echo "Part $N stopped at $name"; tail -5 "Part$N/work/$name.log"; exit 1; }; }
 inside(){ (cd "Part$N" && $PY "$S/$@"); }
 [ -n "$SOUND" ] || { step speak py -3.14 Series/speak.py "$N"; step timeline inside timeline.py; }
 step score inside score.py; step mix inside mix.py; step titles inside titles.py
 [ -n "$SOUND" ] || step full node Series/render.mjs "$N" full
 step finish inside finish.py; step verify inside verify.py; echo "Part $N built"
done

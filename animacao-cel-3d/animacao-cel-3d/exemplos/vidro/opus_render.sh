#!/bin/bash
# Surrender from an example group in parallel pieces (4 processes).
# use (from inside blender/): bash opus_render.sh <group> <pct> [render
# BLENDER = executable path (default: macOS); CASES = how many Blenders at the same time (default 4)
K="$(cd "$(dirname "$0")" && pwd)"
BL=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
G=$1; PCT=$2; MODO=${3:-render}; FX=${4:-0:360}
export CONTRALUZ=${CONTRALUZ:-1}
cd $K
mkdir -p render_tripo/opus/$G/logs
A=${FX%:*}; B=${FX#*:}; P=$(( (B - A + 3) / 4 ))
for i in 0 1 2 3; do
  a=$(( A + i * P )); b=$(( a + P )); [ $b -gt $B ] && b=$B
  [ $a -ge $b ] && continue
  $BL --factory-startup -b -P opus_filme.py -- $G $MODO $a:$b $PCT > render_tripo/opus/$G/logs/${MODO}_$a.log 2>&1 &
done
wait
grep -h -E "Error|Traceback" render_tripo/opus/$G/logs/${MODO}_*.log | grep -v strokes | head -5
echo "[render] $G $MODO ready: $(ls render_tripo/opus/$G/q*.png 2>/dev/null | wc -l) frames"

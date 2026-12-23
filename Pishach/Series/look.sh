#!/bin/bash
# Larger stills at chosen seconds: bash Series/look.sh 4 26.9 38.6 ... writes work/proof/big.jpg
cd "$(dirname "$0")/../Part$1/Director" || exit 1; shift; rm -f work/proof/f*.jpg
node ../../Series/render.mjs "$@" | tail -1
C=$(( $# < 8 ? $# : 8 )); ffmpeg -v error -y -i work/proof/f%d.jpg -vf "scale=300:-2,tile=${C}x$(( ($# + 7) / 8 )):padding=3" -frames:v 1 -q:v 3 work/proof/big.jpg

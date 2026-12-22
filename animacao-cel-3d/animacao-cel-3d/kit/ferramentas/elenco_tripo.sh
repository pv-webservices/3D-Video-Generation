#!/bin/bash
# Cast 3 step (after pose A and Tripo H3.1): lowers the GLB, reduces to 60 thousand faces, turns forward and
# does the previous front toon, 3/4 and profile.
# use: bash elenco_tripo.sh <name> <url_do_glb> (name with history prefix, e.g.: picole_frank)
set -e
B="${DESENHO_BLENDER:-$(cd "$(dirname "$0")/../blender" && pwd)}"
BL=/Applications/Blender.app/Contents/MacOS/Blender
N=$1; URL=$2
cd $B
curl -s -o tripo_recebidos/${N}_h31.glb "$URL"
$BL --factory-startup -b -P reduzir_glb.py -- tripo_recebidos/${N}_h31.glb tripo_recebidos/${N}_leve.glb 60000 -90 > /dev/null 2>&1
$BL --factory-startup -b -P tripo_toon.py -- tripo_recebidos/${N}_leve.glb render_tripo/${N} 80000 frente,tres_quartos,perfil > /dev/null 2>&1
ls -la tripo_recebidos/${N}_leve.glb render_tripo/${N}/ | tail -5

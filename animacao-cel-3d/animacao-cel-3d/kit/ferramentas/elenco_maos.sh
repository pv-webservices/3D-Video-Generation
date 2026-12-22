#!/bin/bash
# Cast 4 step (after automatic rig Higgsfield, "3d_rigging"): lowers the rigid GLB, makes views of
# hands and marks the knuckles of the fingers alone (marcar_maos.py). LOOK base_anim/<name>_maos_conferir.png later.
# use: bash elenco_maos.sh <name> <url_do_rig> [leave]
set -e
B="${DESENHO_BLENDER:-$(cd "$(dirname "$0")/../blender" && pwd)}"
F="$(cd "$(dirname "$0")" && pwd)"
BL=/Applications/Blender.app/Contents/MacOS/Blender
N=$1; URL=$2; SAIA=$3
cd $B
curl -s -o tripo_recebidos/${N}_rig.glb "$URL"
$BL --factory-startup -b -P rig_base.py -- folha tripo_recebidos/${N}_rig.glb base_anim ${N} > /dev/null 2>&1
python3 $F/marcar_maos.py ${N} $SAIA 2>&1 | grep -v Warning | grep -v "proj =\|larga_\|ang_ante"

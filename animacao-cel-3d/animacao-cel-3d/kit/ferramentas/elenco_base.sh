#!/bin/bash
# Cast 5 to 7 steps: own rig (hands with 5 fingers on the marked joints), approved design designed on texture,
# weights by volume + spinning bones, amplitude test. Wheel inside blender/.
# use: bash elenco_base.sh <name> <apose.png>
#   weight config (optional) in base_anim/volume/<name>.json: {"cirurgia": false} = old weights + spin (default)
#   good); long skirt: {"leave": {"barra": 0.07, "perfil": "quadratico"}}; jacket/brake: {"coat": {"barra": 0.26, ...}}
set -e
B="${DESENHO_BLENDER:-$(cd "$(dirname "$0")/../blender" && pwd)}"
BL=/Applications/Blender.app/Contents/MacOS/Blender
N=$1; AP=$2
cd $B
echo "== $N: rig"
$BL --factory-startup -b -P rig_base.py -- tripo_recebidos/${N}_rig.glb base_anim/${N}.blend base_anim/${N}_maos.json render_tripo/conferir_maos_${N} 2>&1 | grep -E "Error|Traceback|\[rig\]" | grep -v strokes || true
echo "== $N: project artwork onto texture"
$BL --factory-startup -b -P projetar_desenho.py -- vistas ${N} 2>&1 | grep "\[desenho\]" || true
python3 parear_desenho.py ${N} "$AP" 2>&1 | grep -v "Warning\|d = c2" | tail -3
$BL --factory-startup -b -P projetar_desenho.py -- assar ${N} 2>&1 | grep -E "\[desenho\]|Error|Traceback" || true
echo "== $N: weights"
[ -f base_anim/volume/${N}.json ] || echo '{"cirurgia": false}' > base_anim/volume/${N}.json
SUAVE=0 $BL --factory-startup -b -P repesar_volume.py -- exportar ${N} 2>&1 | grep -E "\[volume\]|Error|Traceback" || true
python3 pesos_volume.py base_anim/volume/${N}_ossos.npz base_anim/volume/${N}_pesos.npz base_anim/volume/${N}.json 2>&1 | tail -2
SUAVE=0 $BL --factory-startup -b -P repesar_volume.py -- importar ${N} 2>&1 | grep -E "\[volume\]|Error|Traceback" || true
echo "== $N: range of motion"
$BL --factory-startup -b -P teste_amplitude.py -- base_anim/${N}.blend render_tripo/amplitude_${N} 2>&1 | grep -E "Error|Traceback" | grep -v strokes || true
python3 folha_amplitude.py render_tripo/amplitude_${N} > /dev/null 2>&1 || true
echo "== $N ready"

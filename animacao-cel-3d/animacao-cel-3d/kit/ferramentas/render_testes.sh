#!/bin/bash
# 10 s tests: full (with review) conference of the three groups, render the 100% in pieces, masks of the
# blur (Workbench) and assembly (legend, blur, shine, grain, whip, sound).
S="${SCRATCH:-$(mktemp -d)}"
mkdir -p $S/logs
BL=/Applications/Blender.app/Contents/MacOS/Blender
export CONTRALUZ=1          # peach stripe along the lit character edge (guide E4)
cd "${DESENHO_BLENDER:-$(dirname "$0")/../blender}"
for g in picole_noite picole_manha micro; do
  $BL --factory-startup -b -P testes_filme.py -- $g preparar 100 > $S/logs/tfull_prep_$g.log 2>&1 &
done
wait
echo "prepared $(date +%H:%M)"
for r in "picole_noite 0:50" "picole_noite 50:100" "picole_noite 100:150" "picole_manha 0:45" "picole_manha 45:90" "micro 0:60" "micro 60:120" "micro 120:180" "micro 180:240"; do
  set -- $r
  $BL --factory-startup -b -P testes_filme.py -- $1 render $2 100 > $S/logs/tfull_render_${1}_${2/:/_}.log 2>&1 &
done
wait
echo "rendered $(date +%H:%M)"
for g in picole_noite picole_manha micro; do
  rm -rf render_tripo/testes/$g/mascara render_tripo/testes/$g/luz
  $BL --factory-startup -b -P testes_filme.py -- $g mascara 0:240 100 > $S/logs/tfull_mascara_$g.log 2>&1 &
  $BL --factory-startup -b -P testes_filme.py -- $g luz 0:240 100 > $S/logs/tfull_luz_$g.log 2>&1 &
done
wait
for g in picole_noite picole_manha micro; do echo "$g: $(ls render_tripo/testes/$g/q*.png | wc -l) frames, $(ls render_tripo/testes/$g/mascara/m*.png 2>/dev/null | wc -l) masks, $(ls render_tripo/testes/$g/luz/l*.png 2>/dev/null | wc -l) light passes"; done
python3 testes_montar.py 2>&1 | grep -v Warning
echo "END $(date +%H:%M)"

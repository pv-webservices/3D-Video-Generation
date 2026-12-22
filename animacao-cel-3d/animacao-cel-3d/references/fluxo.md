# The flow, command by command

All commands run from inside the project folder created by `novo_projeto.py`. `blender` is the Blender executable (in macOS: `/Applications/Blender.app/Contents/MacOS/Blender`; set `BLENDER` if not in PATH).

## 0. Project
```bash
python3 <SKILL_DIR>/scripts/novo_projeto.py ~/meu-curta          # --exemplo vidro brings the short ready
cd ~/meu-curta
```

## 1. History and plan (references/historia-e-plano.md)
- Premise, beats in order, fact checking (if true), narration and caption, shot plan.
- `cp blender/opus_linha.py blender/<filme>_linha.py` (of example; or the old template `testes_linha.py`) and write groups, takes, subtitles and sounds.

## 2. Characters (references/personagem.md)
```bash
# cast sheet and pose A: manage with the prompts of prompts/01_elenco.md and prompts/02_pose_A.md
python3 ferramentas/recortar_elenco.py elenco/folha.png elenco/ nome1 nome2
# 3D image (external service) → GLB; reduce and rotate
bash ferramentas/elenco_tripo.sh nome1 <url_ou_caminho_do_glb>
# automatic rig (external service) → GLB with rig; hands
bash ferramentas/elenco_maos.sh nome1 <url_do_rig>
# own rig, design designed in texture, weights, width
bash ferramentas/elenco_base.sh nome1 elenco/apose_nome1.png
# texture high (and the back of the head, if dark)
python3 ferramentas/chapar_textura.py nome1 --pele "#e98b96"
```
Register `blender/elenco.json`: `{"nome1": ["base_anim/nome1.blend", 1.72]}`.

## 3. Face (references/rosto.md)
```bash
cd blender
blender --factory-startup -b -P rosto_base.py -- nome1
# Mark eyes, eyebrows, mouth and skin on rosto_expressoes.MARKS["name1"]
python3 rosto_expressoes.py nome1      # Look rosto/nome1_conferir.png
```

## 4. Scenario and scene (references/cena-no-blender.md and molde-do-filme.md)
```bash
cp opus_cenario.py <filme>_cenario.py   # glass example (--exemplo vidro)
cp opus_objetos.py <filme>_objetos.py
cp opus_filme.py <filme>_filme.py       # Change the cast, the groups, the scripts and the cameras
SEM_REVISAO=1 blender --factory-startup -b -P <filme>_filme.py -- g01 preparar 40 > ../logs_g01.txt 2>&1
```

## 5-7. Hands, actuation, camera (references/maos-e-objetos.md, atuacao-e-olhar.md, camera-e-luz.md)
```bash
PONTOS="maos,cabecas,cotovelos,<objeto>" PONTOS_TRECHO="0,<N>" \
  blender --factory-startup -b -P <filme>_filme.py -- g01 preparar 50 > ../prep_g01.txt 2>&1
grep "\[medir\]\|AVISO\|\[revisao\]\|Traceback" ../prep_g01.txt
python3 ../ferramentas/rosto_ang.py render_tripo/opus/g01 <ator>
python3 ../ferramentas/conferir_camera.py render_tripo/opus/g01 "<ator>:cabeca:dentro:0.10:0-<N>" \
  "<ator>:mao.D:dentro:0.08:0-<N>"
SAIDA_RENDER=/tmp/teste blender --factory-startup -b -P <filme>_filme.py -- g01 render 40,80,120 50
```
(The glass template output folder is `render_tripo/opus/<grupo>`; change `SAIDA` in your `<filme>_filme.py` if you want another.)

## 8. Render and revision (references/revisao.md and agents/)
```bash
rm -f render_tripo/opus/g01/q[0-9]*.png
blender --factory-startup -b -P <filme>_filme.py -- g01 render 0:<N> 50
```
Blind reading sheets (1 frame each 6, no caption, 540 px), blind reviewer and reading in parallel, style reviewer, new rules in `regras/catalogo.md`, correction, again.

## 9. Assembly (references/montagem-e-som.md)
```bash
ffmpeg -y -framerate 24 -start_number 0 -i render_tripo/opus/g01/q%03d.png -c:v libx264 -pix_fmt yuv420p \
  previas/g01_v1.mp4
cp opus_montar.py <filme>_montar.py     # caption, blur, beams, effects, sound, final video
```

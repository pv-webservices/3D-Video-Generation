# Kit: code for 3D cel animation

Everything runs on Blender by script from inside the project's `blender/` folder:

```bash
blender --factory-startup -b -P <script>.py -- <argumentos>
```

`--factory-startup` opens Blender without extensions (faster and without surprises). Blender only releases what it prints when it finishes: send the output to a log file and read later. Useful variables:

| Variable | What's it for? |
|---|---|
| `BLENDER` | Blender executable path (`novo_projeto.py` search alone) |
| `DESENHO_BLENDER` | the project's `blender/` folder for tools to find characters |
| `DESENHO_REFERENCIA` | the folder with the frames of YOUR style reference (for `medir_estilo.py` and `lado_a_lado.py`) |
| `DESENHO_FONTES` | system source folder (default: macOS; in Windows `C:\Windows\Fonts\`) |
| `SEM_REVISAO=1` | fast preparation without long conference (only to test camera and staging) |
| `PONTOS="obj1,maos,cabecas,cotovelos"` + `PONTOS_TRECHO="a,b"` | record in the preparation the real points (hands, face, objects) to measure without rendering |
| `SAIDA_RENDER=<pasta>` | renders in another folder (test) without touching the frames of the movie |

## Character: from pose A to animable character
| Module | What do you do? |
|---|---|
| `reduzir_glb.py` | reduces the GLB of 3D service and rotates head-on |
| `tripo_toon.py` | Toon material: color of texture x (white in light, cold shadow in shadow), without brightness |
| `rig_base.py`, `retarget_hy.py` | own rig: automatic rig body + 5 hands fingers on the joints marked |
| `projetar_desenho.py`, `parear_desenho.py` | designs the approved texture design (3D looks like sheet; prints IoU) |
| `repesar_volume.py`, `pesos_volume.py` | weights by volume (arm does not pull trunk), spinning bones, coat and loose skirt |
| `teste_amplitude.py`, `folha_amplitude.py` | the poses at the limit and the mesh tear measure (`elenco_base.sh` calls both) |
| `textura_chapada.py` | uses the stoned texture (`base_anim/desenho/<nome>_chapada.png`) when it exists |
| `mao_nova.py` | exchange the hand of 3D for a drawing hand attached to the bones (large fingers, palm in sections) |
| `rosto_mapa.py`, `rosto_base.py`, `rosto_expressoes.py`, `rosto_camadas.py`, `rosto.py` | the 2D face on the 3D head: the front projection (UV "face"), the layers (eyes, pupils, eyelids, eyebrows, mouths) and the control by frame |
| `rosto_ajustes.py` | adjustments that were born from revisions: faces of the underside of the mustache with the projection of the face, smooth glabella in a single tone, mouth without trace |
| `personagem.py` | `PG.Personagem(cena, col, "nome")`; characters come from `elenco.json` (`{"nome": ["base_anim/nome.blend", altura_m]}`) |
| `cena_base.py` | `Ator` (loads the .blend), ink (trace), camera |
| `pelo_selecionar.py`, `pelo_branco.py`, `marcar_sem_traco.py` | choose the hair by drawing; untraced faces on the inside (shave, hair) — each new character wins its entry in `marcar_sem_traco.REGRAS` |

## Movement, hands and objects
| Module | What do you do? |
|---|---|
| `movimento.py` | `MV.Cena(n)`, `cena.ator(p, xy, rumo)`; in actor: `chave(q, pose, dur, antecipa, mola, atraso)`, `andar_ate`, `virar`, `olhar(q, alvo, cruza, peito, tronco)`, `falar`, `camada(q, fn, ate)`, `sem_piscar`, `sem_vida`; `preparar`, `aplicar(quadros, q)` |
| `poses_prontas.py` | poses with range (`"alcance": {"E": {"local": [x, y, z], "normal_local": [...]}}`: +X is the left of the character, −Y ahead, Z the height of the ground); `resolver` makes the IK |
| `pose_quadro.py` | applies the pose on the skeleton; `PEGADAS` by name (relaxed, open, support, pinca, cylinder, handle, flame, point); `palma_mundo(arm, lado)` |
| `pegada.py` | hands pressed on a table (`chapar`, which seeks slope and distance), `com_mao`, `registrar_ponto`, `palmas_local`, `congelar_mao`, `medir_pose`, `registrar_duas_pincas` |
| `molas.py`, `acoes.py`, `plano_movimento_base.py` | springs (hair balance/clothing), short actions ready, foot lock |
| `mola_exata.py` | (1.1) Spring dampened by the exact formula (even result in any fps), `acompanhamento` (scratches and passes-and-sits only when the joint accelerates) and the `inercia` chemical; `python3 mola_exata.py` runs the autotest. `movimento.py` uses both on the "accompaniment" and "no jump" passes (`MV.ACOMPANHAMENTO`, `MV.SEM_PULO`, `MV.TRANSICAO`) |
| `medir_suavidade.py` | (1.1) smoothness rule without Blender: jumps, locks, shakes and bumps by joint of a `quadros.json`; with two files, compare before and after |
| `objeto_glb.py` | (1.1) scene object outside Blender (`.glb` of the Sculta) in the style of the house: stoned with hard edge or glass, father at the base (`references/objetos-com-sculta.md`) |
| `conferir_quadro.py`, `refinador.py`, `medir_pele.py` | cross another / the body itself, contact; collision correction |
| `objetos_testes.py`, `objetos_levi.py` | ready-made scene objects (cup, popsicle, bag, paper, coins, roll of fabric...) and `texto` (signboards) |

## Camera, scenery and light
| Module | What do you do? |
|---|---|
| `camera_viva.py` | `CV.trilha(cams, a, b, [pos0, pos1], [olha0, olha1], lente, lente_fim)` and `CV.balanco` (never-dead camera) |
| `camera_plano.py` | `CP.Plano(...).tomada(...)`: heads cut, axle, size |
| `plano_policial.py`, `kit_blender.py` | `mat_chapado(nome, sombra, luz)` (two shades by light), `caixa`, `plano`, `cilindro`, `tinta_por_colecao` (trace by collection) |
| `cenario_testes.py` | background template (varanda, laboratory) already in palette: a hard edge sun, sky, lit glass |
| `cenario_alfaiataria.py` | example of a room with window, door and sun entering only through the spans |

## The whole scene, the check and the assembly
| Module | What do you do? |
|---|---|
| `opus_linha.py` (example) | **timeline frame**: groups (scenes), taken, subtitles, sounds, whip, blur, beams |
| `opus_filme.py` (example) | ** Engine module**: `preparar` (movement + camera + conference + measurements), `render a:b`, `mascara`, `luz` |
| `testes_linha.py`, `testes_filme.py` | the old template, simpler (10 s tests); the `opus_filme.py` imports parts from it |
| `revisar_animacao.py`, `folhas_revisao.py`, `folha_cega_filme.py` | automated check (`revisao.json`, sheets per shot, worst frames) and blind reading sheets |
| `testes_montar.py`, `opus_montar.py` (example) | assembly: blur by mask, brightness, grain, beams, yellow caption with hard shadow, synthesized sound (`som.py`) |
| `levi_linha.py`, `levi_montar.py`, `matarazzo_bl.py`, `levi_piloto_*` | examples of a full film (dependence of molds; read as an example) |

## Tools (`ferramentas/`)
| Tool | What do you do? |
|---|---|
| `projetar.py` | where a point of the world falls on the frame 9:16 (board, caption track) |
| `conferir_camera.py` | it checks by the projection, before rendering, if each set of points is inside/out/above |
| `buscar_camera.py` | Find the camera that fulfills the margins |
| `rosto_ang.py` | face against lens, frame by frame: "looking at the lens" and "> 20° below the line" (without actor name, uses first `pontos.json`) |
| `medir_estilo.py`, `lado_a_lado.py` | color numbers, light and dash against YOUR reference; our x reference sheet |
| `chapar_textura.py`, `mascara_uv.py` | stoned texture (skin smooth, flushing) and correction of a region (dark nut) |
| `marcar_maos.py`, `recortar_elenco.py`, `elenco_*.sh` | Finger joints, cast sheet clippings, batch cast |
| `bancada_maos.py` | the hand of a character in each grip ready, front and side, with dash (check before scene) |
| `folha_cega.py` | blind reading sheets: 1 frame each N, 540 px, without legend, numbered, in two sheets |
| `previa_cenario.py`, `render_cena.sh`, `render_testes.sh` | pre-scene; render in parallel pieces with masks and mounting |

## The commands of a scene
```bash
cd <projeto>/blender
# fast camera test and staging (without long conference)
SEM_REVISAO=1 blender --factory-startup -b -P meu_filme.py -- <grupo> preparar 40
# real preparation, with the points to measure
PONTOS="maos,cabecas,cotovelos" PONTOS_TRECHO="0,<N>" blender --factory-startup -b -P meu_filme.py -- <grupo> preparar 50
# measure before looking
python3 ../ferramentas/rosto_ang.py render_tripo/opus/<grupo> <ator>
python3 ../ferramentas/conferir_camera.py render_tripo/opus/<grupo> "<ator>:mao.D:dentro:0.08:a-b"
# render 50% (previous) and only a few frames in a test
blender --factory-startup -b -P meu_filme.py -- <grupo> render 0:<N> 50
SAIDA_RENDER=/tmp/teste blender --factory-startup -b -P meu_filme.py -- <grupo> render 120,150,180 50
```
`meu_filme.py` is born from a copy of the `opus_filme.py` example (see `references/molde-do-filme.md`).

## Known limits
- The caption and sign fonts come from the system (`DESENHO_FONTES`).
- The Freestyle is proportional to the percentage of the render: always check out on the final scale.
- The templates came from a real project and still quote his characters; exchange their names for yours in `elenco.json` and the script.

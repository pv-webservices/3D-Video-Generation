---
name: animacao-cel-3d
description: "Create, improve or review vertical 3D cel animation. Use the project's Sculta and Three.js workflow for new shorts, Caramelo, reference matching, character acting, camera work, water, lighting, captions and video checks. Also covers the original Farol, Suez and Vidro examples."
---

# Code-driven 3D cel animation

Choose the workflow for the requested deliverable. SKILL_DIR is the directory containing this file. Generate projects outside the skill installation.

## Start here in 3D-Video-Generation

**Female character voices.** Give every female character a distinct female performance in the spoken language and keep her voice consistent across episodes. For Hindi, use the local voices in `voice/README.md`. Amma uses `hf_beta` and the default for another female role is `hf_alpha`. Split direct quotes from narration, preserve the narrator and male cast, and listen to each change of speaker in the mix. Pitching up the narrator does not count as casting a female voice.

**Required watermark for every video.** Burn the exact handle `@the.horror.storiesss` into every video delivered from this project, from the first frame through the last. This includes previews, episodes, recaps, alternate cuts, revised exports and both captioned and clean editions. “Clean” means caption-free and still carries the watermark. Verify the handle in each encoded file before delivery.

For new shorts, revisions and reviews in this project, read [the Sculta and Three.js workflow](references/three-js-animation.md) first. Use the project's local Sculta checkout, Three.js and FFmpeg without Blender. The commands, installation steps and kit-specific review scripts below belong to the upstream examples. Use them only when that workflow is requested.

- Reuse the six-video comparison and the improved Caramelo renderer from the first pilot. Start with expressive acting, anchored contacts, motivated camera moves, cast shadows, fine contours, selective focus and restrained water effects. Adapt the timing and setting to the story.
- Check the affected action against the saved examples. Revisit original clips for new references, a changed target, a specific unresolved question or an explicit comparison request.
- For a Caramelo preview, run `node .agents/skills/animacao-cel-3d/scripts/preview-three.mjs 382 592` from the project root. The end frame is exclusive. For the editor use `npm.cmd start`.
- **Keep this skill current.** After verifying a reusable improvement, update the shared guide in the same task. Record the symptom, fix, code location and how to check it. Update the local Sculta skill for changes to the modeling workflow. Keep story-specific notes in `regras/catalogo.md`. Revise existing guidance if it has changed.

## Original examples and supporting references

- **New story or visual reference.** Consult [directing short films](references/direcao-de-curtas.md). Plan the action in the first second, the visible evidence for every sentence, and the reveal of scale. Check the entire scene against the original source. Use `scripts/decupagem.py` to measure local footage and align poses.
- **Caramelo, bodies, gestures, water and rescue.** See the [animation lab](references/laboratorio.md) and `scripts/laboratorio.py`. Code can generate the entire Farol library and horse without image services. Refine the cast and joints outside the scene. Check three grayscale views, contacts and one critical sequence before batch production.
- **Sculta.** Distinguish rigid prop modeling, V4 optimization and a Sculta-only film. The lab explains all three and the limits of the Suez relief technique. For Sculta alone, skip the Blender steps.
- **Vidro and layered faces.** Use the classic kit below with the reference for each phase. Duration and rhythm are starting points. If the action needs a 1.2-second insert or a longer push-in, let changes in information and speech determine the timing.

## Classic Vidro kit

| Location | Use |
|---|---|
| `references/fluxo.md` | Commands in order for character, face, scene, rendering and editing |
| `references/molde-do-filme.md` | How to write the timeline, engine, set, prop and assembly files using the glass example |
| `references/historia-e-plano.md` | Chronology, narrator or captions, portrait shot list and pilot |
| `references/personagem.md` | Cast sheet, A-pose, image-to-3D, rigging, hands, flat textures and skin |
| `references/rosto.md` | 2D facial layers, expressions, smiles under beards and screen-pixel measurements |
| `references/atuacao-e-olhar.md` | Acting beats, gaze, thought, decisions, laughter, smooth curves, exact springs and removal of pops |
| `references/maos-e-objetos.md` | Named grips, bone attachments, tables, paper, handled tools and level strikes |
| `references/objetos-com-sculta.md` | Text-defined props and style integration with `objeto_glb.py` |
| `references/camera-e-luz.md` | Projected framing, edges, 180° axis, inserts, light, shadow, focus and outlines |
| `references/cena-no-blender.md` | Preparation, measurement, rendering and process pitfalls |
| `references/revisao.md` | Four review gates, blind A/B comparisons and stopping criteria |
| `references/montagem-e-som.md` | Captions, blur, whip pans, beams, grain, synthesized sound and loudness |
| `references/regras-indice.md` | Rules 462–550 from the glass example and version 1.1, indexed by file |
| `agents/` | Reviewer prompts for new conversations or subagents. Use `revisor-animacao`, `leitor-cego`, `juiz-de-estilo` or `leitor-ab`. |
| `kit/` | 61 modules under `blender/`, measurement, camera and cast tools in `ferramentas/`, plus `prompts/` and `som/` |
| `scripts/novo_projeto.py` | Create a project and copy the kit. Include samples with `--exemplo vidro,objetos_sculta`. |
| `exemplos/vidro/` | Full glass short, engine, shots, set, objects, assembly, two finished characters in `dados/` and A/B notes |
| `exemplos/objetos_sculta/` | Three glass-story props in .sculta and .glb and the comparison script `comparar_objetos.py` |

## Intended result

A 15–60 second short with 3D characters that look hand-drawn. Use flat skin colors with blush, tapering black ink, and expressive 2D eyes and mouths. A hard-edged peach light enters a blue room through a window. Keep the camera in motion, use hand and object inserts, and whip-pan between scenes. Set yellow captions in the lower third. The scripts regenerate the scene after each correction without a generative video service.

## Getting started with the original kit

```bash
python3 SKILL_DIR/scripts/novo_projeto.py ~/meu-curta --exemplo vidro,objetos_sculta
```

This creates the project, copies the kit and both sample characters, and checks Blender, Python (NumPy, Pillow, OpenCV and SciPy) and FFmpeg. Omit `--exemplo` for a blank story.

### Run the original glass example at no additional cost

Run from `~/meu-curta/blender`. The executable is `blender`, or `/Applications/Blender.app/Contents/MacOS/Blender` on macOS.

```bash
blender --factory-startup -b -P opus_previa.py -- dourada ../previas/cenario 40        # both characters on their marks
blender --factory-startup -b -P opus_filme.py -- opus_acidente preparar 40 > ../prep_acidente.log 2>&1
blender --factory-startup -b -P opus_filme.py -- opus_teste preparar 40 > ../prep_teste.log 2>&1
grep "\[medir\]\|AVISO\|Traceback" ../prep_*.log                                       # inspect the checks
bash opus_render.sh opus_acidente 40 && bash opus_render.sh opus_teste 40              # four render processes
bash opus_render.sh opus_acidente 40 mascara && bash opus_render.sh opus_teste 40 mascara   # blur masks
python3 opus_montar.py                                                                 # ../video/vidro_opus_30s.mp4
```

Preparation writes poses for every frame (`quadros.json`), camera data (`camera.json`), measurements and review results under `render_tripo/opus/<grupo>/`. The `revisao/` folder contains shot contact sheets, the worst frames and `revisao.json`. Prefix preparation with `SEM_REVISAO=1` for a quicker staging-only test.

The example reproduces the original 1.0 motion frame by frame. To compare version 1.1, prefix preparation and rendering with `ANIM_NOVA=1` and measure the difference.

```bash
cp -R render_tripo/opus antes                                                     # save version 1.0 motion
ANIM_NOVA=1 blender --factory-startup -b -P opus_filme.py -- opus_acidente preparar 40 > ../prep_nova.log 2>&1
python3 medir_suavidade.py antes/opus_acidente/quadros.json render_tripo/opus/opus_acidente/quadros.json
blender --factory-startup -b -P comparar_objetos.py -- ../previas/objetos.png      # Sculta above Blender
```

## Production workflow

Check each phase before advancing. Catch errors while corrections are inexpensive. Text costs nothing, preparation takes minutes and full-resolution rendering can take hours.

| Phase | Work and tools | Acceptance check |
|---|---|---|
| 1 | Put the story in order, check facts and assign one beat per shot. See `historia-e-plano.md`. | Every spoken or captioned sentence has a matching shot. A new reader understands it. |
| 2 | Plan 9:16 shots lasting 1.5–4 seconds, one action and at most two characters each. Use `<filme>_linha.py` with `opus_linha.py` as the template. | No combined actions or hand-to-hand transfers. |
| 3 | Cast sheet, A-pose, image-to-3D, rig, hands, flat texture. See `kit/prompts/01–04` and `ferramentas/elenco_*.sh`. | Recognizable from a distance, no tearing at full motion range, back and nape verified. |
| 4 | Layer eyes, pupils, eyelids, brows and mouths with `rosto_base.py` and `rosto_expressoes.py`. | Check at 4× and at 540 px display size. |
| 5 | Set and props with actors on marks. Use `<filme>_cenario.py`, `<filme>_objetos.py`, `objetos-com-sculta.md` and `opus_previa.py`. | Check motivated light, tool contrast and four views per Sculta prop. |
| 6 | Stage the performance, hands, gaze and camera in `<filme>_filme.py`. Refer to `opus_filme.py` and `medir_suavidade.py`. | Run `preparar` with no `AVISO`. Measure every grip and contact with `[medir]`. Check free motion for pops and jitter. |
| 7 | Render a 10–15 s pilot at 40–50% with `opus_render.sh`. Run automated checks and the three reviews in `agents/`. | No high or medium findings. Blind review reads the intended emotion. |
| 8 | Get the author's approval of the pilot and repeat the cycle scene by scene. | Apply phase 7 to every scene. |
| 9 | Assemble captions, blur, whip pans, beams, grain and sound at −16 LUFS with `<filme>_montar.py` based on `opus_montar.py`. | Watch the full preview. Keep captions clear of faces and action. |
| 10 | Render at 100% with `opus_render.sh <g> 100` and run a final blind review. | No new high-severity findings. |

See `references/fluxo.md` for commands and `references/molde-do-filme.md` for adapting the example to a new story.

## Four reviews for phases 6, 7 and 10

1. **Automated checks.** During preparation, `revisar_animacao.py` measures foot sliding, limbs intersecting bodies or scenery, hands missing props, cropped heads, camera jumps and frozen faces. It also generates contact sheets.
2. **Animation reviewer** (`agents/revisor-animacao.md`). Review sheets, worst frames and measurements, then give a verdict and a specific fix for each shot, including the function and value.
3. **Blind reader** (`agents/leitor-cego.md`). A fresh agent sees only uncaptioned sheets at 540 px. Ask what happened and how each moment felt. This determines whether the silent action reads clearly.
4. **Style judge** (`agents/juiz-de-estilo.md`). Compare each shot with the user's reference in `referencia/quadros/`, assign a score and suggest the three most effective improvements.

Run the three agents in parallel, each in a fresh conversation without seeing the code. Immediately record each finding as a numbered rule in `regras/catalogo.md`. Correct, prepare and review again, since a fix may introduce a new issue. Stop when the animation reviewer has no high or medium findings and the blind reader understands the story.

Use `agents/leitor-ab.md` to compare models or iterations. Present the sheets as A and B with the key in a separate file. Score motion, acting, faces, hands, camera, fidelity and clarity. This is how the glass example was assessed.

## Lessons from the glass short and earlier films

1. Measure before looking. Derive poses, grips, placement, contact, framing and gaze from preparation logs, `[medir]`, `PONTOS=...`, `ferramentas/conferir_camera.py` and `ferramentas/rosto_ang.py`.
2. Attach the prop to the measured hand bone on the prepared frame. Derive collision, pickup and placement points from prepared poses and aim insert cameras at them (143–145, 200–209).
3. Use one action per shot and at most two actors. Avoid passing small objects between hands.
4. Keep actions intelligible without sound. Introduce a prop before use, maintain hand contact, choose a contrasting background and name the grip (pinch, cylindrical, support or pointing).
5. Keep inserts on the same side of the preceding shot axis. A crossover made the hammer appear to switch hands in the A/B review (508).
6. Recalculate contacts after changing a camera. A wider lens can expose an off-screen support or another actor at the edge (509, 511, 516).
7. Strike with the handle level within ±5° and the wrist at the height of the head's center. Use the example's `_golpe_nivelado` optimizer because the arm solver does not control the handle angle (510).
8. From the back of the hand, close the thumb or lay it along the handle to avoid a thumbs-up silhouette. Test candidate poses in the actual shot (518, 522).
9. Raise the testing hand, hover, then rest it. Adjust in 3 mm steps until zero vertices penetrate the surface (513, 517).
10. Two consecutive eased transitions can stall an object halfway. Use a single curve between the two keys (523).
11. After revising motion, regenerate color, masks and light for every shot viewing that action (532).
12. A foreground flag can correct insert colors without altering composition or camera position (528, 531, 534).
13. Keep wrist hue within 4° and value within 3% between hand and forearm. Use a consistent skin hue across the cast (527, 537).
14. Never render into a folder under review. Preparation and frames must come from the same revision.
15. Limit each shot correction to that shot to prevent changes leaking into others (529).
16. Log every finding immediately as a numbered rule, even if the fix must wait.
17. Use quintic transitions only for 14 frames or more. Shorter gestures have greater jerk than smoothstep. `movimento.py` selects by duration (538).
18. Overshoot has two layers. The key's `_mola` reaches 65% and overshoots 5% as in 1.0. The exact spring above it increases overshoot for quick gestures and eliminates it for slow ones. The anti-pop pass handles gaze changes. Exclude contact arms and laughter from the spring and pass. Run `medir_suavidade.py` before and after motion changes and repeat the complete check (539–541, 546–548).
19. Model rigid props in Sculta using revolved profiles, shells and bevels, then import through `objeto_glb.importar`. The original kit keeps characters, cloth and deforming parts in Blender (542–545).

## Film template at a glance

Each scene uses a pair of files plus the set, objects and edit.

| File | Contents |
|---|---|
| `<filme>_linha.py` | `GRUPOS` contains scenes with N frames, their sets, shots (name, start, end, number), captions (start, end, text), sounds (type, frame), whip blur, depth bands and light beams. |
| `<filme>_filme.py` | Per-group engine with `objetos`, `roteiro` (registered key poses, actors, face layers), measured `camera` per shot, bone attachments in `por_quadro`, `foco`, thick-outlined `heroi`, `medir` and `pre_medir`. Modes are `preparar`, `render`, `mascara` and `luz`. |
| `<filme>_cenario.py` | Scripted walls, windows, sunlight and floor marks in `info["marcas"]`. |
| `<filme>_objetos.py` | Two-tone outlined props, with rigid ones from `objetos/*.sculta` exported to .glb. |
| `<filme>_montar.py` | Join groups, apply masked blur, whip transitions, light edging, glow, grain, beams and captions, and mix synthetic sound. |

Copy the sample `opus_*` files, rename them and rewrite each scene. See `references/molde-do-filme.md`.

## Historical costs and timings

- **Characters.** The sample's paid step used two Seedream 5.5 cast sheets, four A-pose images, two Tripo H3.1 image-to-3D jobs and two automatic rigs, about 61 Higgsfield credits for two characters. Any image generator and textured rigged mesh service can work. See `kit/prompts/`.
- **Rendering.** On a Mac with Blender 5.2, preparing 360 frames (15 s) at 25% with `SEM_REVISAO=1` took about six minutes. Full checks take longer. At 40%, scene building took about 40 s and each frame about 1.5 s. Four parallel processes rendered a 15 s scene in a few minutes plus masks. At full resolution allow three to five times longer.
- **Review.** Each cycle requires preparation, a 40–50% render and three parallel reviewers. Shot T11 with the hammer required four animation review passes in the glass example.

## Known limitations

- Some templates still name prior characters such as Levi and the police officer. Add yours in `blender/elenco.json` with the original key and .blend path format.
- Sculta models geometry. The original style needs a separate animation and rendering engine. The author evaluated BoneDry for rigging and animation, and Jolteon for rendering. The original kit excluded both due to npm availability and lack of cel shading and outlines in the renderer. See `objetos-com-sculta.md`.
- Édouard's hair varies by viewing angle. This cost fidelity points in the A/B review. On 10/12, the reviewer also found older 1.0 defects. T4 ends with the right hand intersecting the bench at frames 187–203. Henri's fingers enter the right edge of T9 at frames 85–87. T7 starts with a cropped hand and flask at frames 298–305.
- Version 1.1 motion was approved as the default with four minor issues in rule 550.
- Captions use system fonts. `DESENHO_FONTES` defaults to the macOS font folder.
- The example narration is caption-only. Record your own voice if desired. The skill does not synthesize speech.
- The package includes no style-reference frames. Supply your own.

## Creating your style

The sample uses flat skin, stippled blush, short beard strokes, thick outer contours, desaturated blues and hard-edged peach patches. For another reference, follow these steps.

1. Place one frame per shot type in `referencia/quadros/`, for example `close.png`, `medio.png`, `geral.png`, `inserto.png`, `mao.png`, `perfil.png` and `dois.png`.
2. Run `python3 ferramentas/medir_estilo.py referencia` to measure your targets. Run `python3 ferramentas/medir_estilo.py <pasta_ou_mp4>` for the scene's value, saturation, blues, browns, warm light, shadow, outline and cutting rhythm.
3. Run `python3 ferramentas/lado_a_lado.py saida.png nosso.png:close outro.png:inserto` for a side-by-side comparison of each shot with the matching reference type.
4. Have the style judge compare against the original reference. Using your previous render as the target can repeat its defects.

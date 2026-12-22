# Animation lab

Run the following original commands in the folder containing SKILL.md. Give each run a new destination outside the skill installation. Examples produce editable source files and silent scenes. Review the visuals before rendering the full film.

**Workspace adaptation.** For Caramelo and new shorts in 3D-Video-Generation, use [the local Sculta and Three.js workflow](three-js-animation.md). It covers the editor, isolated pilots, full renders, captions and checks without Blender. The commands below refer to the upstream examples.

| Goal | Command | Output |
|---|---|---|
| Prepare the cast | `python3 scripts/laboratorio.py elenco ~/farol-01` | Four people, catalog, poses and Blender extension |
| Recreate V4 | `python3 scripts/laboratorio.py caramelo ~/caramelo-01` | Cast, horse, three profiles, 26 shots and contact report |
| Compare geometry | `python3 scripts/laboratorio.py hibrido ~/comparacao-01` | V4 and a simplified copy with counts in `dados/malhas.json` |
| Test relief animation | `python3 scripts/laboratorio.py suez ~/suez-01` | 72 PNGs and three .sculta files |

Add `--preparar` to copy source files and package the extension where applicable without building scenes. The first three modes use Blender 5.2, tested on 5.2.2. Set `BLENDER` if the executable is outside the PATH and default folders. The last two modes install only sculta-3d 0.4.6 using local npm ci with install scripts disabled. They require Node and npm and were tested with Node 24. The first install may need network access.

## Farol

In the generated folder, install Farol-Elenco.zip from Blender's extension menu. Point the Farol tab at `elenco`. Follow the [extension manual](../exemplos/resgate/farol/LEIA-ME.md). The extension has its own GPL-3.0-or-later license. It is optional for opening generated scenes. Each of the four actors has 52 bones. There are 23 poses, 12 expressions and 8 hand gestures. The humans and horse use different control structures.

Change proportions in the generators in `fonte` and check the profile from the front. The file `fonte/poses.json` includes per-actor support offsets. After changing the body, check sole height and joint bends before reusing the offsets. The catalog contains hashes for the generated files in `elenco`. Insert a new copy to test a change. The add-on allows acting while flagging changes in scale, meshes or monitored materials.

## Caramelo

Read the [script, sources and simplifications](../exemplos/resgate/Roteiro.md). V4 opens above the neighborhood and approaches the horse. It shows the breach at F112–139, the wet roof, the rescue team's approach, the crossing and recovery. Use `cenas/Caramelo-V4.blend` with its cut markers. It has 1,040 frames numbered 0–1039 at 24 fps, 720 × 1280. The script guides the edit. The scene has no narration, subtitles or post-production.

- **Horse.** `fonte/cavalo.py` builds the volume from cross-sections. Check muzzle width, nostril wings, lip and jaw at 0°, −36° and −90°. The root positions the horse. Neck, head and breathing are independent.
- **Camera.** `fonte/voo.py` handles the opening. The intervals in `fonte/planos.py` include their start and exclude their end. Establishing scale can take longer than an insert.
- **Water.** `fonte/rio.py`, `dique.py` and `arte.py` separate river reflections, the muddy surge, contact with the roof and final color. Check the same area across adjacent frames for flicker.
- **Paddle.** `fonte/remo.py` keeps blade, grip and shaft together. `fonte/filme.py` solves wrist positions. The 76 entries of `cenas/folgas.json` span F332–407. Distances in meters approximate shaft and wrist clearance from head vertices and shaft clearance from a lateral cylinder. This does not test every finger, cloth surface or blade collision.

For the original generated copy, enter the project folder with Blender on PATH and run the background check.

```sh
blender -b --factory-startup --python-exit-code 3 -P fonte/conferir.py
```

It inserts each actor, applies the rowing pose (`Remar`) and runs validation. For each available scene it saves F0, F120 and F369 to `provas` using the CPU at 30% resolution with three samples. Use these noisier previews to check readability and composition.

## Hybrid

Sculta reduces selected repeated geometry such as tree crowns, rocks and hardware. Blender restores positions, materials and hierarchy. The example keeps V4 alongside `Hibrido.blend`. Preserve originals for critical close-ups. Check edges and motion when trying a different reduction.

An earlier experiment reduced base geometry from 2,668,779 to 1,688,453 triangles. It sampled 40 frames across 26 shots with eight warm-up frames in each of six alternating sessions. The setup used Blender 5.2.2, Cycles, Metal, M5 Pro and five samples. Median render times were 24.01 and 19.49 seconds, peak physical memory 10.43 and 10.00 GiB, and peak RSS 2.87 and 2.54 GiB. Additional preparation took about 5.33 seconds. Compare initial passes and revisions separately. Do not extrapolate these measurements to the whole film.

[Session data](sessoes.csv) uses seconds and MiB. [Per-frame measurements](desempenho.csv) include luminance SSIM and pixel differences. The CSVs use semicolons and decimal commas. The generator does not run this historical benchmark.

## Suez

The three-second test uses relief profiles and layer displacement. The worker is fictional. In the Suez output folder, crop the vertical region from the PNGs and encode a silent preview with FFmpeg.

```sh
ffmpeg -n -framerate 24 -i build/f%04d.png -vf crop=720:1280:664:395 -an -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart abertura.mp4
```

Sculta generates all artwork. Node controls the poses and FFmpeg assembles the file. This test does not reproduce Caramelo's volumetric scene.

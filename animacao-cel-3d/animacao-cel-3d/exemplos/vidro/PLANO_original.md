# Opus 5.5 (Claude Code, xhigh effort) redoing "The glass that doesn't shatter"

The goal is to see who animates better. So it looks like Neon everything that is not animation: the author's request, the story, the final script (the 14 taken, the times and subtitles of the `vidro_linha.py` Pro), the generation prompts and the project tools. What changes is who writes the animation: rig, scenario, objects, staging, camera, expressions, assembly and revision. This code is ours, written from scratch in this folder, without opening the Neon code (`vidro_filme.py`, `cenario_vidro.py`, `objetos_vidro.py`, `cinematografia_pro.py`, `rig_local.py`, `vidro_montar.py`).

## Folder
- `kit/`: frozen copy of `desenho_em_codigo/blender/*.py` and `estilo/ferramentas/`, from 06/12 to 19:50 (see `kit/SNAPSHOT_DATA.txt`), without the files created by Neon. The paths were exchanged for this folder, then the dolls, The renders and textures here do not touch `blender/`. Antigravity keeps moving the plugin, and the copy protects us from it.
- `elenco/`: The sheets and poses A generated with the Neon prompts (`neon/prompts_neon.json`).
- `video/`: Our film, side by side and the comparison note.
- `revisao/`: the opinions of the reviewer-animation, the judge-style-design and blind reading.

## Path (the same as Neon)
1. Request 0 ("analyze the project and deliver the video of 30 s"):
   - cast sheet: 2× Seedream 5.5, with the same prompt and the same references;
   - cut-off and pose A: 4× Seedream 5.5;
   - Tripo H3.1: 2×;
   - rig, hands, base, stoned texture and face;
   - scenario, objects, staging, prior to 40%, render 100%, assembly, and triple revision until approved.
2. Request 650 ("case studies, improve every detail, leave professional"): study of the reference and tests, then a round of improvement in scenario, acting, camera and effects, reviewed again.
3. Side by side synchronized (Neon v8 × ours, same time) and a short note.

**Declared difference:**Neon made the rig with its own script because CLI did not climb the `.glb`. This is the official step of the project (`prompts/04_3d_rig_rosto.md`: `3d_rigging` Higgsfield by `media_upload`), if the author approves the cost.

## Cost requested by the author before generating (Higgsfield)
| Step | Template | Quantity | Credits |
|---|---|---|---|
| Casting Sheet | seedream_5_5 16:9 2k | 2 | 3 |
| Pose A | seedream_5_5 3:4 2k | 4 | 6 |
| 3D | tripo_h3_1_image_to_3d | 2 | 36 |
| Auto Rig | 3d_rigging | 2 | ~16 |
| **Total** | | | **~61** |

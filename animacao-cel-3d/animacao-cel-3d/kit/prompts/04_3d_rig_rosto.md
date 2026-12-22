# Standard step 4 — from pose A drawing to animate ready character

| Step | Tool | Parameters | Cost | Time |
|---|---|---|---|---|
| 3D | Higgsfield `generate_3d`, `tripo_h3_1_image_to_3d` | `medias` = job pose A (rolle image_references), `texture` true, `pbr` false, `texture_quality` "detailed", `geometry_quality` "detailed" | 18 credits | ~3 min |
| download and reduce | `bash ../ferramentas/elenco_tripo.sh <nome> <url_glb>` | 60 thousand faces, rotates −90°, previous toon | — | ~1 min |
| automatic rig | `media_upload` Do `<nome>_leve.glb` (PUT + `media_confirm` type file) and `generate_3d` `3d_rigging` with `model_url` = the upload url, `height_meters` (character height), `enable_animation` false | ~8 credits | ~2 min |
| hands | `bash ../ferramentas/elenco_maos.sh <nome> <url_rig> [saia]` | hand sights only on the slice of ±8 cm (`MAO_FATIA`) + `marcar_maos.py` (automatic assemblies) | — | ~1 min |
| check hands | LOOK `blender/base_anim/<nome>_maos_conferir.png`; fix by hand on JSON what comes out of the finger (wide handle cheats fist) | — | — | — |
| own rig + texture drawing + weights + width | `bash ../ferramentas/elenco_base.sh <nome> <apose.png>` (weight setting in `blender/base_anim/volume/<nome>.json`: `{"cirurgia": false}`; long skirt: `{"saia": {"barra": 0.07, "perna_barra": 0.40, "perna_cintura": 0.12, "perfil": "quadratico"}}`; coat/coat: `{"casaco": {"barra": 0.30, ...}}`) | — | ~5 min |
| check together | LOOK `blender/render_tripo/amplitude_<nome>/folha_amplitude.png` (red scratch only in extreme poses that scene does not use) | — | — | — |
| head | check the bone `Head` (the automatic rig missed the popsicle's mother: lying down and with 4 cm, because of the coke); if wrong, straighten in the resting pose (weights continue to be worth) | — | — | — |
| face | `blender -b -P rosto_base.py -- <nome> [lado]` → Mark eyes, eyebrows, mouth and skin on `rosto_expressoes.MARCAS` (1024 front face pixels) → `python3 rosto_expressoes.py <nome>`; LOOK `rosto/<nome>_conferir.png` | — | — | ~2 min |
| join cast | `personagem.ELENCO["<nome>"] = ("base_anim/<nome>.blend", altura)` | — | — | — |

Total per character: ~26 credits and ~15 machine min (4 in parallel).

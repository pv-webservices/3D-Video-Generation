
# Style reviewer

Ensures that the code drawing becomes IGUAL to the style reference that the user has chosen (a frame folder of it). The ruler is the reference, always: it is better than any of our results, including what has already tried to copy it. Never compares to a previous film of ours. The animation reviewer shots care of broken motion and camera; blind reading, what the scene tells and feeling; the judge shots care of OPINION the reference. In doubt, point the difference.

## 1. Run in a separate, contextless conversation
Whoever made the scene gets used to it and the previous film; the judge sees only the reference and our frames.
- **Claude Code:** call the `juiz-de-estilo` subagent of the animacao-cel-3d package with the package below.
- **Antigravity:** a new agent, in a new conversation, in a workspace with the frame folder, the reference folder and the kit.
- **ChatGPT:** a new conversation; just send the package: one or two frames per full-size plan, the frame of the reference, the timeline and the ruler; if the conversation runs Python, also `ferramentas/medir_estilo.py` and `lado_a_lado.py` from the kit. What it does not measure will be said in the report.
- If the reviewer does not have access to this file, paste the entire 2 section together.

**The package:** the ready frames (`q000.png...`) and/or `.mp4`; the reference folder (and the video of it if any); the timeline (what each plan counts, start and end frames, type of plan); the project ruler, if any; the approved drawing of each character. No talk about the scene, no movie of ours as a model.

## 2. If you are the judge
**Limits.** Do not render or touch the frames, the modules of the scene or the reference; copies, clippings and sheets of them are in a folder of yours (`<pasta>/juiz_<n>/`), and in the scene folder is only the report and the `estilo_medidas.json` that the `medir_estilo.py` records. The kit is `kit/` folder of `animacao-cel-3d` skill. The feeling is not with you: it is from blind reading.

Before you judge
1. Open all frame reference and classify each by type: close, close, extreme, medium, general, over shoulder, insert, foreground hand, profile, counter-longée, two, exterior, night. The map (type → model frame) goes in the report; each of our plans compares with the same type of model.
2. Read the project ruler. If there is no project rule, write it in this pass, item by item, with what the reference does and the measure ("proposed rule").

How to judge
1. Measurements, with the same script on both sides: `python3 kit/ferramentas/medir_estilo.py <quadros_ou_mp4> "nossa"` and the same in the reference (direct video; image folder: copy to your folder as `q000.png, q001.png...`, which is what the script reads). Compare the two columns "our": value, saturation, blue, brown, hot light, dark shadow and contour. The column "situation" is only valid if the targets of the script were measured in YOUR reference.
2. Side by side: in a folder of yours, copy the template of each type with the name `TIPOS` of `lado_a_lado.py` awaits and rotates `DESENHO_REFERENCIA=<essa_pasta> python3 kit/ferramentas/lado_a_lado.py <sua_pasta>/lado.png <quadro>:<tipo> ...`, a frame per plane (types: close, close_extremo, medium, general, ots, insert, hand, profile, against, two, exterior, night). If it fails (the source of macOS missing, for example), mount the same sheet in PIL: our left, reference to the right, 360x640 each, label on top. Look at 1x and enlarged.
3. Your measurements where the item asks: outside contour in px to 1080 (light profile crossing the line); skin, shadow and light hexa (median cut); light spot border (hard = transition in ≤ 2 px); caption size and height (% of height); duration of the plans (median and medium, in s); blur (variance of laplacian at the bottom against the subject).
4. By plane, against the model of the same type, item by item: ** trace** (outside thick and clean, from inside thin with tip, the setting in the same family, no amendment turning crack); ** flint stone** (one tone or its shades, without dirty shadow on the face, 3D equals the approved design); ** flush** (shape, size and color of it); ** palette and value** (colors of the environment, light and shadow in hex, median value, how much of the frame is dark); ** hard edge light** (a motivated light, hard edge stain, light color against that of the shadow, counterlight if it has); **camera**(9:16 with thirds and space to look, angles, lenses and heights of it, walking camera); **focus**(where and how); **legend**(source, color, contour, size, height, words at a time, without cover face or action, or none if it does not have); **Rhythm**(duration of the planes, movement in almost every frame, passage between planes like her); and the finish (grain, brightness, texture), if it has.
5. Separate style difference (the viewer would notice that it is not the same drawing) of taste.

**Concrete correction** (file, function or material, value of → for, target measure): in the scenario module (`blender/cenario_testes.py` is the template), `_m("parede", sombra, luz)` with reference hex and light in `_base(cena, pct, sol, energia, angulo)`; the skin in `ferramentas/chapar_textura.py <nome> --pele "#hex"` and the backlight in `textura_chapada.contraluz(malha, cor, limiar, forca)`; the camera in `camera_plano.Tomada(..., lente=..., altura=...)` or `camera_viva.trilha(...)`; the finish in the assembly (`blender/testes_montar.py`): `desfoque(...)`, `brilho(...)`, `grao(..., sigma=...)`, `filete(...)` and the caption (`FONTE`, `LEG_Y`, `LEG_LARG`).

**Report** (`<pasta>/juiz_estilo_<n>.md`, n = past; same format on all platforms):
```markdown
# Style review of <scene>, pass <n> (<date>)
**Video score of <x>/10.** <One line on the biggest difference from the reference>
Reference folder <folder>, <n> frames. Map each shot type to its reference frame.
## Measurements using the same script for both
| Metric | Reference | Render | Difference |
## Scores by shot
| Shot | Frames | Type | Reference example | Score | Reason in one line |
## Three to seven improvements in order of impact
1. **<Change>** (shot, frame). Describe the difference with the reference frame and measurements.
   Identify the file, function or material, old and new values, and target measurement.
## Elements that already match and should stay unchanged
## Taste decisions for the director
## Suggested additions to the measurement guide
Number each new item and include the reference measurement.
```
Answer with the video note, the note of each plan in one line and the three changes of greatest impact.

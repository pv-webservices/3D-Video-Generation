# Scene rules in Blender

What is the use: the structure of a film script in the kit and the process traps that cost rounds to a real project. Read before mounting the first scene and when something "does not change" after a fix.

## The structure
- **A group = a scene in a scenario**, with the number of frames (`n`), the cast and functions `objetos`, `roteiro`, `camera`, `por_quadro` (objects that change each frame) and `medir` (measures that the check does not do).
- **Convention of the character's reference:** +X is his left, −Y ahead, Z the height of the ground. Point "in front of him" handwritten passes by `local_para_mundo`; never disappear coordinates from the world by hand.
- **Zhound = 0**where characters step (the feet lock in z = 0).Devlevel goes down.
- **A motivated light.** Heaven and lamp lit with emission; effects, sky and fog in the collection "effects" (without trace).

## The script
- `chave(q, pose, dur)`: `dur` is how many frames the transition leads to the key; `mola=False, atraso=False, antecipa=False` when the key has to fall exactly (one contact, one blow).
- `camada(q, fn, ate)`: sum, per frame, joint angles or face values (expression, blinking, swing). Face layers are worth from `q` to `ate` inclusive.
- `olhar(q, alvo, cruza)`: the head turns in `cruza` frames; two overlapping looks add the rest to the pupil.
- `sem_piscar(a, b)`, `sem_vida(a, b)`: without blinking; without breathing (with your hands planted, the breath slips your palms).
- Every key is the whole body; no "stopped" in the middle of an arm action.

## Case
- **Blender only releases what it prints when it ends**: send to a log and read later.
- **Fast test:**`SEM_REVISAO=1 ... preparar 40` and loose frames with `SAIDA_RENDER=<pasta>` (does not override the movie).Render of loose frames uses commas (`render 120,150,180 50`); track uses two points (`render 0:210 50`).
- **Preparation and frames are always the same.** Changed script? Prepare again before rendering. Without `PONTOS`, preparation erases old `pontos.json` (it would measure the old animation).
- **Delete old frames** before a full render (`rm -f q[0-9]*.png`, never `q*` — `quadros.json` also starts with q).
- **Never render a folder a reviewer is reading.**
- **Heavy modifier evaluated in every frame leaves the preparation slow** (a smoothing of 20 passed led to the preparation of 1,5 for 24 min): apply to the mesh once, which does not change with the pose.
- **A group only adjustment** (paint the texture, change UV, mark faces) is done in the image and mesh in memory, within the `objetos` of the group: the character file does not change and the other plans stay as they were.
- **A face or character correction that changes the file is valid for all of his plans**: remake and check each one.

## Diagnosis
- Defect you don't know where it comes from: paint the candidate faces of a live color (green) only in a test yield and see if the defect turns green.
- Posis that "does not obey": read the `[poses] AVISO` (the range missed X cm) and the `[medir]` (normal of the palm, tips, thumb).
- Camera: Design the dots (`conferir_camera.py`) before rendering; do not adjust the camera by looking at frames.

## Check before delivering
- The preparation is the youngest and the frames were rendered after it.
- [ ] The log has neither `Traceback` nor `AVISO` above 8 cm.
- [ ] `[revisao]` without serious picture.
- [ ] `rosto_ang.py` and `conferir_camera.py` clean.
- [ ] No old painting in the folder.
- [ ] No reviewer reading the folder while rendering.

## Round glass (Rules 462–537)

From the recreation of 06/12 (glass, ice cream, microwave and *The rivet*) and short *The glass that does not shatter*, whose code is in `exemplos/vidro/` (the `opus_*.py` cited). T = shot, q = frame. Index of all: `regras-indice.md`.

- **470. Reconstruction by transcription: repeat also `python3 - <<EOF`, `sed -i` and `cat >>`.** · *Why:* With only the writings and file edits, `suavizar.py` returned without `manter`/`regiao`, `retimar.py` without `por_chaves` and the incomplete microwave assembly; special preparations fell silent. · *Correction:* remake shell commands in order and check the frame count against the original video.
- **483. Reassembled character: the pose search can choose another solution; lock approved.** · *Why:* After the loss, `pegada.chapar(..., inclinacoes=((3, 2), (6, 5), (9, 8)))` has started to choose (9, 8) and Jacob's nose and mustache entered the edge of the insert (q50-q105). · * Correct:* Every search that chooses between options records in the log which you have chosen; in the reassembly, compare with the approved log and beam (`inclinacoes=((3, 2),)` resolved without changing the hand).
- **514. Size taken from a matrix relative to the bone carries the skeleton scale.** · *Why:*The radius of the face of the hammer calculated by `rel` (bone → object) gave meters, and the target rose 40 cm. · *Correct:*Size measurements come out of the object matrix in the world.
- **523. Two smoothed transitions followed stop the object in the middle of the path.** · *Why:* in T11, the hammer head went from 39 to 14 px per frame and returned to 29 (q176). · *Correction:*If only one hand needs the middle key, the other is stopped in the first part and walks in a single transition.

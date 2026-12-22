#!/usr/bin/env python3
"""Create a 3D cel animation project ready for the first scene.

    python3 novo_projeto.py <pasta_do_projeto> [--exemplo vidro[,objetos_sculta]] [--forcar]

--exemplo vidro also copies the short "The glass that would not shatter" (code, the two characters ready and the layers
                 from the face), to run the example from beginning to end before writing yours.
--exemplo objetos_sculta three scene objects modeled on Sculta (.sculta and .glb) and comparar.py, which puts them
                 in the kit style next to the same objects made in Blender. Various: --exemplo vidro,objetos_sculta

What does it do:
  1. copies the kit (blender/, ferramentas/, prompts/ and synthesized sound) to the folder;
  2. creates data folders (characters, face layers, renders, style reference, previews);
  3. creates the project rules catalog (regras/catalogo.md), the character record (blender/elenco.json) and the
     Step script (PROJETO.md);
  4. checks the Blender, Python (numpy, pillow, opencv, scixy) and ffmpeg, and tells what is missing.
Do not overwrite anything that already exists (use --forcar to copy the kit code).
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
KIT = AQUI.parent / "kit"
EXEMPLOS = AQUI.parent / "exemplos"

PASTAS = [
    "blender/base_anim/desenho",     # characters (.blend) and stoned textures
    "blender/rosto",                 # 2D layers of each character's face
    "blender/render_tripo",          # tables, measures and revisions of each group (scene)
    "blender/revisao",
    "referencia/quadros",            # A SINCE style reference (PNG frames), for the style reviewer
    "elenco",                        # character sheets, clippings, poses A, 3D Service GLB
    "previas",                       # mp4 previews to show the author
    "video",                         # the mounted film
    "regras",
]

PROJETO_MD = """# {nome}

Mark each step when its review passes. The method is in SKILL.md and references/ of the `animacao-cel-3d` skill.

- [ ] 1. Story, beats and shot plan (references/historia-e-plano.md). Check facts and show every sentence.
- [ ] 2. Cast sheet, A-pose, 3D, rig, hands and flat textures (references/personagem.md). Register characters in blender/elenco.json.
- [ ] 3. Layered faces (references/rosto.md). Check at 4× and at display size.
- [ ] 4. Script the set and scene (references/molde-do-filme.md). Preview actors on their marks.
- [ ] 5. Measure hand and prop contacts (references/maos-e-objetos.md). Check [medir] lines for warnings.
- [ ] 6. Acting and gaze (references/atuacao-e-olhar.md). Check rosto_ang.py for accidental looks into the lens.
- [ ] 7. Camera and light (references/camera-e-luz.md). No FALHA in conferir_camera.py.
- [ ] 8. Prepare and render a 10–15 s pilot. Run animation, blind and style reviews (references/revisao.md).
- [ ] 9. Author approval of the pilot.
- [ ] 10. Complete the remaining scenes using the same review cycle.
- [ ] 11. Edit and sound (references/montagem-e-som.md). Watch the preview, then render at 100%.

Record each finding immediately in regras/catalogo.md, numbering from 1.
"""

CATALOGO_MD = """# Project rules

Immediately record each finding from automated checks, the animation reviewer, the blind reader, the style reviewer or the author.

N. **Give the rule as a direct instruction.** Identify the shot and frame. Describe what appeared and how reviewers interpreted it. Give the measurement, correction function and value. Mention the rule being corrected, if applicable.
"""


def _rodar(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else ""
    except Exception:
        return ""


def achar_blender():
    for c in [os.environ.get("BLENDER"), shutil.which("blender"),
              "/Applications/Blender.app/Contents/MacOS/Blender",
              r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe",
              r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"]:
        if c and Path(c).exists():
            return c
    return None


def conferir_ambiente():
    faltas = []
    b = achar_blender()
    if b:
        print(f"[ok] Blender: {b} ({_rodar([b, '--version']) or 'version unavailable'})")
    else:
        faltas.append("Blender 4.2+ (install or set BLENDER=/path/to/blender)")
    for mod, pip in (("numpy", "numpy"), ("PIL", "pillow"), ("cv2", "opencv-python"), ("scipy", "scipy")):
        try:
            __import__(mod)
            print(f"[ok] python: {mod}")
        except ImportError:
            faltas.append(f"python: pip install {pip}")
    if shutil.which("ffmpeg"):
        print("[ok] ffmpeg")
    else:
        faltas.append("ffmpeg (for encoding previews and the film)")
    if faltas:
        print("\nMissing dependencies:")
        for f in faltas:
            print("  -", f)
    else:
        print("\nEnvironment ready.")
    return faltas


def copiar(origem, destino, forcar):
    if destino.exists() and not forcar:
        print(f"[=] already exists, left unchanged: {destino}")
        return
    if destino.exists():
        shutil.rmtree(destino)
    shutil.copytree(origem, destino)
    print(f"[+] {destino}")


def copiar_exemplo(nome, bl):
    """Copy the code and data from an example to the project blender/ folder (without overwriting data)."""
    ex = EXEMPLOS / nome
    if not ex.exists():
        sys.exit(f"Example not found: {ex} (available: {', '.join(p.name for p in EXEMPLOS.iterdir() if p.is_dir())})")
    for f in list(ex.glob("*.py")) + list(ex.glob("*.sh")):
        shutil.copy2(f, bl / f.name)
    dados = ex / "dados"
    if dados.exists():
        shutil.copytree(dados, bl, dirs_exist_ok=True)
    for f in ex.glob("*.md"):
        shutil.copy2(f, bl.parent / f"exemplo_{nome}_{f.name}")
    print(f"[+] example '{nome}': code and data in {bl}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    forcar = "--forcar" in sys.argv
    exemplo = None
    if "--exemplo" in sys.argv:
        i = sys.argv.index("--exemplo")
        exemplo = sys.argv[i + 1] if i + 1 < len(sys.argv) else "vidro"
        args = [a for a in args if a != exemplo]
    if not args:
        print(__doc__)
        sys.exit(1)
    if exemplo:
        for item in exemplo.split(","):
            nome = item.strip()
            if nome in {"resgate", "suez"}:
                modo = "caramelo" if nome == "resgate" else "suez"
                sys.exit(f"Use scripts/laboratorio.py {modo} NEW_FOLDER for this example.")
            if not nome or Path(nome).name != nome or nome in (".", "..") or not (EXEMPLOS / nome).is_dir():
                sys.exit(f"Invalid example: {nome}")
    proj = Path(args[0]).expanduser().resolve()
    proj.mkdir(parents=True, exist_ok=True)
    if not KIT.exists():
        sys.exit(f"Kit not found in {KIT}")
    # code: Data layers are outside the copied folders so they are not deleted with --forcar
    bl = proj / "blender"
    if bl.exists() and not forcar:
        print(f"[=] already exists, left unchanged: {bl} (use --forcar to copy only the .py kit)")
    else:
        bl.mkdir(parents=True, exist_ok=True)
        for f in (KIT / "blender").glob("*.py"):
            shutil.copy2(f, bl / f.name)
        if (KIT / "blender" / "texturas").exists():
            shutil.copytree(KIT / "blender" / "texturas", bl / "texturas", dirs_exist_ok=True)
        print(f"[+] {bl} ({len(list((KIT / 'blender').glob('*.py')))} modules)")
    copiar(KIT / "ferramentas", proj / "ferramentas", forcar)
    copiar(KIT / "prompts", proj / "prompts", forcar)
    (proj / "kit").mkdir(exist_ok=True)
    shutil.copy2(KIT / "som" / "som.py", proj / "kit" / "som.py")   # Mounting Imports ../kit/som.py
    for p in PASTAS:
        (proj / p).mkdir(parents=True, exist_ok=True)
    el = bl / "elenco.json"
    if not el.exists():
        el.write_text(json.dumps({}, indent=1) + "\n")
        print(f"[+] {el}  (register each character: {{\"nome\": [\"base_anim/nome.blend\", altura_m]}})")
    cat = proj / "regras" / "catalogo.md"
    if not cat.exists():
        cat.write_text(CATALOGO_MD)
        print(f"[+] {cat}")
    pm = proj / "PROJETO.md"
    if not pm.exists():
        pm.write_text(PROJETO_MD.format(nome=proj.name))
        print(f"[+] {pm}")
    shutil.copy2(KIT / "LEIAME.md", proj / "LEIAME_KIT.md")
    if exemplo:
        for nome in exemplo.split(","):
            copiar_exemplo(nome.strip(), bl)
    print()
    conferir_ambiente()
    if exemplo:
        print(f"\nNext step: run the example (SKILL.md, \"Run the original glass example\") from {bl}.")
    else:
        print(f"\nNext step: write the story in {proj}/PROJETO.md (references/historia-e-plano.md).")


if __name__ == "__main__":
    main()

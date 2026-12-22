"""Measure the frames of a scene against the style reference: color, light, contour and cutting rhythm.

    python3 medir_estilo.py <pasta_ou_mp4> [label] # e.g.: .././bender/render_tripo/levi_filme/p1
    python3 medir_estilo.py reference # recalculates targets in the reference itself

A table "Measure .reference . Our situation" and saves <pasta>/estilo_medidas.json. Target tracks
were measured in the reference (29 frames full of style/reference/frames/, without the label track):

  median value (bright) ~0,53 the reference is clear; below 0,45 the table "dinks"
  median saturation ~0,49 desaturated but not gray color
  blue on the board ~45% walls, floor and shade in jeans blue (#364a7e, #293b5d, #61729c, #7b98c9)
  browns in the picture ~15% wood and hair; above 30% the picture turns "sepia"
  hot light (pess/pink) ~17% hard edge window spots + skin
  dark shade (V < 0,25) ~10% contour and sea-blue shadow
  dark contour (px/1000) measured thick and clean black trace (6-8 px to 1080 width)
  median cut ~1,5 s, mean ~2,3 s (38 flat in 85 s)

Levi (pilot v2) gives value 0,37 and 33% brown: darker and more "wood" than reference. Use this BEFORE you use
show a scene and after each light/color adjustment.
"""
import colorsys
import glob
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
REF = os.environ.get("DESENHO_REFERENCIA", os.path.join(AQUI, "..", "referencia", "quadros"))   # THE SECURITISATION (PNG tables)
ALVO = {"valor": (0.53, 0.45, 0.62), "saturacao": (0.49, 0.38, 0.60), "azuis": (0.45, 0.30, 0.65),
        "marrons": (0.15, 0.0, 0.28), "luz_quente": (0.17, 0.08, 0.30), "sombra_escura": (0.10, 0.04, 0.18),
        "contorno": (None, None, None)}


def quadros_de(alvo, n=30):
    if alvo == "referencia":
        return sorted(glob.glob(os.path.join(REF, "*.png")))
    if alvo.endswith(".mp4"):
        tmp = "/tmp/medir_estilo_quadros"
        os.makedirs(tmp, exist_ok=True)
        for f in glob.glob(os.path.join(tmp, "*.png")):
            os.remove(f)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                    "default=nw=1:nk=1", alvo], capture_output=True, text=True).stdout)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", alvo, "-vf", f"fps={n / dur:.4f}",
                        os.path.join(tmp, "f%03d.png")])
        return sorted(glob.glob(os.path.join(tmp, "*.png")))
    fs = sorted(glob.glob(os.path.join(alvo, "q*.png")))
    passo = max(1, len(fs) // n)
    return fs[::passo]


def medir_quadro(f):
    im = Image.open(f).convert("RGB").resize((270, 480))
    a = np.asarray(im).astype(float) / 255
    a = a[: int(480 * 0.75)]                                   # without the label track
    px = a.reshape(-1, 3)[::5]
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in px])
    h, s, v = hsv[:, 0] * 360, hsv[:, 1], hsv[:, 2]
    azul = (h > 195) & (h < 250) & (s > 0.18) & (v > 0.18)
    marrom = (h >= 15) & (h < 45) & (s > 0.25) & (v > 0.15) & (v < 0.62)
    quente = ((h < 50) | (h > 330)) & (s > 0.25) & (v > 0.55)
    escuro = v < 0.25
    # contour: almost black and thin pixels (line) in full image
    g = np.asarray(Image.open(f).convert("L").resize((540, 960))).astype(float)
    linha = (g < 45)
    return {"valor": float(np.median(v)), "saturacao": float(np.median(s)), "azuis": float(azul.mean()),
            "marrons": float(marrom.mean()), "luz_quente": float(quente.mean()), "sombra_escura": float(escuro.mean()),
            "contorno": float(linha.mean() * 1000)}


def main(alvo, rotulo=None):
    fs = quadros_de(alvo)
    if not fs:
        raise SystemExit(f"no frames in {alvo}")
    med = [medir_quadro(f) for f in fs]
    nossa = {k: float(np.median([m[k] for m in med])) for k in med[0]}
    ref_json = os.path.join(AQUI, "..", "referencia", "medidas_referencia.json")
    if alvo == "referencia":
        json.dump(nossa, open(ref_json, "w"), indent=1)
        print("[style] reference targets recorded on", ref_json)
    ref = json.load(open(ref_json)) if os.path.exists(ref_json) else {}
    print(f"\n{rotulo or alvo} ({len(fs)} quadros)")
    print(f"{'metric':16s} {'reference':>10s} {'ours':>8s}  status")
    for k, val in nossa.items():
        r = ref.get(k)
        alvo_k = ALVO.get(k, (None, None, None))
        if alvo_k[1] is not None:
            sit = "ok" if alvo_k[1] <= val <= alvo_k[2] else ("BAIXO" if val < alvo_k[1] else "ALTO")
        elif r:
            sit = "ok" if 0.7 * r <= val <= 1.4 * r else ("BAIXO" if val < 0.7 * r else "ALTO")
        else:
            sit = "-"
        print(f"{k:16s} {('%.2f' % r) if r is not None else '-':>10s} {val:8.2f}  {sit}")
    if alvo != "referencia" and os.path.isdir(alvo):
        json.dump({"nossa": nossa, "referencia": ref}, open(os.path.join(alvo, "estilo_medidas.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)

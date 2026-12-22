"""Glass scene objects: what the kit does in the Blender (cylinders and stacked boxes) below, and the same
modeled on Sculta (objects/*.sculta -> .glb) on top, the two in kit style (plated with hard edge and trace
Freestyle). You need the glass example in the same design (opus_objetos.py).

    blender --factory-startup -b -P comparar_objetos.py -- ../previas/objetos.png [pct]

To redo the .glb after changing a .sculta (without installing anything other than Node):
    npx -y sculta-3d@0.4.6 eval --strict --scene --out objetos/reagente.glb --render objetos/reagente.png objetos/reagente.sculta
"""
import math
import os
import sys

import bpy

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import kit_blender as K  # noqa: E402
import objeto_glb as OG  # noqa: E402
import objetos_levi as OL  # noqa: E402
import objetos_testes as OT  # noqa: E402
import opus_objetos as OO  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SAIDA = os.path.abspath(args[0]) if args else os.path.join(AQUI, "..", "previas", "objetos.png")
PCT = int(args[1]) if len(args) > 1 else 100

CORES = {
    "reagente": {"vidro": ("vidro", "#a8622a", 0.78), "rolha": ("#5a4a50", "#c8a07a"),
                 "rotulo": ("#c9b89a", "#f4e8d0")},
    "balao": {"vidro": ("vidro", "#dfeaf8", 0.15)},     # the shell has two sides: half of the alpha
    "martelo": {"madeira": ("#7d5440", "#c08a60"), "ferro": ("#3a4258", "#9aa4ba")},
}
X = {"reagente": -0.26, "balao": 0.0, "martelo": 0.27}
Z_SCULTA = 0.42


def main():
    cena = K.limpar()
    col = cena.collection
    K.fundo(cena, "#efe6d6")
    K.luz_sol(cena, rot=(50, 0, -40), energia=3.0)
    K.tinta(cena, fora=4.0, dentro=2.0)
    K.configurar_render(cena, 1600, 1100, PCT)
    # below: the kit in Blender
    r = OO.frasco_reagente(col, "kit_reagente")
    r["pai"].location = (X["reagente"], 0, 0)
    b = OT.frasco(col, "kit_balao", rachaduras=False)
    b["pai"].location = (X["balao"], 0, b.get("raio", 0.045))
    m = OL.martelo(col, "kit_martelo")
    m["pivo"].rotation_euler = (0, math.radians(90), 0)          # cable up, face to -X
    m["pivo"].location = (X["martelo"] + 0.0, 0, 0.0)
    # top: the Sculta
    for nome in ("reagente", "balao", "martelo"):
        s = OG.importar(os.path.join(AQUI, "objetos", f"{nome}.glb"), col, f"sculta_{nome}", CORES[nome])
        s["pai"].location = (X[nome], 0, Z_SCULTA)
        if nome == "martelo":
            s["pai"].rotation_euler = (0, 0, math.radians(180))       # face to -X, like the kit
    cam = K.camera(cena, alvo=(0.0, 0, 0.36), dist=2.3, lente=50)
    if cam is not None:
        cena.camera = cam
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    K.renderizar(cena, SAIDA)
    print(f"[objetos] {SAIDA}")


main()

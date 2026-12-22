"""Mark a character's faces so they don't get risk of paint IN (outside contour only):
Folds in the mesh (long skirt, spiking beard) turned to traced scribble when the mesh was walking.

    SWEET=0 blender -b -P marcar_sem_traco.py --levi_cliente come out # rule in RULES

Rule: Height range (character height fraction) and texture color (maximum value, maximum saturation). Marks the
whole face when all vertices pass. Summarize the marks that already exist (attribute "freestyle_face")
before it is in base_anim/v4_antes_marcas/. The set "personagem_dentro" of plano_policial.tinta_por_colecao jumps
the faces marked.
"""
import os
import shutil
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repesar_volume as RV  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
REGRAS = {
    ("levi_cliente", "saia"): {"z": (0.05, 0.60), "valor_max": 0.45, "sat_max": 0.95},
}


def main(nome, regra):
    cfg = REGRAS[(nome, regra)]
    f = os.path.join(AQUI, "base_anim", f"{nome}.blend")
    bpy.ops.wm.open_mainfile(filepath=f)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    me_o = next(o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers))
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    me = me_o.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    mw = np.array(me_o.matrix_world)
    V = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
    cor = RV.cor_por_vertice(me_o).astype(float)
    mx, mn = cor.max(1), cor.min(1)
    sat = (mx - mn) / np.maximum(mx, 1e-6)
    zr = (V[:, 2] - V[:, 2].min()) / max(V[:, 2].max() - V[:, 2].min(), 1e-6)
    ok_v = (zr >= cfg["z"][0]) & (zr <= cfg["z"][1]) & (mx <= cfg["valor_max"]) & (sat <= cfg["sat_max"])
    nf = len(me.polygons)
    tot = np.empty(nf, np.int64)
    me.polygons.foreach_get("loop_total", tot)
    vi = np.empty(len(me.loops), np.int64)
    me.loops.foreach_get("vertex_index", vi)
    fl = np.repeat(np.arange(nf), tot)
    marca = np.bincount(fl, weights=ok_v[vi].astype(float), minlength=nf) >= tot - 0.01
    att = me.attributes.get("freestyle_face") or me.attributes.new("freestyle_face", "BOOLEAN", "FACE")
    atual = np.zeros(nf, bool)
    att.data.foreach_get("value", atual)
    att.data.foreach_set("value", atual | marca)
    antes = os.path.join(AQUI, "base_anim", "v4_antes_marcas")
    os.makedirs(antes, exist_ok=True)
    if not os.path.exists(os.path.join(antes, f"{nome}.blend")):
        shutil.copy2(f, os.path.join(antes, f"{nome}.blend"))
    arm.data.pose_position = "POSE"
    tmp = f + ".novo.blend"
    bpy.ops.wm.save_as_mainfile(filepath=tmp, copy=True)
    shutil.move(tmp, f)
    print(f"[marcas] {nome}/{regra}: {int(marca.sum())} risk-free sides inside (total marked "
          f"{int((atual | marca).sum())}); antes em {antes}")


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    main(a[0], a[1])

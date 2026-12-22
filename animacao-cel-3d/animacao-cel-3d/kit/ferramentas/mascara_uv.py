"""UV polygons of a body region of a base character (to correct the texture only there).

    --factory-startup -b -P mascara_uv.py -- <name> <saida.json> on the back
Regions:
  I fish the whole neck below the jaw (sides and under the chin), v8b
  neck and head back of the hair line (where the front projection of the drawing
         played the underhand shadow of the chin: the "black nut" of the picole_frank, reviewer 04/12, rule 149)
A JSON with the list of polygons (UV coordinates from 0 to 1, source below left, as in Blender) is output;
`chapar_textura.py --nuca <json>` rasterizes and repaints.
"""
import json
import os
import sys

import bpy
from mathutils import Vector

BL = os.environ.get("DESENHO_BLENDER", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "blender"))
sys.path.insert(0, BL)
import kit_blender as K  # noqa: E402
import rig_base as RB  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:]
nome, saida, regiao = args[0], args[1], args[2]
cena = K.limpar()
arm, me, col = RB.carregar(cena, os.path.join(BL, "base_anim", f"{nome}.blend"))
bpy.context.view_layer.update()
mw = me.matrix_world
ossos = arm.data.bones
pesc = arm.matrix_world @ ossos["Neck"].head_local if "Neck" in ossos else None
cab = arm.matrix_world @ ossos["Head"].head_local
z0 = (pesc.z - 0.04) if pesc else cab.z - 0.12
z1 = cab.z + 0.035                                   # just above the base of the skull (below the hairline)
frente = (mw.to_3x3() @ Vector((0, -1, 0))).normalized()
uv = me.data.uv_layers.active.data
polis = []
for p in me.data.polygons:
    c = mw @ p.center
    n = (mw.to_3x3() @ p.normal).normalized()
    if regiao == "nuca" and z0 <= c.z <= z1 and n.dot(frente) < -0.15 and abs(c.x - cab.x) < 0.11:
        polis.append([list(uv[i].uv) for i in p.loop_indices])
    # (v8b) the whole neck below the jaw, sides and under the chin: the chin shadow projected by
    # front drawing was like black serrated stain under the ear (reviewer v8, 151 rule again)
    if regiao == "pescoco":
        eixo = pesc if pesc is not None else cab            # (Frank's rig has no Neck bone: the axis is the one on the head)
        zb = (pesc.z - 0.02) if pesc is not None else (cab.z - 0.10)
        if zb <= c.z <= (cab.z + 0.015) and (c.xy - eixo.xy).length < 0.085:
            polis.append([list(uv[i].uv) for i in p.loop_indices])
json.dump({"nome": nome, "regiao": regiao, "z": [z0, z1], "poligonos": polis}, open(saida, "w"))
print(f"[mascara] {nome} {regiao}: {len(polis)} faces between z {z0:.3f} e {z1:.3f} -> {saida}")

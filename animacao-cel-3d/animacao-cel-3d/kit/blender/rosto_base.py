"""2D face of the characters of the base (step 1): renders the face face face face, stoned (only the texture), in the square
of the projection "face" (the same as rosto_mapa.py), to mark eyes, eyebrows and mouth.

    blender -b -P rosto_base.py -- <nome> [lado_m]       # nome = levi_jacob; sai rosto/levi_jacob_frente.png

The side of the square leaves the head size (1,15 x the head bone) if not given; it is engraved on
face/<name>_quadro.json to install it to use the same.
"""
import json
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_blender as K  # noqa: E402
import rig_base as RB  # noqa: E402
import rosto_mapa  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, "rosto")


def lado_da_cabeca(arm):
    b = arm.data.bones["Head"]
    fim = arm.data.bones.get("head_end")
    a = arm.matrix_world @ b.head_local
    z = arm.matrix_world @ (fim.head_local if fim else b.tail_local)
    return round(1.15 * (z - a).length, 3)


def folha(nome, lado=None):
    cena = K.limpar()
    arm, me, col = RB.carregar(cena, os.path.join(AQUI, "base_anim", f"{nome}.blend"))
    import textura_chapada
    textura_chapada.trocar(me, nome)                 # the layers come out of the same skin that goes to render it
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    lado = lado or lado_da_cabeca(arm)
    c = rosto_mapa.projetar_rosto(me, arm, lado)
    for slot in me.material_slots:
        nt = slot.material.node_tree
        tex = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
        emi = next(n for n in nt.nodes if n.type == "EMISSION")
        for l in list(emi.inputs[0].links):
            nt.links.remove(l)
        nt.links.new(tex.outputs[0], emi.inputs[0])
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        nt.links.new(emi.outputs[0], out.inputs[0])
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = lado
    cam.location = c + Vector((0, -3, 0))
    cam.rotation_euler = (1.5707963, 0, 0)
    K.fundo(cena, "#808080")
    r = cena.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x = r.resolution_y = 1024
    r.resolution_percentage = 100
    r.use_freestyle = False
    cena.view_settings.view_transform = "Standard"
    r.filepath = os.path.join(PASTA, f"{nome}_frente.png")
    bpy.ops.render.render(write_still=True)
    json.dump({"lado": lado, "centro": list(c)}, open(os.path.join(PASTA, f"{nome}_quadro.json"), "w"))
    print(f"[rosto] {nome}: side {lado} m, centre {tuple(round(x, 3) for x in c)}")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    folha(args[0], float(args[1]) if len(args) > 1 else None)

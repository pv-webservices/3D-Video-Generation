"""Swap a character's roast texture for the stoned (estilo/ferramentas/chapar_textura.py) when it exists:
block color, smooth pink skin, dot flush (E2 rule). Used by personagem.py (new cast) and by
rosto_base.py (for the layers of the face to come out of the same skin and not leave ring around the eye).
To return to roast: CHAPADA=0 in the environment."""
import os

import bpy

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base_anim", "desenho")


def trocar(malha, nome):
    caminho = os.path.join(PASTA, f"{nome}_chapada.png")
    if os.environ.get("CHAPADA", "1") != "1":
        return False
    if not os.path.exists(caminho):
        # (549 rule) without warning, the 1.0 example rendered with the roasted texture (peach skin, disco flush)
        # because the package did not carry base_anim/design/<name>_chapada.png
        print(f"[textura] AVISO {nome}: without {os.path.relpath(caminho)}; using the roasted texture (skin and flushing of the "
              f"gerador). Rode ferramentas/chapar_textura.py ou copie a chapada do projeto de origem.")
        return False
    img = bpy.data.images.load(caminho, check_existing=True)
    trocou = 0
    for slot in malha.material_slots:
        if not slot.material or not slot.material.node_tree:
            continue
        for n in slot.material.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image and max(n.image.size) >= 2048 and n.image != img:
                n.image = img
                trocou += 1
    return trocou > 0


def contraluz(malha, cor="#f3b186", limiar=0.80, forca=0.85, aceso_min=0.15):   # (Judge v2: 0,68 has become yellow spot; back to pattern)
    """Contralight peach on the edge (Red E4): thin strip on the silhouette of the side lit by motivated light (Layer Weight
    "Facing" above the threshold times the diffuse lit), over the color of the toon. Connects with CONTRALUZ=1 (on test)."""
    import kit_blender as K
    for slot in malha.material_slots:
        mat = slot.material
        if not mat or not mat.node_tree or "contraluz" in mat:
            continue
        nt = mat.node_tree
        emi = next((n for n in nt.nodes if n.type == "EMISSION"), None)
        s2r = next((n for n in nt.nodes if n.type == "SHADERTORGB"), None)
        if not emi or not s2r or not emi.inputs[0].is_linked:
            continue
        origem = emi.inputs[0].links[0].from_socket
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.5
        borda = nt.nodes.new("ShaderNodeMath")
        borda.operation = "GREATER_THAN"
        borda.inputs[1].default_value = limiar
        nt.links.new(lw.outputs["Facing"], borda.inputs[0])
        bw = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(s2r.outputs[0], bw.inputs[0])
        aceso = nt.nodes.new("ShaderNodeMath")
        aceso.operation = "GREATER_THAN"
        aceso.inputs[1].default_value = aceso_min      # (Judge v3: with 0,45 the rasante edge almost never lit)
        nt.links.new(bw.outputs[0], aceso.inputs[0])
        vez = nt.nodes.new("ShaderNodeMath")
        vez.operation = "MULTIPLY"
        nt.links.new(borda.outputs[0], vez.inputs[0])
        nt.links.new(aceso.outputs[0], vez.inputs[1])
        f = nt.nodes.new("ShaderNodeMath")
        f.operation = "MULTIPLY"
        f.inputs[1].default_value = forca
        nt.links.new(vez.outputs[0], f.inputs[0])
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        nt.links.new(f.outputs[0], mx.inputs[0])
        nt.links.new(origem, mx.inputs[6])
        mx.inputs[7].default_value = K.lin(cor)
        nt.links.new(mx.outputs[2], emi.inputs[0])
        mat["contraluz"] = True

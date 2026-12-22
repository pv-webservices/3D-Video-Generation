"""2D face over the 3D head, step 3: installs the layers (rosto_camadas.py) in the character material and controls
frame by frame: where the pupils look, the blink and the mouth.

    ctrl = face.install(smash, skeleton, "police", side=0.40)
    face.pose(ctrl, look=(dx, dy), blink=0..1, mouth=0..1)
    face.life(ctrl, i, target=..., blinks=[...]) # look that walks, blinks of 3 frames

The UV "face" is the front projection made in the resting pose, so the layers accompany the head when it rotates.
"""
import math
import os

import bpy

import rosto_mapa

PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rosto")


def _img(nome):
    caminho = os.path.join(PASTA, nome)
    if not os.path.exists(caminho):
        return None
    return bpy.data.images.load(caminho, check_existing=True)


def _camada(nt, uv, img, deslocar=False):
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.extension = "CLIP"
    tex.interpolation = "Linear"
    mapa = None
    if deslocar:
        mapa = nt.nodes.new("ShaderNodeMapping")
        nt.links.new(uv.outputs[0], mapa.inputs[0])
        nt.links.new(mapa.outputs[0], tex.inputs[0])
    else:
        nt.links.new(uv.outputs[0], tex.inputs[0])
    return tex, mapa


def _sobre(nt, base_cor, cor, alfa, fator=None):
    """Put color over base_cor by alpha (sometimes an optional factor, controlled by frame)."""
    if fator is not None:
        mult = nt.nodes.new("ShaderNodeMath")
        mult.operation = "MULTIPLY"
        nt.links.new(alfa, mult.inputs[0])
        mult.inputs[1].default_value = 0.0
        alfa = mult.outputs[0]
        fator.append(mult.inputs[1])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(alfa, mix.inputs[0])
    nt.links.new(base_cor, mix.inputs[6])
    nt.links.new(cor, mix.inputs[7])
    return mix.outputs[2]


def instalar(me, arm, nome, lado=0.40):
    if tem_camadas(nome):
        return instalar_camadas(me, arm, nome, lado)
    pose_antes = arm.data.pose_position
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    rosto_mapa.projetar_rosto(me, arm, lado)
    arm.data.pose_position = pose_antes
    bpy.context.view_layer.update()
    ctrl = {"mapa": None, "piscar": [], "boca": [], "olhos": []}
    for slot in me.material_slots:
        mat = slot.material
        nt = mat.node_tree
        tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE"), None)
        if tex is None:
            continue
        destinos = [l.to_socket for l in tex.outputs[0].links]
        uv = nt.nodes.new("ShaderNodeUVMap")
        uv.uv_map = "rosto"
        cor = tex.outputs[0]
        olhos, branco, pupilas = _img(f"{nome}_olhos.png"), _img(f"{nome}_branco.png"), _img(f"{nome}_pupilas.png")
        if olhos:
            t, _ = _camada(nt, uv, olhos)
            cor = _sobre(nt, cor, t.outputs[0], t.outputs[1], ctrl["olhos"])
            for s in ctrl["olhos"]:
                s.default_value = 1.0
        if pupilas and branco:
            tp, mapa = _camada(nt, uv, pupilas, deslocar=True)
            tb, _ = _camada(nt, uv, branco)
            dentro = nt.nodes.new("ShaderNodeMath")
            dentro.operation = "MULTIPLY"
            nt.links.new(tp.outputs[1], dentro.inputs[0])
            nt.links.new(tb.outputs[1], dentro.inputs[1])
            cor = _sobre(nt, cor, tp.outputs[0], dentro.outputs[0])
            ctrl["mapa"] = mapa
        fechado = _img(f"{nome}_fechado.png")
        if fechado:
            t, _ = _camada(nt, uv, fechado)
            cor = _sobre(nt, cor, t.outputs[0], t.outputs[1], ctrl["piscar"])
        boca = _img(f"{nome}_boca.png")
        if boca:
            t, _ = _camada(nt, uv, boca)
            cor = _sobre(nt, cor, t.outputs[0], t.outputs[1], ctrl["boca"])
        for d in destinos:
            nt.links.new(cor, d)
    return ctrl


def pose(ctrl, olhar=(0.0, 0.0), piscar=0.0, boca=0.0, sobrancelha=0, palpebra=None):
    """look at projection pixels (1024 = face width); blink and mouth from 0 to 1 (new faces: also
    mouth/sobrellha/palpebra by name)."""
    if ctrl.get("novo"):
        return pose_nova(ctrl, olhar, piscar, boca, sobrancelha, palpebra)
    if ctrl.get("mapa") is not None:
        ctrl["mapa"].inputs["Location"].default_value = (-olhar[0] / 1024.0, olhar[1] / 1024.0, 0.0)
    for s in ctrl["piscar"]:
        s.default_value = 1.0 if piscar >= 0.5 else 0.0
    for s in ctrl["boca"]:
        s.default_value = 1.0 if boca >= 0.5 else 0.0


def piscadas(n, inicio=10, media=70, semente=1):
    """Frames where a blink starts (each closes 2 frames): irregular 2 to 4 s intervals."""
    import random
    rnd = random.Random(semente)
    out, f = [], inicio
    while f < n:
        out.append(f)
        f += int(media * rnd.uniform(0.6, 1.4))
    return out


def olhar_passeia(i, semente=0, alcance=10.0):
    """Look alive: Safe and jumps (sacked in 2 frames), never drifts slowly like fish."""
    import random
    rnd = random.Random(semente)
    pontos, f = [(0, (0.0, 0.0))], 0
    while f < i + 60:
        f += rnd.randint(14, 40)
        pontos.append((f, (rnd.uniform(-alcance, alcance), rnd.uniform(-alcance * 0.4, alcance * 0.4))))
    for k in range(len(pontos) - 1):
        f0, p0 = pontos[k]
        f1, p1 = pontos[k + 1]
        if f0 <= i < f1:
            if i >= f1 - 2:                                  # jumps on the last 2 frames
                t = (i - (f1 - 2) + 1) / 2
                return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)
            return p0
    return (0.0, 0.0)


# ------------------------------------------------------------------ new faces: expression layers
BOCAS = ["", "a", "o", "sorriso", "triste", "riso", "neutra", "sorriso_fechado", "sorriso_coberto"]  # (0 = drawing; v9e: "laughs" 420, "neutral"/"sorriso_fechado" 435)
SOBRANCELHAS = ["", "brava", "triste", "surpresa", "contente", "contente_alta"]  # (v9e: "content" 389; "contente_alta", which rises in the decision, 435)
PALPEBRAS = ["", "meio", "feliz"]                   # "palpebra" property index (v9e: "happy", closed eyes arc, 391 rule)
PROPS = {"olhar_x": 0.0, "olhar_y": 0.0, "piscar": 0.0, "palpebra": 0, "boca": 0, "sobrancelha": 0}


def tem_camadas(nome):
    return os.path.exists(os.path.join(PASTA, f"{nome}_camadas.json"))


def _dirigir(socket, dono, prop, expr, caminho_valor="default_value", indice=-1):
    """Driver: the shot value exits the `prop` property of the control bone (posebone) by an expression
    simple (without Python: runs even with offline scripts)."""
    fc = socket.driver_add(caminho_valor) if indice < 0 else socket.driver_add(caminho_valor, indice)
    drv = fc.driver
    drv.type = "SCRIPTED"
    v = drv.variables.new()
    v.name = "p"
    v.type = "SINGLE_PROP"
    v.targets[0].id_type = "OBJECT"
    v.targets[0].id = dono[0]
    v.targets[0].data_path = f'pose.bones["{dono[1]}"]["{prop}"]'
    drv.expression = expr
    return fc


def preparar_controle(arm, nome_osso="controle_rosto"):
    """Face control bone (not deform, son of head) with the properties of expression."""
    if nome_osso not in arm.data.bones:
        bpy.context.view_layer.objects.active = arm
        for o in bpy.context.view_layer.objects:
            o.select_set(o == arm)
        modo = arm.mode
        bpy.ops.object.mode_set(mode="EDIT")
        eb = arm.data.edit_bones
        cab = eb["Head"]
        b = eb.new(nome_osso)
        frente = cab.head + (cab.tail - cab.head) * 0.45
        comp = (cab.tail - cab.head).length
        # in front of the face (the character looks at -Y in the world; in the space of the skeleton, by matrix)
        inv = arm.matrix_world.to_3x3().inverted()
        from mathutils import Vector
        d = inv @ Vector((0, -1, 0))
        d.normalize()
        b.head = frente + d * comp * 0.9
        b.tail = b.head + (cab.tail - cab.head).normalized() * comp * 0.25
        b.parent = cab
        b.use_deform = False
        bpy.ops.object.mode_set(mode=modo if modo != "EDIT" else "OBJECT")
    pb = arm.pose.bones[nome_osso]
    for k, v in PROPS.items():
        if k not in pb:
            pb[k] = v
    ui = pb.id_properties_ui
    ui("olhar_x").update(min=-30.0, max=30.0, description="+ = pupila para a esquerda do personagem (px)")
    ui("olhar_y").update(min=-20.0, max=20.0, description="+ = pupila para baixo (px)")
    ui("piscar").update(min=0.0, max=1.0, description="Closed eye")
    ui("palpebra").update(min=0, max=len(PALPEBRAS) - 1, description="0 open, 1 medium (untrusted), 2 happy (eyes closed in arc)")
    ui("boca").update(min=0, max=len(BOCAS) - 1, description="0 drawing, 1 A, 2 O, 3 smile, 4 sad, 5 laugh, 6 neutral, 7 closed smile, 8 covered smile")
    ui("sobrancelha").update(min=0, max=len(SOBRANCELHAS) - 1, description="0 drawing, 1 brava, 2 sad, 3 surprise, 4 happy, 5 happy high")
    return pb


def instalar_camadas(me, arm, nome, lado):
    """rosto_expressoes.py layers in the material, all controlled by the `controle_rosto` bone."""
    import json
    cfg = json.load(open(os.path.join(PASTA, f"{nome}_camadas.json")))
    pose_antes = arm.data.pose_position
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    rosto_mapa.projetar_rosto(me, arm, lado)
    arm.data.pose_position = pose_antes
    bpy.context.view_layer.update()
    preparar_controle(arm)
    dono = (arm, "controle_rosto")
    ctrl = {"arm": arm, "novo": True, "palpebra_neutra": cfg.get("palpebra_neutra"), "diretos": [], "arvores": []}
    for slot in me.material_slots:
        mat = slot.material
        nt = mat.node_tree
        tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE"), None)
        if tex is None:
            continue
        destinos = [l.to_socket for l in tex.outputs[0].links]
        uv = nt.nodes.new("ShaderNodeUVMap")
        uv.uv_map = "rosto"
        cor = tex.outputs[0]
        for nm in cfg["camadas"]:
            img = _img(f"{nome}_{nm}.png")
            if img is None:
                continue
            if nm == "pupilas":
                tp, mapa = _camada(nt, uv, img, deslocar=True)
                tb, _ = _camada(nt, uv, _img(f"{nome}_branco.png"))
                dentro = nt.nodes.new("ShaderNodeMath")
                dentro.operation = "MULTIPLY"
                nt.links.new(tp.outputs[1], dentro.inputs[0])
                nt.links.new(tb.outputs[1], dentro.inputs[1])
                cor = _sobre(nt, cor, tp.outputs[0], dentro.outputs[0])
                loc = mapa.inputs["Location"]
                _dirigir(loc, dono, "olhar_x", "-p/1024", indice=0)
                _dirigir(loc, dono, "olhar_y", "p/1024", indice=1)
                ctrl["diretos"].append((loc, "olhar", None))
                continue
            t, _ = _camada(nt, uv, img)
            fat = []
            cor = _sobre(nt, cor, t.outputs[0], t.outputs[1], fat)
            if nm == "olhos":
                fat[0].default_value = 1.0
            elif nm == "fechado":
                _dirigir(fat[0], dono, "piscar", "min(max((p-0.5)*1000,0),1)")
                ctrl["diretos"].append((fat[0], "piscar", None))
            elif nm == "meio":
                _dirigir(fat[0], dono, "palpebra", "1-min(abs(p-1),1)")
                ctrl["diretos"].append((fat[0], "palpebra", 1))
            elif nm == "feliz":                                  # (v9e, rule 391) the smile of eyes
                _dirigir(fat[0], dono, "palpebra", "1-min(abs(p-2),1)")
                ctrl["diretos"].append((fat[0], "palpebra", 2))
            elif nm.startswith("sobr_"):
                k = SOBRANCELHAS.index(nm[5:])
                _dirigir(fat[0], dono, "sobrancelha", f"1-min(abs(p-{k}),1)")
                ctrl["diretos"].append((fat[0], "sobrancelha", k))
            elif nm.startswith("boca_"):
                k = BOCAS.index(nm[5:])
                _dirigir(fat[0], dono, "boca", f"1-min(abs(p-{k}),1)")
                ctrl["diretos"].append((fat[0], "boca", k))
        for d in destinos:
            nt.links.new(cor, d)
        ctrl["arvores"].append(nt)
    revalidar(ctrl)
    if cfg.get("palpebra_neutra") == "meio":
        arm.pose.bones["controle_rosto"]["palpebra"] = 1
    return ctrl


def pose_nova(ctrl, olhar=(0.0, 0.0), piscar=0.0, boca=0, sobrancelha=0, palpebra=None):
    """New faces: record the expression in the properties of the control bone (drivers lead to the material).
    mouth/sobrellha/palpebra accept the name ("a", "smile", "brava", "half") or the index."""
    pb = ctrl["arm"].pose.bones["controle_rosto"]
    if isinstance(boca, float) and not isinstance(boca, bool):
        boca = 1 if boca >= 0.5 else 0
    if isinstance(boca, str):
        boca = BOCAS.index(boca) if boca in BOCAS else 0
    if isinstance(sobrancelha, str):
        sobrancelha = SOBRANCELHAS.index(sobrancelha) if sobrancelha in SOBRANCELHAS else 0
    if sobrancelha is None:                          # "without expression" (the drawing); None broke the int() below
        sobrancelha = 0
    if boca is None:
        boca = 0
    if palpebra is None:
        palpebra = 1 if ctrl.get("palpebra_neutra") == "meio" else 0
    elif isinstance(palpebra, str):
        palpebra = PALPEBRAS.index(palpebra) if palpebra in PALPEBRAS else 0
    pb["olhar_x"], pb["olhar_y"] = float(olhar[0]), float(olhar[1])
    pb["piscar"] = float(piscar)
    pb["boca"], pb["sobrancelha"], pb["palpebra"] = int(boca), int(sobrancelha), int(palpebra)
    # also direct in the material: the render shows the expression even if a driver becomes invalid (happens with the
    # second character of the scene: Blender marks the invalid driver in an old review and does not try again)
    vals = {"boca": int(boca), "sobrancelha": int(sobrancelha), "palpebra": int(palpebra)}
    for sock, tipo, k in ctrl.get("diretos", []):
        if tipo == "olhar":
            sock.default_value = (-float(olhar[0]) / 1024.0, float(olhar[1]) / 1024.0, 0.0)
        elif tipo == "piscar":
            sock.default_value = 1.0 if float(piscar) >= 0.5 else 0.0
        else:
            sock.default_value = 1.0 if vals[tipo] == k else 0.0
    revalidar(ctrl)
    ctrl["arm"].update_tag()


def revalidar(ctrl):
    """Ask Blender to try the face drivers again (the invalid warning gets stuck)."""
    for nt in ctrl.get("arvores", []):
        ad = nt.animation_data
        if ad is None:
            continue
        for fc in ad.drivers:
            fc.driver.is_valid = True

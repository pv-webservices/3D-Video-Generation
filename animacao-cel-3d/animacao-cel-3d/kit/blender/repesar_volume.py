"""Better joints: weights by volume + spinning bones + automatic collarbone, in a character of the base.

    SUAVE=0 blender -b -P repesar_volume.py -- exportar levi_jacob   # base_anim/volume/levi_jacob_ossos.npz
    python3 pesos_volume.py base_anim/volume/levi_jacob_ossos.npz base_anim/volume/levi_jacob_pesos.npz \
        base_anim/volume/levi_jacob.json # (optional config: skirt, coat, beard)
    SUAVE=0 blender -b -P repesar_volume.py -- importar levi_jacob   # grava os pesos, cria os ossos de giro

(SUAVE=0: without the group "juntas_suaves" and the smoother modifier, which rig_base.load puts for the film and not
can enter the weights nor be engraved on the .blend; the two steps also refuse to rotate without it.)

The .blend of the previous is in base_anim/v2_desenho/. Then: teste_amplitude.py and folha_amplitude.py.
New bones: <Side>ForeArmTwist (half forearm near wrist, son of forearm) and <Side>ArmTwist
(half arm near shoulder, son of arm) Not written in pose: pose_quadro.apply distributes the spin
forearm (20% in forearm, 70% in the gyrus bone, 100% in hand) and undoes 60% of the arm spin near the shoulder.
"""
import json
import os
import shutil
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_blender as K  # noqa: E402
import rig_base as RB  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(AQUI, "base_anim", "volume")


def _carregar(nome):
    if os.environ.get("SUAVE") != "0":
        raise SystemExit("[volume] Turn with SWEET=0 (the juntas_suaves group cannot enter the weights)")
    cena = K.limpar()
    arm, me, col = RB.carregar(cena, os.path.join(AQUI, "base_anim", f"{nome}.blend"))
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    return cena, arm, me


PERNA = [("UpLeg", "head"), ("UpLeg", "tail"), ("Leg", "tail"), ("Foot", "tail"), ("ToeBase", "tail")]


def simetrizar(arm, me, tol=0.02):
    """Meshy sometimes misses a joint on one side (Jacob's right ankle was 11 cm behind the left).
    For each joint of the leg: if both sides are not mirrors of each other, it is worth the side closest to the center of the
    Work there, mirrored to the other."""
    from mathutils import Vector
    mw = me.matrix_world
    V = np.array([tuple(mw @ v.co) for v in me.data.vertices])
    amw = arm.matrix_world
    inv = amw.inverted()

    def mundo(b, ponta):
        bb = arm.data.bones[b]
        return amw @ (bb.head_local if ponta == "head" else bb.tail_local)

    def erro(p):
        d = np.linalg.norm(V - np.array(p), axis=1)
        perto = V[d < 0.05]
        return np.linalg.norm(perto.mean(0) - np.array(p)) if len(perto) > 5 else 1.0

    trocas = {}
    for parte, ponta in PERNA:
        pl, pr = mundo("Left" + parte, ponta), mundo("Right" + parte, ponta)
        esp = Vector((-pl.x, pl.y, pl.z))
        if (pr - esp).length <= tol:
            continue
        if erro(pl) <= erro(pr):
            trocas[("Right" + parte, ponta)] = esp
        else:
            trocas[("Left" + parte, ponta)] = Vector((-pr.x, pr.y, pr.z))
    if not trocas:
        return []
    bpy.context.view_layer.objects.active = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    feitos = []
    for (osso, ponta), p in trocas.items():
        loc = inv @ p
        if ponta == "head":
            eb[osso].head = loc
        else:
            eb[osso].tail = loc
            for f in eb[osso].children:          # The joint is the head of the son of the leg too
                if f.name.replace("Left", "").replace("Right", "") in ("Leg", "Foot", "ToeBase"):
                    f.head = loc
        feitos.append(f"{osso}.{ponta}")
    bpy.ops.object.mode_set(mode="OBJECT")
    print(f"[volume] juntas espelhadas: {', '.join(feitos)}")
    return feitos


def cor_por_vertice(me):
    """Color of the roasted texture in each vertex (mean corners), 0-1: separates the clothing by color (e.g. shawl)."""
    img, uvn = None, None
    for m in me.data.materials:
        if not m or not m.node_tree:
            continue
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image:
                img = n.image
                ent = n.inputs.get("Vector")
                if ent and ent.is_linked and ent.links[0].from_node.type == "UVMAP":
                    uvn = ent.links[0].from_node.uv_map or None
                break
        if img:
            break
    nv = len(me.data.vertices)
    if img is None:
        return np.zeros((nv, 3), np.float32)
    W_, H_ = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(H_, W_, 4)[..., :3]
    camada = me.data.uv_layers.get(uvn) if uvn else None
    camada = camada or next((u for u in me.data.uv_layers if u.active_render), me.data.uv_layers.active)
    nl = len(me.data.loops)
    uv = np.empty(nl * 2, np.float32)
    camada.data.foreach_get("uv", uv)
    uv = uv.reshape(-1, 2)
    vi = np.empty(nl, np.int64)
    me.data.loops.foreach_get("vertex_index", vi)
    x = np.clip((uv[:, 0] % 1.0) * W_, 0, W_ - 1).astype(np.int64)
    y = np.clip((uv[:, 1] % 1.0) * H_, 0, H_ - 1).astype(np.int64)
    c = px[y, x]
    soma = np.zeros((nv, 3), np.float64)
    np.add.at(soma, vi, c)
    cont = np.bincount(vi, minlength=nv).astype(np.float64)
    return (soma / np.maximum(cont, 1)[:, None]).astype(np.float32)


def exportar(nome):
    os.makedirs(PASTA, exist_ok=True)
    cena, arm, me = _carregar(nome)
    simetrizar(arm, me)
    mw = me.matrix_world
    V = np.array([tuple(mw @ v.co) for v in me.data.vertices], np.float32)
    me.data.calc_loop_triangles()
    T = np.array([tuple(t.vertices) for t in me.data.loop_triangles], np.int32)
    nomes, W = RB._ler_pesos(me)
    cor = cor_por_vertice(me)
    amw = arm.matrix_world
    ossos = [{"nome": b.name, "cabeca": list(amw @ b.head_local), "cauda": list(amw @ b.tail_local),
              "pai": b.parent.name if b.parent else None, "deforma": bool(b.use_deform)} for b in arm.data.bones]
    np.savez_compressed(os.path.join(PASTA, f"{nome}_ossos.npz"), V=V, T=T, grupos=np.array(nomes), W=W,
                        ossos=json.dumps(ossos), cor=cor)
    print(f"[volume] exportado {nome}: {len(V)} vertices, {len(T)} triangles, {len(nomes)} groups")


def criar_giros(arm):
    bpy.context.view_layer.objects.active = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(o == arm)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    for L in ("Left", "Right"):
        for parte, meio in (("ForeArm", "fim"), ("Arm", "comeco")):
            pai = eb[L + parte]
            n = L + parte + "Twist"
            if n in eb:
                eb.remove(eb[n])
            b = eb.new(n)
            m = pai.head + (pai.tail - pai.head) * 0.5
            b.head, b.tail = (m, pai.tail.copy()) if meio == "fim" else (pai.head.copy(), m)
            b.roll = pai.roll
            b.parent = pai
            b.use_connect = False
            b.use_deform = True
    bpy.ops.object.mode_set(mode="OBJECT")
    for L in ("Left", "Right"):
        for parte in ("ForeArm", "Arm"):
            src = arm.data.bones[L + parte]
            dst = arm.data.bones[L + parte + "Twist"]
            for k in ("eixo_z", "direito"):
                if k in src:
                    dst[k] = src[k]


def importar(nome):
    cena, arm, me = _carregar(nome)
    dados = np.load(os.path.join(PASTA, f"{nome}_pesos.npz"))
    nomes = [str(n) for n in dados["grupos"]]
    W = dados["W"]
    simetrizar(arm, me)
    criar_giros(arm)
    RB._escrever_pesos(me, nomes, W, limite=8)        # without cutting in 4: the spinning bone is an additional influence
    for md in me.modifiers:
        if md.type == "ARMATURE":
            md.use_deform_preserve_volume = True
    arm.data["auto_clavicula"] = True
    arm.data["giro_distribuido"] = True
    arm.data["pesos"] = "volume"
    arm.data.pose_position = "POSE"
    destino = os.path.join(AQUI, "base_anim", f"{nome}.blend")
    v2 = os.path.join(AQUI, "base_anim", "v2_desenho")
    os.makedirs(v2, exist_ok=True)
    if not os.path.exists(os.path.join(v2, f"{nome}.blend")):
        shutil.copy2(destino, os.path.join(v2, f"{nome}.blend"))
    for o in list(bpy.data.objects):
        if o not in (arm, me):
            bpy.data.objects.remove(o)
    for lib in list(bpy.data.libraries):
        bpy.data.libraries.remove(lib)
    tmp = destino + ".novo.blend"
    RB.salvar(tmp)
    shutil.move(tmp, destino)
    print(f"[volume] {nome}: recorded volume weights, gyrus bones created; old in base_anim/v2_desenho/")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    {"exportar": exportar, "importar": importar}[args[0]](args[1])

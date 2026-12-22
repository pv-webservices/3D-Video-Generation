"""Rig own (animation base): the body shots advantage of the position of the joints of the Meshy rig; hands earn five
fingers of three phalanges in joints marked on the view of the hand; the weight of the skin is remade by the heat of the bones in the welded mesh,
without the auxiliary bones (head_end, headfront) and with the anatomical axis of each bone stored in the bone itself.

    blinker -b -P rig_base.py -- sheet <rig_meshy.glb> base_anim <prefix> #hand views to mark
    b-p rig_base.py -- <rig_meshy.glb> <saida.blend> <base_anim/x_maos.json> [pasta_conferencia]

Finger joints are hand-marked once per character over the view of each hand (`folha_da_mao`):
finding the fingers alone failed in this mesh (scrapers and fingertips deflect the distance across the surface).

Output: a .blend with character ready. Every plan loads this file (`carregar`), never the generator GLB.
"""
import heapq
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector, kdtree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

DEDOS = ("Thumb", "Index", "Middle", "Ring", "Pinky")
FRENTE = Vector((0.0, -1.0, 0.0))
CIMA = Vector((0.0, 0.0, 1.0))
NAO_DEFORMA = ("head_end", "headfront")


# ---------------------------------------------------------------- mesh
def soldar(malha, dist=0.0004):
    bm = bmesh.new()
    bm.from_mesh(malha.data)
    n0 = len(bm.verts)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=dist)
    bm.to_mesh(malha.data)
    bm.free()
    print(f"[rig] soldar: {n0} -> {len(malha.data.vertices)} vertices")


def soldar_maos(malha, arm, dist=0.0015, raio=0.30):
    """The hand of the Tripo comes with overlapping chips (the skin of the knot of fingers loose upon closing). Stronger weld only there."""
    mw = malha.matrix_world
    centros = [arm.matrix_world @ arm.data.bones[n].head_local for n in ("LeftHand", "RightHand")]
    bm = bmesh.new()
    bm.from_mesh(malha.data)
    n0 = len(bm.verts)
    sel = [v for v in bm.verts if min(((mw @ v.co) - c).length for c in centros) < raio]
    bmesh.ops.remove_doubles(bm, verts=sel, dist=dist)
    bm.to_mesh(malha.data)
    bm.free()
    print(f"[rig] weld hands ({dist * 1000:.1f} mm): {n0} -> {len(malha.data.vertices)} vertices")


def _cor_por_vertice(malha):
    import separar_arma as SA
    cores_f = SA._cor_por_face(malha)
    soma = np.zeros((len(malha.data.vertices), 3))
    n = np.zeros(len(malha.data.vertices))
    for p, c in zip(malha.data.polygons, cores_f):
        for vi in p.vertices:
            soma[vi] += c
            n[vi] += 1
    return soma / np.maximum(n, 1)[:, None]


def _pele(c):
    h, s, v = c
    return (h < 0.08 or h > 0.90) and s > 0.22 and v > 0.22


# ---------------------------------------------------------------- fingers
class _Grafo:
    """Graph of the vertices of the hand, with the vertices duplicated in the seam welded by proximity (1,2 mm)."""

    def __init__(self, P, faces):
        n = len(P)
        kd = kdtree.KDTree(n)
        for i, p in enumerate(P):
            kd.insert(p, i)
        kd.balance()
        pai = list(range(n))

        def raiz(i):
            while pai[i] != i:
                pai[i] = pai[pai[i]]
                i = pai[i]
            return i
        for i, p in enumerate(P):
            for (_, j, _) in kd.find_range(p, 0.0012):
                a, b = raiz(i), raiz(j)
                if a != b:
                    pai[a] = b
        self.no = [raiz(i) for i in range(n)]
        self.viz = {}
        for f in faces:
            for k in range(len(f)):
                a, b = self.no[f[k]], self.no[f[(k + 1) % len(f)]]
                if a == b:
                    continue
                d = (P[a] - P[b]).length
                self.viz.setdefault(a, {})[b] = d
                self.viz.setdefault(b, {})[a] = d
        self.P = P

    def dijkstra(self, fontes):
        dist = {}
        fila = [(0.0, self.no[s]) for s in fontes]
        heapq.heapify(fila)
        while fila:
            d, u = heapq.heappop(fila)
            if u in dist:
                continue
            dist[u] = d
            for w, c in self.viz.get(u, {}).items():
                if w not in dist:
                    heapq.heappush(fila, (d + c, w))
        return dist


def _componentes(nos, viz):
    nos = set(nos)
    vist, comps = set(), []
    for s in nos:
        if s in vist:
            continue
        pilha, comp = [s], []
        while pilha:
            u = pilha.pop()
            if u in vist:
                continue
            vist.add(u)
            comp.append(u)
            pilha.extend(w for w in viz.get(u, {}) if w in nos and w not in vist)
        comps.append(comp)
    return comps


def pontos_da_mao(malha, arm, lado, cores=None):
    """Skin attached near the handle (the largest piece): the points of the hand, in the world."""
    mw = malha.matrix_world
    amw = arm.matrix_world
    L = "Left" if lado == "E" else "Right"
    cot = amw @ arm.data.bones[L + "ForeArm"].head_local
    pulso0 = amw @ arm.data.bones[L + "Hand"].head_local
    eixo = (pulso0 - cot).normalized()
    if cores is None:
        cores = _cor_por_vertice(malha)
    me = malha.data
    P_all = [mw @ v.co for v in me.vertices]
    perto = set()
    for i, p in enumerate(P_all):
        t = (p - pulso0).dot(eixo)
        if -0.06 < t < 0.32 and (p - pulso0).length < 0.30 and _pele(cores[i]):
            perto.add(i)
    faces = [tuple(p.vertices) for p in me.polygons if all(v in perto for v in p.vertices)]
    usados = sorted({v for f in faces for v in f})
    idx = {v: k for k, v in enumerate(usados)}
    P = [P_all[v] for v in usados]
    G = _Grafo(P, [tuple(idx[v] for v in f) for f in faces])
    comps = _componentes(set(G.no), G.viz)
    no_mao = set(max(comps, key=len))
    return [P[k] for k in range(len(P)) if G.no[k] in no_mao]


def quadro_da_mao(pts, arm, lado):
    """Center, length and normal (no signal) of the hand by analyzing components; it serves for the mark view."""
    Pm = np.array([p[:] for p in pts])
    _, _, vt = np.linalg.svd(Pm - Pm.mean(0))
    return Vector(Pm.mean(0)), Vector(vt[0]).normalized(), Vector(vt[2]).normalized()


def juntas_marcadas(marcas, mapa, lado, pts):
    """3D joints from the pixel markings: position in the plane of view and depth in the middle of the hand."""
    mp = mapa[f"{lado}_palma"]
    ctr, dirx, cima, olhar = (Vector(mp[k]) for k in ("centro", "direita", "cima", "olhar"))
    m, W = mp["m_por_px"], mp["W"]
    prof = [((p - ctr).dot(dirx), (p - ctr).dot(cima), (p - ctr).dot(olhar)) for p in pts]
    prof_media = sum(z for _, _, z in prof) / len(prof)

    def em3d(xy):
        x = (xy[0] - W / 2) * m
        y = (W / 2 - xy[1]) * m
        zs = [z for (a, b, z) in prof if (a - x) ** 2 + (b - y) ** 2 < 0.006 ** 2]
        z = (min(zs) + max(zs)) / 2 if len(zs) >= 3 else prof_media
        return ctr + dirx * x + cima * y + olhar * z
    M = marcas[lado]
    juntas = {nome: [em3d(p) for p in M[nome]] for nome in DEDOS}
    vista = M.get("vista", marcas.get("vista_mostra", "costas"))     # image shows palm or back
    normal = olhar if vista == "costas" else -olhar
    return {"juntas": juntas, "pulso": em3d(M["pulso"]), "normal_palma": normal.normalized()}


def folha_da_mao(cena, malha, arm, pasta, prefixo, cores=None, escala=0.34, W=1000):
    """Spelling view of each hand (1000 px) + pixel map -> world, to mark the joints by hand (new character)."""
    import json
    r = cena.render
    r.engine = "BLENDER_WORKBENCH"
    cena.display.shading.light = "STUDIO"
    cena.display.shading.color_type = "TEXTURE"
    r.resolution_x = r.resolution_y = W
    cam = bpy.data.objects.new("cam_mao", bpy.data.cameras.new("cam_mao"))
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = escala
    # only the slice of ±8 cm around the hand plane: leg, pants and boot behind hand (boy, short arm) not
    # They get in the view, and the silhouette is clean for marcar_maos.py
    fatia = float(os.environ.get("MAO_FATIA", "0.08"))
    cam.data.clip_start, cam.data.clip_end = 2.0 - fatia, 2.0 + fatia
    mapa = {}
    for lado in ("E", "D"):
        ctr, _, normal = quadro_da_mao(pontos_da_mao(malha, arm, lado, cores), arm, lado)
        cam.location = ctr + normal * 2.0
        cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Z").to_euler()
        bpy.context.view_layer.update()
        M = cam.matrix_world.to_3x3()
        r.filepath = os.path.join(pasta, f"{prefixo}_mao_{lado}.png")
        bpy.ops.render.render(write_still=True)
        mapa[f"{lado}_palma"] = {"centro": list(ctr), "direita": list(M.col[0]), "cima": list(M.col[1]),
                                 "olhar": list(-M.col[2]), "m_por_px": escala / W, "W": W}
    json.dump(mapa, open(os.path.join(pasta, f"{prefixo}_maos_mapa.json"), "w"), indent=1)


# ---------------------------------------------------------------- skeleton
def montar(cena, glb, marcas, conferencia=None, pesos="meshy"):
    """`marcas`: JSON path of the hand joints (the view map is next door, <prefix>_maos_mapa.json)."""
    import json
    import retarget_hy as RT
    raiz, arm, col, malhas = RT.preparar_alvo(cena, glb)
    malha = malhas[0]
    if arm.parent is not None:                       # the skeleton turns to root (the base .blend does not take the void)
        mw = arm.matrix_world.copy()
        arm.parent = None
        arm.matrix_world = mw
    soldar(malha)
    if os.environ.get("SOLDA_MAO", "1") != "0":
        soldar_maos(malha, arm, float(os.environ.get("SOLDA_MAO_MM", "3")) / 1000)
    cores = _cor_por_vertice(malha)
    M = json.load(open(marcas))
    mapa = json.load(open(marcas.replace("_maos.json", "_maos_mapa.json")))
    maos = {lado: juntas_marcadas(M, mapa, lado, pontos_da_mao(malha, arm, lado, cores)) for lado in ("E", "D")}
    vl = bpy.context.view_layer
    vl.objects.active = arm
    inv = arm.matrix_world.inverted()
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    for lado, info in maos.items():
        L = "Left" if lado == "E" else "Right"
        mao = eb[L + "Hand"]
        juntas = info["juntas"]
        mao.head = inv @ info["pulso"]                     # handle at the center of the sleeve ring
        bases = [juntas[n][0] for n in DEDOS[1:] if n in juntas]
        nucl = sum(bases, Vector()) / len(bases)
        mao.tail = inv @ nucl
        normal_l = (inv.to_3x3() @ info["normal_palma"]).normalized()
        mao.align_roll(normal_l)
        for nome in DEDOS:
            jj = juntas[nome]
            pai = mao
            for k in range(3):
                b = eb.new(f"{L}Hand{nome}{k + 1}")
                b.head = inv @ jj[k]
                b.tail = inv @ jj[k + 1]
                b.parent = pai
                b.use_connect = k > 0
                b.align_roll(normal_l)
                pai = b
    bpy.ops.object.mode_set(mode="OBJECT")
    for n in NAO_DEFORMA:
        if n in arm.data.bones:
            arm.data.bones[n].use_deform = False
    gravar_eixos(arm, {lado: maos[lado]["normal_palma"] for lado in maos})
    nomes0, W0 = _ler_pesos(malha)                    # original weight of Meshy (survivor to welding)
    repesar(arm, malha)
    if pesos == "meshy":
        pesos_meshy_com_dedos(malha, arm, nomes0, W0)
    colar_pesos(malha, arm)
    colar_pesos(malha, arm, raio=0.02, passos=4, sigma=0.01, so_ossos=["LeftHand", "RightHand"])
    if json.load(open(marcas)).get("saia"):
        saia_no_quadril(malha, arm)
    if conferencia:
        os.makedirs(conferencia, exist_ok=True)
        conferir_maos(cena, arm, malha, maos, conferencia)
    return raiz, arm, col, malha


def gravar_eixos(arm, normais):
    """Keeps in each bone the reference axis of the anatomical frame (bone z at rest, in skeleton space)
    And the signs that mirror the right side. The pose per frame (pose_quadro.py) reads only this."""
    inv3 = arm.matrix_world.to_3x3().inverted()
    for b in arm.data.bones:
        n = b.name
        ref = FRENTE
        if "Foot" in n or "Toe" in n:
            ref = CIMA
        if "Hand" in n:
            lado = "E" if n.startswith("Left") else "D"
            ref = normais[lado]
        b["eixo_z"] = list((inv3 @ ref).normalized())
        b["direito"] = 1 if n.startswith("Right") else 0


def _ler_pesos(malha):
    nomes = [g.name for g in malha.vertex_groups]
    W = np.zeros((len(malha.data.vertices), len(nomes)), dtype=np.float32)
    for v in malha.data.vertices:
        for g in v.groups:
            W[v.index, g.group] = g.weight
    return nomes, W


def _escrever_pesos(malha, nomes, W, limite=4):
    malha.vertex_groups.clear()
    grupos = [malha.vertex_groups.new(name=n) for n in nomes]
    ordem = np.argsort(-W, axis=1)[:, :limite]
    for vi in range(W.shape[0]):
        idx = ordem[vi]
        w = W[vi, idx]
        s = w.sum()
        if s <= 1e-6:
            continue
        for gi, wi in zip(idx, w / s):
            if wi > 1e-3:
                grupos[gi].add([vi], float(wi), "REPLACE")


def _parentesco(arm, nomes):
    """Pairs of bones that can mix weight: the same, father and son, grandfather and grandson."""
    idx = {n: i for i, n in enumerate(nomes)}
    K = np.eye(len(nomes), dtype=bool)
    for b in arm.data.bones:
        if b.name not in idx:
            continue
        p = b.parent
        for _ in range(2):
            if p is None:
                break
            if p.name in idx:
                K[idx[b.name], idx[p.name]] = K[idx[p.name], idx[b.name]] = True
            p = p.parent
    return K


def colar_pesos(malha, arm, raio=0.012, passos=2, sigma=0.006, so_ossos=None):
    """The Tripo mesh comes in thousands of loose pieces; the heat of bones does not cross the crack and each piece
    you can have another bone (tear when stirring). average weight with the neighbors in space (not by mesh), only between
    related bones; weightless vertex shots the neighbor's nearest."""
    nomes, W = _ler_pesos(malha)
    K = _parentesco(arm, nomes)
    co = [v.co.copy() for v in malha.data.vertices]
    n = len(co)
    kd = kdtree.KDTree(n)
    for i, p in enumerate(co):
        kd.insert(p, i)
    kd.balance()
    sel = range(n)
    if so_ossos is not None:                         # only vertices whose main bone is on the list
        alvo = np.array([any(nm.startswith(o) for o in so_ossos) for nm in nomes])
        sel = [i for i in range(n) if alvo[W[i].argmax()]]
    viz = {i: kd.find_range(co[i], raio) for i in sel}
    sem = np.where(W.sum(1) < 1e-4)[0]
    for vi in sem:
        for (_, j, _) in sorted(kd.find_range(co[vi], 0.04), key=lambda x: x[2]):
            if W[j].sum() > 1e-4:
                W[vi] = W[j]
                break
    for _ in range(passos):
        dom = W.argmax(1)
        N = W.copy()
        for i in sel:
            acc = np.zeros(W.shape[1], dtype=np.float32)
            tot = 0.0
            di = dom[i]
            for (_, j, d) in viz[i]:
                if not K[di, dom[j]]:
                    continue
                k = math.exp(-(d * d) / (2 * sigma * sigma))
                acc += k * W[j]
                tot += k
            N[i] = acc / tot if tot > 0 else W[i]
        W = N
    _escrever_pesos(malha, nomes, W)
    print(f"[rig] transfer weights: {len(sem)} filled weightless vertices, {passos} Passed on the radius {raio * 100:.1f} cm")


def calor_por_distancia(malha, arm, nomes, Wc, potencia=4.0):
    """When the heat of the bones fails (wraps in pieces: Blender gives up and leaves everything weightless), the weight of each
    hand vertex between hand and fingers leaves the distance to each bone (1/d^4). It serves for separate fingers."""
    import numpy as np
    from mathutils.geometry import intersect_point_line
    mw = malha.matrix_world
    amw = arm.matrix_world
    idx = {nm: i for i, nm in enumerate(nomes)}
    for L in ("Left", "Right"):
        conj = [nm for nm in nomes if nm == L + "Hand" or nm.startswith(L + "Hand")]
        segs = []
        for nm in conj:
            b = arm.data.bones[nm]
            segs.append((idx[nm], amw @ b.head_local, amw @ b.tail_local))
        centro = amw @ arm.data.bones[L + "Hand"].head_local
        for v in malha.data.vertices:
            p = mw @ v.co
            if (p - centro).length > 0.30:
                continue
            ds = []
            for gi, a, b in segs:
                q, t = intersect_point_line(p, a, b)
                t = min(max(t, 0.0), 1.0)
                ds.append((gi, max((p - (a + (b - a) * t)).length, 0.004)))
            w = np.array([1.0 / d ** potencia for _, d in ds])
            w /= w.sum()
            for (gi, _), wi in zip(ds, w):
                Wc[v.index, gi] = wi
    return Wc


def pesos_meshy_com_dedos(malha, arm, nomes0, W0):
    """Body with the original weight of Meshy; the weight of Meshy's hand is divided between the hand and the fingers by the heat."""
    nomes, Wc = _ler_pesos(malha)                     # heat (all new bones)
    if Wc.sum() < 1e-3:
        print("[rig] the heat of bones failed in this mesh: fingers by the distance to the bones")
        Wc = calor_por_distancia(malha, arm, nomes, Wc)
    idx_c = {nm: i for i, nm in enumerate(nomes)}
    W = np.zeros_like(Wc)
    for j, nm in enumerate(nomes0):
        if nm in idx_c and nm not in NAO_DEFORMA:
            W[:, idx_c[nm]] = W0[:, j]
    for L in ("Left", "Right"):
        conj = [idx_c[nm] for nm in nomes if nm == L + "Hand" or nm.startswith(L + "Hand")]
        h = W[:, idx_c[L + "Hand"]].copy()
        calor = Wc[:, conj]
        s = calor.sum(1, keepdims=True)
        parte = np.where(s > 1e-4, calor / np.maximum(s, 1e-6), 0.0)
        parte[:, conj.index(idx_c[L + "Hand"])] += (s[:, 0] <= 1e-4)
        W[:, conj] = h[:, None] * parte
    # the weight Meshy gave to the auxiliary bones goes to the head (above the neck) or to the chest (the badge)
    z_pesc = (arm.matrix_world @ arm.data.bones["neck"].head_local).z
    zs = np.array([(malha.matrix_world @ v.co).z for v in malha.data.vertices])
    for nm in NAO_DEFORMA:
        if nm in nomes0:
            w = W0[:, nomes0.index(nm)]
            W[:, idx_c["Head"]] += np.where(zs > z_pesc, w, 0.0)
            W[:, idx_c["Spine"]] += np.where(zs <= z_pesc, w, 0.0)
    _escrever_pesos(malha, nomes, W)


def saia_no_quadril(malha, arm, fracao_perna=0.2):
    """Long skirt: Tripo models the skirt as a volume only (without leg in) and the rig gave its weight to the legs — in
    Between the hip and the ankle, 75% of the weight of the legs passes to the hip."""
    nomes, W = _ler_pesos(malha)
    idx = {nm: i for i, nm in enumerate(nomes)}
    mw = malha.matrix_world
    amw = arm.matrix_world
    z_quadril = (amw @ arm.data.bones["Hips"].head_local).z
    # to the bar, which is at ankle height (the shoe is from the foot bone and does not change)
    z_tornozelo = min((amw @ arm.data.bones[n].head_local).z for n in ("LeftFoot", "RightFoot")) - 0.03
    pernas = [idx[n] for n in idx if "UpLeg" in n or ("Leg" in n and "Up" not in n)]
    h = idx["Hips"]
    n = 0
    for v in malha.data.vertices:
        z = (mw @ v.co).z
        if not (z_tornozelo < z < z_quadril):
            continue
        tira = W[v.index, pernas] * (1.0 - fracao_perna)
        if tira.sum() > 1e-4:
            W[v.index, pernas] -= tira
            W[v.index, h] += tira.sum()
            n += 1
    _escrever_pesos(malha, nomes, W)
    print(f"[rig] saia: {n} vertices between the hip and ankle passed {int((1 - fracao_perna) * 100)}% of weight "
          f"das pernas para o quadril")


def repesar(arm, malha):
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    mw = malha.matrix_world.copy()
    for md in list(malha.modifiers):
        if md.type == "ARMATURE":
            malha.modifiers.remove(md)
    malha.vertex_groups.clear()
    malha.parent = None
    malha.matrix_world = mw
    bpy.ops.object.select_all(action="DESELECT")
    malha.select_set(True)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    bpy.context.view_layer.objects.active = malha
    bpy.ops.object.vertex_group_limit_total(limit=4)
    bpy.ops.object.vertex_group_normalize_all(lock_active=False)
    for md in malha.modifiers:
        if md.type == "ARMATURE":
            md.use_deform_preserve_volume = True
    arm.data.pose_position = "POSE"
    sem = sum(1 for v in malha.data.vertices if sum(g.weight for g in v.groups) < 1e-3)
    print(f"[rig] peso pelo calor: {len(malha.vertex_groups)} groups, {sem} weightless vertices")


def conferir_maos(cena, arm, malha, maos, pasta):
    """Red balls on the knuckles, hand seen from outside and from below (Workbench)."""
    r = cena.render
    r.engine = "BLENDER_WORKBENCH"
    cena.display.shading.light = "STUDIO"
    cena.display.shading.color_type = "TEXTURE"
    r.resolution_x = r.resolution_y = 600
    mat = bpy.data.materials.new("marca")
    mat.diffuse_color = (1, 0, 0, 1)
    marcas = []
    for b in arm.data.bones:
        if "Hand" in b.name:
            for p in (b.head_local, b.tail_local):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=arm.matrix_world @ p)
                o = bpy.context.active_object
                o.data.materials.append(mat)
                o.show_in_front = True
                marcas.append(o)
    cena.display.shading.color_type = "OBJECT"
    for o in marcas:
        o.color = (1, 0, 0, 1)
    malha.color = (0.85, 0.75, 0.7, 1)
    cam = bpy.data.objects.new("cam_mao", bpy.data.cameras.new("cam_mao"))
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 0.30
    for lado, info in maos.items():
        jj = [p for n in DEDOS for p in info["juntas"][n]]
        ctr = sum(jj, Vector()) / len(jj)
        lado_v = (info["juntas"]["Middle"][3] - info["pulso"]).cross(info["normal_palma"]).normalized()
        for vista, d in (("palma", info["normal_palma"]), ("lado", lado_v)):
            cam.location = ctr + d.normalized() * 2.0
            cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Z").to_euler()
            r.filepath = os.path.join(pasta, f"mao_{lado}_{vista}.png")
            bpy.ops.render.render(write_still=True)
    for o in marcas:
        bpy.data.objects.remove(o)


def salvar(caminho):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(caminho))
    print("[rig] salvo", caminho)


def carregar(cena, blend, col_nome="personagem"):
    """Brings the character ready from a .blend of the base (skeleton + mesh), in a new collection."""
    with bpy.data.libraries.load(blend, link=False) as (src, dst):
        dst.objects = list(src.objects)
    col = bpy.data.collections.new(col_nome)
    cena.collection.children.link(col)
    arm = malha = None
    for o in dst.objects:
        if o is None or o.type not in ("ARMATURE", "MESH"):
            continue
        if o.type == "MESH" and o.name.startswith("marca"):
            continue
        col.objects.link(o)
        if o.type == "ARMATURE":
            arm = o
        elif o.find_armature() is not None or any(md.type == "ARMATURE" for md in o.modifiers):
            malha = o
    bpy.context.view_layer.update()                  # the scale (0,01) only appears in matrix_world after this
    if malha is not None and os.environ.get("SUAVE", "1") != "0":
        suavizar_juntas(malha)
    return arm, malha, col


def grupo_das_juntas(malha, nome="juntas_suaves"):
    """Group of vertices of the joint zones: where the skin divides the weight between bones (maximum weight < 0,9), a little
    The smoothing doesn't work."""
    if nome in malha.vertex_groups:
        return malha.vertex_groups[nome]
    idx_def = {g.index for g in malha.vertex_groups if not g.name.startswith("juntas")}
    n = len(malha.data.vertices)
    w = np.zeros(n)
    for v in malha.data.vertices:
        m = max((g.weight for g in v.groups if g.group in idx_def), default=1.0)
        w[v.index] = min(1.0, max(0.0, (0.92 - m) * 4.0))
    viz = [[] for _ in range(n)]
    for e in malha.data.edges:
        a, b = e.vertices
        viz[a].append(b)
        viz[b].append(a)
    for _ in range(3):
        w = np.array([max(w[i], 0.85 * max((w[j] for j in viz[i]), default=0)) for i in range(n)])
    g = malha.vertex_groups.new(name=nome)
    for i in range(n):
        if w[i] > 0.01:
            g.add([i], float(w[i]), "REPLACE")
    return g


def suavizar_juntas(malha, iteracoes=None, fator=None):
    """Corrective smoothing ("delta mush") after skeleton: smoothes only what the deformation has spoiled (along with
    afina, fold that turns splinter, stretched skin) and returns the detail of the rest mesh. Where the part only rotates
    (head, hand still) doesn't change anything, so the face 2D and texture don't leave the place."""
    if any(md.type == "CORRECTIVE_SMOOTH" for md in malha.modifiers):
        return
    if os.environ.get("SUAVE_MASCARA", "1") == "1":
        grupo_das_juntas(malha)
    md = malha.modifiers.new("suaviza_juntas", "CORRECTIVE_SMOOTH")
    if "juntas_suaves" in malha.vertex_groups:
        md.vertex_group = "juntas_suaves"
    md.iterations = int(iteracoes or os.environ.get("SUAVE_IT", 10))
    md.factor = float(fator or os.environ.get("SUAVE_FATOR", 0.6))
    md.smooth_type = "LENGTH_WEIGHTED"
    md.rest_source = "ORCO"
    md.use_pin_boundary = True


if __name__ == "__main__":
    import kit_blender as K
    args = sys.argv[sys.argv.index("--") + 1:]
    cena = K.limpar()
    if args[0] == "folha":                           # New character: Handsights to Mark Joints
        import retarget_hy as RT
        raiz, arm, col, malhas = RT.preparar_alvo(cena, args[1])
        if arm.parent is not None:
            mw = arm.matrix_world.copy()
            arm.parent = None
            arm.matrix_world = mw
        os.makedirs(args[2], exist_ok=True)
        folha_da_mao(cena, malhas[0], arm, args[2], args[3])
    else:
        raiz, arm, col, malha = montar(cena, args[0], args[2], args[3] if len(args) > 3 else None,
                                       os.environ.get("PESOS", "meshy"))
        salvar(args[1])

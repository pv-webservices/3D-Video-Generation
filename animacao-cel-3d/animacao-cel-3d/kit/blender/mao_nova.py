"""New hand drawn in code: reshape the hand of the character of the base (the Tripo came out with thick and soft fingers, the
stretched texture and the grip turning claw; the author found "the hands strange", 04/12).

The old hand comes out of the mesh (heavy vertices on the bones of the hand and fingers) and enters a hand of clean shapes, attached to the
bones: rounded-chine palm (hand to finger joints) and each phalanx one capsule (3 per finger, thumb with the
thicker base), in the color plated skin of the face, with the character trace on top. Fingers fold as pieces of
cartoon: the joint is the round tip of the capsule, nothing stretches or dents.

    import mao_nova
    objs = mao_nova.install(arm, mesh, "micro_percy", col) # after the Actor (scale and height already placed)
The size comes out of the bones themselves (long of the phalanges and distance between the joints), then it serves any
Base character. MAO_NOVA=0 in the environment keeps the old hand.
"""
import json
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

import kit_blender as K
import plano_policial as P

AQUI = os.path.dirname(os.path.abspath(__file__))
DEDOS = ("Thumb", "Index", "Middle", "Ring", "Pinky")
LADOS = {"E": "Left", "D": "Right"}
# (04/12, v2) the finger skeleton that came from the Tripo is crooked at rest (in Percy the ringar already folds 52° and the minimum 50°,
# each finger to one side: any pose turned claw. Fingers are redone at rest: joints aligned at the tip of the
# palm, straight fingers in a light fan, drawing phalanges (base, middle and tip in 1 : 0,62 : 0,48).
# by finger: (base phalange in fraction of the length of the hand, fan in degrees to the side of the thumb, recoil of the joint
# in fraction of the hand; the average is the longest and the minimum is born further behind), and the relative radius
# (v8b, judge: "long fingers that merge in a row") shorter base phalanges, wider palm
PROP = {"Index": (0.34, 5.0, 0.00, 1.00), "Middle": (0.37, 1.0, 0.02, 1.03), "Ring": (0.35, -3.0, -0.01, 0.98),
        "Pinky": (0.28, -8.0, -0.07, 0.88)}
FALANGES = (1.0, 0.62, 0.48)
POLEGAR = (0.40, 0.30, 0.24)          # metacarpal (fat base), middle and tip, in fraction of the hand
RAIO_POLEGAR = 1.18
# radius of the finger in fraction of the space between joints (0,5 = leaning): thick drawing finger, as in the reference
RAIO_DEDO = 0.42                       # (v8b: 0,47 attached fingers to a paddle)
ESPACO_JUNTAS = 0.28                   # distance between the joints of the fingers, in fraction of the length of the hand
Y_CORTE = -0.10                        # the cut of the old hand at the end of the forearm, before the pivot of the fist (hand fraction)
AFINA = (1.0, 0.88, 0.76)


def _capsula(nome, comp, r0, r1, seg=14, aneis=5):
    """Capsule along +Y, from 0 to `comp`, radius r0 at the base and r1 at the tip, the two round caps."""
    perfil = []
    for i in range(aneis + 1):                       # half the base sphere (the pole in y = -r0)
        a = math.pi / 2 * (1 - i / aneis)
        perfil.append((-r0 * math.sin(a), r0 * math.cos(a)))
    for i in range(1, 4):
        t = i / 4
        perfil.append((comp * t, r0 + (r1 - r0) * t))
    for i in range(0, aneis + 1):                    # half-sphere tip
        a = math.pi / 2 * i / aneis
        perfil.append((comp + r1 * math.sin(a), r1 * math.cos(a)))
    bm = bmesh.new()
    aneis_v = []
    for (y, r) in perfil:
        if r < 1e-6:
            aneis_v.append([bm.verts.new((0.0, y, 0.0))])
        else:
            aneis_v.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), y, r * math.sin(2 * math.pi * k / seg)))
                            for k in range(seg)])
    for a, b in zip(aneis_v[:-1], aneis_v[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for k in range(seg):
                bm.faces.new((a[0], b[(k + 1) % seg], b[k]))
        elif len(b) == 1:
            for k in range(seg):
                bm.faces.new((a[k], a[(k + 1) % seg], b[0]))
        else:
            for k in range(seg):
                bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def _palma(nome, x0, x1, y0, y1, z0, z1, quina, tras=None):
    """Rounded corner box (bevel) at given limits. The back face has the handle size (`tras` = centre x,
    center z, half width, half thickness of the arm cut), for the hand to come out of the arm without step; without `tras`, only one
    A little narrower."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        x = x0 + (v.co.x + 0.5) * (x1 - x0)
        y = y0 + (v.co.y + 0.5) * (y1 - y0)
        z = z0 + (v.co.z + 0.5) * (z1 - z0)
        if v.co.y < 0:
            if tras:
                cx, cz, rx, rz = tras
                x = cx + (1 if v.co.x > 0 else -1) * rx
                z = cz + (1 if v.co.z > 0 else -1) * rz
            else:
                cx = (x0 + x1) / 2
                x = cx + (x - cx) * 0.82
        v.co = Vector((x, y, z))
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=quina, segments=3, affect="EDGES", profile=0.5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def _superelipse(cx, cz, ax, az, n, seg):
    out = []
    for k in range(seg):
        t = 2 * math.pi * k / seg
        c, s_ = math.cos(t), math.sin(t)
        out.append((cx + ax * math.copysign(abs(c) ** (2.0 / n), c), cz + az * math.copysign(abs(s_) ** (2.0 / n), s_)))
    return out


def _palma_loft(nome, secoes, A3, o, L, y_a, y_b, seg=28):
    """Real palm: sections (y, cx, cz, ax, az, n) in the frame of the hand, from the back (within the arm, in the size of the cut)
    to the joints (rounded rectangle), with a dome in front and behind. Mounted in the space of the skeleton and
    heavy on the forearm (behind) and on the hand (in front): the fist folds like skin, without step or frenzy."""
    bm = bmesh.new()
    dg = bm.verts.layers.deform.verify()
    aneis = []
    for (y, cx, cz, ax, az, n) in secoes:
        anel = []
        for (x, z) in _superelipse(cx, cz, ax, az, n, seg):
            v = bm.verts.new(o + A3 @ Vector((x, y, z)))
            u = min(max((y - y_a) / (y_b - y_a), 0.0), 1.0)
            w = u * u * (3 - 2 * u)
            v[dg][0] = 1.0 - w                    # 0 group: forearm
            v[dg][1] = w                          # 1 group: hand
            anel.append(v)
        aneis.append(anel)
    for a, b in zip(aneis[:-1], aneis[1:]):
        for k in range(seg):
            bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    for anel in (aneis[0], aneis[-1]):
        bm.faces.new(anel if anel is aneis[-1] else list(reversed(anel)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    for pl in me.polygons:
        pl.use_smooth = True
    return me


def _material(nome, pele, sombra):
    """Color high from the skin (the same as the face) with the two-tone toon by light, like the rest of the character."""
    s = Vector(K.lin(sombra)[:3])
    c = Vector(K.lin("#%02x%02x%02x" % tuple(pele))[:3])
    sombra_cor = "#%02x%02x%02x" % tuple(int(round(255 * (min(1.0, a * b) ** (1 / 2.2)))) for a, b in zip(c, s))
    return P.mat_chapado(nome, sombra_cor, "#%02x%02x%02x" % tuple(pele), pincel_forca=0.4)


def _pele_do_antebraco(malha, arm, L):
    """(v9c, reviewer: "the hands come out red and read like glove") The skin color of the forearm near the fist, taken from
    body texture: the median of the pixels of the heavy faces on the forearm less than 8 cm from the hand (at rest)
    The face of the big man is red with sunshine; not the arm."""
    import numpy as np
    img = None
    for m in malha.data.materials:
        if m and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0:
                    img = n.image
                    break
        if img:
            break
    uv = malha.data.uv_layers.active
    if img is None or uv is None:
        return None
    grupos = {g.index: g.name for g in malha.vertex_groups}
    alvo = {gi for gi, nm in grupos.items() if nm in (L + "ForeArm", L + "ForeArmTwist")}
    if not alvo:
        return None
    # distances in the WORLD (the skeleton of the Tripo comes in centimeters with 0,01: in its space 8 cm are 8 units)
    mao = arm.matrix_world @ arm.data.bones[L + "Hand"].head_local
    mw = malha.matrix_world
    me = malha.data
    perto = set()
    for v in me.vertices:
        w = sum(g.weight for g in v.groups if g.group in alvo)
        if w >= 0.6 and ((mw @ v.co) - mao).length < 0.08:
            perto.add(v.index)
    if not perto:
        return None
    W, H = img.size
    px = np.asarray(img.pixels[:], dtype=np.float32).reshape(H, W, img.channels)
    cores = []
    for p in me.polygons:
        if all(i in perto for i in p.vertices):
            for li in p.loop_indices:
                u, v_ = uv.data[li].uv
                x = int(min(max(u, 0.0), 0.9999) * W)
                y = int(min(max(v_, 0.0), 0.9999) * H)
                cores.append(px[y, x, :3])
    if len(cores) < 8:
        return None
    c = np.median(np.array(cores), axis=0)
    if img.colorspace_settings.name == "sRGB":
        return [int(round(255 * float(k))) for k in c]
    return [int(round(255 * (float(k) ** (1 / 2.2)))) for k in c]


def _matiz(c):
    """Hue in degrees of a color [r, g, b] from 0 to 255."""
    import colorsys
    return 360.0 * colorsys.rgb_to_hsv(*(x / 255.0 for x in c[:3]))[0]


def _pele_do_rosto(nome):
    try:
        return json.load(open(os.path.join(AQUI, "rosto", f"{nome}_camadas.json")))["pele"]
    except Exception:
        return [236, 160, 150]


def _tirar_mao_velha(malha, arm, L, A3, o, Hm, y_corte):
    """Cut the old mesh hand in a straight plane on the handle (y_corte on the hand frame, at rest), only in the heavy region
    the bones of the hand and fingers, and closes the hole (open edge drew a dash cut off the fist)
    in the hand frame: (center x, center z, half width, half thickness), or None."""
    grupos = {g.index for g in malha.vertex_groups if g.name == L + "Hand" or
              (g.name.startswith(L + "Hand") and any(d in g.name for d in DEDOS))}
    if not grupos:
        return None
    me = malha.data
    bm = bmesh.new()
    bm.from_mesh(me)
    deform = bm.verts.layers.deform.verify()

    def peso(v):
        return sum(w for gi, w in v[deform].items() if gi in grupos)
    Ma = arm.matrix_world.inverted() @ malha.matrix_world        # mesh -> skeleton
    Mi = Ma.inverted()
    co = Mi @ (o + A3 @ Vector((0.0, y_corte, 0.0)))
    no = (Mi.to_3x3() @ (A3 @ Vector((0.0, 1.0, 0.0)))).normalized()
    regiao = [f for f in bm.faces if any(peso(v) >= 0.15 for v in f.verts)]
    if regiao:
        geom = list(set(regiao) | {e for f in regiao for e in f.edges} | {v for f in regiao for v in f.verts})
        bmesh.ops.bisect_plane(bm, geom=geom, dist=1e-6, plane_co=co, plane_no=no, clear_outer=True)
    sobra = [v for v in bm.verts if (v.co - co).dot(no) > 1e-5 and peso(v) >= 0.3]
    if sobra:
        bmesh.ops.delete(bm, geom=sobra, context="VERTS")
    Ai = A3.transposed()

    def no_punho(v):                     # near the plane of the cut E near the axis of the hand (not the collar, not the bar)
        q = Ai @ (Ma @ v.co - o)
        return abs(q.y - y_corte) < 0.03 * Hm and math.hypot(q.x, q.z) < 0.7 * Hm
    borda = [e for e in bm.edges if e.is_boundary and all(no_punho(v) for v in e.verts)]
    anel = {v for e in borda for v in e.verts}
    res = None
    if len(anel) >= 6:
        pts = [Ai @ (Ma @ v.co - o) for v in anel]
        xs = [p.x for p in pts]
        zs = [p.z for p in pts]
        res = ((max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2, (max(xs) - min(xs)) / 2, (max(zs) - min(zs)) / 2)
        try:
            bmesh.ops.holes_fill(bm, edges=borda, sides=0)
        except Exception:
            pass
    bm.to_mesh(me)
    bm.free()
    me.update()
    return res


def _presa_ao_osso(o, arm, osso, M_mundo):
    o.parent = arm
    o.parent_type = "BONE"
    o.parent_bone = osso
    bpy.context.view_layer.update()
    o.matrix_world = M_mundo


def _quadro_mao(arm, L):
    mao = arm.data.bones[L + "Hand"]
    y = (mao.tail_local - mao.head_local).normalized()
    z = Vector(mao.get("eixo_z", (0.0, 0.0, 1.0)))
    z = (z - y * z.dot(y)).normalized()
    x = y.cross(z).normalized()
    return Matrix((x, y, z)).transposed(), mao.head_local.copy(), mao.length, z


def _regularizar(arm, L):
    """Remakes the bones of the fingers at rest (edition mode): together in line at the tip of the palm, equally spaced,
    straight fingers in fan, drawing phalanges; thumb comes out of the same spot, straight, diagonally from the palm. All bones
    the fingers get the eixo_z of the hand (the fold goes to the palm side). Returns the space between the joints."""
    bones = arm.data.bones
    nomes = {d: [f"{L}Hand{d}{k}" for k in (1, 2, 3)] for d in DEDOS}
    if any(n not in bones for ns in nomes.values() for n in ns):
        return None
    A, o, H, z = _quadro_mao(arm, L)
    Ai = A.transposed()
    cab = {d: Ai @ (bones[nomes[d][0]].head_local - o) for d in DEDOS}
    sx = 1.0 if cab["Index"].x > cab["Pinky"].x else -1.0
    xc = (cab["Index"].x + cab["Pinky"].x) / 2
    # space between the joints by the length of the hand (the Tripo varied too much: in Jacob the fingers were leaving 1 cm wires)
    esp = ESPACO_JUNTAS * H
    yk = sum(cab[d].y for d in DEDOS[1:]) / 4
    zc = sum(cab[d].z for d in DEDOS[1:]) / 4
    plano = {}
    for i, d in enumerate(DEDOS[1:]):
        f1, leque, recuo, _r = PROP[d]
        c = Vector((xc + sx * esp * (1.5 - i), yk + recuo * H, zc))
        dv = Vector((sx * math.tan(math.radians(leque)), 1.0, 0.0)).normalized()
        plano[d] = (c, [dv] * 3, [f1 * H * k for k in FALANGES])
    d1 = Vector((0.70 * sx, 0.62, 0.24)).normalized()          # the thumb resting is ~45°, just ahead of the palm
    d2 = Vector((0.45 * sx, 0.85, 0.24)).normalized()
    plano["Thumb"] = (cab["Thumb"], [d1, d2, d2], [k * H for k in POLEGAR])
    vl = bpy.context.view_layer
    ativo = vl.objects.active
    esc = (arm.hide_viewport, arm.hide_get())
    arm.hide_viewport = False
    arm.hide_set(False)
    vl.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.data.edit_bones
    for d, (c, dirs, comps) in plano.items():
        for n in nomes[d]:
            eb[n].use_connect = False
        pnt = o + A @ c
        for k, n in enumerate(nomes[d]):
            e = eb[n]
            e.head = pnt
            pnt = pnt + (A @ dirs[k]) * comps[k]
            e.tail = pnt
            e.align_roll(z)
            if k > 0:
                e.use_connect = True
    bpy.ops.object.mode_set(mode="OBJECT")
    for ns in nomes.values():
        for n in ns:
            arm.data.bones[n]["eixo_z"] = list(z)
    arm.hide_viewport, _ = esc
    arm.hide_set(esc[1])
    vl.objects.active = ativo
    return esp


def _punho(arm, malha, L, A3, o, Hm):
    """The edge of the arm that remains after taking off the old hand (cut and with border trace) is covered by a
    handle: flattened capsule attached to hand, the size of the forearm tip, which enters 0,6 radius in the arm and goes to the
    palm. Return (y0, y1, rx, rz) in the hand frame, or None."""
    me = malha.data
    bm = bmesh.new()
    bm.from_mesh(me)
    Ma = arm.matrix_world.inverted() @ malha.matrix_world
    Ai = A3.transposed()
    pts = []
    for v in bm.verts:
        if not v.is_boundary:
            continue
        p = Ai @ (Ma @ v.co - o)
        if -0.6 * Hm < p.y < 0.5 * Hm and math.hypot(p.x, p.z) < 0.6 * Hm:
            pts.append(p)
    bm.free()
    if len(pts) < 6:
        return None
    cx = sum(p.x for p in pts) / len(pts)
    cz = sum(p.z for p in pts) / len(pts)
    rx = sorted(abs(p.x - cx) for p in pts)[int(0.9 * (len(pts) - 1))] * 1.06
    rz = sorted(abs(p.z - cz) for p in pts)[int(0.9 * (len(pts) - 1))] * 1.06
    ys = sorted(p.y for p in pts)
    return (ys[0] - 0.6 * max(rx, rz), max(ys[-1], 0.0) + 0.15 * Hm, cx, cz, rx, rz)


def instalar(arm, malha, nome, col, sombra="#eceef6"):
    """Switch both hands. Returns new objects (palm and phalanges) already in the character collection."""
    if os.environ.get("MAO_NOVA", "1") != "1":
        return []
    pele = _pele_do_rosto(nome)
    pos0 = arm.data.pose_position
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    try:
        braco = _pele_do_antebraco(malha, arm, "Right")
    except Exception as e:                                  # (without texture or group: the face is left)
        print(f"[mao] {nome}: without the forearm color ({e})")
        braco = None
    print(f"[mao] {nome}: face skin {pele}, forearm {braco}")
    # only if the sample looks like skin (in Levi and the old forearm is inside the sleeve of the coat: gray, brown)
    if braco and braco[0] > 170 and braco[0] - braco[2] > 50 and braco[0] >= braco[1]:
        # (Judge T11 v3, E61) and only if her hue is <= 5° of the skin of the face: in Édouard the sample would come out salmon
        # (#f6b197, 16°) and the forearm rendered is the rose of the face (#eb9794, 2°); the hand reads glove with seam on the handle
        dm = abs((_matiz(braco) - _matiz(pele) + 180.0) % 360.0 - 180.0)
        if dm <= 5.0:
            pele = braco
        else:
            print(f"[mao] {nome}: sample of forearm refused (matisfied to {dm:.1f}Face °): the face remains")
    mat = _material(f"mao_{nome}", pele, sombra)
    objs = []
    for lado, L in LADOS.items():
        if L + "Hand" not in arm.data.bones:
            continue
        A3_0, o_0, H_0, _z = _quadro_mao(arm, L)
        corte = _tirar_mao_velha(malha, arm, L, A3_0, o_0, H_0, Y_CORTE * H_0)
        esp_j = _regularizar(arm, L)
        if esp_j is None:
            continue
        bpy.context.view_layer.update()
        mw = arm.matrix_world
        A3, o, Hm, z = _quadro_mao(arm, L)
        A = A3.to_4x4()
        A.translation = o
        Ainv = A.inverted()
        cab = {d: Ainv @ arm.data.bones[f"{L}Hand{d}1"].head_local for d in DEDOS[1:]}
        r = RAIO_DEDO * esp_j
        xs = [c.x for c in cab.values()]
        yk = max(c.y for c in cab.values())
        zc = sum(c.z for c in cab.values()) / len(cab)
        esp = 2.5 * r                                  # thick palm (drawing glove)
        W2 = (max(xs) - min(xs)) / 2 + 1.05 * r          # half width of palm on joints
        xcp = (max(xs) + min(xs)) / 2
        e2 = esp / 2
        y_k = yk - 0.1 * r
        yc = Y_CORTE * Hm
        if corte:
            cx, cz, rx, rz = corte
        else:
            cx, cz, rx, rz = xcp, zc, 0.8 * W2, 1.3 * e2
        def mist(t, a, b):
            return a + (b - a) * t
        secoes = [(yc - 0.12 * Hm, cx, cz, rx * 0.92, rz * 0.92, 2.2),       # inside the arm (hidden)
                  (yc - 0.02 * Hm, cx, cz, rx * 1.00, rz * 1.00, 2.3),
                  (yc + 0.04 * Hm, cx, cz, rx * 1.00, rz * 1.00, 2.4)]          # covers the cutting cap
        for t in (0.35, 0.65):
            yy = mist(t, yc + 0.04 * Hm, y_k)
            secoes.append((yy, mist(t, cx, xcp), mist(t, cz, zc), mist(t, rx, W2), mist(t, rz, e2), mist(t, 2.4, 3.6)))
        secoes.append((y_k, xcp, zc, W2, e2, 3.8))
        for f, dy in ((0.88, 0.35), (0.62, 0.62), (0.25, 0.80)):            # joint dome
            secoes.append((y_k + dy * r, xcp, zc, W2 * f, e2 * f, 3.8))
        me = _palma_loft(f"palma_{nome}_{lado}", secoes, A3, o, L, yc - 0.10 * Hm, yc + 0.22 * Hm)
        o_p = bpy.data.objects.new(me.name, me)
        o_p.data.materials.append(mat)
        col.objects.link(o_p)
        o_p.vertex_groups.new(name=L + "ForeArm")
        o_p.vertex_groups.new(name=L + "Hand")
        o_p.parent = arm
        o_p.matrix_parent_inverse.identity()
        o_p.matrix_basis.identity()
        md = o_p.modifiers.new("esqueleto", "ARMATURE")
        md.object = arm
        objs.append(o_p)
        for d in DEDOS:
            r0 = r * (RAIO_POLEGAR if d == "Thumb" else PROP[d][3])
            for k in (1, 2, 3):
                b = arm.data.bones.get(f"{L}Hand{d}{k}")
                if b is None:
                    continue
                ra = r0 * AFINA[k - 1]
                rb = r0 * (AFINA[k] if k < 3 else AFINA[2] * 0.94)
                comp = b.length if k < 3 else max(b.length - 0.45 * rb, 0.3 * b.length)
                me = _capsula(f"dedo_{nome}_{lado}_{d}{k}", comp, ra, rb)
                o_d = bpy.data.objects.new(me.name, me)
                o_d.data.materials.append(mat)
                col.objects.link(o_d)
                _presa_ao_osso(o_d, arm, b.name, mw @ b.matrix_local)
                objs.append(o_d)
    arm.data.pose_position = pos0
    bpy.context.view_layer.update()
    for ob in objs:
        ob["sem_colisao"] = False
        ob["mao_nova"] = True
    return objs

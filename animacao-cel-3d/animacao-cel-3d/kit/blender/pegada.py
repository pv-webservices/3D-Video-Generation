"""Footprints and objects held in the hand (refine v8, 200-242) rules: the object that someone uses is held by the first hand
the last frame, and the pose is measured by the point that holds (the clamp or the middle of the fist closed), not by the palm.

Local reference of the poses of reach: +X = the left of the character, -Y = the front, Z = the height of the ground.

    import footprints PG_
    PG_.registrar_ponto(pers, xy, heading, "jacob_bate", "D", (-0.20, -0.28, 1.01), point=PG_.punho_mundo,
                        catch="fist", normal=(0.2, 0, -1))
    loc = PG_.learn(martelo, pers.arm, "RightHand") # in the reference table
    PG_.follow( hammer, pers.arm, "RightHand", loc) # on every frame (por_quadro)
"""
import math
import os

import bpy
from mathutils import Matrix, Vector

import pose_quadro as PQ
import poses_prontas as PP

OSSO_MAO = {"E": "LeftHand", "D": "RightHand"}


def local_de(xy, rumo, p):
    """World point in the range poses framework (`xy` = where the hip is, `rumo` in degrees)."""
    r = math.radians(rumo)
    frente = Vector((math.sin(r), -math.cos(r)))
    esquerda = Vector((math.cos(r), math.sin(r)))
    d = Vector((p[0] - xy[0], p[1] - xy[1]))
    return [round(d.dot(esquerda), 4), round(-d.dot(frente), 4), round(p[2], 4)]


def mundo_de(xy, rumo, loc):
    """The inverse of local_de."""
    r = math.radians(rumo)
    frente = Vector((math.sin(r), -math.cos(r)))
    esquerda = Vector((math.cos(r), math.sin(r)))
    d = esquerda * loc[0] - frente * loc[1]
    return Vector((xy[0] + d.x, xy[1] + d.y, loc[2]))


def superficie_frente(pers, PX, rumo, pontos_xz, pose=None):
    """(rule 381) The front of the character's clothing (or body): for each (x_local, z) launches a front beam to
    back against his meshes (without the new hand parts) in the `pose` pose and returns the first touch y_local (None
    If you don't touch it, the target of a hand on your own body leaves here, with the palm 1-1,5 cm out: with the target chosen
    In the eye, the hand of the s20 was behind the flap of the coat and it was gone inside."""
    from mathutils.bvhtree import BVHTree
    if pose:
        pers._cache.pop(pose, None)
        pers.pose(pose)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    malhas = []
    for o in bpy.data.objects:
        if o.type != "MESH" or o.get("mao_nova") or o.hide_render:
            continue
        p_ = o
        while p_ is not None and p_.type != "ARMATURE":
            p_ = p_.parent
        if p_ is pers.arm:
            malhas.append(o)
    arvores = [(o, BVHTree.FromObject(o, dg), o.matrix_world.inverted()) for o in malhas]
    out = []
    for x, z in pontos_xz:
        a = Vector(mundo_de(PX, rumo, (x, -1.0, z)))
        b = Vector(mundo_de(PX, rumo, (x, 0.6, z)))
        melhor = None
        for o, t, inv in arvores:
            a_, b_ = inv @ a, inv @ b
            d = b_ - a_
            hit = t.ray_cast(a_, d.normalized(), d.length)
            if hit[0] is not None:
                yl = local_de(PX, rumo, tuple(o.matrix_world @ hit[0]))[1]
                melhor = yl if melhor is None else min(melhor, yl)
        out.append(melhor)
    return out


def palma_ponto(arm, lado):
    """The middle of the palm (for `registrar_ponto` of a hand splattered on a surface)."""
    return PQ.palma_mundo(arm, lado)[0]


def registrar(nome, juntas=None, maos=None, alcance=None, rosto=None, base="parado"):
    """New pose in PP.POSE (the movement only solves pose range with name)."""
    p = {"descricao": nome, "juntas": dict(PP.POSES[base]["juntas"]) if base else {},
         "maos": dict(PP.POSES[base].get("maos", {})) if base else {}}
    p["juntas"].update(juntas or {})
    p["maos"].update(maos or {})
    if alcance:
        p["alcance"] = alcance
    if rosto:
        p["rosto"] = rosto
    PP.POSES[nome] = p
    return nome


def quadro_da_mao(arm, lado):
    """Reference of palm in the world: origin in the middle of the palm, Z = normal of the palm, Y = for fingers."""
    pb = arm.pose.bones[OSSO_MAO[lado]]
    c, n = PQ.palma_mundo(arm, lado)
    mw = arm.matrix_world
    y = (mw @ pb.tail - mw @ pb.head).normalized()
    y = (y - n * y.dot(n)).normalized()
    x = y.cross(n).normalized()
    m = Matrix((x, y, n)).transposed().to_4x4()
    m.translation = c
    return m


def pinca_mundo(arm, lado):
    """The point between the tip of the thumb and the index finger (where the clamp holds)."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    return (mw @ arm.pose.bones[L + "HandIndex3"].tail + mw @ arm.pose.bones[L + "HandThumb3"].tail) / 2


def punho_mundo(arm, lado):
    """The middle of the fist closed (where a handle passes): between the palm and the second medium phalange."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    c, n = PQ.palma_mundo(arm, lado)
    m2 = mw @ arm.pose.bones[L + "HandMiddle2"].head
    return (c + m2) / 2 + n * 0.006


def pontas_mundo(arm, lado):
    """The middle of the indicator tips, medium and ring (bone; skin stays ~9 mm beyond, rule 333), for MEDIR. Do not use
    as `ponto=` of support hand: the solver lays his hand aside to take the tip to the target (rule 344)."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    return sum((mw @ arm.pose.bones[L + d].tail for d in ("HandIndex3", "HandMiddle3", "HandRing3")), Vector()) / 3


def lado_polegar(arm, lado):
    """Direction (world, unit) of the thumb side along the shaft of the handle (the cable comes out here)."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    m = quadro_da_mao(arm, lado)
    x = m.col[0].to_3d()
    pp = mw @ arm.pose.bones[L + "HandThumb1"].head
    return x if (pp - m.translation).dot(x) > 0 else -x


def registrar_ponto(pers, PX, rumo, nome, lado, alvo_local, ponto=pinca_mundo, pega="pinca", normal=None,
                    normal_local=None, peso_normal=0.5, juntas=None, maos_extra=None, voltas=5, alcance_extra=None,
                    rosto=None, base="parado", forca=1.0):
    """Post with the SECURITY POINT on the target (the clamp or the middle of the fist): the range points to the palm, then solves, measures
    where the point was and corrects the aim until 5 mm (without this the object was 12-26 cm away from the fingers)."""
    alvo = list(alvo_local)
    mira = list(alvo_local)
    err = [0.0, 0.0, 0.0]
    for _ in range(voltas):
        alc = {"local": [round(v, 4) for v in mira], "peso_normal": peso_normal, "mira": True}
        if normal:
            alc["normal"] = list(normal)
        if normal_local:
            alc["normal_local"] = list(normal_local)
        maos = {lado: {"pega": pega, "forca": forca}}
        maos.update(maos_extra or {})
        alcs = {lado: alc}
        alcs.update(alcance_extra or {})
        registrar(nome, juntas=juntas, maos=maos, alcance=alcs, rosto=rosto, base=base)
        pers._cache.pop(nome, None)
        pers.pose(nome)
        bpy.context.view_layer.update()
        pin = local_de(PX, rumo, tuple(ponto(pers.arm, lado)))
        err = [a - b for a, b in zip(alvo, pin)]
        if max(abs(e) for e in err) < 0.005:
            break
        mira = [m + e for m, e in zip(mira, err)]
    e_ = max(abs(e) for e in err)
    print(f"[pegada] {nome}: Final error {e_ * 100:.1f} cm (mir) {[round(v, 3) for v in mira]})")
    if e_ > 0.03:                                  # what is worth is the point that holds (the aim passes from the target purpose)
        print(f"[pegada] AVISO {nome}: the point of the hand {lado} the {e_ * 100:.0f} cm of target")
    return nome


DEDOS_NOMES = ("polegar", "indicador", "medio", "anelar", "minimo")


def com_mao(pers, nome, lado, pega, forca=1.0, abre=None, juntas=None):
    """The `nome` pose already resolved (arm, trunk, head equal) with another footprint in hand `lado`: to release a
    object without moving the arm (hand opens on the cable and only then leaves; rule 343). `abre`: finger removal (0 =
    together); `juntas`: angles that exchange over (e.g.: {"mao.D": [22, 0, 0]}, the fist flexed from the raised hand,
    349 rule. Returns a dict to `chave`."""
    import copy
    p = copy.deepcopy(pers.resolvida(nome) if isinstance(nome, str) else nome)   # name or pose already mounted (link)
    p["juntas"] = {k: v for k, v in p.get("juntas", {}).items()
                   if not (k.endswith("." + lado) and k.split(".")[0].rstrip("123") in DEDOS_NOMES)}
    p["juntas"].update({k: list(v) for k, v in (juntas or {}).items()})
    m = {"pega": pega, "forca": forca}
    if abre is not None:
        m["abre"] = abre
    p.setdefault("maos", {})[lado] = m
    return p


def pega_juntas(lado, pega, forca=1.0):
    """Fingers of a ready-to-take (for a layer over the pose)."""
    return dict(PQ.expandir_maos({"maos": {lado: {"pega": pega, "forca": forca}}}))


def osso_mundo(arm, osso):
    return arm.matrix_world @ arm.pose.bones[osso].matrix


def prender(obj, arm, osso):
    """Object matrix in the bone space, in the current frame (the frame of reference of the footprint)."""
    bpy.context.view_layer.update()
    return osso_mundo(arm, osso).inverted() @ obj.matrix_world


def seguir(obj, arm, osso, local):
    """Put the object in its place in his hand (call on every frame, after applying the pose)."""
    obj.matrix_world = osso_mundo(arm, osso) @ local


def matriz_eixos(origem, x=None, y=None, z=None):
    """Matrix with origin and two axes given (the third exits the vector product); the axes are orthogonalized in the
    order in which they come (the first given commands)."""
    ex = Vector(x).normalized() if x is not None else None
    ey = Vector(y).normalized() if y is not None else None
    ez = Vector(z).normalized() if z is not None else None
    if ex is not None and ez is not None:
        ey = ez.cross(ex).normalized()
        ez = ex.cross(ey).normalized()
    elif ex is not None and ey is not None:
        ez = ex.cross(ey).normalized()
        ey = ez.cross(ex).normalized()
    elif ey is not None and ez is not None:
        ex = ey.cross(ez).normalized()
        ez = ex.cross(ey).normalized()
    m = Matrix((ex, ey, ez)).transposed().to_4x4()
    m.translation = Vector(origem)
    return m


def registrar_agachado(pers, nome, coxa, juntas=None, maos=None, rosto=None, base="parado", voltas=14):
    """Stitching with the feet in place: given the flexion of the thigh (degrees), finds the knee and ankle of each leg
    that leave the ankle in the same position forward (in relation to the hip) and flat foot. The height comes alone:
    the movement puts the feet on the ground in every frame (`aterrar`), then the root descends with the knees."""
    arm = pers.arm

    def osso(n):
        return arm.matrix_world @ arm.pose.bones[n].head

    fwd = arm.matrix_world.to_3x3() @ Vector((0, -1, 0))
    fwd.z = 0
    fwd.normalize()
    pers._cache.pop(base, None)
    pers.pose(base)
    bpy.context.view_layer.update()
    ref = {}
    for l, L in (("E", "Left"), ("D", "Right")):
        a, t = osso(L + "Foot"), osso(L + "ToeBase")
        ref[l] = (a.dot(fwd), t.z - a.z)
    q = {l: [2.0 * coxa, coxa] for l in ("E", "D")}          # [Knee, ankle]

    def aplica(qq):
        jj = dict(juntas or {})
        for l in ("E", "D"):
            jj[f"coxa.{l}"] = [float(coxa), 0.0, 0.0]
            jj[f"canela.{l}"] = [round(qq[l][0], 2), 0.0, 0.0]
            jj[f"pe.{l}"] = [round(qq[l][1], 2), 0.0, 0.0]
        registrar(nome, juntas=jj, maos=maos, rosto=rosto, base=base)
        pers._cache.pop(nome, None)
        pers.pose(nome)
        bpy.context.view_layer.update()

    def res():
        out = {}
        for l, L in (("E", "Left"), ("D", "Right")):
            a, t = osso(L + "Foot"), osso(L + "ToeBase")
            out[l] = [a.dot(fwd) - ref[l][0], (t.z - a.z) - ref[l][1]]
        return out

    r0 = None
    for _ in range(voltas):
        aplica(q)
        r0 = res()
        if max(abs(v) for l in r0 for v in r0[l]) < 0.005:
            break
        J = {l: [[0.0, 0.0], [0.0, 0.0]] for l in q}
        for k in range(2):
            qp = {l: list(q[l]) for l in q}
            for l in qp:
                qp[l][k] += 2.0
            aplica(qp)
            r1 = res()
            for l in q:
                J[l][0][k] = (r1[l][0] - r0[l][0]) / 2.0
                J[l][1][k] = (r1[l][1] - r0[l][1]) / 2.0
        for l in q:
            (a, b), (c, d) = J[l]
            det = a * d - b * c
            if abs(det) < 1e-12:
                continue
            dx = -(d * r0[l][0] - b * r0[l][1]) / det
            dy = -(-c * r0[l][0] + a * r0[l][1]) / det
            q[l][0] += max(-15.0, min(15.0, dx))
            q[l][1] += max(-15.0, min(15.0, dy))
    aplica(q)
    r0 = res()
    print(f"[pegada] {nome}: thigh {coxa}, knee E {q['E'][0]:.1f} D {q['D'][0]:.1f}, ankle E {q['E'][1]:.1f} "
          f"D {q['D'][1]:.1f}; erro {max(abs(v) for l in r0 for v in r0[l]) * 100:.1f} cm")
    return nome


def registrar_duas_pincas(pers, PX, rumo, nome, alvos, normais=None, pega="pinca", peso_normal=0.4, juntas=None,
                          voltas=6, rosto=None, base="parado", ponto=None):
    """The two hands holding the same object (paper by the edges, pants by the waist): corrects the sight of both palms
    together until the two clamps are left at 5 mm of targets (places)."""
    ponto = ponto or pinca_mundo
    mira = {l: list(v) for l, v in alvos.items()}
    err = {l: [0.0, 0.0, 0.0] for l in alvos}
    for _ in range(voltas):
        alc = {}
        for l in alvos:
            a = {"local": [round(v, 4) for v in mira[l]], "peso_normal": peso_normal, "mira": True}
            if normais and normais.get(l):
                a["normal_local"] = list(normais[l])
            alc[l] = a
        registrar(nome, juntas=juntas, maos={l: {"pega": pega} for l in alvos}, alcance=alc, rosto=rosto, base=base)
        pers._cache.pop(nome, None)
        pers.pose(nome)
        bpy.context.view_layer.update()
        pior = 0.0
        for l in alvos:
            pin = local_de(PX, rumo, tuple(ponto(pers.arm, l)))
            err[l] = [a - b for a, b in zip(alvos[l], pin)]
            pior = max(pior, max(abs(e) for e in err[l]))
        if pior < 0.005:
            break
        for l in alvos:
            mira[l] = [m + e for m, e in zip(mira[l], err[l])]
    print(f"[pegada] {nome}: Final error " + ", ".join(f"{l} {max(abs(e) for e in err[l]) * 100:.1f} cm" for l in alvos))
    for l in alvos:
        if max(abs(e) for e in err[l]) > 0.03:
            print(f"[pegada] AVISO {nome}: the point of the hand {l} the {max(abs(e) for e in err[l]) * 100:.0f} cm of target")
    return nome


def furo_punho(arm, lado):
    """(v9c) The hole of the fist closed, through which a handle passes: between the middle of the palm and the middle of the fingers folded (the three
    The `punho_mundo` (palma + 2nd middle phalange) was in front of the fingers and the handle of the
    stamp appeared above them in the close-up (reviewer v9, s24)."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    c, n = PQ.palma_mundo(arm, lado)
    pts = []
    for d in ("Index", "Middle", "Ring", "Pinky"):
        for k in (1, 2, 3):
            pb = arm.pose.bones.get(f"{L}Hand{d}{k}")
            if pb:
                pts.append(mw @ ((pb.head + pb.tail) / 2))
    dedos = sum(pts, Vector()) / max(len(pts), 1)
    return (c + dedos) / 2

DEDOS_PONTA = ("HandIndex3", "HandMiddle3", "HandRing3", "HandPinky3")


def medir_chapada(pers, lado, tampo):
    """As the hand is on a height top `tampo`: the normal palm (z = -1 is lying), the middle height of the palm
    and the tips of the 4 fingers (bone; skin is ~5 mm beyond) above the top, in meters."""
    L = PQ.LADOS[lado]
    c, n = PQ.palma_mundo(pers.arm, lado)
    pontas = [(pers.arm.matrix_world @ pers.arm.pose.bones[L + d].tail).z - tampo for d in DEDOS_PONTA]
    # (rule 371) the thumb apart (does not enter the `chapar` search note, so as not to change what it has already chosen)
    pb = pers.arm.pose.bones.get(L + "HandThumb3")
    pol = (pers.arm.matrix_world @ pb.tail).z - tampo if pb else None
    return {"nz": n.z, "palma": c.z - tampo, "pontas": pontas, "polegar": pol}


def medir_pose(pers, nome, lado, tampo):
    """(regra 295) Aplica a pose registrada `nome` e imprime a medida da mão `lado` sobre o tampo ([medir])."""
    pers._cache.pop(nome, None)
    pers.pose(nome)
    bpy.context.view_layer.update()
    m = medir_chapada(pers, lado, tampo)
    pts = " ".join(f"{p * 100:.1f}" for p in m["pontas"])
    pol = f", polegar a {m['polegar'] * 100:.1f} cm" if m.get("polegar") is not None else ""
    print(f"[medir] {nome} {lado}: normal palm z {m['nz']:.2f}, palm a {m['palma'] * 100:.1f} cm, tips to {pts} cm "
          f"do tampo{pol}")
    return m


def _xy(v, y):
    """Search side `chapar`: x (the hand at the search distance) or (x, dy) (the search distance + dy)."""
    return (v[0], y + v[1]) if isinstance(v, (tuple, list)) else (v, y)


def bracos_de(pers, nome, lados=("E", "D")):
    """The resolved angles of the arm (clavicle, arm, forearm, hand) of a registered pose: to CONGELAR a
    support hand in the following poses (pass `juntas=` and take your hand out of reach). Without this the solver remakes his hand
    support in each pose, with another error, and it slips between poses (r14: 4-6 cm)."""
    p = pers.resolvida(nome)
    return {k: list(v) for k, v in p["juntas"].items()
            if k.split(".")[0] in ("clavicula", "braco", "antebraco", "mao") and k.split(".")[-1] in lados}


def congelar_mao(pers, nome, de, lado):
    """(12th pass of s20, 384 and 409) The `lado` support hand of the registered pose `nome` becomes to have the arm, the
    footprint and the fingers of the `de` pose (where it landed) and exits reach: the solver does not remake the hand stopped in each pose
    new, so it does not slip between poses (s20: the left walked 1,3 cm from q158 to q180, a search `chapar` for
    It's worth the same token in both poses."""
    src, dst = PP.POSES[de], PP.POSES[nome]
    dst["juntas"].update(bracos_de(pers, de, (lado,)))
    for k, v in src.get("juntas", {}).items():
        if k.endswith("." + lado) and k.split(".")[0].rstrip("123") in DEDOS_NOMES:
            dst["juntas"][k] = list(v)
    if lado in src.get("maos", {}):
        dst.setdefault("maos", {})[lado] = dict(src["maos"][lado])
    dst.get("alcance", {}).pop(lado, None)
    pers._cache.pop(nome, None)
    return nome


def palmas_local(pers, nome, PX, rumo, lados=("E", "D")):
    """The middle of each palm of the registered pose `nome`, in the local referential (to hold the palms with
    `registrar_ponto` in a new body pose: rule 401)."""
    pers._cache.pop(nome, None)
    pers.pose(nome)
    bpy.context.view_layer.update()
    return {l: local_de(PX, rumo, tuple(palma_ponto(pers.arm, l))) for l in lados}


def chapar(pers, PX, rumo, nome, tampo, lados, frentes=(-0.28, -0.32, -0.36), inclinacoes=((9, 8), (12, 10), (15, 12)),
           altura=0.024, forca=0.15, erguida=None, rosto=None, base="parado", juntas_extra=None, giros=(None,),
           flexoes=(-50, -65), giros_braco=(-55, -70, -85)):
    """Hands on a top: look for the slope of the trunk and the distance ahead that lay the palm with the
    fingertips touching, measuring each attempt (normal of the palm and height of the tips), and records the best.
    Sides: {lado: x_local ou (x_local, dy)} of hands pressed (+x is his left); raised: {lado: (x, dy, z, forca)} one hand
    raised with palm down (before tapa), on the same slope. Hand standing on the tips of the fingers, with palm
    for the camera, it is what comes out when the table is low and close to the body (s20, rule 296).
    Seeds (the reach solver does not extend the handle or rotate the arm alone): the handle at -50° and the arm rotated
    -55 to -85° on shoulder (s20: without seed the palm stopped the ~55° of the plated, normal z -0,6; with them, normal z -0,96).
    Returns (front, slope, measures) the chosen one."""
    melhor = None
    for incl, y, giro, flexao, gb in ((i, y, g, fx, b) for i in inclinacoes for y in frentes for g in giros
                                      for fx in flexoes for b in giros_braco):
        if True:
            # (v9e) the seed of the solver: the forearm already rotated and the fist already bent back (without it the palm
            # Stopped ~55° from the plate: the solver does not extend the handle alone; diagnosis with CHAPAR_DBG=1)
            juntas = {"coluna1": [incl[0], 0, 0], "coluna2": [incl[1], 0, 0]}
            for l in list(lados) + list(erguida or {}):     # the raised also (without seed was the 6 cm of the target)
                if giro is not None:
                    juntas[f"antebraco.{l}"] = [35, 0, giro]
                if flexao is not None:
                    juntas[f"mao.{l}"] = [flexao, 0, 0]
                if gb is not None:                       # the arm rotated on the shoulder (with it stretched, rotates the palm)
                    juntas[f"braco.{l}"] = [20, 0, gb]
            juntas.update(juntas_extra or {})
            maos = {l: {"pega": "aberta", "forca": forca} for l in lados}
            alc = {l: {"local": [_xy(v, y)[0], _xy(v, y)[1], tampo + altura], "normal_local": [0, 0, -1],
                       "peso_normal": 0.9} for l, v in lados.items()}
            for l, (x, dy, z, fz) in (erguida or {}).items():
                maos[l] = {"pega": fz} if isinstance(fz, str) else {"pega": "aberta", "forca": fz}
                alc[l] = {"local": [x, y + dy, z], "normal_local": [0, 0.15, -1], "peso_normal": 0.8, "gesto": True}
            registrar(nome, juntas=juntas, maos=maos, alcance=alc, rosto=rosto, base=base)
            pers._cache.pop(nome, None)
            pers.pose(nome)
            bpy.context.view_layer.update()
            nota, med = 0.02 * (incl[0] + incl[1]), {}
            for l, v in lados.items():
                m = medir_chapada(pers, l, tampo)
                c, _n = PQ.palma_mundo(pers.arm, l)
                cl = local_de(PX, rumo, tuple(c))
                m["erro"] = math.dist((cl[0], cl[1]), _xy(v, y)) + abs(c.z - tampo - altura)
                med[l] = m
                nota += 10 * max(0.0, 1 + m["nz"] - 0.08)                     # Lying: normal z ≤ -0,92
                for p in m["pontas"]:
                    # skin on top, without sinking or floating (v9e: with 100 the search accepted tips 4-7 cm in air, r16)
                    nota += 300 * max(0.0, 0.004 - p) + 200 * max(0.0, p - 0.016)
                nota += 20 * m["erro"]
            for l, (x, dy, z, fz) in (erguida or {}).items():
                c, n = PQ.palma_mundo(pers.arm, l)
                cl = local_de(PX, rumo, tuple(c))
                med[l] = {"nz": n.z, "erro": math.dist((cl[0], cl[1], c.z), (x, y + dy, z))}
                nota += 3 * max(0.0, 1 + n.z - 0.3) + 20 * med[l]["erro"]
            if os.environ.get("CHAPAR_DBG"):
                cq = PQ.palma_mundo(pers.arm, next(iter(lados)))[0]
                ombro = pers.arm.matrix_world @ pers.arm.pose.bones[PQ.LADOS[next(iter(lados))] + "Arm"].head
                print(f"[chapar] {nome} incl {incl} front {y} rotation {giro} flexion {flexao} arm {gb}: note {nota:.2f} | "
                      + " | ".join(f"{l} nz {m['nz']:.2f} erro {m['erro'] * 100:.1f}" for l, m in med.items())
                      + f" | palma ({cq.x:.2f},{cq.y:.2f},{cq.z:.2f}) ombro ({ombro.x:.2f},{ombro.y:.2f},{ombro.z:.2f})")
            if melhor is None or nota < melhor[0]:
                melhor = (nota, y, incl, med, giro, flexao, gb)
    nota, y, incl, med, giro, flexao, gb = melhor
    juntas = {"coluna1": [incl[0], 0, 0], "coluna2": [incl[1], 0, 0]}
    for l in list(lados) + list(erguida or {}):
        if giro is not None:
            juntas[f"antebraco.{l}"] = [35, 0, giro]
        if flexao is not None:
            juntas[f"mao.{l}"] = [flexao, 0, 0]
        if gb is not None:
            juntas[f"braco.{l}"] = [20, 0, gb]
    juntas.update(juntas_extra or {})
    maos = {l: {"pega": "aberta", "forca": forca} for l in lados}
    alc = {l: {"local": [_xy(v, y)[0], _xy(v, y)[1], tampo + altura], "normal_local": [0, 0, -1], "peso_normal": 0.9}
           for l, v in lados.items()}
    for l, (x, dy, z, fz) in (erguida or {}).items():
        maos[l] = {"pega": fz} if isinstance(fz, str) else {"pega": "aberta", "forca": fz}
        alc[l] = {"local": [x, y + dy, z], "normal_local": [0, 0.15, -1], "peso_normal": 0.8, "gesto": True}
    registrar(nome, juntas=juntas, maos=maos, alcance=alc, rosto=rosto, base=base)
    pers._cache.pop(nome, None)
    for l, m in med.items():
        pts = " ".join(f"{p * 100:.1f}" for p in m.get("pontas", []))
        pol = f", polegar a {m['polegar'] * 100:.1f} cm" if m.get("polegar") is not None else ""
        print(f"[medir] {nome} {l}: normal palm z {m['nz']:.2f}, error {m['erro'] * 100:.1f} cm"
              + (f", pontas a {pts} cm do tampo" if pts else "") + pol
              + f" (frente {y:.2f}, inclinação {incl}, giro {giro}, flexão {flexao}, braço {gb})")
    return y, incl, med

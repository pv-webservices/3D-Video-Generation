"""The two 10 s tests of the style library (testes_linha.py): the Popsicle (Walanda, 1905) and the microwave
(laboratory, 1945). Same engine as "The rivet" (levi_filme.py): each group is a set scene (movement, camera,
conference, leaves) and rendered alone.

    blender --factory-startup -b -P testes_filme.py -- <group> prepare [pct]
    blender --factory-startup -b -P testes_filme.py -- <group> render a:b
    blender --factory-startup -b -P testes_filme.py -- <group> mask a:b [pct] # blur masks (E5)
    blender --factory-startup -b -P testes_filme.py -- <group> light a:b [pct] # fillet light mask (E3)
    SEM_REVISAO=1 ... prepare rapid test (without long conference; prints scene measurements)
Groups: picole_noite, picole_manha, micro (render_tripo/tests/<group>/) Assembly: testes_montar.py.

How a new test is written (the library template, estilo/workflow.md):
  1. testes_linha.py: shots (frames), captions in pieces of 2-4 words, sounds;
  2. here: MARKS (where each stays), POSES of range measures for the brand (register), the script (key, look,
     layer, speak), the cameras of each shot (position, sight, lens at the beginning and end) and the objects per frame;
  3. prepare with SEM_REVISAO, look at the conference frames and measures, adjust; then prepare with the
     conference, render, assemble, reviewer-animation and judge-style design.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import camera_plano as CP  # noqa: E402
import camera_viva as CV  # noqa: E402
import cena_base as CB  # noqa: E402
import cenario_testes as CT  # noqa: E402
import kit_blender as K  # noqa: E402
import movimento as MV  # noqa: E402
import objetos_testes as OT  # noqa: E402
import personagem as PG  # noqa: E402
import pose_quadro as PQ  # noqa: E402
import poses_prontas as PP  # noqa: E402
import revisar_animacao as RA  # noqa: E402
import testes_linha as TL  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:]
GRUPO, MODO = args[0], args[1]
FAIXA = args[2] if MODO in ("render", "mascara", "luz") else None
PCT = int(args[-1]) if args[-1].isdigit() else 40
G = TL.GRUPOS[GRUPO]
N = G["n"]
SAIDA = os.path.join(AQUI, "render_tripo", "testes", GRUPO)
TOM = {t[3]: (t[1], t[2], t[0]) for t in G["tomadas"]}


def _liso(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def _chicote(cams, a, b, graus):
    """Clash Pass (Red E7): in the frames [a, b) the aim rises `graus[k]` (mounting blurs towards the
    Move, testes_linha "borrao"). Turn the direction of the camera upwards around the axis of her right."""
    for k, q in enumerate(range(a, b)):
        if q >= len(cams) or cams[q] is None:
            continue
        pos, olha = Vector(cams[q]["pos"]), Vector(cams[q]["olha"])
        d = olha - pos
        h = d.xy.length
        e = math.atan2(d.z, h) + math.radians(graus[k])
        L = d.length
        nd = Vector((d.x / h * math.cos(e) * L, d.y / h * math.cos(e) * L, math.sin(e) * L))
        cams[q]["olha"] = list(pos + nd)


def expressao(a, q, ate=None, **rosto):
    a.camada(q, lambda qq, r=dict(rosto): {"rosto": r}, ate=ate)


def piscar(a, q):
    a.camada(q, lambda qq: {"rosto": {"piscar": 1.0}}, ate=q + 3)


def local_de(xy, rumo, p):
    """World point in the range poses reference: +X = the left of the character, -Y = the front, Z = the height
    floor (the floor of all scenarios is z = 0). `xy` = where the hip is; `rumo` in degrees (MV.rumo_para)."""
    r = math.radians(rumo)
    frente = Vector((math.sin(r), -math.cos(r)))
    esquerda = Vector((math.cos(r), math.sin(r)))
    d = Vector((p[0] - xy[0], p[1] - xy[1]))
    return [round(d.dot(esquerda), 3), round(-d.dot(frente), 3), round(p[2], 3)]


def registrar(nome, juntas=None, maos=None, alcance=None, rosto=None, base="parado"):
    """New test pose in PP.POOSES (the movement only solves pose range with name)."""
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
    L = "Left" if lado == "E" else "Right"
    pb = arm.pose.bones[L + "Hand"]
    c, n = PQ.palma_mundo(arm, lado)
    mw = arm.matrix_world
    y = (mw @ pb.tail - mw @ pb.head).normalized()
    y = (y - n * y.dot(n)).normalized()
    x = y.cross(n).normalized()
    m = Matrix((x, y, n)).transposed().to_4x4()
    m.translation = c
    return m


def _mostrar(o, vis):
    for x in [o] + list(o.children_recursive):
        x.hide_render = not vis
        x.hide_viewport = not vis


def _sem_colisao(o):
    for x in [o] + list(o.children_recursive):
        x["sem_colisao"] = True


def _dedos(lado, v, polegar=False):
    """Finger joints closing `v` (0-1) over pose (the layers only add together and face); with `polegar` o
    thumb closes together (without it, at the end of the cycle there was left thumb up: "knelt")."""
    j = {}
    for pt in PQ.DEDOS:
        if pt == "polegar":
            if polegar:
                for k in (1, 2, 3):
                    j[f"polegar{k}.{lado}"] = [PQ.CURVA_FECHA["polegar"][k - 1] * v, 0.0, 0.0]
            continue
        for k in (1, 2, 3):
            j[f"{pt}{k}.{lado}"] = [PQ.CURVA_FECHA["dedo"][k - 1] * v, 0.0, 0.0]
    return j


def _ir(ctx, at, q):
    """Put the scene on the q frame (poses + objects), to measure."""
    ctx["cmv"].aplicar(ctx["quadros"], q)
    bpy.context.view_layer.update()
    if "por_quadro" in E:
        E["por_quadro"](q, ctx, at)
        bpy.context.view_layer.update()


def _pele_dentro(malha, obj, folga=0.0):
    """How many vertices of the skin (deformed mesh) are inside the object (by the object box, in its space) and the
    larger depth (cm). Measure what the conference does not measure: skin x loose object (rule 143)."""
    dg = bpy.context.evaluated_depsgraph_get()
    me = malha.evaluated_get(dg).to_mesh()
    inv = obj.matrix_world.inverted()
    xs = [v.co for v in obj.data.vertices]
    lo = Vector((min(c.x for c in xs), min(c.y for c in xs), min(c.z for c in xs)))
    hi = Vector((max(c.x for c in xs), max(c.y for c in xs), max(c.z for c in xs)))
    n, prof = 0, 0.0
    mw = malha.matrix_world
    for v in me.vertices:
        c = inv @ (mw @ v.co)
        d = min(c.x - lo.x, hi.x - c.x, c.y - lo.y, hi.y - c.y, c.z - lo.z, hi.z - c.z)
        if d > folga:
            n += 1
            prof = max(prof, d)
    malha.evaluated_get(dg).to_mesh_clear()
    return n, prof * 100


def medir(ctx, at):
    """The pick-up and contact measures of each group (printed on the log; see 143-145) rules."""
    fn = globals().get(GRUPO + "_medir")
    if fn:
        fn(ctx, at)


# =====================================================References====References====
def _pinca_mundo(arm, lado):
    """The point between the tip of the thumb and the index finger (where the clamp holds)."""
    L = "Left" if lado == "E" else "Right"
    mw = arm.matrix_world
    pi_ = mw @ arm.pose.bones[L + "HandIndex3"].tail
    pp_ = mw @ arm.pose.bones[L + "HandThumb3"].tail
    return (pi_ + pp_) / 2


def registrar_pinca(pers, PX, rumo, nome, lado, alvo_local, pega="pinca", normal=None, normal_local=None,
                    peso_normal=0.5, juntas=None, maos_extra=None, voltas=4, alcance_extra=None):
    """(v8) POSE with PINÇ (between the thumb tip and the index finger) on the target, not the palm: the reach points to the palm,
    then it solves, measures where the clamp stayed and corrects the aim (until 5 mm). Without this the role of the candy and the mouth of the bag
    12 to 26 cm away from the fingers and the object jumped into the hand."""
    alvo = list(alvo_local)
    mira = list(alvo_local)
    err = [0.0, 0.0, 0.0]
    for _ in range(voltas):
        alc = {"local": [round(v, 4) for v in mira], "peso_normal": peso_normal}
        if normal:
            alc["normal"] = normal
        if normal_local:
            alc["normal_local"] = normal_local
        maos = {lado: {"pega": pega}}
        maos.update(maos_extra or {})
        alcs = {lado: alc}
        alcs.update(alcance_extra or {})
        registrar(nome, juntas=juntas, maos=maos, alcance=alcs)
        pers._cache.pop(nome, None)
        pers.pose(nome)
        bpy.context.view_layer.update()
        pin = local_de(PX, rumo, tuple(_pinca_mundo(pers.arm, lado)))
        err = [a - b for a, b in zip(alvo, pin)]
        if max(abs(e) for e in err) < 0.005:
            break
        mira = [m + e for m, e in zip(mira, err)]
    print(f"[pinca] {nome}: Final error {max(abs(e) for e in err) * 100:.1f} cm (mir) {[round(v, 3) for v in mira]})")
    return nome


# ========================================================Screen: night========1-3===
# (v8, 04/12) remade by blind reading of v7 and the author ("animations were not so refined, objects were not
# so well done and the hands became strange"): the left hand holds the glass underneath (cylinder grip), the right hand
# pinches the tip of the 7 cm toothpick above the edge and moves (the two hands no longer stack on a pink cake); it stays on the
# handrail, in the place where she leaves the glass; the mother has a shot of her own (without the giant ear in front); the insert shows the
# hand leaving the glass on the banister and then the snow falling and frost rising in the cup and the banister.
FRANK_N = (1.60, 0.42)                       # on the handrail, next to where the glass is (the same place in the morning)
FRANK_N_RUMO = -20.0                         # in 3/4 for T1 camera, looking at the backyard
MAE = (-0.05, 1.80)                          # on the threshold of the door (back in the lit span)
COPO_CORRIMAO = Vector((1.75, 0.06, 0.855 + 0.055))       # the glass left on the rail (half of the glass; top of the rail
#                                                           a 0,855)
PALITO_TOPO = 0.125                          # the top tip of the standing toothpick above the middle of the cup (= morning)
Q_SOLTA_PALITO, Q_POE, Q_SOLTA_COPO, Q_SAI = 92, 106, 111, 122   # Q_SAI = the cut for the night (T3b)


def picole_noite_objetos(ctx):
    col = ctx["col"]
    c = OT.copo_refresco(col, "copo")
    _sem_colisao(c["pai"])
    ctx["copo"] = c
    ctx["flocos"] = OT.flocos(ctx["info"]["efeitos"], n=40)
    ctx["geada_trilho"] = OT.geada_corrimao(col, COPO_CORRIMAO + Vector((0, 0, -0.055 + 0.003)))


def _centro_copo(arm, c):
    """The glass in the left hand: the middle of the glass to a radius + palm finger, towards the normal one (the fingers on the outside)."""
    M = quadro_da_mao(arm, "E")
    return M.translation + M.col[2].to_3d() * (c["raio"] + 0.028)


def picole_noite_roteiro(cmv, ctx):
    pf, pm = ctx["p"]["picole_frank"], ctx["p"]["picole_mae"]
    c = ctx["copo"]
    af = cmv.ator(pf, FRANK_N, rumo=FRANK_N_RUMO)
    am = cmv.ator(pm, MAE, rumo=MV.rumo_para(MAE, FRANK_N))
    am.chave(0, "parado")
    J = {"cabeca": [6, 0, 0], "pescoco": [4, 0, 0]}
    copo_E = {"local": [0.06, -0.22, 0.99], "normal": "dentro", "peso_normal": 0.5}
    # 1) only the hand of the cup, to know where the cup is; 2) the right clamp at the tip of the stick standing, 7 cm above
    # from the edge (the toothpick goes from the bottom of the glass to the tweezers)
    registrar("t_frank_copo_so", juntas=J, maos={"E": {"pega": "cilindro"}, "D": {"pega": "relaxada"}},
              alcance={"E": copo_E})
    pf._cache.pop("t_frank_copo_so", None)
    pf.pose("t_frank_copo_so")
    bpy.context.view_layer.update()
    cen = _centro_copo(pf.arm, c)
    topo = cen + Vector((0, 0, PALITO_TOPO))
    l_topo = local_de(FRANK_N, FRANK_N_RUMO, tuple(topo))
    registrar_pinca(pf, FRANK_N, FRANK_N_RUMO, "t_frank_copo", "D", l_topo, normal_local=[0, 0, -1], peso_normal=0.3,
                    juntas=J, maos_extra={"E": {"pega": "cilindro"}}, alcance_extra={"E": copo_E})
    # 3) the glass goes to the handrail (the middle of the glass in COPO_CORRIMAO) and the hand opens and rises
    pf._cache.pop("t_frank_copo", None)
    pf.pose("t_frank_copo")
    bpy.context.view_layer.update()
    M = quadro_da_mao(pf.arm, "E")
    desl = (M.translation - _centro_copo(pf.arm, c))            # from palm to cup (in the world, in this pose)
    l_poe = local_de(FRANK_N, FRANK_N_RUMO, tuple(COPO_CORRIMAO + desl))
    n_l = local_de((0, 0), FRANK_N_RUMO, tuple(M.col[2].to_3d()))      # the normal palm (for cup), site
    for nome_p, dz, fora, pega in (("t_frank_poe_alto.E", 0.06, 0.0, "cilindro"), ("t_frank_poe.E", 0.0, 0.0, "cilindro"),
                                   ("t_frank_solta.E", 0.03, 0.03, "relaxada"), ("t_frank_sobe.E", 0.05, 0.16, "relaxada")):
        registrar(nome_p, juntas={"cabeca": [12, 0, 0], "pescoco": [6, 0, 0], "coluna1": [6, 0, 0]},
                  maos={"E": {"pega": pega}, "D": {"pega": "relaxada"}},
                  alcance={"E": {"local": [l_poe[0] - n_l[0] * fora, l_poe[1] - n_l[1] * fora, l_poe[2] + dz],
                                 "normal": "dentro", "peso_normal": 0.5}})
    registrar("t_frank_sai", juntas={"cabeca": [0, 0, 0]}, maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    af.chave(0, "t_frank_copo")
    # move: the right hand makes a small circle (the toothpick follows the tweezer; the foot is at the bottom of the cup)
    af.camada(0, lambda qq: {"juntas": {"mao.D": [10.0 * math.sin(2 * math.pi * qq / 14.0), 0.0,
                                                   10.0 * math.cos(2 * math.pi * qq / 14.0)]}}, ate=84)
    expressao(af, 0, ate=150, sobrancelha=0)
    af.olhar(-10, local_para_mundo(FRANK_N, FRANK_N_RUMO, (0.0, -1.5, 1.05)), cruza=8)   # shakes it looking in the backyard
    af.olhar(44, am, cruza=10)                                              # Mom called: look at the door
    expressao(af, 62, ate=150, sobrancelha="triste")                       # "oh, mother..."
    # (out of frame in T2) lets the toothpick stand, turns to the handrail and leaves the glass; in the insert you see the hand
    af.chave(Q_SOLTA_PALITO, "t_frank_copo_so", dur=6, antecipa=False)
    af.olhar(94, COPO_CORRIMAO, cruza=8)
    af.chave(Q_POE - 4, "t_frank_poe_alto.E", dur=8, antecipa=False)
    af.chave(Q_POE, "t_frank_poe.E", dur=4, antecipa=False, mola=False)
    af.chave(Q_SOLTA_COPO, "t_frank_solta.E", dur=6, antecipa=False, mola=False)   # (fingers opening unlocked)
    af.chave(Q_SOLTA_COPO + 6, "t_frank_sobe.E", dur=6, antecipa=False, mola=False)  # backs up over the railing
    #                                     (v8b: rising open, the hand reads nod; retreats to it, half closed)
    af.chave(Q_SOLTA_COPO + 16, "t_frank_sai", dur=8, antecipa=False)
    # (v8) after releasing, it turns and exits to the door; (v8b) it disappears into the T3 cut for the night (without disappearing in the middle of the
    # plan with half-frame occupied)
    af.olhar(Q_SOLTA_COPO + 6, Vector((-0.05, 1.80, 1.20)), cruza=6)      # Head turns to door before body
    af.andar_ate(Q_SOLTA_COPO + 12, (1.05, 0.95), ritmo=10, balanco=0.6)
    # the mother calls: the right hand stretched out to him in front of the chest, palm up, and the fingers "come here" (opens and
    # double folds; then indicates the door with the head
    # (v8: fingers folding with the front palm read "knee"; the "come here" now is the whole forearm: the hand goes
    # Opened towards him and back to the chest with fingers folded twice)
    registrar("t_mae_vem_fora.D", juntas={"cabeca": [-3, 0, 0]}, maos={"D": {"pega": "chama", "forca": 0.7}},
              alcance={"D": {"local": [-0.16, -0.46, 1.14], "normal": "cima", "peso_normal": 0.7}})
    registrar("t_mae_vem_dentro.D", juntas={"cabeca": [-3, 0, 0]}, maos={"D": {"pega": "chama", "forca": 1.1}},
              alcance={"D": {"local": [-0.13, -0.36, 1.00], "normal": "dentro", "peso_normal": 0.4}})
    # (v8b, reviewer: the T2 opened in the middle of the climb and the hand passed through the forehead, eye and cheek) the climb
    # it happens BEFORE the cut, at the bottom of the T1 (she calls; it looks at q44), by a low pass pose next to the
    # body; in T2 the hand is already in front, and only goes and returns
    registrar("t_mae_passa.D", juntas={"cabeca": [-3, 0, 0]}, maos={"D": {"pega": "chama", "forca": 0.6}},
              alcance={"D": {"local": [-0.26, -0.20, 0.92], "normal": "dentro", "peso_normal": 0.3}})
    am.chave(34, "t_mae_passa.D", dur=10, mola=False, atraso=False)
    am.chave(46, "t_mae_vem_fora.D", dur=12, antecipa=False, mola=False, atraso=False)
    for k, q_ in enumerate((64, 72)):
        am.chave(q_, "t_mae_vem_dentro.D" if k % 2 == 0 else "t_mae_vem_fora.D", dur=8, antecipa=False, mola=False,
                 atraso=False)
    # and enters the house (turns back to him at the end of the plan): "everybody in"
    am.chave(86, "parado", dur=8, antecipa=False)
    am.virar(90, 150, quadros=12)
    am.falar(40, 34)
    expressao(am, 0, ate=50, sobrancelha=0)
    expressao(am, 50, ate=150, sobrancelha="brava")
    am.olhar(-10, af, cruza=10)
    am.olhar(86, Vector((-0.6, 2.6, 1.5)), cruza=8)                     # "Inside!" (the head indicates the house)
    return {"picole_frank": af, "picole_mae": am}


def _pega_juntas(lado, pega, forca=1.0):
    """Fingers together of a ready footprint (layer over pose)."""
    return {k: v for k, v in PQ.expandir_maos({"maos": {lado: {"pega": pega, "forca": forca}}}).items()}


def _palito_entre(c, pe, topo, acima=0.012):
    """The toothpick comes out of the bottom of the cup (pe) and passes 1,2 cm from the tweezer (top)."""
    d = topo - pe
    L = d.length
    comp = c.get("palito_comp", 0.19)
    if L < 0.02:
        return L
    dirn = d.normalized()
    vis = min(comp, L + acima)
    m = dirn.to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((1.0, 1.0, vis / comp, 1.0))
    m.translation = pe + dirn * vis / 2
    c["palito"].matrix_world = m
    return L


# camera of each plane (all side of the yard of the boy-mother line)
CAM_PN = {
    # General T1 of the yard, at the height of his eye: the boy on the rail (the cup and the two hands above the rail) and the
    # Little mother in the door lit, in the background
    1: {"pos": [(2.05, -0.62, 1.12), (2.02, -0.56, 1.12)], "olha": [(1.15, 1.10, 1.06), (1.16, 1.10, 1.07)],
        "lente": (26.0, 27.0)},
    # T2 the mother alone, from his place (his head is off the board: in v7 the huge ear in front read as
    # "an egg"); the hand calling in front of the chest
    2: {"pos": [(0.86, 0.72, 1.20), (0.84, 0.74, 1.21)], "olha": [(-0.05, 1.80, 1.22), (-0.05, 1.80, 1.23)],
        "lente": (36.0, 38.0)},          # (v8b) her look comes to the right of the lens, where it is in the T1
    # T3 insert of the yard: the glass on the handrail with the house behind it; his hand lands the cup and leaves; then snow and the
    # frost (the last 4 frames rise: whip for the morning)
    3: {"pos": [(1.90, -0.56, 0.94), (1.89, -0.54, 0.945)], "olha": [(1.75, 0.08, 0.90), (1.75, 0.08, 0.905)],
        "lente": (46.0, 47.0)},          # low: hand and glass (his head is above the frame)
    # (v8b) T3b, after cutting (he leaves in the cut, do not disappear in the middle of the plan): from inside the balcony to the yard, the
    # cup on the banister with the moon and houses behind, snow falling and frost rising; at the end, whip for the morning
    4: {"pos": [(1.80, 0.53, 0.98), (1.79, 0.50, 0.985)], "olha": [(1.77, -0.94, 0.83), (1.765, -0.94, 0.835)],
        "lente": (45.0, 46.0)},
}
CHICOTE_PN = (146, 150, [3.0, 8.0, 16.0, 26.0])    # pictures and how the sight rises (degrees): the passage to the morning


def picole_noite_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    tam = {1: "geral", 2: "medio", 3: "close", 4: "close"}
    quem = {1: ["picole_frank"], 2: ["picole_mae"], 3: ["picole_frank"], 4: []}   # (v8b: T3a at the conference)
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM_PN[plano]
        if quem[plano]:
            pl.tomada(a, b, "unico", [at[n] for n in quem[plano]], tamanho=tam[plano], lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=5)
    _chicote(cams, *CHICOTE_PN)
    return pl, cams


def picole_noite_por_quadro(q, ctx, at):
    c = ctx["copo"]
    pf, pm = ctx["p"]["picole_frank"], ctx["p"]["picole_mae"]
    rumo = pf.arm.matrix_world.to_euler().z
    pouso = _cache_noite(ctx)
    if q < Q_SOLTA_COPO:                     # on the left hand, standing (until landing on the rail)
        cen = _centro_copo(pf.arm, c)
        if q >= Q_PODE_DESCER:               # (v8b) on descent the base never gets on track
            cen.z = max(cen.z, COPO_CORRIMAO.z)
        if q >= Q_POE:
            cen = pouso.copy()               # (v8b) where the hand left (jump ~6 cm for the mark: rule 156)
        m = Matrix.Rotation(rumo, 4, "Z")
        m.translation = cen
        c["pai"].matrix_world = m
        bpy.context.view_layer.update()
        pe = c["pai"].matrix_world @ Vector((0.0, 0.0, -c["altura"] / 2 + 0.012))
        if q < Q_SOLTA_PALITO:
            _palito_entre(c, pe, _pinca_mundo(pf.arm, "D"))
        else:
            _palito_entre(c, pe, cen + Vector((0, 0, PALITO_TOPO)), acima=0.0)
    else:                                    # on the handrail: standing, the stick standing in the middle
        m = Matrix.Rotation(rumo, 4, "Z")
        m.translation = pouso
        c["pai"].matrix_world = m
        bpy.context.view_layer.update()
        pe = c["pai"].matrix_world @ Vector((0.0, 0.0, -c["altura"] / 2 + 0.012))
        _palito_entre(c, pe, pouso + Vector((0, 0, PALITO_TOPO)), acima=0.0)
    # The cold: the snow falls and the frost rises in the glass and on the banister all night (after he enters)
    OT.geada_em(c, _liso((q - Q_SAI) / 22.0))
    OT.geada_corrimao_em(ctx["geada_trilho"], _liso((q - Q_SAI) / 24.0))
    OT.flocos_em(ctx["flocos"], q, Q_SAI, (1.45, 2.10, -0.50, -0.06, 0.86, 1.25))   # (off the roof)
    _mostrar(pf.malha, q < Q_SAI)            # (the boy entered: the time passage of the insert)
    for o in getattr(pf, "maos", []):
        o.hide_render = q >= Q_SAI
    _mostrar(pm.malha, q < 100)
    for o in getattr(pm, "maos", []):
        o.hide_render = q >= 100


Q_PODE_DESCER = 96


def _cache_noite(ctx):
    """Where the glass lands: the middle of the glass where the hand leaves it on Q_POE, with the base at the top of the rail."""
    if "pn_cache" in ctx:
        return ctx["pn_cache"]
    cmv, quadros = ctx.get("cmv"), ctx.get("quadros")
    if not cmv or not quadros:
        return COPO_CORRIMAO.copy()
    cmv.aplicar(quadros, Q_POE)
    bpy.context.view_layer.update()
    cen = _centro_copo(ctx["p"]["picole_frank"].arm, ctx["copo"])
    pouso = Vector((cen.x, cen.y, COPO_CORRIMAO.z))
    print(f"[medir] evening ice pop: o copo pousa a {(pouso - COPO_CORRIMAO).length * 100:.1f} cm of the mark")
    ctx["pn_cache"] = pouso
    q_atual = bpy.context.scene.frame_current
    cmv.aplicar(quadros, q_atual)
    bpy.context.view_layer.update()
    return pouso


def picole_noite_medir(ctx, at):
    c = ctx["copo"]
    pf = ctx["p"]["picole_frank"]
    for q in (0, 7, 14, 30, 47, 80, 90, 96, 104, 106, 108):
        _ir(ctx, at, q)
        cen = c["pai"].matrix_world.translation
        pin = _pinca_mundo(pf.arm, "D")
        topo = cen + Vector((0, 0, c["altura"] / 2))
        n, pr = _pele_dentro(pf.malha, c["palito"])
        n2, pr2 = _pele_dentro(pf.malha, c["liquido"])
        print(f"[medir] evening ice pop q{q}: cup {[round(v, 3) for v in cen]}; D-clamp above the edge "
              f"{(pin.z - topo.z) * 100:.1f} cm, ao lado {(pin.xy - topo.xy).length * 100:.1f} cm; pele no palito {n} "
              f"({pr:.1f} cm), no copo {n2} ({pr2:.1f} cm)")


# =================================References====External links== 4-5)
# (v8) the right hand lays the iced glass on the rail (cylinder grip) and the left pinches the tip of the toothpick and
# pull: the refreshment comes out whole, in the shape of the glass, and the glass becomes VAZIO (blind reading v7: "the glass remains full").
# The look stays on the toothpick during the grip (without blinking); in the close he holds the popsicle hanging from the tip of the toothpick on the
# Face front and spins light to look.
FRANK_M = (1.72, 0.40)                       # (v8) right in front of the glass: the right hand was sticking the glass across
FRANK_M_RUMO = 0.0                           # the body (skin stretched on the shoulder, q26-34)
Q_VIRA0, Q_VIRA1 = 31, 40                    # the popsicle turns in hand (ice upwards) while the hand descends to the chest


def _topo_palito_manha():
    return COPO_CORRIMAO + Vector((0.0, 0.0, PALITO_TOPO))


def local_para_mundo(xy, rumo, l):
    """Inverse local_de: local pose point -> world."""
    r = math.radians(rumo)
    frente = Vector((math.sin(r), -math.cos(r)))
    esquerda = Vector((math.cos(r), math.sin(r)))
    p = Vector(xy) + esquerda * l[0] - frente * l[1]
    return Vector((p.x, p.y, l[2]))


def picole_manha_objetos(ctx):
    col = ctx["col"]
    c = OT.copo_refresco(col, "copo")
    c["liquido"].hide_render = True          # the refreshment turned the popsicle (which is inside the cup until it pulls)
    c["palito"].hide_render = True
    p = OT.picole(col, "picole")
    for o in (c["pai"], p["pai"]):
        _sem_colisao(o)
    g = OT.geada_corrimao(col, COPO_CORRIMAO + Vector((0, 0, -0.055 + 0.003)))
    OT.geada_corrimao_em(g, 1.0, teto=0.45)        # (the white glass of frost fades in the white handrail)
    ctx["copo"], ctx["picole"], ctx["geada_trilho"] = c, p, g


def picole_manha_roteiro(cmv, ctx):
    pf = ctx["p"]["picole_frank"]
    af = cmv.ator(pf, FRANK_M, rumo=FRANK_M_RUMO)
    topo = _topo_palito_manha()
    l_topo = local_de(FRANK_M, FRANK_M_RUMO, tuple(topo))
    # the right hand on the glass, next to it (the palm facing the glass)
    lado_d = Vector((-1.0, 0.0, 0.0))                       # His right (front to -Y)
    l_copo_D = local_de(FRANK_M, FRANK_M_RUMO, tuple(COPO_CORRIMAO + lado_d * (0.035 + 0.034) + Vector((0, 0, 0.032))))
    copo_D = {"local": list(l_copo_D), "normal": "dentro", "peso_normal": 0.6}
    J = {"cabeca": [16, 0, 0], "pescoco": [8, 0, 0], "coluna2": [6, 0, 0]}    # Head goes down to the glass
    for nome_p, alvo_l, pega in (("t_frank_pairar.E", (l_topo[0], l_topo[1], l_topo[2] + 0.045), "relaxada"),
                                 ("t_frank_pega.E", (l_topo[0], l_topo[1], l_topo[2] - 0.006), "pinca"),
                                 ("t_frank_puxa.E", (l_topo[0] + 0.06, l_topo[1], l_topo[2] + 0.115), "pinca")):
        registrar_pinca(pf, FRANK_M, FRANK_M_RUMO, nome_p, "E", alvo_l, pega=pega, normal="baixo", peso_normal=0.3,
                        juntas=J, maos_extra={"D": {"pega": "cilindro"}}, alcance_extra={"D": copo_D})
    # (v8) after pulling, turn the ice popsicle up, as you hold Popsicle) and hold the toothpick with your hand closed
    # in front of the chest; hanging from the tip, at eye height, read "rat by the tail" and the arm went above the head
    registrar_pinca(pf, FRANK_M, FRANK_M_RUMO, "t_frank_mostra.E", "E", (0.21, -0.26, 0.93), pega="punho",
                    normal="dentro", peso_normal=0.4, juntas={"cabeca": [6, 0, 0]},
                    maos_extra={"D": {"pega": "cilindro"}}, alcance_extra={"D": copo_D})
    # begins with the left hand supported on the railing (from below she crossed the railing in q6)
    l_apoio = local_de(FRANK_M, FRANK_M_RUMO, (COPO_CORRIMAO.x + 0.15, COPO_CORRIMAO.y + 0.02, 0.89))
    registrar("t_frank_copo_so.D", juntas=J, maos={"E": {"pega": "apoio"}, "D": {"pega": "cilindro"}},
              alcance={"D": copo_D, "E": {"local": list(l_apoio), "normal": "baixo", "peso_normal": 0.5}})
    af.chave(0, "t_frank_copo_so.D")
    af.chave(10, "t_frank_pairar.E", dur=8, antecipa=False)
    af.chave(16, "t_frank_pega.E", dur=6, antecipa=False, mola=False, atraso=False)   # (fingers closing unlocked)
    af.chave(30, "t_frank_puxa.E", dur=12, antecipa=False, mola=False, atraso=False)
    af.chave(Q_VIRA1 + 2, "t_frank_mostra.E", dur=12, antecipa=False, atraso=False)
    # in close it rotates the light popsicle (the handle), looking (until the cut to the T6: the turn to the cut)
    af.camada(52, lambda qq: {"juntas": {"mao.E": [0.0, 0.0, 14.0 * math.sin(2 * math.pi * (qq - 52) / 30.0)]}},
              ate=N)
    # (06/12, 15 s) T6: Lifts the popsicle beside the face and admires it, smiling. (The bite did not read: the head went down by
    # Upon the fist and the ice was inside the face; on the side, only the fist was seen on the chin.)
    # (viewer 06/12) the 1,07 m and 3 cm clamps in front left the toothpick between the nose and the eye: 10 cm to the side and
    # 9 cm lower, head without chin climbing
    registrar_pinca(pf, FRANK_M, FRANK_M_RUMO, "t_frank_ergue.E", "E", (0.29, -0.10, 0.98), pega="punho",
                    normal="dentro", peso_normal=0.4, juntas={"cabeca": [4, 0, 0]},
                    maos_extra={"D": {"pega": "cilindro"}}, alcance_extra={"D": copo_D})
    # (06/12) in T6 it NOT raises the popsicle: raised, on either side, the arm did not reach the side of the face and the ice fell
    # in front of the eye (3 attempts); it is at the height of the chest, spinning, and it smiles (rule 449/447)
    af.olhar(-10, topo + Vector((0, 0, 0.02)), cruza=8)                  # the toothpick (without blinking on the handle)
    ponto = local_para_mundo(FRANK_M, FRANK_M_RUMO, (0.21, -0.26, 1.06))
    af.olhar(32, ponto, cruza=10)                                         # the popsicle in hand
    af.olhar(118, local_para_mundo(FRANK_M, FRANK_M_RUMO, (0.90, -1.20, 1.35)), cruza=12)   # lift your eyes up, happy
    #                                                                          (37° outside the lens: does not face the camera)
    af.olhar(146, ponto, cruza=12)                                                          # And back to the Popsicle
    expressao(af, 0, ate=30, sobrancelha=0)
    expressao(af, 30, ate=58, sobrancelha="surpresa", boca="o")
    expressao(af, 58, ate=105, sobrancelha="surpresa", boca="a")       # (v8b) joy of open mouth (the "smile"
    #                                                                      wavy read "ih", I'm afraid)
    expressao(af, 105, ate=120, sobrancelha="surpresa", boca="a")
    expressao(af, 120, ate=N, sobrancelha="contente", boca="sorriso")
    ctx["q_pega"] = 16
    return {"picole_frank": af}


CAM_PM = {
    # T4 from the backyard, just below: the boy on the handrail from the waist up, the iced glass with the toothpick and the two
    # hands (right in the cup, left pulling); in the first 4 frames the aim descends from the sky (whistle)
    # (v8b) from his left: the hand that pulls is on the side of the lens, not in front of the face (on the right hand, the hand went up
    # in front of the eye: "It looks like it scratches the head")
    4: {"pos": [(1.46, -0.52, 1.34), (1.46, -0.49, 1.34)], "olha": [(1.74, 0.26, 1.04), (1.75, 0.26, 1.05)],
        "lente": (28.0, 29.0)},          # (v8b) from the right and a little above: the hand that grabs is below the face
    #                                      (from the left arm covered the whole face; at the height of the hand, the fist in the eye)
    # T5 close: face and popsicle hanging in front of chin
    # (v8b) on the same side of the T4 (without the glass skip side in the cut) and more open: the whole popsicle in the frame (in the
    # Right side he'd come out cut)
    5: {"pos": [(1.66, -0.24, 1.18), (1.66, -0.22, 1.18)], "olha": [(1.90, 0.42, 1.10), (1.90, 0.42, 1.11)],
        "lente": (23.0, 24.0)},          # (06/12: with the longest close-up, the 26 mm ice would come out the right edge) # (v8b) close on the same side of the T4, 1,5 ever larger (without jumping), face and popsicle
    #                                      ~14% of edges
    # (06/12) T6 the Popsicle raised: midfront plane, from the yard (the rail below), more open than the close (the
    # size changes in cutting); ice 29 cm to the side of the face. (From his left, the side of the hand, everything he raised
    # I'd fall in front of my face.)
    6: {"pos": [(1.92, -0.70, 1.06), (1.91, -0.64, 1.06)], "olha": [(1.86, 0.30, 1.06), (1.86, 0.30, 1.07)],
        "lente": (26.0, 27.0)},
}
CHICOTE_PM = (0, 4, [26.0, 16.0, 8.0, 3.0])


def picole_manha_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM_PM[plano]
        pl.tomada(a, b, "unico", [at["picole_frank"]], tamanho="medio" if plano == 4 else "close",
                  lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=6)
    _chicote(cams, *CHICOTE_PM)
    return pl, cams


def _cache_manha(ctx):
    """The displacement between the clamp and the tip of the toothpick in the frame of the handle (the popsicle comes out of the cup without jumping); high warning
    if the clamp is more than 1,5 cm from the tip (144 rule)."""
    if "pm_cache" in ctx:
        return ctx["pm_cache"]
    cmv, quadros = ctx["cmv"], ctx["quadros"]
    cmv.aplicar(quadros, ctx["q_pega"])
    bpy.context.view_layer.update()
    pf = ctx["p"]["picole_frank"]
    pin = _pinca_mundo(pf.arm, "E")
    topo = _topo_palito_manha()
    erro = (pin - topo).length
    if erro > 0.015:
        print(f"[medir] AVISO morning ice pop: a pinça pega a {erro * 100:.1f} cm of the toothpick tip (max. 1,5)")
    ctx["pm_cache"] = {"desloc": topo - pin, "erro": erro}
    q_atual = bpy.context.scene.frame_current
    cmv.aplicar(quadros, q_atual)
    bpy.context.view_layer.update()
    return ctx["pm_cache"]


def picole_manha_por_quadro(q, ctx, at):
    c, p = ctx["copo"], ctx["picole"]
    c["pai"].matrix_world = Matrix.Translation(COPO_CORRIMAO)
    OT.geada_em(c, 1.0)
    cc = _cache_manha(ctx)
    pf = ctx["p"]["picole_frank"]
    if q <= ctx["q_pega"]:
        p["pai"].matrix_world = Matrix.Translation(_topo_palito_manha())
    else:
        # in the clamp (the vertical toothpick); between Q_VIRA0 and Q_VIRA1 turns 180° around the Y (front to the lens) and
        # is iced up, with the toothpick tip inside the closed hand; rotates with your fist around the toothpick
        pin = _pinca_mundo(pf.arm, "E") + cc["desloc"] * max(0.0, 1.0 - (q - ctx["q_pega"]) / 6.0)
        M = quadro_da_mao(pf.arm, "E")
        giro = math.atan2(M.col[1].y, M.col[1].x)
        th = -math.pi * _liso((q - Q_VIRA0) / (Q_VIRA1 - Q_VIRA0))   # (v8b) out: turning to the
        #                                                                   The ice swept the glass
        p["pai"].matrix_world = (Matrix.Translation(pin) @ Matrix.Rotation(th, 4, "Y") @
                                 Matrix.Rotation(giro, 4, "Z") @ Matrix.Translation((0, 0, 0.012 * th / math.pi)))


def picole_manha_medir(ctx, at):
    pf, p = ctx["p"]["picole_frank"], ctx["picole"]
    print(f"[medir] morning ice pop: erro da pega (pinça x ponta do palito) {_cache_manha(ctx)['erro'] * 100:.1f} cm")
    for q in (10, 15, 20, 30, 40, 50, 60, 80):
        _ir(ctx, at, q)
        pin = _pinca_mundo(pf.arm, "E")
        topo = p["pai"].matrix_world.translation
        cab = pf.ator.ponto("Head", 0.08)
        bloco = p["bloco"].matrix_world.translation
        n, pr = _pele_dentro(pf.malha, p["bloco"])
        print(f"[medir] morning ice pop q{q}: Tweezers E-> toothpick tip {(pin - topo).length * 100:.1f} cm; ice -> "
              f"cabeça {(bloco - cab).length * 100:.0f} cm (gelo a {bloco.z:.2f} m); pele no gelo {n} ({pr:.1f} cm)")


# ===========================================References==== 1-5)
# (v8, 04/12) remade by the blind reading of v7 and the author ("you cannot understand what the person is doing there, no
# it is clear what tool she is using, and the way she shots the objects can also not identify"):
# a clear action per plane, each object seen before being used and never disappearing from the hand.
#   T1 Percy pulls the lever of the radar machine; the valve lights up and the plate releases waves"(((".
#   T2 waves pass through it; it feels the pocket (the red paper of the candy to show since the T1), beats the hand spattered
#      And take the candy out by paper: soft, hanging, dripping. Look at the candy and look at the dish: you understand.
#   T3 leaves the candy on the top (stay there), picks up the bag of corn (the ear drawn) by the mouth wrapped and puts it in front
#      The plate.
#   T4 insert: the waves hit the bag, it greenhouses, the mouth opens and the popcorn bursts.
#   T5 Percy laughs, with his hands open, the popcorn flying in front of him.
SACO_ALCA = 0.17 + 0.020                     # from the base of the bag to the middle of the palm pinching the mouth wrapped
SACO_AJUSTE = (0.032, -0.054, 0.007)         # (local) what the tweezers miss in the bag handle in movement (the look and the
#                                              trunk move shoulder), measured by micro_medir
BOLSO_Y = -0.125                             # (local) front of the chest at pocket height (measured by micro_medir)
BOLSO = (0.13, 1.06)                         # (local x, z) the bottom pocket of the vest (v8: the chest to tweezers not
#                                              reached, was 14 cm inside the chest; the paper of the candy appears on top
BOLSO_Y_BAIXO = -0.20                        # (local) front of the belly at pocket height (measured by micro_medir)
ALAV_OFF, ALAV_ON = 140.0, 20.0              # lever angle (degrees around X): off/on
Q_LIGA = 24                                  # The lever comes on top: the valve lights up and the waves start


def _bolso_colete(ctx):
    """(v8b, reviewer: the candy was glued off the vest, without pocket) a pocket flap in the color of the vest in front
    (v9: attached to the bone only once, it was in the air when it moved, "the rectangle
    loose brown"; now follows the trunk bone in every frame, with the displacement measured in the frame of the handle.)"""
    cc = _cache_micro(ctx)
    ap = ctx["p"]["micro_percy"]
    arm = ap.arm
    osso = next((n for n in ("Spine1", "Spine", "Spine2", "Hips") if n in arm.pose.bones), None)
    if not ctx.get("bolso_obj"):
        mat = OT._m("bolso_colete", "#4e3424", "#86603f")      # (v9) in the color of the vest: dark read chocolate stain
        o = OT.P.caixa("bolso_colete", (0, 0, 0), (0.085, 0.008, 0.06), mat, ctx["col"])
        o["sem_colisao"] = True
        ctx["bolso_obj"] = o
    o = ctx["bolso_obj"]
    if osso and "bolso_local" in cc:
        Mb = arm.matrix_world @ arm.pose.bones[osso].matrix
        o.matrix_world = Mb @ cc["bolso_local"]


def micro_objetos(ctx):
    col = ctx["col"]
    b = OT.barra_embrulhada(col, "barra")
    s = OT.saco_espiga(col, "saco")
    pp = OT.pipocas(col, n=40)
    ond = OT.ondas(ctx["info"]["efeitos"], n=4)
    for o in [b["pai"], s["pai"]] + [d["pai"] for d in pp]:
        _sem_colisao(o)
    ctx.update({"barra": b, "saco": s, "pipocas": pp, "ondas": ond, "alavanca": ctx["info"]["alavanca"]})


def _bola_alavanca(ctx, ang):
    """Where is the center of the red ball with the lever in `ang` degrees."""
    piv = ctx["info"]["marcas"]["alavanca"]
    a = math.radians(ang)
    return piv + Vector((0.016, -math.sin(a) * 0.215, math.cos(a) * 0.215))


def micro_roteiro(cmv, ctx):
    M = ctx["info"]["marcas"]
    PX = M["percy"]
    rumo_p = 180.0                                            # facing the bench (+Y)
    bz = M["bancada_z"]
    SACO0 = Vector((PX[0] + 0.45, 1.47, bz + 0.002))          # The bag waits on the top, to the right of it
    pp_ = ctx["p"]["micro_percy"]
    ap = cmv.ator(pp_, PX, rumo=rumo_p)
    alvo = M["milho"]
    # ---- T1: The lever. The palm is outside the ball (the ball between the palm and the side of the machine)
    for nome_p, ang, dx, pega in (("t_percy_alav_pairar.E", ALAV_OFF, 0.075, "relaxada"),
                                  ("t_percy_alav_off.E", ALAV_OFF, 0.040, "cilindro"),
                                  ("t_percy_alav_on.E", ALAV_ON, 0.040, "cilindro"),
                                  ("t_percy_alav_solta.E", ALAV_ON, 0.10, "relaxada")):
        bola = _bola_alavanca(ctx, ang) + Vector((dx, 0.0, 0.0))
        if nome_p == "t_percy_alav_solta.E":          # released out of the cabinet (descent down, fingers entered
            bola = _bola_alavanca(ctx, ang) + Vector((0.14, -0.10, -0.05))   # 3 cm in the corner, q42)
        registrar(nome_p, juntas={"cabeca": [4, 0, 0], "coluna1": [4, 0, 0]},
                  maos={"E": {"pega": pega, "forca": 1.15 if pega == "cilindro" else 1.0}},
                  alcance={"E": {"local": local_de(PX, rumo_p, tuple(bola)), "normal_local": [1, 0, 0],
                                 "peso_normal": 0.7}})
    # ---- T2: the pocket and the candy
    bx, bzz = BOLSO
    registrar("t_percy_bate_bolso.E", juntas={"cabeca": [0, 0, 0]}, maos={"E": {"pega": "apoio"}},
              alcance={"E": {"local": [bx, BOLSO_Y_BAIXO - 0.035, bzz - 0.03], "normal_local": [0, 1, 0],
                             "peso_normal": 0.6}})
    registrar("t_percy_bate_bolso2.E", juntas={"cabeca": [0, 0, 0]}, maos={"E": {"pega": "apoio"}},
              alcance={"E": {"local": [bx, BOLSO_Y_BAIXO - 0.075, bzz - 0.02], "normal_local": [0, 1, 0],
                             "peso_normal": 0.6}})
    # the role of candy: upside down in pocket, the tip of the 4 cm paper above the pocket mouth (BOLSO z)
    # (the upper hand, palm down, does not arrive: the tweezers are 10 cm in front of the chest; on the side, yes)
    melhor = None
    for nl in ([-1.0, 0.0, 0.0], [-0.7, 0.6, 0.0], [0.0, 1.0, 0.0], [-0.6, 0.3, -0.6], [0.0, 0.0, -1.0]):
        registrar_pinca(pp_, PX, rumo_p, "t_percy_belisca.E", "E", (bx, BOLSO_Y_BAIXO - 0.012, bzz + 0.055),
                        normal_local=nl, peso_normal=0.5, juntas={"cabeca": [0, 0, 0]})
        e = (Vector(local_de(PX, rumo_p, tuple(_pinca_mundo(pp_.arm, "E")))) -
             Vector((bx, BOLSO_Y_BAIXO - 0.012, bzz + 0.055))).length
        if melhor is None or e < melhor[0]:
            melhor = (e, nl, dict(PP.POSES["t_percy_belisca.E"]))
    PP.POSES["t_percy_belisca.E"] = melhor[2]
    pp_._cache.pop("t_percy_belisca.E", None)
    pp_.pose("t_percy_belisca.E")
    bpy.context.view_layer.update()
    pin0 = local_de(PX, rumo_p, tuple(_pinca_mundo(pp_.arm, "E")))     # where the candy paper is in the pocket
    print(f"[pinca] bolso: melhor normal {melhor[1]} error {melhor[0] * 100:.1f} cm; sweet in {pin0}")
    # the hand spreads over the pocket, in the candy itself (v8: 8,5 cm below the paper the hand was in the air in the
    # front of the belly and read "hand down"), twice
    for nome_b, dy in (("t_percy_bate_bolso.E", 0.0), ("t_percy_bate_bolso2.E", -0.035)):
        registrar(nome_b, juntas={"cabeca": [0, 0, 0]}, maos={"E": {"pega": "apoio"}},
                  alcance={"E": {"local": [pin0[0], pin0[1] - 0.03 + dy, pin0[2] - 0.035], "normal_local": [0, 1, 0],
                                 "peso_normal": 0.6}})
        pp_._cache.pop(nome_b, None)
    registrar_pinca(pp_, PX, rumo_p, "t_percy_barra.E", "E", (0.27, -0.36, 1.36), normal="baixo", peso_normal=0.3,
                    juntas={"cabeca": [0, 0, 0]})
    # ---- T3: the candy goes to the top (to the left of it, lying down), the bag goes to the front of the dish
    registrar_pinca(pp_, PX, rumo_p, "t_percy_barra_mesa.E", "E", (0.24, -0.30, bz + 0.13), normal="baixo",
                    peso_normal=0.3, juntas={"cabeca": [6, 0, 0], "coluna1": [6, 0, 0]})
    registrar_pinca(pp_, PX, rumo_p, "t_percy_barra_solta.E", "E", (0.24, -0.28, bz + 0.17), pega="aberta",
                    normal="baixo", peso_normal=0.3, juntas={"cabeca": [6, 0, 0], "coluna1": [6, 0, 0]})
    l_saco0 = local_de(PX, rumo_p, (SACO0.x, SACO0.y, bz + SACO_ALCA))
    l_alvo = local_de(PX, rumo_p, (alvo.x, alvo.y, bz + SACO_ALCA))
    sa = SACO_AJUSTE
    for nome_p, alvo_l, pega in (("t_percy_saco_pairar.D", (l_saco0[0] + sa[0], l_saco0[1] + sa[1],
                                                            l_saco0[2] + sa[2] + 0.04), "relaxada"),
                                 ("t_percy_saco_pega.D", (l_saco0[0] + sa[0], l_saco0[1] + sa[1], l_saco0[2] + sa[2]),
                                  "pinca"),
                                 ("t_percy_saco_alto.D", (l_alvo[0], l_alvo[1], l_alvo[2] + 0.07), "pinca"),
                                 ("t_percy_saco_pousa.D", (l_alvo[0], l_alvo[1], l_alvo[2]), "pinca"),
                                 ("t_percy_saco_abre.D", (l_alvo[0], l_alvo[1], l_alvo[2] + 0.02), "aberta"),
                                 ("t_percy_saco_sobe.D", (l_alvo[0] - 0.05, l_alvo[1] + 0.12, l_alvo[2] + 0.22),
                                  "relaxada")):
        registrar_pinca(pp_, PX, rumo_p, nome_p, "D", alvo_l, pega=pega, normal_local=[0, 0, -1], peso_normal=0.3,
                        juntas={"cabeca": [6, 0, 0], "coluna1": [6, 0, 0], "coluna2": [4, 0, 0]},
                        maos_extra={"E": {"pega": "relaxada"}})
    # ---- T5: hands open at chest height, palms forward and upward ("look at this!")
    registrar("t_percy_riso", juntas={"coluna1": [-6, 0, 0], "cabeca": [-4, 0, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "aberta"}},
              alcance={"E": {"local": [0.27, -0.20, 1.30], "normal_local": [0.3, -1, 0.6], "peso_normal": 0.4},
                       "D": {"local": [-0.27, -0.20, 1.30], "normal_local": [-0.3, -1, 0.6], "peso_normal": 0.4}})
    registrar("t_percy_riso2", juntas={"coluna1": [-8, 0, 0], "cabeca": [-8, 0, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "aberta"}},
              alcance={"E": {"local": [0.29, -0.18, 1.36], "normal_local": [0.3, -1, 0.7], "peso_normal": 0.4},
                       "D": {"local": [-0.29, -0.18, 1.36], "normal_local": [-0.3, -1, 0.7], "peso_normal": 0.4}})
    registrar("t_percy_parado", maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    # ---- Percy
    ap.chave(0, "t_percy_alav_pairar.E")
    ap.chave(8, "t_percy_alav_off.E", dur=8, antecipa=False)
    ap.chave(Q_LIGA, "t_percy_alav_on.E", dur=14, antecipa=False, mola=False)
    ap.chave(42, "t_percy_parado", dur=16, antecipa=False)        # (v8b) lets loose and goes straight down, without stopping in the air
    ap.olhar(-10, _bola_alavanca(ctx, ALAV_OFF), cruza=8)
    ap.olhar(Q_LIGA + 2, M["valvula"], cruza=8)
    ap.olhar(40, M["prato"], cruza=10)
    expressao(ap, 0, ate=Q_LIGA, sobrancelha=0)
    expressao(ap, Q_LIGA + 2, ate=58, sobrancelha=0, boca="sorriso")
    # T2: Feel (look at the chest), beat the hand, pinch the paper and pull the candy out
    ap.olhar(60, local_para_mundo(PX, rumo_p, (0.13, -0.60, 1.10)), cruza=8)
    expressao(ap, 60, ate=90, sobrancelha="brava")
    # (v8) without the beating in the pocket: spread against the belly the hand did not arrive (it was in the air near the top); he looks,
    # frown and go straight with the tweezers on the candy paper
    ap.chave(80, "t_percy_belisca.E", dur=12, antecipa=False)
    ap.chave(94, "t_percy_barra.E", dur=12, antecipa=False)
    ap.olhar(88, local_para_mundo(PX, rumo_p, (0.27, -0.40, 1.28)), cruza=8)   # the soft sweet hanging
    expressao(ap, 92, ate=104, sobrancelha="surpresa", boca="o")
    ap.olhar(104, M["prato"], cruza=8)                                         # Look at the dish: it was the machine
    expressao(ap, 104, ate=126, sobrancelha="surpresa", boca=0)
    # T3: the candy for the top, the bag for the front of the dish
    # (each key is the whole body: a "stopped" key in the middle pulled the arm of the bag down; v8 q128 the tweezers
    # 17 cm. The poses of the bag already have the left arm loose, and the transitions do not overlap)
    # (fingers opening and closing in 5-6 frames: with 3-4 the conference accused jump joint on fingers)
    ap.chave(118, "t_percy_barra_mesa.E", dur=8, antecipa=False)
    ap.chave(124, "t_percy_barra_solta.E", dur=6, antecipa=False, mola=False)
    ap.chave(132, "t_percy_saco_pairar.D", dur=8, antecipa=False)
    ap.chave(137, "t_percy_saco_pega.D", dur=5, antecipa=False, mola=False, atraso=False)
    ap.chave(144, "t_percy_saco_alto.D", dur=7, antecipa=False, mola=False, atraso=False)
    ap.chave(150, "t_percy_saco_pousa.D", dur=6, antecipa=False, mola=False, atraso=False)
    ap.chave(155, "t_percy_saco_abre.D", dur=5, antecipa=False, mola=False, atraso=False)
    ap.chave(163, "t_percy_saco_sobe.D", dur=8, antecipa=False, mola=False, atraso=False)
    ap.chave(175, "t_percy_parado", dur=12)
    ap.olhar(112, local_para_mundo(PX, rumo_p, (0.24, -0.30, bz + 0.05)), cruza=6)
    ap.olhar(126, SACO0 + Vector((0, 0, 0.30)), cruza=8)
    ap.olhar(141, alvo + Vector((0, 0, 0.30)), cruza=8)
    expressao(ap, 126, ate=200, sobrancelha=0)
    # T5: the burst (in the insert he waits, with the look in the bag), then the laughter
    ap.chave(206, "t_percy_riso", dur=8)
    ap.chave(222, "t_percy_riso2", dur=10)
    ap.chave(236, "t_percy_riso", dur=10)
    expressao(ap, 200, ate=210, sobrancelha="surpresa", boca="o")
    # (reviewer 06/12) with head 26-32° down the nose covered the mouth and the "surprise" view from above read bravo: no
    # laugh he lifts his head forward (next to the lens), laughing mouth, happy eyebrow
    ap.olhar(208, local_para_mundo(PX, rumo_p, (0.40, -1.50, 1.62)), cruza=8)
    expressao(ap, 210, ate=256, sobrancelha="contente", boca="riso")
    # (06/12, 15 s) T6: hands go down, trunk goes back a little and it looks at the top of the machine, happy
    registrar("t_percy_olha_alto", juntas={"coluna1": [-6, 0, 0], "coluna2": [-3, 0, 0]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    ap.chave(272, "t_percy_olha_alto", dur=16)
    ap.olhar(258, Vector((-1.05, 1.85, 1.90)), cruza=14, tronco=True)     # the top of the cabinet
    expressao(ap, 256, ate=N, sobrancelha="contente", boca="sorriso")
    ctx["q_pega_saco"], ctx["q_pousa"], ctx["q_solta_saco"] = 137, 150, 155
    ctx["q_belisca"], ctx["q_solta_barra"] = 80, 124
    ctx["q_estufa"], ctx["q_abre"], ctx["q_estoura"] = 164, 174, 176
    ctx["saco0"] = SACO0
    ctx["PX"], ctx["rumo_p"] = PX, rumo_p
    return {"micro_percy": ap}


# cameras: behind the countertop (side of the wall of the bottom), from where you see the face of those facing it
CAM_MI = {
    # T1 from the back and right: the entire machine (back panel lit, side with lever and warning, dish) and
    # Percy from the waist up pulling the lever; the top only at the foot of the frame
    1: {"pos": [(0.70, 2.95, 1.62), (0.65, 2.89, 1.60)], "olha": [(-0.62, 1.50, 1.28), (-0.60, 1.50, 1.29)],
        "lente": (25.0, 26.0)},
    # Percy's average T2 (waist up), the plate on the left edge dropping the waves towards him
    2: {"pos": [(0.32, 2.45, 1.48), (0.30, 2.41, 1.48)], "olha": [(-0.54, 1.30, 1.28), (-0.54, 1.30, 1.29)],
        "lente": (26.0, 27.5)},
    # T3 from the back, higher and right: the plate on the left, the candy on the top, the bag coming from the right to the mouth
    3: {"pos": [(1.06, 2.04, 1.22), (1.03, 2.02, 1.22)], "olha": [(-0.36, 1.48, 1.06), (-0.36, 1.48, 1.06)],
        "lente": (24.0, 25.0)},          # (v8b) right, low and 30° T2: no jump cutting and no face from above
    # T4 insert: the bag in front, the plate behind mouth for the lens (waves come towards the bag)
    # (v8) side to beam: the plate on the left, the arches "(((" passing, the bag on the right
    4: {"pos": [(0.62, 2.12, 1.46), (0.60, 2.11, 1.45)], "olha": [(-0.32, 1.74, 1.02), (-0.31, 1.73, 1.03)],
        "lente": (28.0, 30.0)},          # (v8b) further: the bag and plate whole in the frame (close, the bag
    #                                      It was cut on the edge and the dish went out the other side)
    # T5 average front: laughter, popcorn flying between it and the lens
    5: {"pos": [(0.10, 2.40, 1.60), (0.10, 2.34, 1.60)], "olha": [(-0.38, 1.16, 1.44), (-0.38, 1.16, 1.45)],
        "lente": (28.0, 29.0)},          # (v8b) at eye height: from below, the nose covered the mouth of laughter
    # (06/12) T6 from the bottom and right, more open than T1: the whole machine and it next to it looking up at it
    # (reviewer) The aim rises with his gaze, from Percy to the top of the machine (height must be seen)
    6: {"pos": [(0.85, 2.95, 1.05), (0.82, 2.92, 1.02)], "olha": [(-0.70, 1.50, 1.30), (-0.85, 1.70, 1.78)],
        "lente": (20.0, 19.0)},
}


def micro_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    saco = _cache_micro(ctx)["saco_no_tampo"]
    ctx.pop("mi_cache", None)
    alvo = ctx["info"]["marcas"]["milho"]
    dx, dy = saco.x - alvo.x, saco.y - alvo.y
    print(f"[camera] saco pousa a ({dx * 100:+.1f}, {dy * 100:+.1f}) cm of the mark: insert accompanying")
    CAM = {k: {kk: (list(vv) if kk == "lente" else [tuple(p) for p in vv]) for kk, vv in c.items()}
           for k, c in CAM_MI.items()}
    for kk in ("pos", "olha"):
        CAM[4][kk] = [(p[0] + dx, p[1] + dy, p[2]) for p in CAM[4][kk]]
    tam = {1: "geral", 2: "medio", 3: "medio", 4: "close", 5: "medio", 6: "geral"}
    quem = {1: ["micro_percy"], 2: ["micro_percy"], 3: ["micro_percy"], 4: [], 5: ["micro_percy"], 6: ["micro_percy"]}
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM[plano]
        if quem[plano]:
            pl.tomada(a, b, "unico", [at[n] for n in quem[plano]], tamanho=tam[plano], lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=8)
    ctx["cams"] = cams
    return pl, cams


def _cache_micro(ctx):
    """Where the bag is landed (where the hand left it, with the base on the top) and the palm displacement -> mouth in the handle;
    where the candy is on the top (where the hand let it loose)."""
    if "mi_cache" in ctx:
        return ctx["mi_cache"]
    cmv, quadros = ctx["cmv"], ctx["quadros"]
    ap = ctx["p"]["micro_percy"]
    out = {}
    bz = ctx["info"]["marcas"]["bancada_z"]
    cmv.aplicar(quadros, ctx["q_pega_saco"])
    bpy.context.view_layer.update()
    c0 = _pinca_mundo(ap.arm, "D")
    s0 = ctx["saco0"]
    out["desloc"] = Vector((s0.x - c0.x, s0.y - c0.y, s0.z - (c0.z - SACO_ALCA)))
    out["erro_pega"] = out["desloc"].length
    cmv.aplicar(quadros, ctx["q_pousa"])
    bpy.context.view_layer.update()
    c = _pinca_mundo(ap.arm, "D")
    out["saco_no_tampo"] = Vector((c.x + out["desloc"].x, c.y + out["desloc"].y, bz + 0.002))
    out["erro_pouso"] = (c.z - SACO_ALCA + out["desloc"].z) - bz
    cmv.aplicar(quadros, ctx["q_belisca"])            # The candy waits in the pocket exactly where the tweezers will pick up
    bpy.context.view_layer.update()
    out["pin_bolso"] = _pinca_mundo(ap.arm, "E")
    out["rumo_bolso"] = ap.arm.matrix_world.to_euler().z
    osso_b = next((n for n in ("Spine1", "Spine", "Spine2", "Hips") if n in ap.arm.pose.bones), None)
    if osso_b:                                        # (v9) the pocket in the space of the trunk bone, in this box
        rz = out["rumo_bolso"]
        frente = Vector((math.sin(rz), -math.cos(rz), 0.0))
        pos = out["pin_bolso"] + frente * 0.014 + Vector((0, 0, -0.050))
        Mw = Matrix.Translation(pos) @ Matrix.Rotation(math.atan2(-frente.x, frente.y), 4, "Z")
        Mb = ap.arm.matrix_world @ ap.arm.pose.bones[osso_b].matrix
        out["bolso_local"] = Mb.inverted() @ Mw
    cmv.aplicar(quadros, ctx["q_solta_barra"] - 1)
    bpy.context.view_layer.update()
    pb = _pinca_mundo(ap.arm, "E")
    rumo_b = ap.arm.matrix_world.to_euler().z
    out["barra_pendurada"] = (Matrix.Translation(pb) @ Matrix.Rotation(rumo_b - math.pi, 4, "Z") @
                              Matrix.Rotation(math.pi, 4, "X") @ Matrix.Translation((0, 0, 0.02)) @
                              Matrix.Diagonal((1.4, 1.4, 1.4, 1.0)))
    out["barra_no_tampo"] = Vector((pb.x, pb.y, bz + 0.012))
    out["rumo"] = rumo_b
    ctx["mi_cache"] = out
    q_atual = bpy.context.scene.frame_current
    cmv.aplicar(quadros, q_atual)
    bpy.context.view_layer.update()
    return out


def micro_por_quadro(q, ctx, at):
    cc = _cache_micro(ctx)
    _bolso_colete(ctx)
    ap = ctx["p"]["micro_percy"]
    b, s = ctx["barra"], ctx["saco"]
    mk = ctx["info"]["marcas"]
    bz = mk["bancada_z"]
    # the lever follows the hand between the handle and the release (the ball does not slip from the palm); before off, then on
    alav = ctx["alavanca"]
    if q < 8:
        ang = ALAV_OFF
    elif q >= Q_LIGA:
        ang = ALAV_ON
    else:
        c, _ = PQ.palma_mundo(ap.arm, "E")
        d = c - mk["alavanca"]
        ang = math.degrees(math.atan2(-d.y, d.z))
        ang = min(max(ang, ALAV_ON), ALAV_OFF)
    alav["pivo"].rotation_euler = (math.radians(ang), 0, 0)
    # valve and windows: turned off until the lever rises, then lit with a light tremor
    luz = 0.12 if q < Q_LIGA else min(1.0, 0.12 + (q - Q_LIGA) / 4) * (0.92 + 0.08 * math.sin(q * 1.7))
    for nd in ctx["info"]["tubo_mat"].node_tree.nodes:
        if nd.type == "EMISSION":
            nd.inputs["Strength"].default_value = luz
    # waves: from the plate, out of gear; the camera of the frame decides the plane of the arches
    cams = ctx.get("cams")
    cam_pos = Vector(cams[q]["pos"]) if cams and cams[q] else Vector((0.4, 2.5, 1.4))
    # in the T2 the wave front goes to his pocket (the sweet melts); in the rest, to the place of the bag; in the T5 not (the dish
    # Stays out of the picture and the arches were left in front of the laughter)
    if 56 <= q < 112:
        alvo_o = cc["pin_bolso"]
    else:
        alvo_o = cc["saco_no_tampo"] + Vector((0, 0, 0.09))
    eixo_o = (alvo_o - mk["boca_onda"])
    OT.ondas_em(ctx["ondas"], q, Q_LIGA + 2, mk["boca_onda"], eixo_o.normalized(), cam_pos, periodo=18,
                alcance=max(eixo_o.length - 0.06, 0.15), r0=0.05, r1=0.13, ligado=q < 206)
    # the candy: in the pocket with red paper upwards (as shown from the beginning); from tweezers to top; on top after
    _mostrar(ap.arm, not (160 <= q < 206))          # in the insert it stays out (the arm entered by the edge; v8)
    rumo = ap.arm.matrix_world.to_euler().z
    mole = min(1.0, max(0.0, (q - 30) / 50.0))
    if q < ctx["q_belisca"]:
        # upside down (the candy inside the pocket, the paper out), where the tweezers will pick up on q_belisca
        m = (Matrix.Translation(cc["pin_bolso"]) @ Matrix.Rotation(rumo - math.pi, 4, "Z") @
             Matrix.Rotation(math.pi, 4, "X"))
        b["pai"].matrix_world = m @ Matrix.Translation((0, 0, 0.02)) @ Matrix.Diagonal((1.4, 1.4, 1.4, 1.0))
        OT.barra_mole(b, 0.0, q)
        for sg in b["segs"]:
            sg["seg"].hide_render = True                  # The candy is in the pocket
        for pg in b["pingos"]:
            pg.hide_render = True
    elif q < ctx["q_solta_barra"]:
        pin = _pinca_mundo(ap.arm, "E")
        # Hanging by the tweezers: paper in hand, sweet falling soft down, wide face to the T2 camera
        m = Matrix.Translation(pin) @ Matrix.Rotation(rumo - math.pi, 4, "Z") @ Matrix.Rotation(math.pi, 4, "X")
        b["pai"].matrix_world = m @ Matrix.Translation((0, 0, 0.02)) @ Matrix.Diagonal((1.4, 1.4, 1.4, 1.0))
        for sg in b["segs"]:
            sg["seg"].hide_render = False
        OT.barra_mole(b, mole, q)
    else:
        # lying on the top where the hand loosed (paper and soft candy spread), without new drops
        m = (Matrix.Translation(cc["barra_no_tampo"]) @ Matrix.Rotation(cc["rumo"] - math.pi * 0.85, 4, "Z") @
             Matrix.Rotation(math.pi / 2, 4, "X")) @ Matrix.Diagonal((1.4, 1.4, 1.4, 1.0))
        u = _liso((q - ctx["q_solta_barra"]) / 5.0)          # (v8b) Lies on 5 frames, hanging to lying
        b["pai"].matrix_world = cc["barra_pendurada"].lerp(m, u)
        for sg in b["segs"]:
            sg["seg"].hide_render = False
        OT.barra_mole(b, 1.0, 0)
        for pg in b["pingos"]:
            pg.hide_render = True
    # the bag: wait on the top on the right, go in the tweezers, stay where the hand left; greenhouse, open and burst
    if q < ctx["q_pega_saco"]:
        s["pai"].matrix_world = Matrix.Translation(ctx["saco0"])
    elif q < ctx["q_pousa"]:
        c = _pinca_mundo(ap.arm, "D")
        pos = c + Vector((0, 0, -SACO_ALCA)) + cc["desloc"]
        pos.z = max(pos.z, bz)
        s["pai"].matrix_world = Matrix.Translation(pos)
    else:
        pos = cc["saco_no_tampo"].copy()
        if q >= ctx["q_estufa"]:
            k = q - ctx["q_estufa"]
            tre = min(1.0, k / 10.0)
            pos += Vector((0.004 * tre * math.sin(k * 2.7), 0.003 * tre * math.cos(k * 3.1), 0.0))
        s["pai"].matrix_world = Matrix.Translation(pos)
    est = min(1.0, max(0.0, (q - ctx["q_estufa"]) / 10.0))
    abre = min(1.0, max(0.0, (q - ctx["q_abre"]) / 4.0))
    OT.saco_estufa(s, est, abre)
    boca = cc["saco_no_tampo"] + Vector((0, 0, s["altura"] + 0.01))
    OT.pipoca_em(ctx["pipocas"], q, ctx["q_estoura"], 50, boca, bz, tampo=mk["bancada_x"] + mk["bancada_y"])


def PX_MI(ctx):
    return ctx["PX"]


def micro_medir(ctx, at):
    ap = ctx["p"]["micro_percy"]
    PX, rumo = ctx["PX"], ctx["rumo_p"]
    s = ctx["saco"]
    _ir(ctx, at, 0)
    dg = bpy.context.evaluated_depsgraph_get()
    for lx, lz in ((0.10, 1.30), (0.13, 1.06), (0.13, 1.10)):
        o = local_para_mundo(PX, rumo, (lx, -0.6, lz))
        d = local_para_mundo(PX, rumo, (lx, 0.0, lz)) - o
        ok, pos, nor, idx, ob, mat = bpy.context.scene.ray_cast(dg, o, d.normalized())
        if ok:
            print(f"[medir] micro: corpo em x {lx} z {lz}: front to local y {local_de(PX, rumo, pos)[1]} ({ob.name})")
    for q in (0, 8, 16, Q_LIGA, 34):
        _ir(ctx, at, q)
        c, n = PQ.palma_mundo(ap.arm, "E")
        bola = _bola_alavanca(ctx, math.degrees(ctx["alavanca"]["pivo"].rotation_euler.x))
        print(f"[medir] micro q{q}: palm E-> lever ball {(c - bola).length * 100:.1f} cm "
              f"(palma {[round(v, 3) for v in c]}, bola {[round(v, 3) for v in bola]})")
    for q in (72, 80, 94, 104, 118, 123):
        _ir(ctx, at, q)
        pin = _pinca_mundo(ap.arm, "E")
        print(f"[medir] micro q{q}: local and clamp {local_de(PX, rumo, pin)}")
    cc = _cache_micro(ctx)
    dl = cc["desloc"]
    print(f"[medir] micro: bag grip error (pinch vs opening) {dl.length * 100:.1f} cm; add to SACO_AJUSTE (local) "
          f"{local_de((0, 0), ctx['rumo_p'], (dl.x, dl.y, dl.z))}")
    for q in (132, 137, 144, 150, 155, 163):
        _ir(ctx, at, q)
        c = _pinca_mundo(ap.arm, "D")
        base = s["pai"].matrix_world.translation
        np_, pr = _pele_dentro(ap.malha, s["corpo"])
        print(f"[medir] micro q{q}: D z clamp {c.z:.3f}, bag base z {base.z:.3f}; tweezers -> bag mouth "
              f"{(c - base - Vector((0, 0, SACO_ALCA))).length * 100:.1f} cm; pele dentro do saco {np_} ({pr:.1f} cm)")
    print(f"[medir] micro: placement error {cc['erro_pouso'] * 100:+.1f} cm; bag on top "
          f"{[round(v, 3) for v in cc['saco_no_tampo']]}, marca {[round(v, 3) for v in ctx['info']['marcas']['milho']]}")
    perto = 0
    for q in range(176, 240, 4):
        _ir(ctx, at, q)
        cab = ap.ator.ponto("Head", 0.0)
        for d in ctx["pipocas"]:
            o = d["pai"]
            if o.hide_render:
                continue
            p = o.matrix_world.translation
            if abs(p.x - PX[0]) < 0.25 and abs(p.y - PX[1]) < 0.22 and p.z < cab.z + 0.15:
                perto += 1
    print(f"[medir] micro: popcorn inside Percy’s body (50 x 44 cm box): {perto}")


# =================================================References====External links==
def _filhos(o):
    return [o] + list(o.children_recursive)


def picole_noite_heroi(ctx):
    return [x for x in _filhos(ctx["copo"]["pai"]) if "geada" not in x.name]


def picole_manha_heroi(ctx):
    return _filhos(ctx["picole"]["pai"]) + [x for x in _filhos(ctx["copo"]["pai"]) if "geada" not in x.name]


def micro_heroi(ctx):
    return (_filhos(ctx["saco"]["pai"]) + _filhos(ctx["barra"]["pai"]) + _filhos(ctx["alavanca"]["pai"]) +
            [o for o in bpy.data.objects if o.name.startswith(("prato", "corneta2", "gabinete", "valvula"))])


def _apoio(*prefixos):
    return [o for o in bpy.data.objects if o.name.startswith(prefixos)]


def picole_noite_foco(q, ctx):
    if 54 <= q < 100:                         # the mother alone (nite); the rest blurs behind
        return _filhos(ctx["p"]["picole_mae"].arm)
    obs = _filhos(ctx["copo"]["pai"]) + _apoio("corrimao", "poste", "geada_trilho")   # insert: cup and handrail
    if q < Q_SOLTA_COPO + 4:                     # (v8b) the hand that puts the cup in focus with it (judge)
        obs += _filhos(ctx["p"]["picole_frank"].arm)
    return obs


def picole_manha_foco(q, ctx):
    return (_filhos(ctx["p"]["picole_frank"].arm) + _filhos(ctx["picole"]["pai"]) + _filhos(ctx["copo"]["pai"]) +
            _apoio("corrimao", "poste", "balaustre"))


def micro_foco(q, ctx):
    obs = _filhos(ctx["saco"]["pai"]) + [x for d in ctx["pipocas"] for x in _filhos(d["pai"])]
    obs += _filhos(ctx["barra"]["pai"])          # (v8b) the sweet in the whole clear cap (coast in insert, judge)
    obs += _apoio("bancada_tampo", "prato", "corneta2")
    if q < 160:                                  # (v8b) medium plans: clear Percy, the background blurs
        obs += _filhos(ctx["p"]["micro_percy"].arm) + _filhos(ctx["alavanca"]["pai"])
    if q >= 200:
        obs += _filhos(ctx["p"]["micro_percy"].arm)
    return obs



# =================================================Club========06/12===: The opening of "The Glass That Didn't Shrapnel"
# Paris, 1903: Édouard examines a glass balloon raised against light, it slips from the hand, cracks on the ground and does not
# pieces; in the next plane (ellipse: already caught him from the ground) he holds the balloon cracked in the palm and looks at the film by
# inside; the idea. Henri, the helper, next to it. The fall is physical (dropped on Q_VIDRO_SOLTA, hits the ground on Q_VIDRO_CHAO).
# One action per plan; the laboratory radar machine (from 1945) leaves the scene.
# (2nd test, 06/12) 1st test: the balloon at mouth read "drinking" and the open hand of the release covered the face; the
# insert aimed at the point of release and not where the balloon stops (it was in a corner, the shoe dominated); the plan "of
# "low" did not have the balloon and left the two cut on the edges; the final close-up had the face below and the high void.
Q_VIDRO_SOLTA, Q_VIDRO_CHAO, Q_VIDRO_PEGA = 122, 136, 226
ED_MARCA, HE_MARCA = (-0.36, 1.02), (0.52, 1.12)   # (the 0,60 m his left arm entered 3-7 cm into Henri;
# with open loose arm 10°, the left hand fell into the Henri hand on T1 and read "hand in hand": standard arm, the Henri
# 10 cm further and the camera of the T1 further forward — both hands to 7° on screen, not 4,7°)
VIDRO_ESCONDE = ("alavanca", "aviso", "botao", "corneta", "gabinete", "gaveta", "grade", "janelinha", "mostrador",
                 "ponteiro", "prato", "valvula")
VI_ERGUE = [-0.30, -0.24, 1.70]       # T1: right palm raised above the head (the balloon against light, outside the face)
# (blind reading 06/12: at eye height, seen from the camera of T1 his look at the balloon went towards the lens and read
# "look forward, not into the bottle"; above the head he looks up)
VI_SEGURA = [-0.20, -0.36, 1.27]      # T4: the right hand holds the neck in front and right, below the chin; the
                                      # balloon hanging down (3rd test: palm "up" came out facing down,
                                      # the balloon under the hand and fingers in front of the face)
VI_GARGALO = 0.083                    # From the middle of the balloon to where the hand grabs the neck
VI_ROLA = 0.04                        # on the floor the balloon rolls 4 cm back (around the neck), the cracks forward
# (the loose arm of the Édouard: the "stop" base lowers 40° from the rest, but his rig rests more open and the
# arm was the ~40° of the body, with the hand in the hand of Henri on T1; "braco.E" -68 leaves the arm lying beside the body)


def vidro_objetos(ctx):
    for o in bpy.data.objects:
        if o.name.startswith(VIDRO_ESCONDE):
            o.hide_render = True
            o.hide_viewport = True
    col = ctx["col"]
    f = OT.frasco(col, "frasco")
    _sem_colisao(f["pai"])
    ctx["frasco"] = f
    # period glassery on the bottom shelf (without cracks)
    prat = bpy.data.objects.get("prateleira")
    if prat is not None:
        bb = [prat.matrix_world @ Vector(v) for v in prat.bound_box]
        zt = max(v.z for v in bb)
        cx = sum(v.x for v in bb) / 8.0
        cy = sum(v.y for v in bb) / 8.0
        for k, dx in enumerate((-0.55, -0.30, 0.25, 0.50)):
            g = OT.frasco(col, f"vidraria{k}", rachaduras=False)
            g["pai"].location = (cx + dx, cy, zt + g["raio"])
            g["pai"].scale = (0.8 + 0.15 * (k % 2),) * 3
            _sem_colisao(g["pai"])


def vidro_roteiro(cmv, ctx):
    # facing the room (-Y), with back to the countertop and glass shelf: the camera on the side of the room sees the
    # face, hands and floor
    rumo = 0.0
    ed_p, he_p = ctx["p"]["vidro_edouard"], ctx["p"]["vidro_henri"]
    ae = cmv.ator(ed_p, ED_MARCA, rumo=rumo)
    ah = cmv.ator(he_p, HE_MARCA, rumo=rumo)
    r = ctx["frasco"]["raio"]
    registrar("t_ed_examina.D", juntas={"coluna1": [-3, 0, 0], "braco.E": [8, -68, 0], "antebraco.E": [20, 0, -75]},
              maos={"D": {"pega": "cilindro", "forca": 0.85}, "E": {"pega": "relaxada"}},
              alcance={"D": {"local": VI_ERGUE, "normal_local": [1, 0, 0.35], "peso_normal": 0.5}})
    registrar("t_ed_solta.D", juntas={"coluna1": [-3, 0, 0], "braco.E": [8, -68, 0], "antebraco.E": [20, 0, -75]},
              maos={"D": {"pega": "aberta"}, "E": {"pega": "relaxada"}},
              alcance={"D": {"local": [VI_ERGUE[0] - 0.02, VI_ERGUE[1], VI_ERGUE[2] + 0.02], "normal_local": [1, 0, 0.35],
                             "peso_normal": 0.5}})
    registrar("t_ed_susto", juntas={"coluna1": [-4, 0, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "aberta"}},
              alcance={"E": {"local": [0.22, -0.24, 1.28], "normal_local": [0.2, -1, 0.3], "peso_normal": 0.4},
                       "D": {"local": [-0.22, -0.24, 1.28], "normal_local": [-0.2, -1, 0.3], "peso_normal": 0.4}})
    registrar("t_ed_olha", juntas={"coluna1": [8, 0, 0], "coluna2": [4, 0, 0], "braco.E": [8, -68, 0], "antebraco.E": [20, 0, -75], "braco.D": [8, -68, 0], "antebraco.D": [20, 0, -75]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    # T4: Hold the balloon cracked by the neck, hanging, in front of the chest; T5: the hand came down (out of the close)
    registrar("t_ed_mostra.D", juntas={"coluna1": [4, 0, 0], "braco.E": [8, -68, 0], "antebraco.E": [20, 0, -75]},
              maos={"D": {"pega": "cilindro", "forca": 1.0}, "E": {"pega": "relaxada"}},
              alcance={"D": {"local": VI_SEGURA, "normal_local": [1, 0, 0], "peso_normal": 0.5}})
    registrar("t_ed_ideia", juntas={"coluna1": [-3, 0, 0], "braco.E": [8, -68, 0], "antebraco.E": [20, 0, -75]},
              maos={"D": {"pega": "cilindro", "forca": 1.0}, "E": {"pega": "relaxada"}},
              alcance={"D": {"local": [VI_SEGURA[0] - 0.02, VI_SEGURA[1] + 0.10, 1.02], "normal_local": [1, 0, 0],
                             "peso_normal": 0.5}})
    registrar("t_he_parado", juntas={"coluna1": [6, 0, 0]}, maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    registrar("t_he_olha", juntas={"coluna1": [10, 0, 0], "coluna2": [4, 0, 0]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    # ---- Édouard
    ae.chave(0, "t_ed_examina.D")
    ae.chave(Q_VIDRO_SOLTA, "t_ed_solta.D", dur=3, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_VIDRO_SOLTA + 9, "t_ed_susto", dur=7, antecipa=False)
    ae.chave(170, "t_ed_olha", dur=18)
    # Ellipse in the T3 cut -> T4 (T3 only shows the floor and shoe): already caught the balloon and holds it in the palm
    ae.chave(Q_VIDRO_PEGA, "t_ed_mostra.D", dur=1, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_VIDRO_PEGA + 1, "t_ed_mostra.D", dur=1, antecipa=False, mola=False, atraso=False)
    # in the T4 cut -> T5 the hand has already gone down (close does not show; the neck at the bottom edge reads as a loose tube)
    ae.chave(TOM[5][0], "t_ed_ideia", dur=1, antecipa=False, mola=False, atraso=False)
    ae.chave(TOM[5][0] + 1, "t_ed_ideia", dur=1, antecipa=False, mola=False, atraso=False)
    erguido = local_para_mundo(ED_MARCA, rumo, (VI_ERGUE[0] + 0.05, VI_ERGUE[1], VI_ERGUE[2] + 0.02))
    na_palma = local_para_mundo(ED_MARCA, rumo, (VI_SEGURA[0] + 0.024, VI_SEGURA[1], VI_SEGURA[2] - VI_GARGALO))
    # in the fall he looks at the ground in front, not the foot (with the head to 60° the hair covered the face at the end of T2)
    chao_frente = local_para_mundo(ED_MARCA, rumo, (-0.20, -1.90, 0.45))
    chao = local_para_mundo(ED_MARCA, rumo, (VI_ERGUE[0] + 0.07, VI_ERGUE[1] - 0.02 + VI_ROLA, r))
    ae.olhar(-10, erguido, cruza=8)
    ae.olhar(Q_VIDRO_SOLTA + 2, chao_frente, cruza=10)
    ae.olhar(Q_VIDRO_PEGA - 4, na_palma, cruza=2)
    ae.olhar(TOM[5][0], local_para_mundo(ED_MARCA, rumo, (0.90, -0.80, 2.00)), cruza=12)   # the idea: up, on the side
    expressao(ae, 0, ate=Q_VIDRO_SOLTA, sobrancelha=0, boca=0)
    expressao(ae, Q_VIDRO_SOLTA + 1, ate=150, sobrancelha="surpresa", boca="o")
    expressao(ae, 151, ate=303, sobrancelha="surpresa", boca=0)
    # (blind reading: eyebrow by surprise with the smile of teeth looking up at the top read "without grace"; the idea is to
    # eyebrow that rises in decision and the smile closed)
    expressao(ae, 304, ate=N, sobrancelha="contente_alta", boca="sorriso_fechado")
    # ---- Henri: Look at the balloon in the hand of Édouard, turn with the noise and look at the balloon on the floor, then the one in the palm
    ah.chave(0, "t_he_parado")
    ah.chave(176, "t_he_olha", dur=18)
    ah.olhar(-10, erguido, cruza=8)
    ah.olhar(Q_VIDRO_CHAO + 3, chao, cruza=8)
    ah.olhar(Q_VIDRO_PEGA - 4, na_palma, cruza=2)
    expressao(ah, 0, ate=Q_VIDRO_CHAO + 2, sobrancelha=0, boca=0)
    expressao(ah, Q_VIDRO_CHAO + 3, ate=N, sobrancelha="surpresa", boca="o")
    ctx["vidro_chao"] = chao
    return {"vidro_edouard": ae, "vidro_henri": ah}


CAM_VI = {
    # T1 from the room, ahead and right of it: the two (the Édouard in front, the Henri in the side, a little behind), the balloon
    # raised to the left of the frame, the bench and the glass behind
    1: {"pos": [(-0.85, -0.68, 1.50), (-0.80, -0.64, 1.50)], "olha": [(-0.04, 1.08, 1.40), (-0.04, 1.08, 1.41)],
        "lente": (26.0, 27.0)},
    # T2 average Édouard, facing, just below the eyes, from waist to top: the hand opens next to the head and
    # the balloon falls through the entire frame until it comes out from below (the cut to the T3 is in action: it comes in from above and hits)
    2: {"pos": [(-0.62, 0.02, 1.22), (-0.61, 0.05, 1.22)], "olha": [(-0.49, 1.00, 1.45), (-0.49, 1.00, 1.45)],
        "lente": (25.0, 25.5)},
    # T3 (rental to the ground) and T4 (palm) come out of the balloon (vidro_camera); T5 the face of Édouard (the idea), eyes to a
    # third of the top
    5: {"pos": [(-0.30, 0.40, 1.50), (-0.30, 0.45, 1.50)], "olha": [(-0.36, 1.02, 1.43), (-0.36, 1.02, 1.43)],
        "lente": (36.0, 38.0)},
}


def _vidro_repouso(ctx):
    """Where the center of the balloon stops on the floor (layed down, after bounce and roll): vidro_por_quadro and cameras."""
    p0 = _vidro_soltura(ctx)
    r = ctx["frasco"]["raio"]
    return Vector((p0.x + 0.02, p0.y - 0.04 + VI_ROLA, r))


def vidro_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    R = _vidro_repouso(ctx)
    print(f"[camera] glass: flask stops at ({R.x:.2f}, {R.y:.2f})")
    CAM = dict(CAM_VI)
    # T3 insert close to the ground, from front and right, aiming the balloon stopped (the neck goes to +X: the sight walks
    # 3,5 cm to his side; slowly enter (32 -> 38 mm)
    # (3rd test) near the floor (3,5 cm above the middle of the balloon): behind it is the floor of the bottom and the wall, blue
    # (from above, the amber balloon disappeared in the peach spot of floor light)
    alvo3 = R + Vector((0.02, 0.0, 0.025))
    CAM[3] = {"pos": [tuple(R + Vector((0.15, -0.33, 0.035))), tuple(R + Vector((0.13, -0.29, 0.035)))],
              "olha": [tuple(alvo3)] * 2, "lente": (30.0, 36.0)}
    # T4 the balloon cracked in the hand: from the front and the right of it, just below the chin; the balloon below, to the left,
    # the face above looking at it (the hand is below the chin, outside the face)
    F = local_para_mundo(ED_MARCA, 0.0, (VI_SEGURA[0] + 0.024, VI_SEGURA[1], VI_SEGURA[2] - VI_GARGALO))
    olho = Vector((ED_MARCA[0], ED_MARCA[1] - 0.07, 1.53))
    c4 = F + Vector((-0.28, -0.46, 0.10))
    alvo4 = F.lerp(olho, 0.42)
    frente = (alvo4 - c4).normalized()
    CAM[4] = {"pos": [tuple(c4), tuple(c4 + frente * 0.05)], "olha": [tuple(alvo4)] * 2, "lente": (28.0, 31.0)}
    tam = {1: "medio", 2: "medio", 3: "close", 4: "close", 5: "close"}
    quem = {1: ["vidro_edouard", "vidro_henri"], 2: ["vidro_edouard"], 3: [], 4: ["vidro_edouard"],
            5: ["vidro_edouard"]}
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM[plano]
        if quem[plano]:
            tipo = "dois" if len(quem[plano]) == 2 else "unico"
            pl.tomada(a, b, tipo, [at[n] for n in quem[plano]], tamanho=tam[plano], lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=11)
    ctx["cams"] = cams
    return pl, cams


def _vidro_soltura(ctx):
    """Where the balloon is (center) in the frame of the release: the starting point of the fall."""
    if "vidro_solta" in ctx:
        return ctx["vidro_solta"]
    cmv, quadros = ctx["cmv"], ctx["quadros"]
    ed = ctx["p"]["vidro_edouard"]
    q_atual = bpy.context.scene.frame_current
    cmv.aplicar(quadros, Q_VIDRO_SOLTA)
    bpy.context.view_layer.update()
    c, n = PQ.palma_mundo(ed.arm, "D")
    r = ctx["frasco"]["raio"]
    ctx["vidro_solta"] = c + n.normalized() * (r + 0.012)
    cmv.aplicar(quadros, q_atual)
    bpy.context.view_layer.update()
    return ctx["vidro_solta"]


def vidro_por_quadro(q, ctx, at):
    f = ctx["frasco"]
    pai, r = f["pai"], f["raio"]
    ed = ctx["p"]["vidro_edouard"]
    if q < Q_VIDRO_SOLTA:                        # in the hand raised: the body leaning on the palm, standing
        c, n = PQ.palma_mundo(ed.arm, "D")
        p = c + n.normalized() * (r + 0.012)
        giro = Matrix.Identity(4)
    elif q >= Q_VIDRO_PEGA:                      # (elipse) hung by the neck in hand, cracks for camera
        c, n = PQ.palma_mundo(ed.arm, "D")
        nh = Vector((n.x, n.y, 0.0))
        nh = nh.normalized() if nh.length > 1e-6 else Vector((1, 0, 0))
        p = c + nh * 0.024 - Vector((0, 0, VI_GARGALO))
        cams = ctx.get("cams")
        cam = cams[q] if cams and q < len(cams) and cams[q] else None
        alvo = Vector(cam["pos"]) if cam else p + Vector((0, -1, 0))
        v = alvo - p
        giro = Matrix.Rotation(math.atan2(v.y, v.x), 4, "Z")      # +X local (the middle of the star) for camera
    else:
        p0 = _vidro_soltura(ctx)
        z_chao = r
        dur = Q_VIDRO_CHAO - Q_VIDRO_SOLTA
        if q < Q_VIDRO_CHAO:                     # the fall: z falls with t2, rotates until lying down, walks 4 cm forward
            t = (q - Q_VIDRO_SOLTA) / dur
            p = Vector((p0.x + 0.02 * t, p0.y - 0.04 * t, p0.z - (p0.z - z_chao) * t * t))
            giro = Matrix.Rotation(math.radians(78) * t * t, 4, "Y")
        else:                                    # on the ground: bounce, roll 4 cm around the neck and lying
            d = q - Q_VIDRO_CHAO
            pulo = {1: 0.012, 2: 0.016, 3: 0.009, 5: 0.003}.get(d, 0.0)
            u = min(1.0, d / 14.0)
            rola = VI_ROLA * (1.0 - (1.0 - u) ** 2)
            p = Vector((p0.x + 0.02, p0.y - 0.04 + rola, z_chao + pulo))
            ang = math.radians(78 + (6 if d in (1, 2, 3) else 0))
            giro = Matrix.Rotation(-rola / r, 4, "X") @ Matrix.Rotation(ang, 4, "Y")
    pai.matrix_world = Matrix.Translation(p) @ giro
    for o, m in f.get("brilhos", []):            # the reflection is facing the world (just walk with the balloon)
        o.matrix_world = Matrix.Translation(p) @ m
    for o in f["rachaduras"]:
        o.hide_render = q < Q_VIDRO_CHAO


def vidro_medir(ctx, at):
    p0 = _vidro_soltura(ctx)
    print(f"[medir] vidro: soltura a {p0.z:.2f} m of the ground, fall {Q_VIDRO_CHAO - Q_VIDRO_SOLTA} frames "
          f"({(Q_VIDRO_CHAO - Q_VIDRO_SOLTA) / 24.0:.2f} s; física pede {math.sqrt(2 * max(p0.z - 0.045, 0.01) / 9.8):.2f} s)")


def vidro_heroi(ctx):
    return _filhos(ctx["frasco"]["pai"])


def vidro_foco(q, ctx):
    obs = _filhos(ctx["frasco"]["pai"])
    t2, t3 = TOM[2][0], TOM[3][0]
    if q < t3 or q >= Q_VIDRO_PEGA:
        obs += _filhos(ctx["p"]["vidro_edouard"].arm)
    if q < t2:
        obs += _filhos(ctx["p"]["vidro_henri"].arm)
    return obs

# =======================References====External links==
ESPEC = {
    "picole_noite": {"elenco": ["picole_frank", "picole_mae"], "objetos": picole_noite_objetos,
                     "roteiro": picole_noite_roteiro, "camera": picole_noite_camera,
                     "por_quadro": picole_noite_por_quadro, "sombra": "#dfe2f2", "foco": picole_noite_foco, "heroi": picole_noite_heroi},
    "picole_manha": {"elenco": ["picole_frank"], "objetos": picole_manha_objetos, "roteiro": picole_manha_roteiro,
                     "camera": picole_manha_camera, "por_quadro": picole_manha_por_quadro, "foco": picole_manha_foco, "heroi": picole_manha_heroi},
    "micro": {"elenco": ["micro_percy"], "objetos": micro_objetos, "roteiro": micro_roteiro,
              "camera": micro_camera, "por_quadro": micro_por_quadro, "foco": micro_foco, "heroi": micro_heroi},
    "vidro": {"elenco": ["vidro_edouard", "vidro_henri"], "objetos": vidro_objetos, "roteiro": vidro_roteiro,
              "camera": vidro_camera, "por_quadro": vidro_por_quadro, "foco": vidro_foco, "heroi": vidro_heroi},
}
E = ESPEC[GRUPO]


def texto_roteiro():
    linhas = [f'Teste "{GRUPO}" da biblioteca do estilo ({N} quadros a 24 q/s; desenho_em_codigo/testes/).']
    for nome, a, b, plano in G["tomadas"]:
        leg = [t for (x, y, t) in G.get("legendas", []) if a <= x < b]
        linhas.append(f"{nome} (quadros {a}-{b})" + (f' — legenda: "{" / ".join(leg)}"' if leg else ""))
    linhas.append("Regras: nada de pé escorregando, braço atravessando corpo ou cenário, mergulho de braço, cabeça "
                  "cortada, câmera pulando ou atravessando objeto, rosto congelado; objeto na mão segue a palma; "
                  "a legenda (amarela, no terço de baixo, 74-84% da altura) não cobre rosto nem a ação.")
    return "\n".join(linhas)


def montar(cena):
    nome_cen, kw = G["cenario"]
    col, pers, cam, info = getattr(CT, nome_cen)(cena, PCT, **kw)
    ctx = {"cena": cena, "col": col, "pers": pers, "cam": cam, "info": info, "p": {}}
    for nome in E["elenco"]:
        kw_p = {"sombra": E["sombra"]} if E.get("sombra") else {}
        ctx["p"][nome] = PG.Personagem(cena, pers, nome, **kw_p)
    # the thickness of the ink follows the percentage of the render (plano_policial.PCT was in 50: all yielding the 100% came out with
    # the trace in half, 3 px contour instead of 6; finding of the judge-style in 04/12, rule 142)
    CB.P.PCT = PCT
    CB.P.ESP_CENARIO = 3.0                   # more trace in the scenario, such as the reference (Judge 04/12)
    CB.P.MIN_COMPRIMENTO = 8.0               # without flashing strokes on the face (rule 177)
    CB.tinta(cena, pers, col)
    if "objetos" in E:
        E["objetos"](ctx)
    if "heroi" in E:
        _tinta_heroi(cena, E["heroi"](ctx))
    return ctx


def _tinta_heroi(cena, objs):
    """The main object of the plan shots the character's outline (6 px; the 030.5s clock rim has 6 px and the glass
    and the bag came out with the 3 px from the scenario; judge v3)."""
    heroi = bpy.data.collections.new("objetos_heroi")
    cena.collection.children.link(heroi)
    for o in objs:
        if o.type == "MESH" and o.name not in heroi.objects:
            heroi.objects.link(o)
    fs = cena.view_layers[0].freestyle_settings
    ls = fs.linesets.new("objeto_fora")
    ls.select_by_visibility = True
    ls.select_by_edge_types = True
    ls.select_by_collection = True
    ls.collection = heroi
    for t in ("silhouette", "border", "crease", "contour", "external_contour"):
        setattr(ls, "select_" + t, t == "contour")
    ls.linestyle = bpy.data.linestyles.new("tinta_objeto_fora")
    ls.linestyle.color = K.lin("#141016")[:3]
    ls.linestyle.thickness = 6.0 * PCT / 100
    ls.linestyle.caps = "ROUND"


def _salvar(nome, obj):
    os.makedirs(SAIDA, exist_ok=True)
    json.dump(obj, open(os.path.join(SAIDA, nome), "w"),
              default=lambda o: list(o) if hasattr(o, "__iter__") else str(o))


def _gravar_pontos(ctx, cmv, quadros, at, E):
    """(regra 354) PONTOS="obj1,obj2,maos" e PONTOS_TRECHO="a,b[,passo]": grava em SAIDA/pontos.json, por quadro, os
    cantos (mundo) de cada objeto e das peças de malha dele e as pontas dos 5 dedos de cada personagem ("maos"), para
    conferir uma câmera pela projeção ANTES de renderizar (`estilo/ferramentas/conferir_camera.py`)."""
    nomes = [n.strip() for n in os.environ["PONTOS"].split(",") if n.strip()]
    tr = [int(v) for v in os.environ.get("PONTOS_TRECHO", f"0,{N}").split(",")]
    a, b, passo = tr[0], min(tr[1], N), (tr[2] if len(tr) > 2 else 1)
    pq = (lambda q: E["por_quadro"](q, ctx, at)) if "por_quadro" in E else None

    def escondido(o):
        while o is not None:
            if o.hide_render:
                return True
            o = o.parent
        return False
    out = {}
    for q in range(a, b, passo):
        bpy.context.scene.frame_set(q)
        cmv.aplicar(quadros, q)
        bpy.context.view_layer.update()
        if pq:
            pq(q)
            bpy.context.view_layer.update()
        d = {}
        for nm in nomes:
            if nm == "maos":
                for a_ in cmv.atores:
                    arm = a_.p.ator.arm
                    for lado, L in (("E", "Left"), ("D", "Right")):
                        # the tips of the 5 fingers, the nodes of the indicator and the minimum and the pulse: the whole hand (only the
                        # tips gave 10% off with the hand to 4-7% of the edge on the image)
                        pts = [list(arm.matrix_world @ arm.pose.bones[L + dd].tail)
                               for dd in ("HandThumb3", "HandIndex3", "HandMiddle3", "HandRing3", "HandPinky3")
                               if L + dd in arm.pose.bones]
                        pts += [list(arm.matrix_world @ arm.pose.bones[L + dd].head)
                                for dd in ("HandIndex1", "HandPinky1", "Hand", "HandThumb1", "HandThumb2")
                                if L + dd in arm.pose.bones]                  # (rule 371: the whole thumb)
                        d[f"{a_.nome}:mao.{lado}"] = pts
                continue
            if nm == "cotovelos":                  # (14th pass, rule 422) the elbow and sleeve: the joint and 7 cm around
                for a_ in cmv.atores:
                    arm = a_.p.ator.arm
                    for lado, L in (("E", "Left"), ("D", "Right")):
                        if L + "ForeArm" not in arm.pose.bones:
                            continue
                        c_ = arm.matrix_world @ arm.pose.bones[L + "ForeArm"].head
                        d[f"{a_.nome}:cotovelo.{lado}"] = [list(c_ + Vector(v) * 0.07) for v in
                                                           ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
                continue
            if nm == "cabecas":                    # the face box: the head bone and 9 cm for each side
                for a_ in cmv.atores:
                    arm = a_.p.ator.arm
                    if "Head" not in arm.pose.bones:
                        continue
                    # (rule 372) only the rotation and position of the bone: with the skeleton scale (0,01 in Tripo) to
                    # box came out with 2,2 mm instead of 22 cm
                    M0 = arm.matrix_world @ arm.pose.bones["Head"].matrix
                    M = Matrix.Translation(M0.translation) @ M0.to_quaternion().to_matrix().to_4x4()
                    d[f"{a_.nome}:cabeca"] = [list(M @ Vector(v)) for v in
                                              ((0, 0, 0), (0, 0.22, 0), (0.09, 0.10, 0), (-0.09, 0.10, 0),
                                               (0, 0.10, 0.09), (0, 0.10, -0.09))]
                continue
            o = bpy.data.objects.get(nm)
            if o is None:
                continue
            pts = []
            for p_ in [o] + list(o.children_recursive):
                if p_.type == "MESH" and not escondido(p_):
                    pts += [list(p_.matrix_world @ Vector(k)) for k in p_.bound_box]
            d[nm] = pts
        out[q] = d
    _salvar("pontos.json", out)
    print(f"[pontos] {len(out)} pontos.json frames: {', '.join(nomes)}")


def preparar():
    cena = K.limpar()
    ctx = montar(cena)
    os.makedirs(os.path.join(SAIDA, "revisao"), exist_ok=True)
    cmv = MV.Cena(N)
    at = E["roteiro"](cmv, ctx)
    quadros = cmv.preparar(conferir=False)
    pl, cams = E["camera"](cmv, quadros, at, ctx)
    quadros = cmv.refinar(quadros, cams)
    for a in pl.avisos:
        print("[camera]", a)
    _salvar("quadros.json", quadros)
    _salvar("camera.json", cams)
    _salvar("ctx.json", {k: ctx[k] for k in ("q_pega", "q_barra", "q_pousa", "q_estoura") if k in ctx})
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    # (plugin) POINTS="obj1,maos,heads, elbows" PONTOS_TRECHO="a,b": the actual points to measure without rendering
    # (ferramentas/conferir_camera.py, rosto_ang.py); without POINTS, deletes the pontos.json from an old preparation
    if os.environ.get("PONTOS"):
        _gravar_pontos(ctx, cmv, quadros, at, E)
    elif os.path.exists(os.path.join(SAIDA, "pontos.json")):
        os.remove(os.path.join(SAIDA, "pontos.json"))
        print("[pontos] old pontos.json removed (prepare with PONTOS=... to measure)")
    medir(ctx, at)
    if os.environ.get("SEM_REVISAO"):
        print(f"[testes] {GRUPO}: prepared without the conference (SEM_REVISAO)")
        return
    pq = (lambda q: E["por_quadro"](q, ctx, at)) if "por_quadro" in E else None
    RA.revisar(cmv, quadros, cams, pl, SAIDA, roteiro=texto_roteiro(), por_quadro=pq)


def render():
    cena = K.limpar()
    ctx = montar(cena)
    cmv = MV.Cena(N)
    at = E["roteiro"](cmv, ctx)
    quadros = json.load(open(os.path.join(SAIDA, "quadros.json")))
    for nome, fr in quadros.items():
        for f in fr:
            f["rosto"] = {k: (tuple(v) if k == "olhar" else v) for k, v in f.get("rosto", {}).items()}
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    cams = json.load(open(os.environ.get("CAMERA_JSON", os.path.join(SAIDA, "camera.json"))))
    ctx["cams"] = cams                          # (v8) radar waves turned the plan to the camera of the frame
    if "," in FAIXA:
        lista = [int(x) for x in FAIXA.split(",")]
    else:
        a, b = (int(x) for x in FAIXA.split(":"))
        lista = list(range(a, min(b, N)))
    cam = ctx["cam"]
    mascara = MODO == "mascara"
    if mascara:
        # Blur mask (Regium E5): only what is clear (or what is blurry in front), in Workbench, background
        # transparent, untraced; the mount uses alpha (testes_linha "focus")
        faixas = G.get("desfoque", [])
        lista = [q for q in lista if any(a <= q < b for (a, b, *_r) in faixas)]
        cena.render.film_transparent = True
        cena.render.use_freestyle = False
        cena.render.image_settings.color_mode = "RGBA"
        cena.eevee.taa_render_samples = 4
        branco = bpy.data.materials.new("mascara_branca")
        branco.use_nodes = True
        bn = branco.node_tree
        for nd in list(bn.nodes):
            bn.nodes.remove(nd)
        em = bn.nodes.new("ShaderNodeEmission")
        em.inputs[0].default_value = (1, 1, 1, 1)
        bn.links.new(em.outputs[0], bn.nodes.new("ShaderNodeOutputMaterial").inputs[0])
        bpy.context.view_layer.material_override = branco
        os.makedirs(os.path.join(SAIDA, "mascara"), exist_ok=True)
    luz = MODO == "luz"
    if luz:
        # Light mask for the fillet (rule E3): white where the sun hits, black in the shadow; characters and what is
        # issue/transparent (heaven, windows, moon, glass) in holdout (alpha 0: the fillet does not bypass any of this)
        cena.render.film_transparent = True
        cena.render.use_freestyle = False
        cena.render.image_settings.color_mode = "RGBA"
        cena.eevee.taa_render_samples = 4
        ml = bpy.data.materials.new("mascara_luz")
        ml.use_nodes = True
        ln = ml.node_tree
        for nd in list(ln.nodes):
            ln.nodes.remove(nd)
        dif = ln.nodes.new("ShaderNodeBsdfDiffuse")
        dif.inputs[0].default_value = (1, 1, 1, 1)
        s2r = ln.nodes.new("ShaderNodeShaderToRGB")
        bw = ln.nodes.new("ShaderNodeRGBToBW")
        gt = ln.nodes.new("ShaderNodeMath")
        gt.operation = "GREATER_THAN"
        gt.inputs[1].default_value = 0.05
        em = ln.nodes.new("ShaderNodeEmission")
        ln.links.new(dif.outputs[0], s2r.inputs[0])
        ln.links.new(s2r.outputs[0], bw.inputs[0])
        ln.links.new(bw.outputs[0], gt.inputs[0])
        ln.links.new(gt.outputs[0], em.inputs[0])
        ln.links.new(em.outputs[0], ln.nodes.new("ShaderNodeOutputMaterial").inputs[0])
        bpy.context.view_layer.material_override = ml
        pers_objs = set(ctx["pers"].all_objects)

        def sem_luz_propria(o):
            for sl in getattr(o, "material_slots", []):
                if sl.material and sl.material.node_tree and \
                        any(n.type == "BSDF_DIFFUSE" for n in sl.material.node_tree.nodes):
                    return False
            return True
        pequenos = ("pipoca", "saco", "copo", "picole", "barra")    # filet only on large surface (rule 189)
        for o in cena.objects:
            if o.type in ("MESH", "CURVE", "FONT"):
                o.is_holdout = o in pers_objs or sem_luz_propria(o) or o.name.startswith(pequenos)
        os.makedirs(os.path.join(SAIDA, "luz"), exist_ok=True)
    visivel0 = {o.name: o.hide_render for o in cena.objects}
    for q in lista:
        if mascara:                          # each frame starts from the original visibility (focus changes from plane to plane)
            for o in cena.objects:
                o.hide_render = visivel0.get(o.name, o.hide_render)
        cena.frame_set(q)
        cmv.aplicar(quadros, q)
        if "por_quadro" in E:
            bpy.context.view_layer.update()
            E["por_quadro"](q, ctx, at)
        cc = cams[q]
        CB.por_camera(cam, Vector(cc["pos"]), Vector(cc["olha"]), cc["lente"])
        if mascara:
            # what is not focus turns "holdout" (cuts the focus where it passes in front, as depth would);
            # (v3 hid: the focus appeared whole right behind something else and the support dipped)
            foco = set(E["foco"](q, ctx))
            for o in cena.objects:
                if o.type in ("MESH", "CURVE", "FONT"):
                    o.is_holdout = o not in foco
        bpy.context.view_layer.update()
        nome_q = (os.path.join(SAIDA, "mascara", f"m{q:03d}.png") if mascara else
                  os.path.join(SAIDA, "luz", f"l{q:03d}.png") if luz else
                  os.path.join(os.environ.get("SAIDA_RENDER", SAIDA), f"q{q:03d}.png"))
        cena.render.filepath = nome_q
        bpy.ops.render.render(write_still=True)
        print(f"[testes] {GRUPO} frame {q}")


if MODO == "preparar":
    preparar()
else:
    render()                                 # "Render," "masker" or "light"

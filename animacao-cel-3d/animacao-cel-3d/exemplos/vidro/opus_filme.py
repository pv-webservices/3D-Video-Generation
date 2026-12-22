""""The glass that does not shatter" engine remade by Opus 5.5 (compared with Neon): each group of opus_linha.py is
a prepared scene (movement, camera, conference) and rendered alone, in the same way as the project engine
(testes_filme.py: prepare / render / mask / light). The staging, cameras and objects per frame are ours.

    blender --factory-startup -b -P opus_filme.py -- <group> prepare [pct]
    blender --factory-startup -b -P opus_filme.py -- <group> render a:b
    blender --factory-startup -b -P opus_filme.py -- <group> mask a:b [pct]
    blender --factory-startup -b -P opus_filme.py -- <group> light a:b [pct]
    SEM_REVISAO=1 ... prepare (without long conference; print measures)
Groups: opus_acidente, opus_teste (paste) render_tripo/opus/<group>/). Assembly: opus_montar.py.

Principle (Calcade 143-145, 156, 200-209 rules): the object follows the hand MEASURE in the prepared table, never a
animation aside. So the places of the bottle (where the hand bumps, where the hand picks it up on the ground, where it lands) come out
of the already prepared poses (`_medidas_acidente`), and the insert cameras aim at these points.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import camera_plano as CP  # noqa: E402
import camera_viva as CV  # noqa: E402
import cena_base as CB  # noqa: E402
import kit_blender as K  # noqa: E402
import movimento as MV  # noqa: E402
import opus_cenario as OC  # noqa: E402
import opus_linha as TL  # noqa: E402
import opus_objetos as OO  # noqa: E402
import pegada as PGd  # noqa: E402
import personagem as PG  # noqa: E402
import pose_quadro as PQ  # noqa: E402
import poses_prontas as PP  # noqa: E402
import revisar_animacao as RA  # noqa: E402

# (1.1) the example reproduces the film of 1.0 frame by frame: the chemical transition, the exact spring accompaniment and the
# Jumpless pass (rules 538-541, 546-548) are turned off here. ANIM_NOVA=1 connects all three (comparison A×B on skill).
if not os.environ.get("ANIM_NOVA"):
    MV.TRANSICAO, MV.ACOMPANHAMENTO, MV.SEM_PULO = "classica", False, False

args = sys.argv[sys.argv.index("--") + 1:]
GRUPO, MODO = args[0], args[1]
FAIXA = args[2] if MODO in ("render", "mascara", "luz") else None
PCT = int(args[-1]) if args[-1].isdigit() else 40
G = TL.GRUPOS[GRUPO]
N = G["n"]
SAIDA = os.path.join(AQUI, "render_tripo", "opus", GRUPO)
TOM = {t[3]: (t[1], t[2], t[0]) for t in G["tomadas"]}
local_de, mundo_de = PGd.local_de, PGd.mundo_de


def _liso(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def _chicote(cams, a, b, graus):
    """Clash Pass (Red E7): in the frames [a, b) the aim rises `graus[k]` (mounting blurs towards the
    movement, opus_linha "borrao")."""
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


def _tremor(cams, a, b, cm=1.4, graus=1.2, semente=5):
    """Impact tremor (the "stremor" of the cel star): the camera shakes hard on the frame of the blow and settles in b-a
    frames (sine dampened on both axes of the screen)."""
    for q in range(a, min(b, len(cams))):
        c = cams[q]
        if c is None:
            continue
        u = (q - a) / max(b - a, 1)
        amp = (1 - u) ** 2
        pos, olha = Vector(c["pos"]), Vector(c["olha"])
        f = (olha - pos).normalized()
        dx = f.cross(Vector((0, 0, 1))).normalized()
        dy = dx.cross(f).normalized()
        s = math.sin(2 * math.pi * (q - a) / 3.0 + semente)
        s2 = math.cos(2 * math.pi * (q - a) / 2.5 + 2 * semente)
        dist = (olha - pos).length
        olha = olha + (dx * s * 0.6 + dy * s2) * math.tan(math.radians(graus)) * dist * amp
        pos = pos + (dx * s2 * 0.5 + dy * s) * cm / 100 * amp
        c["pos"], c["olha"] = list(pos), list(olha)


def expressao(a, q, ate=None, **rosto):
    a.camada(q, lambda qq, r=dict(rosto): {"rosto": r}, ate=ate)


def registrar(nome, juntas=None, maos=None, alcance=None, rosto=None, base="parado"):
    return PGd.registrar(nome, juntas=juntas, maos=maos, alcance=alcance, rosto=rosto, base=base)


def _sem_colisao(o):
    for x in [o] + list(o.children_recursive):
        x["sem_colisao"] = True


def _filhos(o):
    return [o] + list(o.children_recursive)


def _ir(ctx, q, objetos=True):
    """Put the scene on the q frame (posis and, if requested, objects) to measure."""
    ctx["cmv"].aplicar(ctx["quadros"], q)
    bpy.context.view_layer.update()
    if objetos and "por_quadro" in E:
        E["por_quadro"](q, ctx, ctx.get("at"))
        bpy.context.view_layer.update()


def _cabeca(ctx, nome, q):
    """The middle of `nome`'s face in the q frame (a little above the head bone, to aim for the close-up)."""
    _ir(ctx, q, objetos=False)
    at = ctx["p"][nome].ator
    cab = at.ponto("Head")
    topo = at.ponto("head_end") if "head_end" in at.arm.pose.bones else cab + Vector((0, 0, 0.2))
    return cab + (topo - cab) * 0.35


def _frente(ctx, nome, q):
    _ir(ctx, q, objetos=False)
    fr = ctx["p"][nome].arm.matrix_world.to_3x3().normalized() @ Vector((0, -1, 0))
    fr.z = 0
    return fr.normalized()


def _pele_dentro(malha, obj, folga=0.0):
    """Skin vertices (deformed mesh) inside the `obj` box and the highest depth (cm) (143 rule)."""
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


def _slerp_dir(a, b, u):
    a, b = Vector(a).normalized(), Vector(b).normalized()
    return a.slerp(b, min(max(u, 0.0), 1.0)) if (a - b).length > 1e-6 else a


def _mat_dir(origem, z, x_ref):
    """Matrix with +Z = `z` and +X closest to `x_ref` (orthogonalized)."""
    z = Vector(z).normalized()
    x = Vector(x_ref) - z * Vector(x_ref).dot(z)
    if x.length < 1e-6:
        x = z.orthogonal()
    x.normalize()
    y = z.cross(x).normalized()
    m = Matrix((x, y, z)).transposed().to_4x4()
    m.translation = Vector(origem)
    return m


# ================================================Cena 1: the accident (T1-T7)===
# Édouard behind the bench, facing the room (rumo 0), writing in the notebook; the balloon on the left of it (near the
# right end of the countertop, for whom it looks from the room) and the reagent glass at the tip. It stretches the left hand to the
# reagent in haste and the back of the hand hits the balloon (q38): the balloon drops, rolls slowly to the edge (while the close
# shows the scare) and falls to the free ground after the tip (q87). On T4 he shots a step up there, squats and shots the balloon by the
# left neck (q160); in T5 it turns to the window and rotates the balloon in the light (the idea); in T6 the macro shows the
# film; on the T7 it lands the balloon on the bench (q316) and the camera rises on the whip.
ED_A = (0.62, 2.10)                  # behind the bench (back edge in y = 1,82), in the middle of the notebook; (4th preview)
#                                      closer to the tip: one step only to the fallen balloon (with two, the step not
#                                      It ended before squatting and it stopped inside the corner of the bench)
ED_A2 = (1.05, 1.98)                 # after the step: in addition to the bench corner (0,95; 1,82), near the fallen balloon
# (3rd preview) it squats towards the step (the balloon to where the hand arrives, so it does not need to rotate: the turn in the middle
# the squats were in the legs); RUMO_A2 = the course of the step, calculated in preparing
RUMO_LUZ = 0.0                       # T5/T6: facing the room, the window on the right of it (side light on the face)
RUMO_POUSA = -60.0                   # T7: the corner of the bench in front and left of it (blind reading v2: the hand
#                                      left crossed the body to land on the right)
CADERNO = (0.60, 1.58)               # middle of the spine (running 180°: it reads from the front)
REAGENTE = (0.915, 1.20)             # (v2) revision at the tip, near the front edge: outside the balloon column on screen # (v1) reviewer out of the way of rolling balloon (was inside it)
LINHA_ESCRITA = ((0.592, 1.600), (0.500, 1.600))   # the right page line he writes (q2-q30)
Z_PAPEL = 0.92 + 0.0125
Q_ESCREVE = (2, 30)
Q_OLHA_REAGENTE, Q_ALCANCA, Q_ESBARRA = 27, 41, 38
Q_BORDA, Q_CHAO = 77, 87
Q_PASSO = 126                        # (reviewer v1) the step ends before squatting (x-legs)
Q_PEGA = 160
Q_POUSA = 316
POUSO = (0.82, 1.70)                 # where the balloon is landed on the bench at T7 (the center, standing)
POUSA_DZ = 0.050                     # correction of the landing clamp height (the bottom on top)


def _giro_punho(q):
    """When the left fist rotates the balloon (degrees): it goes and goes twice in the T5 and once slowly in the macro."""
    if q < 196:
        return 0.0
    if q < 252:
        env = min(1.0, (q - 196) / 8.0)
        return 24.0 * env * math.sin(2 * math.pi * (q - 196) / 28.0)
    return 24.0 * math.sin(2 * math.pi * (q - 252) / 92.0)


def _sem_traco(ctx, objs, ligar=True):
    """(100%, macro) cracks go to the collection without trace (effects): with the scenario trace around each,
    100% they turned into thick black sticks in the macro.
    (v3, 529) rule only in the T6 macro (acidente_por_quadro): the correction entered after rendering other shots and only the
    T6 was redone; v2 and blind reading saw T3, T4 and T5 with the thick dash crack. Connected in the whole group, render
    next changed three shots that nobody reviewed (in T4 the fine crack adds to 1080)."""
    ef = ctx["info"]["efeitos"]
    orig = ctx.setdefault("trincas_col", {})
    for o in objs:
        if o.name not in orig:
            orig[o.name] = [c_.name for c_ in o.users_collection]
        quer = [ef] if ligar else [bpy.data.collections[n] for n in orig[o.name]]
        if set(o.users_collection) == set(quer):
            continue
        for c_ in list(o.users_collection):
            c_.objects.unlink(o)
        for c_ in quer:
            c_.objects.link(o)


def acidente_objetos(ctx):
    col = ctx["col"]
    bz = ctx["info"]["marcas"]["bancada_z"]
    f = OO.frasco(col, "frasco")
    _sem_colisao(f["pai"])
    ctx["frasco"] = f
    _sem_traco(ctx, f["rachaduras"], ligar=False)        # (rule 529) stores collections; only connects to T6
    c = OO.caderno(col, "caderno")
    c["pai"].location = (CADERNO[0], CADERNO[1], bz)
    c["pai"].rotation_euler = (0, 0, math.radians(180 + 4))
    _sem_colisao(c["pai"])
    ctx["caderno"] = c
    # the line he writes now: grows behind the feather (rule 248: the ink only where the beak has passed)
    tinta = OO._m("linha_viva_tinta", "#1b1d33", "#2a2c48")
    lv = OO.P.caixa("linha_viva", (0, 0, 0), (1.0, 0.0022, 0.0006), tinta, col)
    lv["sem_colisao"] = True
    ctx["linha_viva"] = lv
    pen = OO.caneta(col, "caneta")
    _sem_colisao(pen["pai"])
    ctx["caneta"] = pen
    r = OO.frasco_reagente(col, "reagente")
    r["pai"].location = (REAGENTE[0], REAGENTE[1], bz)
    _sem_colisao(r["pai"])
    ctx["reagente"] = r
    est = OO.estrela(col, "estrela_chao", tam=0.075)
    OO.mostrar(est["pai"], False)
    ctx["estrela"] = est
    ctx["brilho"] = OO.OL.brilho(col, "brilho_frasco", tam=0.030)
    # glassware on the bottom shelves
    for k, z in enumerate((1.25 + 0.0175, 1.70 + 0.0175)):
        for o in OO.vidraria(col, (-2.10, OC.FUNDO - 0.20), z, n=7, semente=3 + k, nome=f"vidraria{k}"):
            _sem_colisao(o)


def acidente_roteiro(cmv, ctx):
    ed_p = ctx["p"]["opus_edouard"]
    ae = cmv.ator(ed_p, ED_A, rumo=0.0)
    bz = ctx["info"]["marcas"]["bancada_z"]
    L = lambda p: local_de(ED_A, 0.0, p)          # noqa: E731
    # ---- poses (whole body in every key: no "stopped" in the middle of an arm action)
    tronco_esc = {"coluna1": [9, 0, 0], "coluna2": [6, 0, 0], "pescoco": [4, 0, 0], "cabeca": [2, 0, 0]}
    apoio_E = {"local": L((0.67, 1.56, bz + 0.032)), "normal": [0, 0, -1], "peso_normal": 0.8}   # palm on notebook
    (x0, y0), (x1, y1) = LINHA_ESCRITA
    for k, (u, dz) in enumerate(((0.0, 0.006), (0.5, 0.025), (1.0, 0.035))):    # dz: measured (pena on paper)
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        PGd.registrar_ponto(ed_p, ED_A, 0.0, f"a_escreve{k}", "D", L((x + 0.004, y - 0.006, Z_PAPEL + dz)),
                            pega="pinca", normal_local=[0.25, 0.35, -1.0], peso_normal=0.35, juntas=tronco_esc,
                            maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E})
    # the reach in haste: the left hand open goes to the reagent side, passing through the balloon place
    juntas_alc = {"coluna1": [16, 0, 0], "coluna2": [10, 0, 0], "peito": [0, 0, 12], "pescoco": [4, 0, 8],
                  "cabeca": [6, 0, 10], "clavicula.E": [0, 4, 0]}
    registrar("a_alcanca", juntas=juntas_alc, maos={"E": {"pega": "aberta"}, "D": {"pega": "pinca"}},
              alcance={"E": {"local": [0.07, -0.50, 1.00], "normal_local": [-0.2, 0.0, -1.0], "peso_normal": 0.4},
                       "D": {"local": L((x1 + 0.004, y1 + 0.028, Z_PAPEL + 0.03)), "normal_local": [0.25, 0.35, -1],
                             "peso_normal": 0.35}})
    # The shock: shrinks, the two hands rise open (the pen on the right), the shoulders rise
    # (reviewer v1) the indentation of the hand after the bump: it touches and leaves (stumbling reads by the output, rule 487)
    registrar("a_recua", juntas=juntas_alc, maos={"E": {"pega": "relaxada"}, "D": {"pega": "pinca"}},
              alcance={"E": {"local": [0.10, -0.38, 1.08], "normal_local": [-0.2, 0.0, -1.0], "peso_normal": 0.4},
                       "D": {"local": L((x1 + 0.004, y1 + 0.028, Z_PAPEL + 0.03)), "normal_local": [0.25, 0.35, -1],
                             "peso_normal": 0.35}})
    registrar("a_susto", juntas={"coluna1": [-2, 0, 0], "coluna2": [-5, 0, 0], "clavicula.E": [0, 9, 0],
                                 "clavicula.D": [0, 9, 0], "pescoco": [0, 0, 0], "cabeca": [-4, 0, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "pinca"}},
              alcance={"E": {"local": [0.33, -0.24, 1.14], "normal_local": [0.35, -1, 0.15], "peso_normal": 0.4},
                       "D": {"local": [-0.33, -0.24, 1.14], "normal_local": [-0.35, -1, 0.15], "peso_normal": 0.4}})
    # watching the balloon roll to the edge: the body tilts over there, the left hand half stretched (does not reach)
    registrar("a_ve_rolar", juntas={"coluna1": [6, 0, 0], "coluna2": [4, -4, 0], "peito": [0, -3, 10],
                                    "clavicula.D": [0, 5, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "pinca"}},
              alcance={"E": {"local": [0.22, -0.24, 1.22], "normal_local": [0.3, -1, -0.3], "peso_normal": 0.4},
                       "D": {"local": [-0.17, -0.26, 1.18], "normal_local": [-0.3, -1, 0.1], "peso_normal": 0.4}})
    # the face before the burst: shrug, shoulders rise, right hand (with pen) near the chest
    # (3rd preview: left hand went up in front of the mouth, rule 33) the hands are at chest height, open
    registrar("a_careta", juntas={"coluna1": [4, 0, 0], "coluna2": [2, 0, 0], "clavicula.E": [0, 11, 0],
                                  "clavicula.D": [0, 11, 0], "pescoco": [10, 0, 0], "cabeca": [8, 0, -6]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "pinca"}},
              alcance={"E": {"local": [0.30, -0.26, 1.00], "normal_local": [0.3, -1, 0.0], "peso_normal": 0.4},
                       "D": {"local": [-0.20, -0.24, 1.12], "normal_local": [-0.2, -1, 0.1], "peso_normal": 0.4}})
    # Stopped after the burst, the pen already dropped in the notebook (out of frame, insert): loose arms
    registrar("a_largou", juntas={"coluna1": [5, 0, 0], "pescoco": [10, 0, 0], "cabeca": [10, 0, 0],
                                  "braco.D": [8, -68, 0], "braco.E": [8, -68, 0]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    # squatting next to the balloon (in the reference of the step: ED_A2, RUMO_A2); the left hand in the neck is measured later
    # (the balloon where the hand arrives, _medidas_acidente)
    agach = {"coluna1": [24, 0, 0], "coluna2": [14, 0, 0], "peito": [4, 0, 0], "pescoco": [4, 0, 0],
             "cabeca": [4, 0, 0], "braco.D": [8, -50, 0], "antebraco.D": [30, 0, -75]}
    PGd.registrar_agachado(ed_p, "a_agachado_base", 74, juntas=agach,
                           maos={"E": {"pega": "aberta"}, "D": {"pega": "relaxada"}})
    # the clamp in the neck, measured with the squatted body (registrar_ponto uses the pose, which descends the root: the range is
    # resolved at the right time; resolved standing, hand stopped 14 cm above the ground)
    PGd.registrar_ponto(ed_p, ED_A, 0.0, "a_agachado", "E", [0.10, -0.40, 0.095], pega="pinca",
                        normal_local=[0.1, -0.2, -1.0], peso_normal=0.4, juntas=agach,
                        maos_extra={"D": {"pega": "relaxada"}}, base="a_agachado_base")
    ctx["pose_agachado"] = ed_p.resolvida("a_agachado")
    # 1st preview) back standing, in place: otherwise ALL the poses resolved then came out with the low root of
    # squat and hands climbed above the head (the fright, the balloon lifted)
    ed_p.pose("parado")
    ed_p.colocar(ED_A, rumo=0.0)
    # standing with the balloon hanging from the tweezers, front and left of the chest (looking at him)
    registrar("a_ergue", juntas={"coluna1": [5, 0, 0], "pescoco": [10, 0, 0], "cabeca": [10, 0, 6]},
              maos={"E": {"pega": "pinca"}, "D": {"pega": "relaxada"}},
              alcance={"E": {"local": [0.34, -0.20, 1.18], "normal_local": [0.2, -0.3, -1], "peso_normal": 0.4}})
    # T5: facing the window, the balloon raised in the light beside the face (rule 174: next door, never in front)
    # (conference v2) the right hand supported on the corner of the bench (hanging, fingers entered her body)
    apoio_D5 = {"local": local_de(ED_A2, RUMO_LUZ, (0.86, 1.72, bz + 0.040)), "normal": [0, 0, -1], "peso_normal": 1.0}
    registrar("a_na_luz", juntas={"coluna1": [-3, 0, 0], "coluna2": [-2, 0, 0], "pescoco": [-2, 0, 8],
                                  "cabeca": [-4, 0, 12], "braco.E": [60, 25, 0]},
              maos={"E": {"pega": "pinca"}, "D": {"pega": "apoio"}},
              alcance={"E": {"local": [0.26, -0.30, 1.44], "normal_local": [0.2, -0.2, -1], "peso_normal": 0.4}, "D": apoio_D5})
    registrar("a_na_luz2", juntas={"coluna1": [-3, 0, 0], "coluna2": [-2, 0, 0], "pescoco": [-2, 0, 4],
                                   "cabeca": [-4, 0, 12], "braco.E": [60, 25, 0]},
              maos={"E": {"pega": "pinca"}, "D": {"pega": "apoio"}},
              alcance={"E": {"local": [0.27, -0.31, 1.45], "normal_local": [0.2, -0.2, -1], "peso_normal": 0.4}, "D": apoio_D5})
    # T7: Lands on the bench (rum RUMO_POUSA): the clamp above the place, the bottom of the balloon on the top
    pz = bz + 0.004 + ctx["frasco"]["raio"] + 0.80 * ctx["frasco"]["gargalo"] + POUSA_DZ
    pouso_l = local_de(ED_A2, RUMO_POUSA, (POUSO[0], POUSO[1], pz))
    juntas_p = {"coluna1": [12, 0, 0], "coluna2": [6, 0, 0], "pescoco": [2, 0, 0], "cabeca": [4, 0, 0]}
    # (reviewer v1, 364 rule) the right hand supported on the landing top until the end (hanging, turning stump on the bench)
    apoio_D = {"local": local_de(ED_A2, RUMO_POUSA, (0.86, 1.68, bz + 0.040)), "normal": [0, 0, -1],
               "peso_normal": 1.0}
    solto_D = {"braco.D": [8, -68, 0], "antebraco.D": [20, 0, -75]}
    registrar("a_pousa", juntas=dict(juntas_p, **solto_D), maos={"E": {"pega": "pinca"}, "D": {"pega": "relaxada"}},
              alcance={"E": {"local": pouso_l, "normal_local": [0.1, -0.2, -1], "peso_normal": 0.4}})
    registrar("a_solta", juntas=dict(juntas_p, **solto_D), maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}},
              alcance={"E": {"local": [pouso_l[0], pouso_l[1], pouso_l[2] + 0.04], "normal_local": [0.1, -0.2, -1],
                             "peso_normal": 0.4}})
    # the left hand is supported on the top next to the balloon while it decides (does not climb without reason)
    apoio_E7 = {"local": [pouso_l[0] + 0.10, pouso_l[1] + 0.10, bz + 0.040], "normal": [0, 0, -1], "peso_normal": 1.0}
    registrar("a_decide", juntas={"coluna1": [6, 0, 0], "coluna2": [2, 0, 0], "pescoco": [0, 0, 0],
                                  "cabeca": [-2, 0, 0], **solto_D},
              maos={"E": {"pega": "apoio"}, "D": {"pega": "relaxada"}}, alcance={"E": apoio_E7})
    # ---- Édouard: the time
    ae.chave(0, "a_escreve0")
    ae.chave(14, "a_escreve1", dur=12, antecipa=False, mola=False)
    ae.chave(Q_ESCREVE[1], "a_escreve2", dur=14, antecipa=False, mola=False)
    ae.chave(Q_ESBARRA + 1, "a_alcanca", dur=7, antecipa=True, atraso=False, mola=False)   # Hurry up, you're in trouble
    ae.chave(Q_ESBARRA + 5, "a_recua", dur=4, antecipa=False, mola=False, atraso=False)     # and comes out of the balloon
    ae.chave(56, "a_ve_rolar", dur=10)
    ae.chave(66, "a_susto", dur=8)
    ae.chave(82, "a_careta", dur=6, antecipa=False)
    ae.chave(Q_PASSO - 8, "a_largou", dur=12)
    ae.andar_ate(Q_PASSO, ED_A2, ritmo=12, tamanho_max=0.9, balanco=0.15)
    ae.chave(Q_PEGA, ctx["pose_agachado"], dur=10, antecipa=False, atraso=False)
    ae.chave(Q_PEGA + 3, ctx["pose_agachado"], dur=3, antecipa=False, mola=False, atraso=False)
    ae.chave(182, "a_ergue", dur=18)
    ae.chave(212, "a_na_luz", dur=16)
    ae.chave(250, "a_na_luz2", dur=30, antecipa=False, mola=False)
    ae.chave(Q_POUSA, "a_pousa", dur=16, atraso=False)
    ae.chave(Q_POUSA + 6, "a_solta", dur=5, antecipa=False, mola=False, atraso=False)
    ae.chave(338, "a_decide", dur=14)
    # (reviewer v1) Turn the balloon is the handle that rotates (the forearm wheel in phase with the balloon, rule 67)
    ae.camada(196, lambda qq: {"juntas": {"antebraco.E": [0, 0, _giro_punho(qq + 196)]}}, ate=300)
    # spins: after step, for balloon; in T5, for window; in T7, for bench
    ae.virar(176, RUMO_LUZ - ctx["rumo_passo"], quadros=16)     # (v1) revision turns yet on T4: T5 opens front
    ae.virar(300, RUMO_POUSA - RUMO_LUZ, quadros=12)
    # ---- look (eye first; 167 rule: look what is in hand with head + neck ≤ 30°)
    nib = lambda q: ctx.get("pena_q", {}).get(q, Vector((0.35, 1.60, Z_PAPEL)))      # noqa: E731
    ae.olhar(-10, lambda q: nib(q) + Vector((0, 0, 0.20)), cruza=6, tronco=True)   # 167 rule: the rest is eye
    ae.olhar(Q_OLHA_REAGENTE, Vector((REAGENTE[0], REAGENTE[1], bz + 0.08)), cruza=5, tronco=True)
    fr = lambda q: ctx.get("olhar_frasco", {}).get(q, Vector((0.7, 1.7, 1.0)))        # noqa: E731
    ae.olhar(Q_ESBARRA + 2, lambda q: fr(q) + Vector((0, 0, 0.35)), cruza=4, tronco=True)
    ae.olhar(Q_PASSO + 2, lambda q: fr(q) + Vector((0, 0, 0.60)), cruza=8, tronco=True)   # (rule 501) the rest is eye
    ae.olhar(186, lambda q: fr(q) + Vector((0, 0, 0.40)), cruza=8, tronco=True)
    ae.olhar(Q_POUSA - 14, Vector((POUSO[0], POUSO[1], bz + 0.40)), cruza=8, tronco=True)   # The rest is eye
    ae.olhar(336, Vector((ED_A2[0] - 0.60, ED_A2[1] - 1.45, 1.80)), cruza=14)        # the decision: to close to the lens
    # ---- face
    expressao(ae, 0, ate=Q_ESBARRA, sobrancelha="brava", boca=0)                    # concentrate
    ae.sem_piscar(Q_ESBARRA, Q_ESBARRA + 14)
    expressao(ae, Q_ESBARRA + 1, ate=55, sobrancelha="surpresa", boca="o", palpebra="aberta")
    expressao(ae, 56, ate=78, sobrancelha="surpresa", boca="o", palpebra="aberta")
    expressao(ae, 79, ate=Q_PASSO, sobrancelha="brava", boca="triste", piscar=1.0)  # The face, tight eyes
    expressao(ae, Q_PASSO + 1, ate=164, sobrancelha="triste", boca=0)               # Worried, go there
    expressao(ae, 165, ate=214, sobrancelha="surpresa", boca=0, palpebra="aberta")  # It didn't break?
    expressao(ae, 215, ate=223, sobrancelha="surpresa", boca="o", palpebra="aberta")
    # (reviewer v1, rule 491) Heavy eyelid character: "open" in every positive expression (lia boredom)
    expressao(ae, 224, ate=Q_POUSA - 16, sobrancelha="contente_alta", boca="sorriso", palpebra="aberta")   # the idea
    expressao(ae, Q_POUSA - 15, ate=333, sobrancelha="contente", boca="sorriso", palpebra="aberta")
    expressao(ae, 334, ate=345, sobrancelha="contente_alta", boca="sorriso", palpebra="aberta")
    expressao(ae, 346, ate=N, sobrancelha="contente", boca="sorriso", palpebra="feliz")      # (rules 391, 410)
    ae.sem_piscar(244, 254)
    ctx["at"] = {"opus_edouard": ae}
    return ctx["at"]


def _medidas_acidente(ctx, quadros):
    """Measure in the prepared poses: the pen (where he writes), the point of the left hand in the bump and the neck (q160), and
    Puts the balloon in these points: it starts standing where the hand will hit, falls and where the hand shots it."""
    cmv = ctx["cmv"]
    ed = ctx["p"]["opus_edouard"]
    arm = ed.arm
    f = ctx["frasco"]
    r, garg = f["raio"], f["gargalo"]
    bz = ctx["info"]["marcas"]["bancada_z"]
    # the penalty in each painting in which he writes (and a little more: the look goes on the feather)
    pena = {}
    for q in range(0, Q_ALCANCA + 1):
        cmv.aplicar(quadros, q)
        bpy.context.view_layer.update()
        pena[q] = _pena_matriz(arm)
    ctx["pena_mat"] = pena
    ctx["pena_q"] = {q: m @ Vector((0, 0, 0)) for q, m in pena.items()}
    # the bump: the side of the minimum left hand in the Q_ESBARRA frame; the balloon is there, leaning against
    cmv.aplicar(quadros, Q_ESBARRA)
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    mao = mw @ arm.pose.bones["LeftHand"].head
    minimo = mw @ arm.pose.bones["LeftHandPinky1"].head
    cmv.aplicar(quadros, Q_ESBARRA - 2)
    bpy.context.view_layer.update()
    mao_ant = mw @ arm.pose.bones["LeftHandPinky1"].head
    vel = (minimo - mao_ant)
    vel.z = 0
    # (2nd preview) the hand comes back a little to the body (the spring): the push that counts is that of arrival, of the
    # Right to his left (+X), a little forward
    empurra = Vector((1.0, -0.18, 0.0)).normalized()
    toque = (mao + minimo) / 2
    c0 = Vector((toque.x, toque.y, bz + r)) + empurra * (r * 0.95 + 0.016)    # (hand entered 1,8 cm into the balloon)
    lim = Vector((OC.BANCADA["x"][1] - r - 0.02, OC.BANCADA["y"][1] - r - 0.02, 0))
    if c0.x > lim.x or c0.y > lim.y:                  # (rule 485) the limit does not move the object: warns (the pose changes)
        print(f"[medir] AVISO collision: flask would start beyond the worktop ({c0.x:.3f}, {c0.y:.3f}); change the a_alcanca pose")
    c0.x = min(c0.x, lim.x)
    c0.y = min(c0.y, lim.y)
    ctx["frasco_ini"] = c0
    ctx["empurra"] = empurra
    print(f"[medir] collision: hand passes at z = {toque.z:.3f} (flask center at {bz + r:.3f}); pushes to "
          f"({empurra.x:.2f}, {empurra.y:.2f}); o balão começa em ({c0.x:.3f}, {c0.y:.3f})")
    # the neck on the handle frame: the tweezers on the left
    cmv.aplicar(quadros, Q_PEGA)
    bpy.context.view_layer.update()
    pin = PGd.pinca_mundo(arm, "E")
    pe = Vector(ED_A2) if True else None
    dir_h = Vector((pe.x - pin.x, pe.y - pin.y, 0.0))
    dir_h = dir_h.normalized() if dir_h.length > 1e-4 else Vector((-1, 0, 0))
    k = 0.80 * garg
    e = math.asin(max(0.0, min(0.5, (pin.z - r) / k)))
    centro = Vector((pin.x, pin.y, r)) - dir_h * (math.cos(e) * k)
    ctx["frasco_repouso"] = centro
    ctx["gargalo_dir"] = (dir_h * math.cos(e) + Vector((0, 0, math.sin(e)))).normalized()
    print(f"[medir] grip: pinch at z = {pin.z:.3f} (the bottleneck lying asks for {r:.3f}-{r + 0.5 * k:.3f}); "
          f"elevação do gargalo {math.degrees(e):.0f}°; o balão para em ({centro.x:.3f}, {centro.y:.3f})")
    # balloon path in each frame (for por_quadro) and where it is indeed (in the hand after the catch: the look)
    ctx["frasco_q"] = {q: _frasco_centro(ctx, q) for q in range(N)}
    ctx["olhar_frasco"] = dict(ctx["frasco_q"])
    for q in range(Q_PEGA, N):
        cmv.aplicar(quadros, q)
        bpy.context.view_layer.update()
        if q <= Q_POUSA:
            ctx["olhar_frasco"][q] = PGd.pinca_mundo(arm, "E") - Vector((0, 0, 0.8 * garg))
        else:
            ctx["olhar_frasco"][q] = ctx["olhar_frasco"][Q_POUSA]


def _pena_matriz(arm):
    """The pen on the right clamp: the body comes out between the thumb and the index finger and passes over the knuckles of the fingers; the
    feather (origin) 2,6 cm beyond the clamp."""
    mw = arm.matrix_world
    pin = PGd.pinca_mundo(arm, "D")
    nos = mw @ arm.pose.bones["RightHandIndex1"].head
    eixo = (nos - pin).normalized() + Vector((0, 0, 0.55))
    eixo.normalize()
    ponta = pin - eixo * 0.026
    m = _mat_dir(ponta, eixo, Vector((1, 0, 0)))
    return m


def _frasco_centro(ctx, q):
    """Where is the middle of the balloon in the q frame (without the hand): standing, falling, rolling, falling and on the ground."""
    c0 = ctx["frasco_ini"]
    R = ctx["frasco_repouso"]
    r = ctx["frasco"]["raio"]
    bz = ctx["info"]["marcas"]["bancada_z"]
    borda_x = OC.BANCADA["x"][1]
    if q <= Q_ESBARRA:
        return c0.copy()
    if q < Q_ESBARRA + 7:                         # tomba (the middle goes down a little and walks to the side of the push)
        u = _liso((q - Q_ESBARRA) / 7)
        return c0 + ctx["empurra"] * 0.07 * u + Vector((0, 0, -0.004 * math.sin(math.pi * u)))
    tomb = c0 + ctx["empurra"] * 0.07
    beira = Vector((borda_x + 0.01, tomb.y + (R.y - tomb.y) * 0.25, bz + r))
    if q < Q_BORDA:                               # Rolls slowly to the edge (fought a little, then the edge)
        u = (q - Q_ESBARRA - 7) / (Q_BORDA - Q_ESBARRA - 7)
        s = u ** 1.35
        return tomb.lerp(beira, s)
    impacto = Vector((R.x + (beira.x - R.x) * 0.10, R.y + (beira.y - R.y) * 0.10, r))   # (reviewer v1) in the table
    if q < Q_CHAO:                                # falls (z with t2, goes what was happening)
        t = (q - Q_BORDA) / (Q_CHAO - Q_BORDA)
        p = beira.lerp(impacto, t)
        p.z = beira.z - (beira.z - r) * t * t
        return p
    d = q - Q_CHAO                                # On the ground: bounces and rolls as far as the hand will catch
    pulo = {1: 0.016, 2: 0.020, 3: 0.012, 4: 0.004, 6: 0.003}.get(d, 0.0)
    u = 1.0 - (1.0 - min(1.0, d / 18.0)) ** 2
    p = impacto.lerp(R, u)
    p.z = r + pulo
    return p


def _frasco_giro(ctx, q, cams=None):
    """The balloon orientation (matrix 3x3): standing; falling to the side of the push; rolling; falling spinning; on the ground with the
    neck to the side of the Édouard and the crack star (the local +X) for the insert camera."""
    up = Vector((0, 0, 1))
    emp = ctx["empurra"]
    deitado = (emp + Vector((0, 0, 0.12))).normalized()          # neck lying to the side of the push
    gd = ctx["gargalo_dir"]
    cam3 = ctx.get("cam3_pos")
    R = ctx["frasco_repouso"]
    xr = (cam3 - R) if cam3 is not None else Vector((1, -1, 0))
    xr.z = max(xr.z, 0.0)
    if q <= Q_ESBARRA:
        z, x = up, Vector((1, 0, 0))
    elif q < Q_ESBARRA + 7:
        u = _liso((q - Q_ESBARRA) / 7)
        z, x = _slerp_dir(up, deitado, u), Vector((0, 0, -1)).lerp(Vector((1, 0, 0)), 1 - u)
    elif q < Q_CHAO:
        u = (q - Q_ESBARRA - 7) / (Q_CHAO - Q_ESBARRA - 7)
        # rolling: the body rotates around the neck (the +X wheel) and the neck turns to the resting
        z = _slerp_dir(deitado, gd, u ** 2)
        ang = u * 5.0 * math.pi
        base = z.orthogonal().normalized()
        x = Matrix.Rotation(ang, 3, z) @ base
    else:
        z, x = gd, xr
        if q < Q_CHAO + 18:                       # the rolling on the floor ends with the star for the camera
            u = (q - Q_CHAO) / 18.0
            base = z.orthogonal().normalized()
            ang0 = 5.0 * math.pi
            x_rol = Matrix.Rotation(ang0, 3, z) @ base
            x = x_rol.lerp(xr - z * xr.dot(z), _liso(u))
    m = _mat_dir((0, 0, 0), z, x)
    return m.to_3x3()


def acidente_por_quadro(q, ctx, at):
    f = ctx["frasco"]
    _sem_traco(ctx, f["rachaduras"], ligar=252 <= q < 298)     # (529 rule) Untraited crack only in the T6 macro
    pai, r, garg = f["pai"], f["raio"], f["gargalo"]
    ed = ctx["p"]["opus_edouard"]
    arm = ed.arm
    s = OO.ESC_FRASCO
    S = Matrix.Diagonal((s, s, s, 1.0))
    if Q_PEGA <= q < Q_POUSA + 1:
        # in the clamp: hanging by the neck (vertical in the world, rule 148), swinging as you leave the ground
        pin = PGd.pinca_mundo(arm, "E")
        gd = ctx["gargalo_dir"]
        u = (q - Q_PEGA) / 16.0
        if u < 1.0:
            z = _slerp_dir(gd, Vector((0, 0, 1)), _liso(u))
        else:
            bal = math.radians(9) * math.exp(-(q - Q_PEGA - 16) / 10.0) * math.sin((q - Q_PEGA - 16) / 3.2)
            z = Matrix.Rotation(bal, 3, "X") @ Vector((0, 0, 1))
        giro = math.radians(_giro_punho(q)) if 196 <= q <= 300 else 0.0   # the balloon rotates with the fist
        cam = ctx["cams"][q] if ctx.get("cams") and ctx["cams"][q] else None
        xr = (Vector(cam["pos"]) - pin) if cam else Vector((0, -1, 0))
        if q < Q_PEGA + 16 and ctx.get("cam3_pos") is not None:     # (v2 revision) without cracking on the handle
            x_chao = _frasco_giro(ctx, Q_PEGA - 1) @ Vector((1, 0, 0))
            xr = x_chao.lerp(xr.normalized(), _liso((q - Q_PEGA) / 16.0))
        x = Matrix.Rotation(giro, 3, z) @ (xr - z * xr.dot(z))
        centro = pin - z * (0.80 * garg)
        m = _mat_dir(centro, z, x)
    elif q > Q_POUSA:
        m = ctx.get("pousado")
        if m is None:
            m = Matrix.Identity(4)
    else:
        c = ctx["frasco_q"][q] if "frasco_q" in ctx else _frasco_centro(ctx, q)
        m = Matrix.Translation(c) @ _frasco_giro(ctx, q).to_4x4()
    pai.matrix_world = m @ S
    if q == Q_POUSA:
        ctx["pousado"] = m.copy()
    for o, ml in f.get("brilhos", []):            # the reflection is facing the world (just walk with the balloon)
        o.matrix_world = Matrix.Translation(m.translation) @ S @ ml
    cam = ctx["cams"][q] if ctx.get("cams") and ctx["cams"][q] else None
    cp = Vector(cam["pos"]) if cam else None
    for o, nl in f["rachaduras_n"]:
        vis = q >= Q_CHAO
        if vis and cp is not None and 252 <= q < 298:   # (rule 492) in the macro the back does not appear (outside it
            #                                            They all disappeared when the star turned on its back: blind reading)
            nw = (m.to_3x3() @ nl).normalized()
            vis = nw.dot((cp - m.translation).normalized()) > -0.05
        o.hide_render = not vis
    # the pen: in the tweezers until it drops (in the insert, out of the picture); then lying in the notebook
    pen = ctx["caneta"]["pai"]
    if q < 100:
        pen.matrix_world = _pena_matriz(arm)
    else:
        bz = ctx["info"]["marcas"]["bancada_z"]
        pen.matrix_world = _mat_dir((CADERNO[0] + 0.06, CADERNO[1] + 0.05, Z_PAPEL + 0.0062),
                                    Vector((-0.94, 0.34, 0.0)), Vector((0, 0, 1)))
    # the live line: from the beginning to where the penalty has passed
    lv = ctx["linha_viva"]
    (x0, y0), (x1, y1) = LINHA_ESCRITA
    feito = 0.0
    for qq in range(0, min(q, Q_ESCREVE[1]) + 1):
        p = ctx.get("pena_q", {}).get(qq)
        if p is not None and abs(p.z - Z_PAPEL) < 0.012:
            feito = max(feito, min(1.0, max(0.0, (x0 - p.x) / (x0 - x1))))
    comp = max(0.002, (x0 - x1) * feito)
    lv.matrix_world = Matrix.Translation((x0 - comp / 2, y0, Z_PAPEL + 0.0004)) @ Matrix.Diagonal(
        (comp, 1.0, 1.0, 1.0))
    # the impact star (3 frames) facing the camera
    est = ctx["estrela"]
    vis = Q_CHAO <= q < Q_CHAO + 4
    OO.mostrar(est["pai"], vis)
    if vis and ctx.get("cams") and ctx["cams"][q]:
        R = ctx["frasco_q"][Q_CHAO]
        cp = Vector(ctx["cams"][q]["pos"])
        esc = (0.75, 1.15, 1.0, 0.7)[q - Q_CHAO]
        ponto = R + (cp - R).normalized() * 0.07 + Vector((0, 0, 0.01))
        OO.virar_para(est["pai"], ponto, cp, giro=17 * (q - Q_CHAO), escala=esc)


def acidente_brilhos(ctx, cams):
    """The drawing brightness on the glass (q224 on T5 and q268 on the macro): lights on the side of the balloon facing the light."""
    b = ctx["brilho"]
    sol = ctx["info"]["marcas"]["sol"]
    for q0 in (224, 268):
        c = ctx["frasco_q"].get(q0) if q0 < Q_PEGA else None
        _ir(ctx, q0)
        c = ctx["frasco"]["pai"].matrix_world.translation.copy()
        cam = Vector(cams[q0]["pos"])
        ponto = c - sol * ctx["frasco"]["raio"] * 0.8 + (cam - c).normalized() * 0.02
        OO.OL.brilhar(b, ponto, q0, cam, dur=12, pico=1.25, giro=45)


CAM_A = {
    # General T1: from the room, to the right, at the height of the chest, slowly arriving in an arch (he from the waist up behind the
    # countertop, notebook, balloon and reagent on the right; behind it the glassware and window of the roofs)
    # (v1) front-end mirror: push crosses the screen and reagent is next to the balloon
    1: {"pos": [(0.90, 0.10, 1.45), (0.85, 0.45, 1.40)], "olha": [(0.74, 1.80, 1.20), (0.76, 1.76, 1.18)],
        "lente": (24.0, 28.0)},
}


def acidente_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    _medidas_acidente(ctx, quadros)
    R = ctx["frasco_repouso"]
    CAM = dict(CAM_A)
    # T2 close-up of the scare: the side where he looks (the balloon to the left of it, rule 29), below the eyes (rule 25)
    h2 = _cabeca(ctx, "opus_edouard", 70)
    c2 = h2 + Vector((0.30, -0.66, -0.44))       # right below the eyes: he looks at the balloon rolling (rule 25)
    CAM[2] = {"pos": [tuple(c2), tuple(c2 + Vector((-0.03, 0.06, 0.0)))],
              "olha": [tuple(h2 + Vector((0.05, 0, -0.07))), tuple(h2 + Vector((0.04, 0, -0.08)))],
              "lente": (34.0, 37.0)}
    # T3 insert close to the ground: from the back and right of the balloon (the camera perpendicular to the neck, pointing to the
    # Édouard); behind the balloon is the tip of the bench, blue (light glass reads) and not his legs
    gd = ctx["gargalo_dir"]
    perp = Vector((-gd.y, gd.x, 0.0)).normalized()
    if perp.y < 0:
        perp = -perp
    # (reviewer v1) targets the impact (where the star is born) at the beginning; (judge v1) higher, looking at the ground, not the wall
    # (Judge v2, E54: from above the lying balloon read frying pan) close to the ground, from 3/4 to the mouth, longer lens
    d3 = (perp * 0.75 + gd * 0.45).normalized()
    d3.z = 0
    d3.normalize()
    c3 = R + d3 * 0.62 + Vector((0, 0, 0.13))
    ctx["cam3_pos"] = c3
    imp = ctx["frasco_q"][Q_CHAO]
    CAM[3] = {"pos": [tuple(c3 + d3 * 0.06 + Vector((0, 0, 0.03))), tuple(c3)],
              "olha": [tuple(imp + Vector((0, 0, 0.07))), tuple(R + gd * 0.03 + Vector((0, 0, 0.035)))],
              "lente": (36.0, 40.0)}
    # T4 average 3/4: from the room and the right, low; at first aim the ground between it and the balloon, at the end rises with it
    # (4nd preview: from front to end of the bench covered it squatting) from the right of the room, the tip of the bench is behind
    m4 = Vector(((ED_A2[0] + R.x) / 2, (ED_A2[1] + R.y) / 2, 0.0))
    # (reviewer v1) the handle on the ground with clearance from the bottom edge; the aim only rises after the catch (rule 495)
    cx4 = min(2.30, m4.x + 1.05)
    CAM[4] = {"pos": [(cx4, m4.y - 1.30, 0.48), (cx4 - 0.05, m4.y - 1.18, 0.42), (cx4 - 0.08, m4.y - 1.10, 0.55),
                      (cx4 - 0.15, m4.y - 1.00, 1.05)],
              "olha": [tuple(m4 + Vector((-0.10, 0.10, 0.85))), tuple(m4 + Vector((-0.10, 0.10, 0.42))),
                       tuple(m4 + Vector((-0.10, 0.10, 0.55))), tuple(m4 + Vector((-0.12, 0.12, 1.25)))],
              "lente": (21.0, 24.0)}
    # T5 close of the idea: facing and a little side of the window (the light side on the face), at the height of the chest looking
    # Up: face on the top third, balloon in front of chest above caption
    h5 = _cabeca(ctx, "opus_edouard", 232)
    f5 = _frente(ctx, "opus_edouard", 232)
    esq5 = Vector((-f5.y, f5.x, 0))             # His left (where's the balloon; he looks over there, rule 29)
    # (previously 7: on the side of the balloon, it stood between the lens and the face) facing, at chin height: the face in
    # Up, the balloon below and to the right of the frame, without crossing the face
    # (mount v2: with the extended arm the balloon exited by the right edge) the aim between the face and the balloon, more open
    c5 = h5 + f5 * 1.20 + esq5 * 0.16 + Vector((0, 0, -0.16))
    CAM[5] = {"pos": [tuple(c5 + f5 * 0.06), tuple(c5)],
              "olha": [tuple(h5 + esq5 * 0.26 + Vector((0, 0, -0.24)))] * 2, "lente": (25.0, 27.0)}
    # T6 macro film: from the opposite side of the window, looking at the window through the balloon (glass and film
    # against the light, the dark cracks); the hand only on top of the frame
    _ir(ctx, 275)
    fc = ctx["frasco"]["pai"].matrix_world.translation.copy()
    racha = (ctx["frasco"]["pai"].matrix_world.to_3x3() @ Vector((1, 0, 0))).normalized()
    arm = ctx["p"]["opus_edouard"].arm
    mw = arm.matrix_world
    pb = arm.pose.bones
    corpo = [mw @ pb["LeftForeArm"].head, mw @ pb["LeftHand"].head]
    for t in (0.25, 0.5, 0.75):
        corpo.append(corpo[0].lerp(corpo[1], t))
    corpo += [mw @ pb[f"LeftHand{d}3"].tail for d in ("Thumb", "Index", "Middle", "Ring", "Pinky") if f"LeftHand{d}3" in pb]
    corpo += [mw @ pb[b_].head for b_ in ("RightForeArm", "RightHand") if b_ in pb]       # (reviewer v2) the right hand
    tronco = [mw @ pb[b_].head for b_ in ("Spine01", "Spine", "neck", "Head") if b_ in pb]
    sol = ctx["info"]["marcas"]["sol"]
    contra = Vector((sol.x, sol.y, 0)).normalized()
    melhor = None
    for lente6, dist6 in ((60.0, 0.40), (70.0, 0.36), (80.0, 0.34), (90.0, 0.32)):   # (reviewer v2) not complying with falls
      meia_v = math.degrees(math.atan(18.0 / lente6)) + 5.0
      if melhor is not None and melhor[2] >= melhor[5]:
          break
      melhor = None
    # (reviewer v1, rule 493) the arm, fingers and elbow outside the vertical half-opening + 5°; (judge v1, E49) the
    # back window (counterlight) and the star of the cracks facing the lens
      for da in range(-40, 41, 5):
        for el in (-8, -4, 0, 4, 8):
            d = Matrix.Rotation(math.radians(da), 3, "Z") @ contra
            d = Vector((d.x, d.y, math.tan(math.radians(el)))).normalized()
            c = fc + d * dist6
            v = (fc - c).normalized()
            pior = 99.0
            for b_ in corpo:
                w = b_ - c
                ang = math.degrees(v.angle(w)) if w.length > 1e-6 else 0
                atras = w.length > dist6 + 0.02 and ang < 8
                pior = min(pior, 90 if atras else ang)
            longe = min((c - t).length for t in tronco)
            fundo = -v.dot(-contra)
            frente = d.dot(racha)
            nota = min(pior, meia_v) * 2 + 30 * fundo + 12 * frente + (0 if longe > 0.27 else -40)
            nota -= 0 if pior >= meia_v else 200
            if melhor is None or nota > melhor[0]:
                melhor = (nota, c, pior, longe, lente6, meia_v)
    c6, lente6 = melhor[1], melhor[4]
    print(f"[camera] T6: lente {lente6:.0f}, arm to {melhor[2]:.0f}° of the sight (asks for {melhor[5]:.0f}°), trunk to "
          f"{melhor[3] * 100:.0f} cm")
    CAM[6] = {"pos": [tuple(c6 + (c6 - fc).normalized() * 0.05), tuple(c6 - (c6 - fc).normalized() * 0.02)],
              "olha": [tuple(fc + Vector((0, 0, 0.015)))] * 2, "lente": (lente6, lente6 - 2)}
    # Medium T7: from the room, on the window side, it lands the balloon in the countertop (face in sight); then the whip
    m7 = Vector((POUSO[0], POUSO[1], 1.05)).lerp(Vector((ED_A2[0], ED_A2[1], 1.30)), 0.42)
    # (Judge v1) lower and closer: face on landing and less empty top
    CAM[7] = {"pos": [tuple(m7 + Vector((-0.50, -1.25, -0.20))), tuple(m7 + Vector((-0.42, -1.08, -0.18)))],
              "olha": [tuple(m7 + Vector((0.12, 0.08, -0.06))), tuple(m7 + Vector((0, 0, 0.02)))], "lente": (27.0, 31.0)}
    tam = {1: "geral", 2: "close", 3: "close", 4: "medio", 5: "close", 6: "close", 7: "medio"}
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM[plano]
        if plano not in (3, 6):
            pl.tomada(a, b, "unico", [at["opus_edouard"]], tamanho=tam[plano], lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=7)
    _tremor(cams, Q_CHAO, Q_CHAO + 7, cm=1.6, graus=1.4)
    _chicote(cams, 353, 360, [2.0, 5.0, 10.0, 17.0, 25.0, 33.0, 40.0])
    ctx["cams"] = cams
    acidente_brilhos(ctx, cams)
    return pl, cams


def acidente_medir(ctx, at):
    ed = ctx["p"]["opus_edouard"]
    f = ctx["frasco"]
    for q in (Q_ESBARRA - 1, Q_ESBARRA, Q_ESBARRA + 1, Q_PEGA - 1, Q_PEGA, Q_PEGA + 4, Q_POUSA - 1, Q_POUSA):
        _ir(ctx, q)
        n, prof = 0, 0.0
        for mm in [ed.malha] + [o for o in bpy.data.objects if o.get("mao_nova") and "opus_edouard" in o.name]:
            a_, b_ = _pele_dentro(mm, bpy.data.objects["frasco_corpo"])
            n, prof = n + a_, max(prof, b_)
        pin = PGd.pinca_mundo(ed.arm, "E")
        c = f["pai"].matrix_world.translation
        print(f"[medir] q{q}: skin in the balloon {n} vertices ({prof:.1f} cm); middle clamp {(pin - c).length * 100:.1f} cm")
    for q in (0, 4, 8, 14, 20, 24, 30):
        p = ctx["pena_q"][q]
        print(f"[medir] q{q}: pity to {(p.z - Z_PAPEL) * 100:+.1f} cm of paper on ({p.x:.3f}, {p.y:.3f})")
    _ir(ctx, Q_POUSA)
    c = f["pai"].matrix_world.translation
    print(f"[medir] placement: flask base at {(c.z - ctx['frasco']['raio'] - OC.BANCADA['z']) * 100:+.1f} cm of top")


def _sem_trinca(objs):
    """(Judge v2) the cracks are outside the hero's contour: with it each crack won 6 px and turned stick."""
    return [o for o in objs if not any(k in o.name for k in ("_racha", "_ramo", "_anel"))]


def acidente_heroi(ctx):
    return (_sem_trinca(_filhos(ctx["frasco"]["pai"])) + _filhos(ctx["caneta"]["pai"]) +
            _filhos(ctx["reagente"]["pai"]))


def acidente_foco(q, ctx):
    obs = _filhos(ctx["frasco"]["pai"]) + _filhos(ctx["estrela"]["pai"])
    if TOM[3][0] <= q < TOM[3][1]:               # (Judge v2) the ground where it hits enters the focus
        obs += [o for o in bpy.data.objects if o.name == "chao"]
    if q < TOM[3][0] or q >= TOM[4][0]:
        obs += _filhos(ctx["p"]["opus_edouard"].arm) + _filhos(ctx["caneta"]["pai"])
    if 190 <= q < 252:                            # close: clear face and balloon
        pass
    if 252 <= q < 298:                            # macro: only the balloon and hand (face blurs behind)
        obs = _filhos(ctx["frasco"]["pai"])
    if q >= 298:
        obs += _filhos(ctx["caderno"]["pai"]) + [o for o in bpy.data.objects if o.name.startswith("bancada_tampo")]
    return obs


# ===========================================Cena 2: The test (T8-T14)===
# Golden time. Édouard behind the counter (rum 0) with the plate rolled on both hands; the pants and hammer lying already
# Henri on the right end of the bench, side to it (rumo -62), skeptic. Édouard is the plate in the
# panties (q28), picks up the hammer (q82) and lifts; close to Henri panic; the blow (q160) cracks the star plate and it
# does not break; the left hand tests (q190); the Henri looks again (q218); Édouard raises the whole plate to the
# Henri (q258), which points; in the close-up it presents the glass to the camera and smiles.
ED_B = (0.30, 2.10)
HE_B = (1.42, 1.78)
RUMO_HE = -62.0
CALCOS = ((0.17, 1.58), (0.43, 1.58))
CHAPA_C = Vector((0.30, 1.58, 0.92 + 0.05 + 0.0045))      # the middle of the plate seated in the pant
MARTELO_PIVO = Vector((0.0, 1.74, 0.92 + 0.016))           # the tip of the cable (the project hammer pivot)
Q_ASSENTA, Q_SOLTA_CHAPA = 28, 31
Q_PEGA_MARTELO = 82
Q_GOLPE = 160
Q_TESTA = 194                                               # (reviewer v4: hand hovers before pulling over)
Q_LARGA_MARTELO = 214
Q_PEGA_CHAPA = 252
Q_INCLINA = (300, 318)                                      # the plate turns to the foot (front camera) in T14
RUMO_MOSTRA = 48.0                                          # T13: it turns to the Henri with the plate raised


MARTELO_DEITADO = {}


def _martelo_deitado():
    """The hammer lying on the top. (reviewer v1, 281 and 501) It is put the way the hand catches it: the handle
    lying along the hole of the handle (minimum for the indicator), the tip of the 7,5 cm cable beyond the minimum and the head
    in addition to the indicator, side. Calculated in the script (teste_roteiro) from the position of the handle."""
    if "m" in MARTELO_DEITADO:
        return MARTELO_DEITADO["m"].copy()
    m = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))).to_4x4()     # columns: x local -> +Y, y local -> +Z, z local -> +X
    m.translation = MARTELO_PIVO
    return m


def teste_objetos(ctx):
    col = ctx["col"]
    bz = ctx["info"]["marcas"]["bancada_z"]
    ch = OO.chapa(col, "chapa")
    _sem_colisao(ch["pai"])
    ch["pai"].matrix_world = Matrix.Translation(CHAPA_C)
    ctx["chapa"] = ch
    for k, (o, (x, y)) in enumerate(zip(OO.calcos(col, "calco"), CALCOS)):
        o.location = (x, y, bz)
        o["sem_colisao"] = True
    mt = OO.martelo(col, "martelo")
    _sem_colisao(mt["pivo"])
    mt["pivo"].matrix_world = _martelo_deitado()
    ctx["martelo"] = mt
    est = OO.estrela(col, "estrela_chapa", tam=0.065)
    OO.mostrar(est["pai"], False)
    ctx["estrela"] = est
    g = OO.gota(col, "gota", tam=0.032)          # (the 0,020 she had ~15 px to 40%)
    OO.mostrar(g["pai"], False)
    ctx["gota"] = g
    ctx["brilho"] = OO.OL.brilho(col, "brilho_chapa", tam=0.034)
    # the notebook and the cracked balloon of the first scene continue in the bench (continuity), away from the action of the
    c = OO.caderno(col, "caderno")
    c["pai"].location = (-0.55, 1.48, bz)
    c["pai"].rotation_euler = (0, 0, math.radians(180 - 8))
    _sem_colisao(c["pai"])
    f = OO.frasco(col, "frasco")
    f["pai"].location = (-0.80, 1.66, bz + f["raio"])
    for o in f["rachaduras"]:
        o.hide_render = False
    _sem_colisao(f["pai"])
    for k, z in enumerate((1.25 + 0.0175, 1.70 + 0.0175)):
        for o in OO.vidraria(col, (-2.10, OC.FUNDO - 0.20), z, n=7, semente=3 + k, nome=f"vidraria{k}"):
            _sem_colisao(o)
    # (Judge T11 v3, E62) Shadow only flag in the insert (the set "chip"; light continues from the window): the top
    # of the foreground all lit left the orange picture (38-41% lit, 25% blue) 10 cm of the top; with
    # the golden hour sun (0,88; 0,32; -0,20) the shadow walks h*(4,4; 1,6) = (+0,44; +0,16): covers the top of y 1,08 to
    # 1,42 and leaves lit in front of the plate, the pants and hands (y >= 1,45). In a collection of only her, outside the collections of
    # Ink (visible_camera = False does not take the Freestyle dash), and connected only to T11 (teste_por_quadro).
    cb = bpy.data.collections.new("bandeira_sem_traco")
    ctx["cena"].collection.children.link(cb)
    alt = 0.10
    sol = ctx["info"]["marcas"]["sol"]
    sx, sy = sol.x / -sol.z, sol.y / -sol.z
    # the contour of SOMBRA in the top (x, y); the flag is it displaced from -h*(sx, sy). (reviewer v3, found 2) with the border
    # straight in y = 1,42, in front of the plate (x 0,26-0,52), a splint of lit top from 1 to 5 cm until the shadow of the
    # own plate (y ~1,47): an acute wedge with fillet on both sides next to a glass "without shard"
    # x = 0,20 the edge goes to y = 1,50 and leans on the shadow of the plate; the step is under the plate
    # y ~1,55) and the hand on the glass are off (5 cm off); the lane lit to the left of the plate continues.
    contorno = [(-1.00, 1.02), (1.00, 1.02), (1.00, 1.50), (0.20, 1.50), (0.20, 1.42), (-1.00, 1.42)]
    vs = [(x - sx * alt, y - sy * alt, bz + alt) for x, y in contorno]
    me = bpy.data.meshes.new("bandeira_t11")
    me.from_pydata(vs, [], [list(range(len(vs)))])
    me.update()
    mb = bpy.data.materials.new("bandeira_t11")
    me.materials.append(mb)
    ban = bpy.data.objects.new("bandeira_t11", me)
    cb.objects.link(ban)
    ban.modifiers.new("espessura", "SOLIDIFY").thickness = 0.004
    ban.visible_camera = bool(os.environ.get("BANDEIRA_VER"))     # debug: show flag on camera
    ban.visible_diffuse = False
    ban.visible_glossy = False
    ban.visible_transmission = False
    ban.visible_volume_scatter = False
    ban.visible_shadow = True
    ban["sem_colisao"] = True
    ban.hide_render = True
    ban.hide_viewport = True        # outside the rays and the conference (the radius of the drop of the T10 stopped in it); the render sees it
    ctx["bandeira"] = ban


def _que_nao(qq, periodo=14, amp=13.0, ciclos=2.0):
    """Shake the head (sceptical): turn of the head and neck in sine, with smooth entrance and exit."""
    dur = periodo * ciclos
    env = math.sin(math.pi * min(max(qq / dur, 0.0), 1.0))
    g = amp * env * math.sin(2 * math.pi * qq / periodo)
    return {"juntas": {"cabeca": [0.0, 0.0, g], "pescoco": [0.0, 0.0, 0.45 * g]}}


def _recuo(qq, dur=8, amp=-9.0):
    """The shock lock: head and torso go back and back (double-take, panic)."""
    u = min(max(qq / dur, 0.0), 1.0)
    w = math.sin(math.pi * u) if u < 1 else 0.0
    return {"juntas": {"cabeca": [amp * w, 0, 0], "pescoco": [0.6 * amp * w, 0, 0], "coluna2": [0.4 * amp * w, 0, 0]}}


def _golpe_nivelado(pers, base, rel, face_l, alvo_face, z_min_punho, rotulo, partidas_extra=()):
    """(T11 v3 revision, 510) right arm that matches the cable hammer DEITED: the same 7 angles
    `alcancar` (3 arm, forearm flexion and turning, hand flexion and deviation) and the same kinematic, but the cost is the face of the
    hammer in `alvo_face`, the cable without climbing or descending, the face looking down and the hole of the fist above
    `z_min_punho`. Part of the `base` pose (name or dict already resolved) and returns the dict to `chave`."""
    import copy
    arm = pers.arm
    pose = copy.deepcopy(pers.resolvida(base) if isinstance(base, str) else base)
    pers.pose(pose)                               # (by the character: the root on the floor, as in render)
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    j = pose.get("juntas", {})
    Mh = mw @ arm.pose.bones["RightHand"].matrix
    furo_l = Mh.inverted() @ PGd.furo_punho(arm, "D")              # the fist closed does not change: the hole goes with the hand
    auto = PQ._tem_auto_clavicula(arm, pose)
    b_cl = arm.data.bones["RightShoulder"]
    pai_cl = b_cl.parent
    M_pai = arm.pose.bones[pai_cl.name].matrix.copy() @ (pai_cl.matrix_local.inverted() @ b_cl.matrix_local)
    M_fixa = arm.pose.bones["RightShoulder"].matrix.copy()
    base_cl = j.get("clavicula.D")

    def m_clav(br):
        if not auto:
            return M_fixa
        q = PQ.rotacao_local(arm, "clavicula.D", PQ.clavicula_auto(arm, "D", br, base_cl))
        return M_pai @ q.to_matrix().to_4x4()
    LIM = PQ.LIMITES
    lim = [LIM["braco"][0], LIM["braco"][1], LIM["braco"][2], LIM["antebraco"][0], LIM["antebraco"][2],
           LIM["mao"][0], LIM["mao"][1]]
    x0 = list(j.get("braco.D", [40, -20, 0])) + list(j.get("antebraco.D", [60, 0, 0]))[::2] + \
        list(j.get("mao.D", [0, 0, 0]))[:2]

    def angs(x):
        x = [min(max(v, lo), hi) for v, (lo, hi) in zip(x, lim)]
        return [x[0:3], [x[3], 0.0, x[4]], [x[5], x[6], 0.0]]

    def medir(x):
        a_ = angs(x)
        Mm = mw @ PQ._fk_braco(arm, "D", a_, m_clav(a_[0]))[2]
        M = Mm @ rel
        h = -(M.to_3x3().col[0]).normalized()
        fd = -(M.to_3x3().col[2]).normalized()
        return M @ face_l, h, fd, Mm @ furo_l
    # the radius of the face in the world (the crooked face matches the edge). (The scale comes from the hammer matrix IN THE WORLD: the `rel`
    # It carries the skeleton scale and gives meters, rule 514.)
    _M0 = mw @ arm.pose.bones["RightHand"].matrix @ rel
    r_face = 0.017 * _M0.to_3x3().col[1].length

    alvo = [alvo_face.copy()]

    def custo(x):
        fc, h, fd, pu = medir(x)
        c = (fc - alvo[0]).length_squared * 100.0 + 1.0 * h.z ** 2 + 0.5 * (1.0 + fd.z)
        if pu.z < z_min_punho:
            c += 200.0 * (z_min_punho - pu.z) ** 2
        for v, a0, (lo, hi) in zip(x, x0, lim):
            c += 1e-5 * (v - a0) ** 2
            if abs(v - lo) < 3 or abs(v - hi) < 3:
                c += 0.002
            if v < lo:
                c += 0.01 * (lo - v) ** 2
            if v > hi:
                c += 0.01 * (v - hi) ** 2
        return c

    def nelder_mead(xi, it=700):
        n = len(xi)
        simp = [list(xi)] + [[xi[k] + (15.0 if k == i else 0.0) for k in range(n)] for i in range(n)]
        vals = [custo(s_) for s_ in simp]
        for _ in range(it):
            ordem = sorted(range(n + 1), key=lambda k: vals[k])
            simp = [simp[k] for k in ordem]
            vals = [vals[k] for k in ordem]
            c = [sum(simp[k][i] for k in range(n)) / n for i in range(n)]
            xr = [c[i] + (c[i] - simp[-1][i]) for i in range(n)]
            fr = custo(xr)
            if fr < vals[0]:
                xe = [c[i] + 2 * (c[i] - simp[-1][i]) for i in range(n)]
                fe = custo(xe)
                simp[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
            elif fr < vals[-2]:
                simp[-1], vals[-1] = xr, fr
            else:
                xc = [c[i] + 0.5 * (simp[-1][i] - c[i]) for i in range(n)]
                fc_ = custo(xc)
                if fc_ < vals[-1]:
                    simp[-1], vals[-1] = xc, fc_
                else:
                    for k in range(1, n + 1):
                        simp[k] = [simp[0][i] + 0.5 * (simp[k][i] - simp[0][i]) for i in range(n)]
                        vals[k] = custo(simp[k])
        return simp[0], vals[0]
    fc0, h0, fd0, pu0 = medir(x0)
    fc_real = (PGd.osso_mundo(arm, "RightHand") @ rel) @ face_l
    print(f"[golpe] {rotulo} match: x0 {[round(v, 1) for v in x0]}, in the face of the account to {(fc0 - alvo_face).length * 100:.1f} "
          f"cm do alvo, na cena a {(fc_real - alvo_face).length * 100:.1f} cm; conta x cena {(fc0 - fc_real).length * 100:.1f} cm; "
          f"raiz {tuple(round(v, 3) for v in arm.location)}")
    melhor = None
    bases = [x0]
    for pe in partidas_extra:                     # another pose already resolved (e.g. the fist placed in place of the cable lying)
        jj = (pers.resolvida(pe) if isinstance(pe, str) else pe).get("juntas", {})
        bases.append(list(jj.get("braco.D", [40, -20, 0])) + list(jj.get("antebraco.D", [60, 0, 0]))[::2] +
                     list(jj.get("mao.D", [0, 0, 0]))[:2])
    partidas = []
    for b0 in bases:
        partidas += [b0] + [[v + d for v, d in zip(b0, dd)] for dd in ((10, 0, 0, -20, 0, 0, 25),
                                                                       (0, 0, 30, 0, 40, 20, -20),
                                                                       (-10, 0, -30, 10, -40, -20, 20))]
    for k, xi in enumerate(partidas):
        xf, vf = nelder_mead(xi)
        print(f"[golpe] {rotulo} departure {k}: cost {custo(xi):.3f} -> {vf:.3f}")
        if melhor is None or vf < melhor[1]:
            melhor = (xf, vf)
    fc, h, fd, pu = medir(melhor[0])
    print(f"[golpe] {rotulo} First step: face to {(fc - alvo_face).length * 100:.1f} cm, cable z {h.z:+.2f}, face down "
          f"{math.degrees(fd.angle(Vector((0, 0, -1)))):.0f}°, punho z {pu.z:.3f}; raio da face {r_face * 100:.1f} cm")
    for _ in range(2):                            # the crooked face matches the edge: the target rises what the edge descends
        fc, h, fd, pu = medir(melhor[0])
        alvo[0] = alvo_face + Vector((0, 0, r_face * math.sqrt(max(0.0, 1.0 - fd.z ** 2))))
        melhor = nelder_mead(melhor[0], it=400)
    x = [round(min(max(v, lo), hi), 1) for v, (lo, hi) in zip(melhor[0], lim)]
    fc, h, fd, pu = medir(x)
    baixo = fc.z - r_face * math.sqrt(max(0.0, 1.0 - fd.z ** 2))
    print(f"[golpe] {rotulo}: face edge {(baixo - alvo_face.z) * 100:+.1f} cm of target, centre to "
          f"{Vector((fc.x - alvo_face.x, fc.y - alvo_face.y)).length * 100:.1f} cm no tampo, cabo z {h.z:+.2f} "
          f"({math.degrees(math.asin(max(-1, min(1, h.z)))):+.0f}°), face para baixo "
          f"{math.degrees(fd.angle(Vector((0, 0, -1)))):.0f}°, punho z {pu.z:.3f} (mín {z_min_punho:.3f}), "
          f"ângulos {x}")
    a_ = angs(x)
    pose["juntas"]["braco.D"], pose["juntas"]["antebraco.D"], pose["juntas"]["mao.D"] = a_[0], a_[1], a_[2]
    return pose


_BRACO = ("braco", "antebraco", "mao", "clavicula")


def _troca_braco(pers, pose, de, lado):
    """The `pose` pose with the `lado` arm and hand (angles, fingers and footprint) taken from `de` (solved names or dicts):
    to join, in a key, a hand that does one thing and the other that does another (T11 v4 reviewer)."""
    import copy
    p = copy.deepcopy(pers.resolvida(pose) if isinstance(pose, str) else pose)
    q = pers.resolvida(de) if isinstance(de, str) else de
    suf = "." + lado

    def do_braco(k):
        if not k.endswith(suf):
            return False
        b = k.split(".")[0]
        return b in _BRACO or b.rstrip("123") in PGd.DEDOS_NOMES
    p["juntas"] = {k: v for k, v in p.get("juntas", {}).items() if not do_braco(k)}
    p["juntas"].update({k: copy.deepcopy(v) for k, v in q.get("juntas", {}).items() if do_braco(k)})
    if lado in q.get("maos", {}):
        p.setdefault("maos", {})[lado] = copy.deepcopy(q["maos"][lado])
    return p


def _polegar_no_cabo(pose):
    """(T11 v4 revision, 518) rule The thumb closed over the cable: with the thumb of the footprint `punho` standing, the
    camera saw the back and 50% the hand read open, with the hammer hanging from below."""
    # (reviewer v5) the (60, -45) went over the limit of the rig (-35) and the tip was hooked upward ("kick" to 50%).
    # On the counter (opus_bancada_polegar.py) the thumb of this rig does not reach the indicator above; on the plane, the thumb
    # bent under the handle (POLEGAR_TESTE, 3 candidates side by side) was the only one who read closed fist.
    pose["juntas"]["polegar1.D"] = [70.0, -35.0, -30.0]
    pose["juntas"]["polegar2.D"] = [80.0, 0.0, 0.0]
    pose["juntas"]["polegar3.D"] = [80.0, 0.0, 0.0]
    return pose


def teste_roteiro(cmv, ctx):
    ed_p, he_p = ctx["p"]["opus_edouard"], ctx["p"]["opus_henri"]
    ae = cmv.ator(ed_p, ED_B, rumo=0.0)
    ah = cmv.ator(he_p, HE_B, rumo=RUMO_HE)
    bz = ctx["info"]["marcas"]["bancada_z"]
    L = lambda p: local_de(ED_B, 0.0, p)            # noqa: E731
    W2 = OO.CHAPA[0] / 2 + 0.006
    borda = lambda z, y=CHAPA_C.y: {"E": L((CHAPA_C.x + W2, y, z)), "D": L((CHAPA_C.x - W2, y, z))}   # noqa: E731
    nrm = {"E": [0.6, -0.1, -0.6], "D": [-0.6, -0.1, -0.6]}
    tronco_mesa = {"coluna1": [12, 0, 0], "coluna2": [7, 0, 0], "pescoco": [6, 0, 0], "cabeca": [8, 0, 0]}
    # ---- Édouard (the clamp of both hands on the edges of the plate)
    PGd.registrar_duas_pincas(ed_p, ED_B, 0.0, "b_mostra", borda(1.10, CHAPA_C.y + 0.10), normais=nrm,
                              juntas={"coluna1": [4, 0, 0], "pescoco": [8, 0, 0], "cabeca": [8, 0, 0]})
    PGd.registrar_duas_pincas(ed_p, ED_B, 0.0, "b_assenta", borda(CHAPA_C.z), normais=nrm, juntas=tronco_mesa)
    apoio_E = {"local": L((0.52, 1.66, bz + 0.040)), "normal": [0, 0, -1], "peso_normal": 1.0}
    # (T11 v3 revision) in T11 the left hand waits on the top next to the plate: in place of T9 (x 0,52) the fingers
    # they lay on the edge of the plate, which is 6 cm above the top (skin inside the glass in q150-q179)
    apoio_E11 = {"local": L((0.58, 1.74, bz + 0.040)), "normal": [0, 0, -1], "peso_normal": 1.0}   # (approachable)
    registrar("b_solta", juntas=tronco_mesa, maos={"E": {"pega": "aberta"}, "D": {"pega": "aberta"}},
              alcance={"E": {"local": [v + d for v, d in zip(borda(CHAPA_C.z + 0.07)["E"], (0.03, 0.02, 0))],
                             "normal_local": nrm["E"], "peso_normal": 0.3},
                       "D": {"local": [v + d for v, d in zip(borda(CHAPA_C.z + 0.07)["D"], (-0.03, 0.02, 0))],
                             "normal_local": nrm["D"], "peso_normal": 0.3}})
    registrar("b_espera", juntas={"coluna1": [5, 0, 0], "pescoco": [4, 0, 0]},
              maos={"E": {"pega": "apoio"}, "D": {"pega": "relaxada"}}, alcance={"E": apoio_E})
    # the hammer: the hole of the handle in the middle of the cable (rule 281), the cable 1,7 cm above the top (the head does not enter it)
    # (previously 8: with the cable in (0, 1,67) the head fell in the pans) the cable to the right of it, the head away from the plate
    cabo = Vector((-0.10, 1.70, bz + 0.018))
    tronco_pega = dict(tronco_mesa, cabeca=[0, 0, 0])
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_pega_martelo", "D", L(tuple(cabo)), ponto=PGd.furo_punho, pega="punho",
                        normal_local=[0.4, 0.0, -1.0], peso_normal=0.35, juntas=tronco_pega,
                        maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E})
    ed_p.pose("b_pega_martelo")
    bpy.context.view_layer.update()
    arm_ = ed_p.arm
    mwa = arm_.matrix_world
    furo = PGd.furo_punho(arm_, "D")
    eixo = (mwa @ arm_.pose.bones["RightHandIndex1"].head) - (mwa @ arm_.pose.bones["RightHandPinky1"].head)
    eixo.z = 0
    eixo.normalize()
    # x hammer site = -axis of the cable (head is in local X); z local (head standing) = lying on the side
    xl = -eixo
    yl = Vector((0, 0, 1))
    zl = xl.cross(yl).normalized()
    mdeit = Matrix((xl, yl, zl)).transposed().to_4x4()
    mdeit.translation = Vector((furo.x, furo.y, bz + 0.017)) - eixo * 0.075
    MARTELO_DEITADO["m"] = mdeit
    print(f"[medir] hammer at rest: handle points toward ({eixo.x:.2f}, {eixo.y:.2f}); head on "
          f"{tuple(round(v, 3) for v in (mdeit @ Vector((-0.30, 0, 0))))}")
    rel = PGd.osso_mundo(ed_p.arm, "RightHand").inverted() @ _martelo_deitado()
    # (reviewer v2) hovering open 5 cm above cable before closing
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_paira_martelo", "D", L(tuple(cabo + Vector((0, 0, 0.05))) ),
                        ponto=PGd.furo_punho, pega="punho", normal_local=[0.4, 0.0, -1.0], peso_normal=0.35,
                        juntas=tronco_pega, maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E})
    # the passage: the same handle, the 15 cm cable above the top (the hammer spin shots 14+ frames, 501 rule)
    furo_alto = lambda arm, lado: PGd.furo_punho(arm, lado)          # noqa: E731
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_levanta", "D", L(tuple(cabo + Vector((0, 0, 0.15))) ), ponto=furo_alto,
                        pega="punho", normal_local=[0.6, 0.0, -0.8], peso_normal=0.3, juntas=tronco_pega,
                        maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E})
    ctx["martelo_rel"] = rel
    face_l = ctx["martelo"]["face_local"]
    face = lambda arm, lado: (PGd.osso_mundo(arm, "RightHand") @ rel) @ face_l          # noqa: E731
    registrar("b_ergue", juntas={"coluna1": [2, 0, 0], "pescoco": [6, 0, 0], "cabeca": [8, 0, 0]},
              maos={"D": {"pega": "punho"}, "E": {"pega": "apoio"}},
              alcance={"D": {"local": [-0.42, -0.30, 1.28], "normal_local": [0.9, 0.0, -0.2], "peso_normal": 0.3},
                       "E": apoio_E})                 # (previously 8: the hammer head crossed the chin)
    registrar("b_arma", juntas={"coluna1": [-2, 0, 0], "coluna2": [-3, 0, 0], "pescoco": [4, 0, 0],
                                "cabeca": [8, 0, 0]},
              maos={"D": {"pega": "punho"}, "E": {"pega": "apoio"}},
              alcance={"D": {"local": [-0.30, -0.18, 1.72], "normal_local": [0.9, 0.0, 0.2], "peso_normal": 0.3},
                       "E": apoio_E11})               # (v3 reviewer: with apoio_E2 the hand was at the edge of the insert)
    golpe = CHAPA_C + Vector((ctx["chapa"]["centro_golpe"].x, ctx["chapa"]["centro_golpe"].y, 0.0055))
    ctx["golpe"] = golpe
    mira_golpe = golpe + Vector((0, 0, 0.002))      # (measured with the handle by the hole: face reaches the sight)
    # (T11 v3 reviewer, 510) rule, the blow with the CAB LEVEL: with the face pointed straight, the handle fell 4 cm below
    # The face of the glass, behind the back edge, the fingers 2 cm inside the top and the cable cutting the centre of the plate
    # project range does not control the angle of the cable (the requested palm hardly changes the result), so the pose leaves
    # same kinematics of the arm with another cost: face at the point of the blow, cable lying down, face down and fist
    # above the plate (`_golpe_nivelado`).
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_golpe", "D", L(tuple(mira_golpe)), ponto=face, pega="punho",
                        normal_local=[0.9, 0.0, -0.3], peso_normal=0.2, juntas=tronco_mesa,
                        maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E11})
    topo_chapa = CHAPA_C.z + OO.CHAPA[2] / 2
    # the good match: the hole of the fist where it gets the cable lying (8 cm above the face, 22 cm to the side of it)
    rumo_h = Vector((golpe.x - 0.18, golpe.y - 1.74, 0.0)).normalized()
    punho_deitado = mira_golpe - rumo_h * 0.225 + Vector((0, 0, 0.082))
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_golpe_punho", "D", L(tuple(punho_deitado)), ponto=PGd.furo_punho,
                        pega="punho", normal_local=[0.9, 0.0, -0.3], peso_normal=0.6, juntas=tronco_mesa,
                        maos_extra={"E": {"pega": "apoio"}}, alcance_extra={"E": apoio_E11})
    pose_golpe = _golpe_nivelado(ed_p, "b_golpe", rel, face_l, mira_golpe, topo_chapa + 0.045, "golpe",
                                 partidas_extra=("b_golpe_punho",))
    pose_sobe = _golpe_nivelado(ed_p, pose_golpe, rel, face_l, golpe + Vector((0, 0, 0.12)), topo_chapa + 0.16,
                                "sobe")
    # (T11 v4 revision, 519 rule) After the blow only the hammer moves, from lying cable, to the top to the left
    # and it is there, whole in the frame, while the other hand tests (the switch to b_depois rotated the forearm 79° and the
    # Hammer crossed the edge in 3 frames; leaving side it would cross in 1-2). It exits in the close up of Henri (T12).
    # (v5) to the height 0,22 and 6 cm closer to the chest the head came to the lens (2x larger, the corner outside the
    # left edge) and forearm entered 7 cm into the vest
    pose_fora = _golpe_nivelado(ed_p, pose_sobe, rel, face_l, golpe + Vector((-0.12, 0.0, 0.16)), topo_chapa + 0.17,
                                "fora")
    for p_ in (pose_golpe, pose_sobe, pose_fora):
        _polegar_no_cabo(p_)
    # (revisor v2) after use the hammer goes up next to the shoulder and exits through the top of the insert (hanging, hand not
    # reached the thigh and the head sank in the top)
    martelo_baixo = {"local": [-0.30, -0.12, 1.40], "normal_local": [0.9, 0.0, 0.0], "peso_normal": 0.3}
    registrar("b_depois", juntas=tronco_mesa, maos={"D": {"pega": "punho"}, "E": {"pega": "aberta"}},
              alcance={"D": martelo_baixo,
                       "E": {"local": L((CHAPA_C.x + 0.10, CHAPA_C.y + 0.03, CHAPA_C.z + 0.10)),
                             "normal_local": [0, 0, -1], "peso_normal": 0.6}})
    # the hand that tests: spread and straight (the fingers do not bend into the glass), the palm 2,2 cm above the face
    # (reviewer v2) the palm attached to the target by the measurement (3,5 cm above the face, lying down), straight fingers
    # (T11 v3 reviewer, 513) rule, palm rises from 3 in 3 mm until no fingertips are inside the glass (the ring
    # and the least appeared clear through it, q185-q198)
    vidros_ = [o for o in bpy.data.objects if o.name.startswith("chapa_vidro")]
    malhas_ = [ed_p.malha] + [o for o in bpy.data.objects if o.get("mao_nova") and "opus_edouard" in o.name]
    sobe_ = 0.0
    for _ in range(9):
        PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_testa", "E", L((CHAPA_C.x + 0.07, CHAPA_C.y + 0.02,
                                                               CHAPA_C.z + 0.0045 + 0.035 + sobe_)),
                            ponto=PGd.palma_ponto, pega="aberta", normal_local=[0, 0, -1], peso_normal=1.0,
                            juntas=tronco_mesa, maos_extra={"D": {"pega": "punho"}}, alcance_extra={"D": martelo_baixo})
        bpy.context.view_layer.update()
        n_ = sum(_pele_dentro(mm, v)[0] for mm in malhas_ for v in vidros_)
        print(f"[testa] palma +{sobe_ * 100:.1f} cm: {n_} vertices inside the glass")
        if n_ == 0:
            break
        sobe_ += 0.003
    # (T11 v4 revision) the same hand 5 cm above touch: it arrives hovering and only then descends (it goes straight from the support
    # to contact and drag the fingers by the edge of the plate)
    PGd.registrar_ponto(ed_p, ED_B, 0.0, "b_paira_testa", "E", L((CHAPA_C.x + 0.07, CHAPA_C.y + 0.02,
                                                                 CHAPA_C.z + 0.0045 + 0.035 + sobe_ + 0.05)),
                        ponto=PGd.palma_ponto, pega="aberta", normal_local=[0, 0, -1], peso_normal=1.0,
                        juntas=tronco_mesa, maos_extra={"D": {"pega": "punho"}}, alcance_extra={"D": martelo_baixo})
    # (T11 v4 revision) before going up to the glass the left hand rises straight from the top, next to the plate (of the support
    # straight to the hovering she cut the plate's corner in q175-q180
    registrar("b_ergue_E11", juntas=tronco_mesa, maos={"E": {"pega": "relaxada"}, "D": {"pega": "punho"}},
              alcance={"E": {"local": L((0.56, 1.72, bz + 0.15)), "normal": [0, 0, -1], "peso_normal": 0.6},
                       "D": martelo_baixo})
    registrar("b_testa_sai", juntas=tronco_mesa, maos={"D": {"pega": "punho"}, "E": {"pega": "relaxada"}},
              alcance={"D": martelo_baixo,
                       "E": {"local": L((CHAPA_C.x + 0.10, CHAPA_C.y + 0.08, CHAPA_C.z + 0.13)),
                             "normal_local": [0, 0, -1], "peso_normal": 0.6}})
    # (v1) without hammer: the two hands supported on the top (hanging, entered it in the cut of the T13)
    registrar("b_mao_vazia", juntas={"coluna1": [6, 0, 0]}, maos={"E": {"pega": "apoio"}, "D": {"pega": "apoio"}},
              alcance={"E": {"local": L((0.52, 1.68, bz + 0.040)), "normal": [0, 0, -1], "peso_normal": 1.0},
                       "D": {"local": L((0.04, 1.70, bz + 0.040)), "normal": [0, 0, -1], "peso_normal": 1.0}})
    # the plate raised to the Henri (in front of the chest) and standing for the camera at the end
    # (reviewer v1, 495 rule) the 2,2 cm clamp inside the edge and the hand turned as the plate will be
    Wc = OO.CHAPA[0] / 2 - 0.022
    PGd.registrar_duas_pincas(ed_p, ED_B, 0.0, "b_ergue_chapa", {"E": [Wc, -0.40, 1.22], "D": [-Wc, -0.40, 1.22]},
                              normais={"E": [0.8, -0.1, -0.35], "D": [-0.8, -0.1, -0.35]},
                              juntas={"coluna1": [-2, 0, 0], "pescoco": [4, 0, 0], "cabeca": [6, 0, 0]})
    PGd.registrar_duas_pincas(ed_p, ED_B, 0.0, "b_apresenta", {"E": [Wc, -0.36, 1.20], "D": [-Wc, -0.36, 1.20]},
                              normais={"E": [0.9, -0.1, 0.0], "D": [-0.9, -0.1, 0.0]},
                              juntas={"coluna1": [-3, 0, 0], "pescoco": [-2, 0, 0], "cabeca": [-2, 0, 0]})
    # (Édouard back standing in place: measured poses move at the root)
    ed_p.pose("parado")
    ed_p.colocar(ED_B, rumo=0.0)
    ae.chave(0, "b_mostra")
    ae.chave(Q_ASSENTA, "b_assenta", dur=20, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_ASSENTA + 3, "b_assenta", dur=3, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_SOLTA_CHAPA + 7, "b_solta", dur=7, antecipa=False, mola=False, atraso=False)
    ae.chave(52, "b_espera", dur=14)
    ae.chave(Q_PEGA_MARTELO - 6, PGd.com_mao(ed_p, "b_paira_martelo", "D", "aberta"), dur=12, antecipa=False,
             atraso=False)
    ae.chave(Q_PEGA_MARTELO, "b_pega_martelo", dur=6, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_PEGA_MARTELO + 2, "b_pega_martelo", dur=2, antecipa=False, mola=False, atraso=False)
    ae.chave(96, "b_levanta", dur=10, antecipa=False, atraso=False)
    ae.chave(114, "b_ergue", dur=16, atraso=False)
    ae.chave(152, "b_arma", dur=12, antecipa=True)
    ae.chave(Q_GOLPE, pose_golpe, dur=5, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_GOLPE + 2, pose_golpe, dur=2, antecipa=False, mola=False, atraso=False)
    ae.chave(170, pose_sobe, dur=8, antecipa=False, mola=False, atraso=False)
    # (T11 v4 revision) the pass: the hammer goes out side (translation only) and the left hand comes hovering over the
    # glass; then descends (8 q), hold until q202 and exits half closed. The hammer is out of the frame until the end of T11.
    passagem = _troca_braco(ed_p, pose_fora, "b_paira_testa", "E")
    testa = _troca_braco(ed_p, "b_testa", pose_fora, "D")
    testa_sai = _troca_braco(ed_p, "b_testa_sai", pose_fora, "D")
    ergue_e = _troca_braco(ed_p, PP.misturar(pose_sobe, pose_fora, 0.375), "b_ergue_E11", "E")
    ae.chave(176, ergue_e, dur=6, antecipa=False, mola=False, atraso=False)
    ae.chave(186, passagem, dur=10, antecipa=False, mola=False, atraso=False)
    ae.chave(Q_TESTA, testa, dur=8, antecipa=False, mola=False, atraso=False)
    ae.chave(202, testa, dur=8, antecipa=False, mola=False, atraso=False)
    ae.chave(210, testa_sai, dur=8, antecipa=False, mola=False, atraso=False)
    ae.chave(234, "b_mao_vazia", dur=14)
    ae.chave(Q_PEGA_CHAPA, "b_assenta", dur=12, antecipa=False, atraso=False)
    ae.chave(Q_PEGA_CHAPA + 2, "b_assenta", dur=2, antecipa=False, mola=False, atraso=False)
    ae.chave(266, "b_ergue_chapa", dur=12)
    ae.chave(Q_INCLINA[1], "b_apresenta", dur=18)
    # (rule 370) in contacts with the plate and with the handle breathing and weight change stop (hands slipping
    # 2-7 cm: the plate jumped when it sat down and when it was caught, the hammer jumped into the hand)
    for de, ate in ((14, 44), (68, 92), (148, 168), (182, 200), (240, 262)):
        ae.sem_vida(de, ate)
    ae.virar(262, RUMO_MOSTRA - 15, quadros=14)
    ae.virar(298, -(RUMO_MOSTRA - 15) - 6, quadros=14)
    chapa_c = lambda q: ctx.get("chapa_q", {}).get(q, CHAPA_C)       # noqa: E731
    ae.olhar(-10, chapa_c, cruza=8, tronco=True, peito=0.0)
    ae.olhar(44, ah, cruza=10)
    # (reviewer v1, 500) high targets: with hair high the face disappears before the limit of degrees
    ae.olhar(66, lambda q: _martelo_deitado().translation + Vector((0, -0.12, 0.32)), cruza=8, tronco=True, peito=0.0)
    ae.olhar(110, lambda q: CHAPA_C + Vector((0, 0, 0.45)), cruza=8, tronco=True, peito=0.0)
    ae.olhar(208, ah, cruza=10)
    ae.olhar(240, lambda q: chapa_c(q) + Vector((0, 0, 0.12)), cruza=8, tronco=True, peito=0.0)
    ae.olhar(270, ah, cruza=10)
    ae.olhar(306, Vector((0.20, 0.86, 1.48)), cruza=10)                         # the lens of the final close-up
    expressao(ae, 0, ate=40, sobrancelha=0, boca=0)
    # (v1 revision, 498) "sorriso_fechado" does not exist in the Édouard: falls in the drawing mouth
    expressao(ae, 41, ate=62, sobrancelha="contente", boca="sorriso", palpebra="aberta")   # insurance of you
    expressao(ae, 63, ate=208, sobrancelha="brava", boca=0, olhar=(0, 14))               # Concentrated on the blow
    expressao(ae, 209, ate=262, sobrancelha="contente", boca="sorriso", palpebra="aberta")
    expressao(ae, 263, ate=305, sobrancelha="contente", boca="sorriso", palpebra="aberta")
    # (reviewer v1) the end: smile that appears under the mustache ("laughs") and the eyes in bow (rules 391 and 397)
    expressao(ae, 306, ate=317, sobrancelha="contente", boca="sorriso", palpebra="aberta")
    expressao(ae, 318, ate=319, sobrancelha="contente", boca="sorriso", palpebra="meio")
    expressao(ae, 320, ate=N, sobrancelha="contente", boca="riso", palpebra="feliz")
    # (reviewer v2) two swings of laughter of 8 pictures: the pride that laughs, not the face stopped with eyes closed
    ae.camada(322, lambda qq: {"juntas": {"cabeca": [6.0 * math.sin(2 * math.pi * qq / 8.0) ** 2, 0, 0],
                                          "pescoco": [2.5 * math.sin(2 * math.pi * qq / 8.0) ** 2, 0, 0]}}, ate=338)
    ae.sem_piscar(Q_GOLPE - 6, Q_GOLPE + 4)
    # ---- Henri
    pens = PP.POSES["pensar.D"]
    # (previously 7: hand on chin read "eating") skeptical hands on waist, head back
    mc = PP.POSES["maos_na_cintura"]
    registrar("h_cetico", juntas={**{k: list(v) for k, v in mc["juntas"].items()}, "cabeca": [-4, 0, 6],
                                  "coluna1": [-4, 0, 0]},
              maos=dict(mc["maos"]), alcance={k: dict(v) for k, v in mc["alcance"].items()})
    registrar("h_alarme", juntas={"coluna1": [-1, 0, 0], "coluna2": [-2, 0, 0], "clavicula.E": [0, 8, 0],
                                  "clavicula.D": [0, 8, 0]},
              maos={"E": {"pega": "aberta"}, "D": {"pega": "aberta"}},
              alcance={"E": {"local": [0.30, -0.32, 1.06], "normal_local": [0.3, -1, 0.1], "peso_normal": 0.4},
                       "D": {"local": [-0.30, -0.32, 1.06], "normal_local": [-0.3, -1, 0.1], "peso_normal": 0.4}})
    registrar("h_olha", juntas={"coluna1": [8, 0, 0], "coluna2": [4, 0, 0], "pescoco": [6, 0, 0]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "relaxada"}})
    # (reviewer v1) the footprint "points" (one finger only) and the spin of the smaller forearm (the sleeve pierced)
    registrar("h_aponta", juntas={"coluna1": [2, 0, 0], "braco.D": [74, -30, 0], "antebraco.D": [14, 0, -20]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "aponta"}})
    registrar("h_aponta_passa", juntas={"coluna1": [1, 0, 0], "braco.D": [40, -34, 0], "antebraco.D": [40, 0, -30]},
              maos={"E": {"pega": "relaxada"}, "D": {"pega": "aponta"}})
    ah.chave(0, "h_cetico")
    ah.chave(92, "h_alarme", dur=12)
    ah.chave(200, "h_olha", dur=14)
    ah.chave(258, "h_aponta_passa", dur=8)
    ah.chave(268, "h_aponta", dur=10)
    ah.chave(304, "h_olha", dur=16)
    ah.virar(256, -90.0 - RUMO_HE, quadros=12)
    ah.camada(26, lambda qq: _que_nao(qq, periodo=16, amp=16.0, ciclos=2.0), ate=26 + 32)
    ah.camada(116, lambda qq: _recuo(qq, dur=10, amp=-5.0), ate=128)
    ah.camada(220, lambda qq: _recuo(qq, dur=8, amp=-10.0), ate=230)
    ah.olhar(-10, chapa_c, cruza=8, tronco=True)
    ah.olhar(60, lambda q: MARTELO_PIVO + Vector((0, -0.15, 0.08)), cruza=8, tronco=True)
    ah.olhar(100, lambda q: ctx.get("martelo_q", {}).get(q, Vector((0.05, 1.85, 1.35))), cruza=6)
    ah.olhar(204, lambda q: CHAPA_C + Vector((0, 0, 0.10)), cruza=6, tronco=True)
    ah.olhar(209, ae, cruza=5)                                                  # "Look again": it deflects...
    ah.olhar(219, lambda q: CHAPA_C + Vector((0, 0, 0.10)), cruza=3, tronco=True)   # ...and comes back in a jam
    ah.olhar(258, lambda q: chapa_c(q), cruza=8)
    expressao(ah, 0, ate=90, sobrancelha="brava", boca="triste")                 # skeptic
    expressao(ah, 91, ate=113, sobrancelha="triste", boca=0)                     # worried
    expressao(ah, 114, ate=150, sobrancelha="surpresa", boca="a", palpebra="aberta", olhar=(0, -10))   # panic
    expressao(ah, 151, ate=209, sobrancelha="triste", boca="triste")
    expressao(ah, 209, ate=218, sobrancelha="brava", boca=0)
    expressao(ah, 219, ate=262, sobrancelha="surpresa", boca="a", palpebra="aberta")   # amazement (rule 497)
    expressao(ah, 263, ate=290, sobrancelha="surpresa", boca="a", palpebra="aberta")
    expressao(ah, 291, ate=N, sobrancelha="contente", boca="sorriso")
    ah.falar(266, 20)
    ah.sem_piscar(114, 130)
    ah.sem_piscar(219, 235)
    ctx["at"] = {"opus_edouard": ae, "opus_henri": ah}
    return ctx["at"]


def _medidas_teste(ctx, quadros):
    """The hammer follows the hand from the handle; the plate follows the two tweezers outside the top (q < Q_SOLTA_CHAPA and
    q >= Q_PEGA_CHAPA). Keep where they are (for the looks and cameras)."""
    cmv = ctx["cmv"]
    ed = ctx["p"]["opus_edouard"]
    ctx["chapa_q"], ctx["martelo_q"] = {}, {}
    for q in range(N):
        cmv.aplicar(quadros, q)
        bpy.context.view_layer.update()
        ctx["chapa_q"][q] = _chapa_matriz(ctx, q).translation.copy()
        if Q_PEGA_MARTELO <= q < Q_LARGA_MARTELO:
            ctx["martelo_q"][q] = ((PGd.osso_mundo(ed.arm, "RightHand") @ ctx["martelo_rel"]) @
                                   ctx["martelo"]["face_local"])


def _inclina(q):
    """(v1) The plate turns in two stages: 35° on T13 (the cracked face for Henri and the camera; lying it
    was a fine risk) and standing (72°) in T14. Hand poses (b_ergue_chapa, b_apresenta) are solved with the hand
    turn like this (rule 495)."""
    if q < 268:
        return 0.0
    if q < 300:
        return math.radians(35.0) * _liso((q - 268) / 16.0)
    return math.radians(35.0 + 37.0 * _liso((q - 300) / 18.0))


def _chapa_matriz(ctx, q):
    """The plate on the hands: the middle between the two tweezers, the +X from one tweezers to the other, the top face tilted to the
    front of him by `_inclina`; lying in the panties between Q_SOLTA_CHAPA and Q_PEGA_CHAPA."""
    if Q_SOLTA_CHAPA <= q < Q_PEGA_CHAPA:
        return Matrix.Translation(CHAPA_C)
    arm = ctx["p"]["opus_edouard"].arm
    pe, pd = PGd.pinca_mundo(arm, "E"), PGd.pinca_mundo(arm, "D")
    c = (pe + pd) / 2
    x = pe - pd
    x.z = 0
    x = x.normalized() if x.length > 1e-6 else Vector((1, 0, 0))
    z0 = Vector((0, 0, 1))
    y0 = z0.cross(x).normalized()
    m = Matrix((x, y0, z0)).transposed().to_4x4() @ Matrix.Rotation(_inclina(q), 4, "X")
    m.translation = c
    return m


def teste_por_quadro(q, ctx, at):
    ch = ctx["chapa"]
    ch["pai"].matrix_world = _chapa_matriz(ctx, q)
    # the cracks grow from the point of blow in 4 frames (the rays from the inside out, then the rings)
    for o in ch["rachaduras"]:
        nm = o.name
        if "_anel" in nm:
            o.hide_render = q < Q_GOLPE + 3
        else:
            s = int(nm.split("_racha")[1].split("_")[1])
            o.hide_render = q < Q_GOLPE + s
    ed = ctx["p"]["opus_edouard"]
    # (T11 v4 reviewer) with the 26,5 mm lens the hand of Henri entered the right edge of the insert: it exits from the
    # camera on T11 (shadow stays)
    # (visible_camera = False is not enough: Freestyle's stroke drew its outline on the edge)
    if os.environ.get("POLEGAR_TESTE") and 144 <= q < 206:      # debugging: "f,l,g;f" changes only the right thumb
        _ps = [[float(v) for v in t.split(",")] for t in os.environ["POLEGAR_TESTE"].split(";")]
        for k_, a_ in enumerate(_ps):
            a_ = (a_ + [0.0, 0.0])[:3]
            b_ = ed.arm.pose.bones[f"RightHandThumb{k_ + 1}"]
            b_.rotation_mode = "QUATERNION"
            b_.rotation_quaternion = PQ.rotacao_local(ed.arm, f"polegar{k_ + 1}.D", a_)
        bpy.context.view_layer.update()
    if "bandeira" in ctx:                            # (Judge T11 v3, E62) the foreground shadow only in the insert
        ctx["bandeira"].hide_render = not (144 <= q < 206) or bool(os.environ.get("SEM_BANDEIRA"))
    he_objs = _filhos(ctx["p"]["opus_henri"].arm)
    if "he_vis0" not in ctx:                         # the state of each piece of it outside T11 (stored once)
        ctx["he_vis0"] = {o.name: o.hide_render for o in he_objs}
    no_t11 = 144 <= q < 206
    for o in he_objs:
        o.hide_render = True if no_t11 else ctx["he_vis0"].get(o.name, o.hide_render)
    mt = ctx["martelo"]["pivo"]
    if Q_PEGA_MARTELO <= q < Q_LARGA_MARTELO:
        mt.matrix_world = PGd.osso_mundo(ed.arm, "RightHand") @ ctx["martelo_rel"]
    elif q >= Q_LARGA_MARTELO:                       # dropped on top right (outside frame in close Henri)
        m = _martelo_deitado()
        m.translation = MARTELO_PIVO + Vector((-0.30, -0.10, 0.0))
        mt.matrix_world = m
    else:
        mt.matrix_world = _martelo_deitado()
    est = ctx["estrela"]
    vis = Q_GOLPE <= q < Q_GOLPE + 4
    OO.mostrar(est["pai"], vis)
    cams = ctx.get("cams")
    if vis and cams and cams[q]:
        cp = Vector(cams[q]["pos"])
        g = ctx["golpe"]
        OO.virar_para(est["pai"], g + (cp - g).normalized() * 0.05, cp, giro=21 * (q - Q_GOLPE),
                      escala=(0.8, 1.2, 1.0, 0.65)[q - Q_GOLPE])
    # the sweat drop of Henri (T10): born in the camera side temple and drains
    gt = ctx["gota"]
    vis_g = 120 <= q < 144
    OO.mostrar(gt["pai"], vis_g)
    if vis_g and cams and cams[q]:
        he = ctx["p"]["opus_henri"]
        cab = he.ator.ponto("Head")
        topo = he.ator.ponto("head_end") if "head_end" in he.arm.pose.bones else cab + Vector((0, 0, 0.2))
        cp = Vector(cams[q]["pos"])
        fr = (cp - cab)
        fr.z = 0
        fr.normalize()
        lado = Vector((fr.y, -fr.x, 0))
        u = (q - 120) / 23.0
        # (reviewer v1, 496) the camera side temple, found by a camera radius to the skin, 1 cm in front
        alvo = cab + (topo - cab) * 0.80 + lado * 0.10 + fr * 0.07 - Vector((0, 0, 0.05 * u * u))   # the temple
        OO.mostrar(gt["pai"], False)              # the lightning cannot hit the gout itself (she was running to the lens)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        p = alvo
        for _t in range(6):                       # (reviewer v2) only worth the right fit on the skin of Henri
            hit, loc, nrm, _i, ob, _mx = bpy.context.scene.ray_cast(dg, cp, (alvo - cp).normalized())
            if hit and ob is not None and (ob == he.malha or ob.parent == he.arm or ob.get("ator") == he.nome):
                p = loc + nrm * 0.008
                break
            alvo = alvo.lerp(cab + (topo - cab) * 0.7, 0.25)
        OO.mostrar(gt["pai"], True)
        OO.virar_para(gt["pai"], p, cp, escala=min(1.0, (q - 119) / 3.0))


def teste_brilhos(ctx, cams):
    b = ctx["brilho"]
    _ir(ctx, 322)
    c = ctx["chapa"]["pai"].matrix_world
    cam = Vector(cams[322]["pos"])
    p = c @ Vector((-0.07, 0.05, 0.006))
    OO.OL.brilhar(b, p + (cam - p).normalized() * 0.01, 322, cam, dur=14, pico=1.3, giro=45)


CAM_B = {
    # T8 two in depth: from the room and the right, the closest Henri (to the right), the Édouard behind with the plate
    # (v1) revision on the left side of the room: the face of the Henri to ~57° (from behind his shoulder the skeptic did not read)
    8: {"pos": [(0.55, -0.25, 1.60), (0.62, -0.05, 1.56)], "olha": [(0.82, 1.94, 1.12), (0.82, 1.93, 1.10)],
        "lente": (24.0, 25.0)},
    # T9 average Édouard: from the room, from his left... (the side of the hammer), the height of the chest
    9: {"pos": [(-0.40, 0.70, 1.30), (-0.30, 0.82, 1.34)], "olha": [(0.18, 1.96, 1.02), (0.16, 1.96, 1.12)],
        "lente": (24.0, 26.0)},
    # T11 plate insert: from the top and the room, the 20°+ drop (rule 34); the hammer enters the right of the frame
    # (read A×B: on his left side the insert jumped the axis of the T9 and the hammer seemed to change hands) on the side
    # His right, the hammer's and the camera's from T9
    11: {"pos": [(0.04, 1.10, 1.34), (0.06, 1.13, 1.32)], "olha": [(0.31, 1.60, 0.98), (0.31, 1.60, 0.98)],
         "lente": (26.5, 27.0)},             # (v3 revision: with 30->33 mm the corners of the plate would go out the edges)
    # T13 two profile with the bottom window between them (the bottom table)
    13: {"pos": [(0.92, -0.35, 1.52), (0.88, -0.28, 1.50)], "olha": [(0.88, 2.35, 1.26), (0.86, 2.35, 1.26)],
         "lente": (24.0, 24.0)},
}


def teste_camera(cmv, quadros, at, ctx):
    pl = CP.Plano(cmv, quadros, limites=ctx["info"]["limites"])
    cams = [None] * N
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    _medidas_teste(ctx, quadros)
    CAM = dict(CAM_B)
    # T10 and T12 close Henri: in front of him, from the side where he looks (the plate), below the eyes
    for plano, qm in ((10, 130), (12, 226)):
        h = _cabeca(ctx, "opus_henri", qm)
        f = _frente(ctx, "opus_henri", qm)
        dirh = Vector((-f.y, f.x, 0)) * -1           # the right of it (the side of the plate)
        # (reviewer v1) T10 at eye height and aiming at the face (from the bottom of the nose covered one eye); T12 as it was
        dz, oz = (0.08, 0.0) if plano == 10 else (-0.02, -0.05)
        c = h + f * 0.80 + dirh * 0.16 + Vector((0, 0, dz))
        CAM[plano] = {"pos": [tuple(c + f * 0.05), tuple(c)], "olha": [tuple(h + Vector((0, 0, oz)))] * 2,
                      "lente": (33.0, 36.0)}
    # T14 close final: facing him, the standing plate in front of the chest, the face on top
    h = _cabeca(ctx, "opus_edouard", 336)
    f = _frente(ctx, "opus_edouard", 336)
    c = h + f * 1.20 + Vector((0, 0, -0.12))      # (v1) further revision: hands and sheet with clearance of edges
    CAM[14] = {"pos": [tuple(c + f * 0.10), tuple(c)], "olha": [tuple(h + Vector((0, 0, -0.30)))] * 2,
               "lente": (28.0, 30.0)}
    tam = {8: "medio", 9: "medio", 10: "close", 11: "close", 12: "close", 13: "medio", 14: "close"}
    quem = {8: ["opus_henri", "opus_edouard"], 9: ["opus_edouard"], 10: ["opus_henri"], 11: [], 12: ["opus_henri"],
            13: ["opus_edouard", "opus_henri"], 14: ["opus_edouard"]}
    for plano, (a, b, nome) in sorted(TOM.items(), key=lambda kv: kv[1][0]):
        c = CAM[plano]
        if quem[plano]:
            tipo = "dois" if len(quem[plano]) == 2 else "unico"
            pl.tomada(a, b, tipo, [at[n] for n in quem[plano]], tamanho=tam[plano], lente=c["lente"][0], nome=nome)
        CV.trilha(cams, a, b, c["pos"], c["olha"], lente=c["lente"][0], lente_fim=c["lente"][1], nome=nome)
    CV.balanco(cams, 0, N, graus=0.3, cm=1.0, semente=13)
    _tremor(cams, Q_GOLPE, Q_GOLPE + 8, cm=1.8, graus=1.6)
    _chicote(cams, 0, 6, [34.0, 24.0, 14.0, 7.0, 3.0, 1.0])       # descends from the top (continues the whip of scene 1)
    ctx["cams"] = cams
    teste_brilhos(ctx, cams)
    return pl, cams


def teste_medir(ctx, at):
    ed = ctx["p"]["opus_edouard"]
    for q in (Q_ASSENTA - 1, Q_ASSENTA, Q_SOLTA_CHAPA, Q_PEGA_CHAPA, Q_PEGA_CHAPA + 1):
        _ir(ctx, q)
        pe, pd = PGd.pinca_mundo(ed.arm, "E"), PGd.pinca_mundo(ed.arm, "D")
        m = ctx["chapa"]["pai"].matrix_world
        W = OO.CHAPA[0] / 2
        be, bd = m @ Vector((W, 0, 0)), m @ Vector((-W, 0, 0))
        print(f"[medir] q{q}: Edge clamps E {(pe - be).length * 100:.1f} cm, D {(pd - bd).length * 100:.1f} cm; "
              f"chapa a z = {m.translation.z:.3f} (assentada {CHAPA_C.z:.3f})")
    for q in (Q_PEGA_MARTELO - 1, Q_PEGA_MARTELO):
        _ir(ctx, q)
        pu = PGd.furo_punho(ed.arm, "D")
        cabo = _martelo_deitado() @ Vector((-0.075, 0, 0))
        print(f"[medir] q{q}: handle hole - handle {(pu - cabo).length * 100:.1f} cm")
    for q in (Q_GOLPE - 1, Q_GOLPE, Q_GOLPE + 1):
        _ir(ctx, q)
        fc = (PGd.osso_mundo(ed.arm, "RightHand") @ ctx["martelo_rel"]) @ ctx["martelo"]["face_local"]
        print(f"[medir] q{q}: face of the hammer to {(fc - ctx['golpe']).length * 100:.1f} cm from the point of the blow "
              f"(z {fc.z:.3f} x chapa {ctx['golpe'].z:.3f})")
    _ir(ctx, Q_TESTA)
    c, n = PQ.palma_mundo(ed.arm, "E")
    print(f"[medir] q{Q_TESTA}: palm left to {(c.z - CHAPA_C.z - 0.0045) * 100:.1f} cm of the face of the plate")
    vidros = [o for o in bpy.data.objects if o.name.startswith("chapa_vidro")]
    malhas = [ed.malha] + [o for o in bpy.data.objects if o.get("mao_nova") and "opus_edouard" in o.name]
    # (T11 v3 revision) frame by frame in the whole insert (each 3 of q176 skipped the blow), and the hammer also
    martelo_m = [o for o in _filhos(ctx["martelo"]["pivo"]) if o.type == "MESH"]
    for q in range(150, 179):
        _ir(ctx, q)
        n_m = sum(_pele_dentro(o, v)[0] for o in martelo_m for v in vidros)
        n_c = sum(_pele_dentro(o, bpy.data.objects[nm])[0] for o in martelo_m
                  for nm in ("bancada_tampo",) if nm in bpy.data.objects)
        if n_m or n_c:
            print(f"[medir] q{q}: hammer inside the plate {n_m} vertices, inside the top {n_c}")
    for q in list(range(150, 207)) + list(range(252, 360, 9)):
        _ir(ctx, q)
        n_, prof = 0, 0.0
        for mm in malhas:                         # (reviewer v2) the new hand is a separate object
            for v in vidros:
                a_, b_ = _pele_dentro(mm, v)
                n_, prof = n_ + a_, max(prof, b_)
        if n_:
            print(f"[medir] q{q}: skin inside the plate {n_} vertices ({prof:.1f} cm)")
    _ir(ctx, 330)
    m = ctx["chapa"]["pai"].matrix_world
    inc = math.degrees(math.acos(max(-1, min(1, (m.to_3x3() @ Vector((0, 0, 1))).z))))
    print(f"[medir] q330: sheet tilted by {inc:.0f}° (upright = 90°)")


def teste_heroi(ctx):
    # (judge v2) the plate comes out of the hero contour (the black frame of 6 px lia tablet); it is the thin trace of the scenario
    return _filhos(ctx["martelo"]["pivo"])


def teste_foco(q, ctx):
    obs = _filhos(ctx["chapa"]["pai"]) + _filhos(ctx["martelo"]["pivo"]) + _filhos(ctx["estrela"]["pai"])
    if 62 <= q < 114:
        obs += _filhos(ctx["p"]["opus_edouard"].arm)
    if 114 <= q < 144 or 206 <= q < 244:
        obs = _filhos(ctx["p"]["opus_henri"].arm) + _filhos(ctx["gota"]["pai"])
    if 144 <= q < 206:
        obs += [o for o in bpy.data.objects if o.name.startswith("calco")] + _filhos(ctx["p"]["opus_edouard"].arm)
        # (Judge T11 v3, E60) in the insert seen from above the whole top enters the focus: blurry, the light spot lost to
        # hard edge and fillet, and the brims floated sharply over a blurry top
        if "bancada_tampo" in bpy.data.objects:
            obs.append(bpy.data.objects["bancada_tampo"])
    if q >= 306:
        obs += _filhos(ctx["p"]["opus_edouard"].arm)
    return obs


# =======================References====External links==
ESPEC = {
    "opus_acidente": {"elenco": ["opus_edouard"], "objetos": acidente_objetos, "roteiro": acidente_roteiro,
                      "camera": acidente_camera, "por_quadro": acidente_por_quadro, "foco": acidente_foco,
                      "heroi": acidente_heroi, "medir": acidente_medir, "pre_medir": _medidas_acidente},
    "opus_teste": {"elenco": ["opus_edouard", "opus_henri"], "objetos": teste_objetos, "roteiro": teste_roteiro,
                   "camera": teste_camera, "por_quadro": teste_por_quadro, "foco": teste_foco, "heroi": teste_heroi,
                   "medir": teste_medir, "pre_medir": _medidas_teste},
}
E = ESPEC[GRUPO]


def texto_roteiro():
    linhas = [f'"O vidro que não estilhaça", cena "{GRUPO}" ({N} quadros a 24 q/s; refeito pelo Opus para comparar com o '
              f'Neon).']
    for nome, a, b, plano in G["tomadas"]:
        leg = [l_[2] for l_ in G.get("legendas", []) if a <= l_[0] < b]
        linhas.append(f"{nome} (quadros {a}-{b})" + (f' — legenda: "{" / ".join(leg)}"' if leg else ""))
    linhas.append("Regras: nada de pé escorregando, braço atravessando corpo ou cenário, mergulho de braço, cabeça "
                  "cortada, câmera pulando ou atravessando objeto, rosto congelado; objeto na mão segue a pinça; "
                  "a legenda (amarela, no terço de baixo, 74-84% da altura) não cobre rosto nem a ação.")
    return "\n".join(linhas)


def montar(cena):
    nome_cen, kw = G["cenario"]
    col, pers, cam, info = getattr(OC, nome_cen)(cena, PCT, **kw)
    ctx = {"cena": cena, "col": col, "pers": pers, "cam": cam, "info": info, "p": {}}
    for nome in E["elenco"]:
        ctx["p"][nome] = PG.Personagem(cena, pers, nome)
    for nome_p, pp in ctx["p"].items():          # (Judge v2) Lighter toon shadow: without the amendment in the middle of the face
        # (Only in the mesh of the body: in the new hands the ramp is the color of the skin, and they became white as gloves)
        for o in [pp.malha]:
            for sl in getattr(o, "material_slots", []):
                if sl.material and sl.material.node_tree:
                    for n_ in sl.material.node_tree.nodes:
                        if n_.type == "VALTORGB":
                            n_.color_ramp.elements[0].color = K.lin("#f3f4f9")
    CB.P.PCT = PCT
    CB.P.ESP_CENARIO = 3.0
    CB.P.MIN_COMPRIMENTO = 8.0
    CB.tinta(cena, pers, col)
    E["objetos"](ctx)
    _tinta_heroi(cena, E["heroi"](ctx))
    return ctx


def _tinta_heroi(cena, objs):
    """The main object shots the character's outline (6 px; judge's rule v3)."""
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


def _rumo_passo(ctx):
    d = Vector(ED_A2) - Vector(ED_A)
    return math.degrees(math.atan2(d.x, -d.y))


def preparar():
    cena = K.limpar()
    ctx = montar(cena)
    ctx["rumo_passo"] = _rumo_passo(ctx)
    os.makedirs(os.path.join(SAIDA, "revisao"), exist_ok=True)
    cmv = MV.Cena(N)
    at = E["roteiro"](cmv, ctx)
    if os.environ.get("SO_POSES"):                # debugging: the arm angles of each key
        for nome_a, a_ in at.items():
            for (qk, pk, *_r) in a_.chaves:
                j = pk.get("juntas", {})
                print(f"[pose] {nome_a} q{qk}: " + "  ".join(
                    f"{k}={[round(v) for v in j[k]]}" for k in ("braco.E", "antebraco.E", "mao.E", "braco.D",
                                                                "antebraco.D", "mao.D") if k in j))
        return
    quadros = cmv.preparar(conferir=False)
    if "pre_medir" in E:
        # (5nd) the looks that aim at measured objects (the feather, the balloon) only exist after the first step:
        # without the second, he looked at the reserve point (in the squat he looked back, in the T5 to the ground)
        ctx["cmv"], ctx["quadros"] = cmv, quadros
        E["pre_medir"](ctx, quadros)
        quadros = cmv.preparar(conferir=False)
    pl, cams = E["camera"](cmv, quadros, at, ctx)
    quadros = cmv.refinar(quadros, cams)
    ctx["quadros"] = quadros
    for a in pl.avisos:
        print("[camera]", a)
    _salvar("quadros.json", quadros)
    _salvar("camera.json", cams)
    _salvar("ctx.json", _ctx_json(ctx))
    E["medir"](ctx, at)
    if os.environ.get("SEM_REVISAO"):
        print(f"[opus] {GRUPO}: prepared without the conference (SEM_REVISAO)")
        return
    pq = (lambda q: E["por_quadro"](q, ctx, at))
    RA.revisar(cmv, quadros, cams, pl, SAIDA, roteiro=texto_roteiro(), por_quadro=pq)


def _ctx_json(ctx):
    out = {}
    for k in ("frasco_ini", "frasco_repouso", "gargalo_dir", "empurra", "cam3_pos"):
        if k in ctx:
            out[k] = list(ctx[k])
    if "pena_mat" in ctx:
        out["pena_mat"] = {str(q): [list(r) for r in m] for q, m in ctx["pena_mat"].items()}
    if "pousado" in ctx:
        out["pousado"] = [list(r) for r in ctx["pousado"]]
    return out


def _ctx_ler(ctx):
    d = json.load(open(os.path.join(SAIDA, "ctx.json")))
    for k in ("frasco_ini", "frasco_repouso", "gargalo_dir", "empurra", "cam3_pos"):
        if k in d:
            ctx[k] = Vector(d[k])
    if "pena_mat" in d:
        ctx["pena_mat"] = {int(q): Matrix(m) for q, m in d["pena_mat"].items()}
        ctx["pena_q"] = {q: m @ Vector((0, 0, 0)) for q, m in ctx["pena_mat"].items()}
    if "pousado" in d:
        ctx["pousado"] = Matrix(d["pousado"])


def render():
    cena = K.limpar()
    ctx = montar(cena)
    ctx["rumo_passo"] = _rumo_passo(ctx)
    cmv = MV.Cena(N)
    at = E["roteiro"](cmv, ctx)
    quadros = json.load(open(os.path.join(SAIDA, "quadros.json")))
    for nome, fr in quadros.items():
        for f in fr:
            f["rosto"] = {k: (tuple(v) if k == "olhar" else v) for k, v in f.get("rosto", {}).items()}
    ctx["cmv"], ctx["quadros"] = cmv, quadros
    cams = json.load(open(os.path.join(SAIDA, "camera.json")))
    ctx["cams"] = cams
    _ctx_ler(ctx)
    if "frasco_repouso" in ctx:
        ctx["frasco_q"] = {q: _frasco_centro(ctx, q) for q in range(N)}
    if GRUPO == "opus_acidente":
        # the precise landing of the Q_POUSA frame calculated before (the matrix of the landed balloon)
        if "pousado" not in ctx:
            _ir(ctx, Q_POUSA)
        acidente_brilhos(ctx, cams)
    if GRUPO == "opus_teste":
        teste_brilhos(ctx, cams)
    if "," in FAIXA:
        lista = [int(x) for x in FAIXA.split(",")]
    else:
        a, b = (int(x) for x in FAIXA.split(":"))
        lista = list(range(a, min(b, N)))
    cam = ctx["cam"]
    mascara = MODO == "mascara"
    if mascara:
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
        pequenos = ("frasco", "reagente", "caderno", "caneta", "linha_viva", "chapa", "calco", "martelo",
                    "vidraria", "estrela", "gota", "brilho")
        for o in cena.objects:
            if o.type in ("MESH", "CURVE", "FONT"):
                o.is_holdout = o in pers_objs or sem_luz_propria(o) or o.name.startswith(pequenos)
        os.makedirs(os.path.join(SAIDA, "luz"), exist_ok=True)
    visivel0 = {o.name: o.hide_render for o in cena.objects}
    # the landed balloon needs the matrix of the landing board, even rendering only pictures after it
    if GRUPO == "opus_acidente" and any(q > Q_POUSA for q in lista) and "pousado" not in ctx:
        cmv.aplicar(quadros, Q_POUSA)
        bpy.context.view_layer.update()
        E["por_quadro"](Q_POUSA, ctx, at)
    for q in lista:
        if mascara:
            for o in cena.objects:
                o.hide_render = visivel0.get(o.name, o.hide_render)
        cena.frame_set(q)
        cmv.aplicar(quadros, q)
        bpy.context.view_layer.update()
        E["por_quadro"](q, ctx, at)
        cc = cams[q]
        if os.environ.get("CAM_FIXA"):            # debugging: "x,y,z;x,y,z;lens" (position; sight; lens)
            a_, b_, c_ = os.environ["CAM_FIXA"].split(";")
            cc = {"pos": [float(v) for v in a_.split(",")], "olha": [float(v) for v in b_.split(",")],
                  "lente": float(c_)}
        CB.por_camera(cam, Vector(cc["pos"]), Vector(cc["olha"]), cc["lente"])
        if mascara:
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
        print(f"[opus] {GRUPO} frame {q}")


if MODO == "preparar":
    preparar()
else:
    render()

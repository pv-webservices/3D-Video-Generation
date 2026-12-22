"""API to manipulate Levi characters (and any base rig) by code in a plan.

    import character as PG
    j = PG. Character(scene, collection, "jacob") # base_anim/levi_jacob.blend, at cast height, with face
    j.put((0.0, 2.0), heading=0) # on the ground, looking at -Y (rumo in degrees)
    j.pose("point.D") # pose ready (solved to his body)
    j.pose("stopped", "point.D", t=0.4) #middle-term between two poses
    j.Rost(mouth="a", eyebrow="brava") # expression (whatever is not said back to neutral)
    j.olhar_para(other.dot("Head")) #neck + head + pupils turned to a point
    j.mao("D", closes=0.8) #hand (closes/opens/shots) over pose
    q = j.frame() # the current frame, ready for plan file
    j.aplicar_quadro(q) # and back

Each call writes numbers on the skeleton: what goes to render it is what pose_quadro.apply puts (without IK, without
The ready poses are in poses_prontas.py; the expressions in rosto.py (BOKE, SOBBERS, PALPEBRAS).
"""
import copy
import math
import os

import bpy
from mathutils import Quaternion, Vector

import cena_base as CB
import pose_quadro as PQ
import poses_prontas as PP

# height of each (m) and base file
ELENCO = {
    "jacob": ("base_anim/levi_jacob.blend", 1.72),
    "cliente": ("base_anim/levi_cliente.blend", 1.60),
    "lenhador": ("base_anim/levi_lenhador.blend", 2.05),
    "levi": ("base_anim/levi_levi.blend", 1.70),
    "magro": ("base_anim/levi_magro.blend", 1.85),
    "velho": ("base_anim/levi_velho.blend", 1.50),
    # 10 s style library (desenho_em_codigo/tests/) tests
    "picole_frank": ("base_anim/picole_frank.blend", 1.40),
    "picole_mae": ("base_anim/picole_mae.blend", 1.72),
    "micro_percy": ("base_anim/micro_percy.blend", 1.78),
    "micro_assistente": ("base_anim/micro_assistente.blend", 1.62),
    # short 30 s: Glass not shattering (desenho_em_codigo/glass/)
    "vidro_edouard": ("base_anim/vidro_edouard.blend", 1.82),
    "vidro_henri": ("base_anim/vidro_henri.blend", 1.58),
    # Opus x Neon (comparacao_opus_x_neon/glass/): same two, remade with Neon prompts
    "opus_edouard": ("base_anim/opus_edouard.blend", 1.82),
    "opus_henri": ("base_anim/opus_henri.blend", 1.58),
}
# (plugin) new characters without touching the code: blender/elenco.json = {"nome": ["base_anim/nome.blend", altura_m]}
_ELENCO_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "elenco.json")
if os.path.exists(_ELENCO_JSON):
    import json as _json
    ELENCO.update({k: tuple(v) for k, v in _json.load(open(_ELENCO_JSON)).items()})
# shade of the toon of new characters (the Levi's have theirs in cena_base): clear and cold, like almost stoned skin
# Reference
SOMBRA_NOVOS = "#eceef6"          # (Judge 04/12: with #cfd3ea the face read 3D painted, with lilac facets)


class Personagem:
    def __init__(self, cena, col, nome, altura=None, **kw):
        antes_das_maos = kw.pop("antes_das_maos", None)       # (v9) wheel before cutting of the old hand
        rig, alt = ELENCO.get(nome, (f"base_anim/{nome}.blend", None))
        if not nome.startswith("levi_") and nome not in ("jacob", "cliente", "lenhador", "levi", "magro", "velho"):
            kw.setdefault("sombra", SOMBRA_NOVOS)
        self.nome = nome
        self.ator = CB.Ator(cena, col, rig, nome, altura=altura or alt, **kw)
        self.arm, self.malha = self.ator.arm, self.ator.malha
        import mao_nova                               # (04/12) Remodeled hand: palm and clean phalanges, attached to bones
        rosto_nome = os.path.splitext(os.path.basename(rig))[0]
        # (v9) who moves the mesh by vertex index (the new woodcutter pants) wheel BEFORE: the cutting of the old hand
        # erases vertices and the indexes go
        if antes_das_maos:
            antes_das_maos(self)
        self.maos = mao_nova.instalar(self.arm, self.malha, rosto_nome, col,
                                      sombra=kw.get("sombra") or ("#d2d5ea" if rosto_nome.startswith("levi_") else
                                                                  SOMBRA_NOVOS))
        if kw.get("sombra") == SOMBRA_NOVOS or nome in ("picole_frank", "picole_mae", "micro_percy", "micro_assistente"):
            import textura_chapada
            textura_chapada.trocar(self.malha, nome)       # new cast: the stoned texture (rule E2), if any
            import os as _os
            if _os.environ.get("CONTRALUZ") == "1":
                textura_chapada.contraluz(self.malha)          # (test) peach strip on the lit edge (E4 rule)
        self._marcos = None
        self._cache = {}
        self.atual = {"juntas": {}, "maos": {}}
        self.expr = {}

    # ---- place
    def colocar(self, xy, rumo=0.0):
        self.ator.colocar(Vector((xy[0], xy[1], 0.0)), math.radians(rumo))
        self.ator.aterrar()

    @property
    def marcos(self):
        if self._marcos is None:
            self._marcos = PP.marcos(self.arm, self.malha)
        return self._marcos

    # ---- pose
    def resolvida(self, nome):
        if nome not in self._cache:
            loc, rot = self.arm.location.copy(), self.arm.rotation_quaternion.copy()
            self._cache[nome] = PP.resolver(self.arm, self.malha, nome, self.marcos)
            self.arm.location, self.arm.rotation_quaternion = loc, rot
        return copy.deepcopy(self._cache[nome])

    def pose(self, a, b=None, t=0.0):
        """Ready pose (name), written pose (dict) or middle-term between two (t from 0 to 1)."""
        pa = self.resolvida(a) if isinstance(a, str) else copy.deepcopy(a)
        if b is not None:
            pb = self.resolvida(b) if isinstance(b, str) else copy.deepcopy(b)
            pa = PP.misturar(pa, pb, t)
        self.atual = pa
        self.ator.aplicar(pa)
        if pa.get("rosto"):
            self.rosto(**pa["rosto"])
        self.ator.aterrar()
        return pa

    def mao(self, lado, fecha=None, abre=None, polegar=None):
        m = self.atual.setdefault("maos", {}).setdefault(lado, {})
        for k, v in (("fecha", fecha), ("abre", abre), ("polegar", polegar)):
            if v is not None:
                m[k] = v
        self.ator.aplicar(self.atual)

    # ---- face
    def rosto(self, olhar=(0.0, 0.0), piscar=0.0, boca=0, sobrancelha=0, palpebra=None):
        self.expr = {"olhar": tuple(olhar), "piscar": piscar, "boca": boca, "sobrancelha": sobrancelha,
                     "palpebra": palpebra}
        self.ator.rosto(self.expr)

    def olhar_para(self, alvo, cabeca=0.7):
        """Turn neck and head to `alvo` (world) to the limit and put the rest in the pupils."""
        cab = self.ator.ponto("Head", 0.08)
        d = (Vector(alvo) - cab)
        inv = self.arm.matrix_world.to_3x3().normalized().inverted()
        dl = inv @ d                                     # in the character space (front = -Y object location)
        frente = -dl.y if abs(dl.y) > 1e-6 else 1e-6
        giro = math.degrees(math.atan2(dl.x, frente))   # + = to his left
        incl = math.degrees(math.atan2(dl.z, math.hypot(dl.x, frente)))
        j = self.atual.setdefault("juntas", {})
        g_c = max(-45, min(45, giro * cabeca * 0.55))
        g_p = max(-45, min(45, giro * cabeca * 0.45))
        f = max(-30, min(30, -incl * cabeca))
        j["pescoco"] = [f * 0.4, 0.0, g_p]
        j["cabeca"] = [f * 0.6, 0.0, g_c]
        resto_g = giro - (g_c + g_p)
        resto_f = -incl - f
        self.ator.aplicar(self.atual)
        ex = dict(self.expr) if self.expr else {}
        ex["olhar"] = (max(-24, min(24, resto_g * 0.8)), max(-14, min(14, resto_f * 0.6)))   # + = left of it
        self.rosto(**{k: v for k, v in ex.items()})

    # ---- frame (for plan file)
    def quadro(self):
        q = PQ.ler_pose(self.arm)
        q["raiz"] = {"pos": list(self.arm.location), "rumo_quat": list(self.arm.rotation_quaternion)}
        q["rosto"] = {k: (list(v) if isinstance(v, tuple) else v) for k, v in self.expr.items()}
        return q

    def aplicar_quadro(self, q):
        if "raiz" in q:
            self.arm.location = Vector(q["raiz"]["pos"])
            if "rumo_quat" in q["raiz"]:
                self.arm.rotation_mode = "QUATERNION"
                self.arm.rotation_quaternion = Quaternion(q["raiz"]["rumo_quat"])
        self.atual = {"juntas": q.get("juntas", {}), "maos": q.get("maos", {})}
        self.ator.aplicar(self.atual)
        if q.get("rosto"):
            self.rosto(**{k: (tuple(v) if k == "olhar" else v) for k, v in q["rosto"].items()})

    def ponto(self, osso, acima=0.0):
        return self.ator.ponto(osso, acima)

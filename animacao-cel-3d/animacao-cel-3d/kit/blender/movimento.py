"""Bugless movement (animation base, simple way): acting by key poses + layers that enter and leave
soft, walk to an exact point, spin in place with little steps, look at someone, talk, and a final filter
(joint limits and maximum speed per joint) so that nothing jumps from one frame to the other.

    import movement of MV
    scene = MV.Cena(n=240)
    j = scene.actor(PG. Character(bcena, col, "jacob"), (0.0, 2.0), heading=0)
    j.key(0, "stopped")
    j.key(30, "point.D", dur=10) # comes in pose in the 30 frame (the shoulder; the hand arrives later)
    j.key(70, "stopped", dur=14)
    j.andar_ate(80, (1.2, 2.6)) # walks to the point (the number of steps comes out of his stride)
    j.virar(150, 90) #turns 90° in place with two steps
    j.look(20, another, up to =120) # Look at the other character (eye, head, chest)
    j.speak(40, 36) #mouth opening and closing by 36 frames
    frames = scene.prepare() #{nome: [quadro, ...]} ready to record and render

Rules (ANIMACAO.md, 24 q/s):
  - transition: hip and legs lead, spine +1 frame, shoulder +1, elbow +2, head +3, hand +4;
    arm and head pass 5% of the stitch and sit; legs and hips do not pass (foot does not slip);
    arm rising over 25° anticipates 10% down in 4 frames;
  - expression exchange in the middle of the transition and blink together (the blink hides the exchange);
  - layers (breathing, looking, speaking) enter and exit on ramp of 6 frames;
  - filter: no joint passes the anatomical limit nor walks more than VEL_MAX degrees in a frame (the excess is
    spread by the surrounding frames, forward and backward).
"""
import copy
import math
import random

import bpy
from mathutils import Quaternion, Vector

import acoes as A
import pose_quadro as PQ

FPS = 24
ATRASO = {"quadril": 0, "coxa": 0, "canela": 0, "pe": 0, "dedo_pe": 0, "coluna1": 0, "coluna2": 1, "peito": 1,
          "clavicula": 1, "braco": 1, "antebraco": 2, "pescoco": 2, "cabeca": 3, "mao": 4, "dedo": 4, "polegar": 4}
COM_MOLA = ("braco", "antebraco", "mao", "cabeca", "pescoco", "clavicula")
VEL_MAX = {"quadril": 6, "coluna1": 6, "coluna2": 6, "peito": 7, "pescoco": 10, "cabeca": 12, "clavicula": 6,
           "braco": 18, "antebraco": 22, "mao": 24, "coxa": 16, "canela": 22, "pe": 18, "dedo_pe": 10,
           "dedo": 26, "polegar": 26}
RAMPA = 6

# ---- 1.1 (rules 538-541, 546-548): chemical transition, exact spring monitoring and no jump pass. Connected by default;
# the example of the glass turns off the three to play the picture of 1.0 frame by frame (ANIM_NOVA=1 turns it on).
TRANSICAO = "quintica"     # "classic": smoothstep, with acceleration jumping at the beginning and end of each transition
ACOMPANHAMENTO = True      # exact spring on head, neck, collarbone, forearm and hand (mola_exata.py)
SEM_PULO = True            # chemical inertia where one jump of a frame is left (mola_exata.inertia)
# type of joint: (half-life in s, excess on a step). Shorter = goes closer; more excess = passes more.
# (541 rule) half-life of 25-35 ms: the 50 ms spring (3,9 Hz) was below the shaking of laughter (6 Hz, 4 frames) and
# added 3,9° in a ±3° shake
# (rule 548) longer forearm and hand (70 ms: they are based on 3-6 frames); laughter and nod are left out by _vibrated
ACOMPANHA = {"cabeca": (0.045, 0.10), "pescoco": (0.04, 0.06), "clavicula": (0.05, 0.05),
             "antebraco": (0.07, 0.12), "mao": (0.07, 0.15)}
ACOMPANHA_MAX = 5.0        # degrees: the accompaniment never goes beyond that (absurd gesture does not turn into whip)
SEM_PULO_QUADROS = 6       # in how many frames the jump is absorbed
SEM_PULO_ACEL = 9.0        # degrees/q2: same conference limit (pulo_junta). That's all: the "insulated spike above
                           # 4°/q2" took the beginning of every gesture and delayed the head (rule 546)
SEM_PULO_TRAVA = 2         # frames: the jump gives two accelerations in a row (+ and −); the second does not trigger another inertia
SEM_PULO_MAX = 12.0        # degrees: the deviation that inertia absorbs never goes beyond this
VIBRADO_JANELA = 4         # frames for each side: 2+ direction changes here = purposely vibrated motion
PERNAS = ("quadril", "coxa", "canela", "pe", "dedo_pe")


def _liso(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def _liso5(t):
    """Quantum (smootherstep): speed and zero acceleration at the tips. Smoothstep (_lyso) starts with acceleration
    6 and ends with -6: in a slow transition, a lock on the first and last table (rule 538)."""
    t = min(max(t, 0.0), 1.0)
    return t * t * t * (t * (6 * t - 15) + 10)


QUINTICA_MIN = 14          # Tables: below this the chemical is PIOR per table (rule 538)


def _curva(t, dur=None):
    """The transition curve. (rule 538) The 24 q/s the chemical only beats the smoothstep in transition of 14 frames or
    more: the frame bump drops 13% in 14, 29% in 20, 33% in 30. In 3-10 frames it concentrates the gesture in the
    medium and gives 17-43% MORE acceleration per frame (fingers closing in 3 frames have locked 11°/q2 against 8)."""
    if TRANSICAO == "quintica" and (dur is None or dur >= QUINTICA_MIN):
        return _liso5(t)
    return _liso(t)


def _mola(t, excesso=0.05):
    """0 -> 1 coming out slowly and coming in in a hurry, passes `excesso` from the point and settles (without shaking, without dropping
    of  supeton: the speed starts at zero)."""
    t = min(max(t, 0.0), 1.0)
    if t < 0.65:
        u = t / 0.65
        return (1 + excesso) * (u * u * (3 - 2 * u))
    u = (t - 0.65) / 0.35
    return 1 + excesso * (1 - _liso(u))


def _hash_fixo(txt):
    """hash() do Python muda a cada execução (PYTHONHASHSEED): a fala e a respiração saíam diferentes entre a
    Preparation and a new render. crc32 is the same always."""
    import zlib
    return zlib.crc32(str(txt).encode("utf-8"))


def _rampa(q, de, ate, r=RAMPA):
    """Weight of a layer: 0 before `de`, rises in r frames, descends in r frames to `ate`."""
    if q < de or (ate is not None and q > ate):
        return 0.0
    w = _curva((q - de) / r, r)
    if ate is not None:
        w = min(w, _curva((ate - q) / r, r))
    return w


def _tipo(nome):
    return PQ.tipo_de(nome)


def _soma(a, b, k=1.0):
    return [x + y * k for x, y in zip(a, b)]


class Atuacao:
    """What a character does in the plan, all in plan frames."""

    def __init__(self, cena, personagem, xy, rumo):
        self.cena, self.p = cena, personagem
        self.nome = personagem.nome
        self.xy0, self.rumo0 = tuple(xy), float(rumo)
        self.chaves = []          # (q, pose, dur, anticipate, spring, delay)
        self.camadas = []         # (from, until, fn) additive
        self.olhares = []         # (from, to, target)
        self.caminhadas = []      # {"q", "ponto", ...}
        self.giros = []           # (q, grades, tables)
        self.saltos = []          # (q, (dx, dy)): time ellipse in a cut (the root jumps in this table)
        self.falas = []           # (q, dur, seed)
        self.respira = True
        self.camadas.append((0, None, A.piscadas(cena.n, inicio=10 + _hash_fixo(self.nome) % 20, media=64,
                                                  semente=_hash_fixo(self.nome) % 11)))

    # ---- what the script writes
    def chave(self, q, pose, dur=12, antecipa=None, mola=True, atraso=True):
        """`atraso=False`: All transition joints go together (without shoulder overlap → elbow → hand).
        Use it on the hand that comes out of a close object by a fair path: with the shoulder in front and the elbow 2 frames
        behind, the forearm still stretched points down and the hand sinks in the middle of the way (the client raised the
        The hand of the coins and it would descend 5 cm back into the air before leaving the frame, plane 7 of p1)."""
        p = self.p.resolvida(pose) if isinstance(pose, str) else copy.deepcopy(pose)
        self.chaves.append((int(q), p, int(dur), antecipa, mola, atraso))
        self.chaves.sort(key=lambda c: c[0])
        return self

    def andar_ate(self, q, ponto, ritmo=12, tamanho_max=1.1, balanco=1.0, elipse=None):
        """`balanco`: how much arms swing (0,5 = little: long skirt, shawl, busy hands).
        `elipse=(q_corte, metros)`: Time ellipse in a plane cut. The walk is planned to `metros` before
        of the point and, in the table `q_corte` (the first of the next plane), the root jumps these meters forward:
        next plane starts near arrival (long walk in a vertical frame does not fit in any plane).
        The conference does not count the jump in this picture (it is cut)."""
        self.caminhadas.append({"q": int(q), "ponto": tuple(ponto), "ritmo": int(ritmo), "tam_max": tamanho_max,
                                "balanco": balanco, "elipse": elipse})
        return self

    def virar(self, q, graus, quadros=14):
        self.giros.append((int(q), float(graus), int(quadros)))
        return self

    def olhar(self, q, alvo, ate=None, cruza=8, peito=1.0, tronco=False):
        """`alvo`: point (x, y, z), other Actuation (look at her head) or function q -> point. `cruza`: how many
        frames the head shots to arrive (and the previous look to exit); 8 is quick turn, 14 is lift the head
        slow. `peito`: how much the chest accompanies the gyrus (0 = nothing: with hands high on a top, the chest spin
        I'd make my palms slip, rule 370). `tronco=True`: discount the slope of the trunk (column + chest) in the
        head — without it, with the trunk 25° the head for ~25° below the target and the pupil returns to the center as if
        had arrived (rule 368)."""
        self.olhares.append((int(q), None if ate is None else int(ate), alvo, int(cruza), float(peito), bool(tronco)))
        return self

    def falar(self, q, dur, semente=None):
        sem = semente if semente is not None else len(self.falas) + 3 + (_hash_fixo(self.nome) % 7)
        self.falas.append((int(q), int(dur), sem))
        self.camadas.append((int(q), int(q) + int(dur), falar(int(dur), sem)))
        return self

    def camada(self, q, fn, ate=None):
        self.camadas.append((int(q), None if ate is None else int(ate), fn))
        return self

    def sem_vida(self, de, ate, rampa=6):
        """Takes away breath and the layer of life (the body that changes weight, the arm that swings) from [to, to] with ramp
        `rampa` frames: with hands pressed on a top, they moved their arms and palms sliding 1,6-2,6 cm
        (s20, rule 370). The head remains alive (look, wave, face)."""
        self.sem_vida_trechos = getattr(self, "sem_vida_trechos", []) + [(int(de), int(ate), int(rampa))]
        return self

    def _peso_vida(self, q):
        w = 1.0
        for de, ate, r in getattr(self, "sem_vida_trechos", []):
            if de - r <= q <= ate + r:
                dentro = min(1.0, max(0.0, (q - (de - r)) / max(r, 1)), max(0.0, ((ate + r) - q) / max(r, 1)))
                w = min(w, 1.0 - _liso(dentro))
        return w

    def sem_piscar(self, de, ate):
        """Takes the automatic wink of [from, even): Closed eye at the peak of a gesture reads as face (the customer blinked
        in the 331 table of p1, with the trunk raised. The 0 layer is always the blinking layer (posted on __init__)."""
        d0, a0, fn = self.camadas[0]
        self.camadas[0] = (d0, a0, lambda qq, fn=fn, d0=d0: None if de <= qq + d0 < ate else fn(qq))
        return self

    # ---- base: key poses with superposition, anticipation and spring
    def base(self, q):
        if not self.chaves:
            return {"juntas": {}, "maos": {}, "rosto": {}}
        q0, p0 = self.chaves[0][0], self.chaves[0][1]
        juntas = {k: list(v) for k, v in PQ.expandir_maos(p0).items()}
        rosto = dict(p0.get("rosto", {}))
        contato = list(p0.get("contato", []))
        anterior = p0
        for (qk, pk, dur, antecipa, mola, com_atraso) in self.chaves[1:]:
            ja, jb = PQ.expandir_maos(anterior), PQ.expandir_maos(pk)
            ini = qk - dur
            for nome in set(ja) | set(jb):
                a = ja.get(nome, [0, 0, 0])
                b = jb.get(nome, [0, 0, 0])
                d = [y - x for x, y in zip(a, b)]
                if max(abs(x) for x in d) < 1e-6:
                    continue
                t = _tipo(nome)
                atraso = ATRASO.get(t, 2) if com_atraso else 0
                u = (q - ini - atraso) / max(dur, 1)
                if mola and t in COM_MOLA:
                    # (rule 548) the spring key continues with the 1.0 _mola (comes to 65% and passes 5%); the spring
                    # exact sum over, proportional to the rush. Trade the _Bule for a curve that only arrives left the
                    # dry stopping arm (the reviewer measured hand 0,75° -> 0,06° of the pass-point) and, arriving in 100%,
                    # He delayed the arm of the hammer 30° and put it inside the body
                    w = _mola(u)
                elif t in PERNAS:
                    # (rule 538) legs and hips are in smoothstep: the foot lock was tuned in; with the
                    # chemical, the foot support slipped 3 frames in the lift of the accident
                    w = _liso(u)
                else:
                    w = _curva(u, dur)
                sobe = (t == "braco") and (d[0] > 25 or d[1] > 25)
                desl = q - ini - atraso
                if TRANSICAO == "quintica":
                    # (rule 539) anticipation goes down and back BEFORE the gesture: a 6 bell frames ending, with
                    # zero speed, in the frame where the gesture begins (the turn rises in 3 The 1.0 I'd be back
                    # to zero in a single frame; a bell inside the gesture sank the arm in the middle of it (the Henri pointing
                    # in T13 dropped 3,4° more and returned drier)
                    if (antecipa if antecipa is not None else sobe) and -6 <= desl < 0:
                        w = -0.10 * math.sin(math.pi * (desl + 6) / 6) ** 2
                elif (antecipa if antecipa is not None else sobe) and -4 <= desl < 0:
                    w = -0.10 * _liso((desl + 4) / 4)
                if w == 0.0:
                    continue
                juntas[nome] = _soma(juntas.get(nome, [0, 0, 0]), d, w)
                lado_j = nome[-1] if nome[-2:] in (".E", ".D") else None
                if t == "braco" and max(abs(x) for x in d) > 20 and 0 < u < 1 and lado_j not in pk.get("contato", []):
                    # arch: the middle of the path passes through the outside of the body (without crossing the belly/hip)
                    arco = math.sin(math.pi * min(max(u, 0.0), 1.0))
                    juntas[nome] = _soma(juntas[nome], [8.0, 14.0, 0.0], arco)
            if q >= ini + dur * 0.5:
                if pk.get("rosto") is not None:
                    rosto = dict(pk.get("rosto", {}))
                elif "boca" in rosto or "olhar" in rosto:
                    # faceless pose: eyebrow continues (hard expression until change), mouth closes (open mouth
                    # standing out of speech seemed stuck: Jacob stayed 40 open-mouth frames) and the deviation of
                    # eye of the previous pose exits (the "think" left the eyes 26° to the side after releasing the
                    # chin: the next look added up and he looked out of the target)
                    rosto = {k: v for k, v in rosto.items() if k not in ("boca", "olhar")}
            if q >= ini + dur * 0.5:
                contato = list(pk.get("contato", []))
            anterior = pk
        return {"juntas": juntas, "maos": {}, "rosto": rosto, "contato": contato}

    def piscadas_de_troca(self):
        """It blinks when the expression changes (in the middle of each transition with different face)."""
        out = []
        ant = self.chaves[0][1].get("rosto", {}) if self.chaves else {}
        for (qk, pk, dur, *_) in self.chaves[1:]:
            r = pk.get("rosto", {})
            if r.get("sobrancelha", 0) != ant.get("sobrancelha", 0) or r.get("boca", 0) != ant.get("boca", 0):
                out.append(int(qk - dur * 0.5) - 1)
            ant = r
        return out

    # ---- automatic layers
    def aditivo(self, q):
        juntas, rosto, passo = {}, {}, None
        wv = self._peso_vida(q)                          # (rule 370) 0 in the `sem_vida` snippets
        if self.respira and wv > 0:
            t = q / FPS
            sem = (_hash_fixo(self.nome) % 100) / 17.0
            resp = math.sin(2 * math.pi * t / 3.6 + sem)
            der = math.sin(2 * math.pi * t / 7.3 + 1.3 * sem)
            for k, v in {"coluna1": [0.7 * resp, 0.5 * der, 0], "peito": [1.0 * resp, 0, 0],
                         "pescoco": [-0.5 * resp, 0, 0.6 * der], "braco.E": [0.7 * resp, 0, 0],
                         "braco.D": [0.7 * resp, 0, 0]}.items():
                juntas[k] = _soma(juntas.get(k, [0, 0, 0]), v, wv)
        if getattr(self, "vida", True) and wv > 0:
            # life layer (refine v2: "people standing as mannequin"): breathing rises the shoulder, trunk changes the
            # weight slowly (side, without moving the hip: foot does not slip), head never freezes and arm
            # slow sinos with a character-specific phase.
            t = q / FPS
            sem = (_hash_fixo(self.nome + "vida") % 100) / 13.0
            resp = math.sin(2 * math.pi * t / 3.6 + (_hash_fixo(self.nome) % 100) / 17.0)
            peso = math.sin(2 * math.pi * t / 4.7 + sem) + 0.35 * math.sin(2 * math.pi * t / 2.3 + 2 * sem)
            cab_x = math.sin(2 * math.pi * t / 3.1 + 1.3 * sem) + 0.5 * math.sin(2 * math.pi * t / 1.7 + sem)
            cab_z = math.sin(2 * math.pi * t / 4.1 + 2.1 * sem) + 0.4 * math.sin(2 * math.pi * t / 2.2 + 0.7 * sem)
            braco = math.sin(2 * math.pi * t / 5.3 + 0.9 * sem)
            for k, v in {"peito": [0.8 * resp, 0, 0], "clavicula.E": [0, 1.3 * resp, 0],
                         "clavicula.D": [0, 1.3 * resp, 0],
                         "coluna1": [0, 1.2 * peso, 0.5 * peso], "coluna2": [0, 0.8 * peso, 0],
                         "pescoco": [0, -0.9 * peso, 0], "cabeca": [0.9 * cab_x, 0, 1.4 * cab_z],
                         "braco.E": [0.9 * braco, 0.5 * braco, 0], "braco.D": [-0.8 * braco, 0.5 * braco, 0],
                         "antebraco.E": [1.2 * braco, 0, 0], "antebraco.D": [-1.0 * braco, 0, 0]}.items():
                juntas[k] = _soma(juntas.get(k, [0, 0, 0]), v, wv)
        for (de, ate, fn) in self.camadas:
            w = _rampa(q, de, ate)
            # (v9e, rule 335) the face is worth from `de` to `ate` inclusive: with the ramp (weight 0 at the tips) two expressions
            # chained to a faceless frame (the eyebrow returned to the drawing by 1 frame in s20)
            no_trecho = q >= de and (ate is None or q <= ate)
            if w <= 0 and not no_trecho:
                continue
            r = fn(q - de) or {}
            if w > 0:
                for k, v in r.get("juntas", {}).items():
                    juntas[k] = _soma(juntas.get(k, [0, 0, 0]), v, w)
            if no_trecho:
                rosto.update(r.get("rosto", {}))
        return {"juntas": juntas, "rosto": rosto, "passo": passo}


class Cena:
    """Add the characters and prepare the frame-by-frame plan, in the past:
    1) poses + walking with the foot lock (the root walks) and spins; 2) looks (depends on where each is);
    3) limit filter and speed; 4) applies, checks by camera (if any) and refine collision."""

    def __init__(self, n, fps=FPS):
        self.n, self.fps = n, fps
        self.atores = []

    def ator(self, personagem, xy, rumo=0.0):
        a = Atuacao(self, personagem, xy, rumo)
        self.atores.append(a)
        personagem.colocar(xy, rumo)
        return a

    # ---- Walk: how many steps and how big to get to the point
    def _passada(self, a, ritmo):
        """Measure (once per character) how much the root walks in n steps of size 1, with the foot lock."""
        chave = (a.nome, ritmo)
        if not hasattr(self, "_cache_passada"):
            self._cache_passada = {}
        if chave in self._cache_passada:
            return self._cache_passada[chave]
        ator = a.p.ator
        loc0, rot0 = ator.arm.location.copy(), ator.arm.rotation_quaternion.copy()
        medidas = {}
        for n_passos in (2, 4, 6):
            acao = A.passos(n_passos, quadros_por_passo=ritmo, tamanho=1.0)
            ator.arm.location, ator.arm.rotation_quaternion = loc0.copy(), rot0.copy()
            ator.plantado = None
            base = a.base(0)
            ini = ator.arm.location.copy()
            for q in range(acao.total):
                r = acao(q) or {}
                j = {k: list(v) for k, v in base["juntas"].items()}
                for k, v in r.get("juntas", {}).items():
                    j[k] = _soma(j.get(k, [0, 0, 0]), v)
                ator.aplicar({"juntas": j, "maos": base.get("maos", {})})
                ator.travar_pe(r.get("passo"))
            medidas[n_passos] = (ator.arm.location - ini).length
        ator.arm.location, ator.arm.rotation_quaternion = loc0, rot0
        ator.plantado = None
        self._cache_passada[chave] = medidas
        return medidas

    def _plano_caminhada(self, a, cam, xy_ini):
        dist = (Vector(cam["ponto"]) - Vector(xy_ini)).length
        med = self._passada(a, cam["ritmo"])
        # distance per step after the first (the first is smaller): straight by measured points
        por_passo = (med[6] - med[2]) / 4.0
        fixo = med[2] - 2 * por_passo
        melhor = None
        for n_passos in range(1, 14):
            d1 = fixo + n_passos * por_passo
            if d1 <= 1e-3:
                continue
            tam = dist / d1
            if 0.55 <= tam <= cam["tam_max"]:
                custo = abs(tam - 0.95)
                if melhor is None or custo < melhor[0]:
                    melhor = (custo, n_passos, tam)
        if melhor is None:
            n_passos = max(1, round((dist - fixo) / por_passo))
            tam = dist / max(fixo + n_passos * por_passo, 1e-3)
        else:
            _, n_passos, tam = melhor
        acao = A.passos(n_passos, quadros_por_passo=cam["ritmo"], tamanho=tam, balanco=cam.get("balanco", 1.0))
        acao.folga = self._folga_braco(a, acao)
        return acao, n_passos, tam, dist

    def _folga_braco(self, a, acao):
        """When you open each arm during the walk so that the balance does not enter the body (leave, belly):
        tests 8 phases of the cycle with the base pose and opens 4° around until exit."""
        import poses_prontas as PP
        conf = PP._conferencia(a.p.ator.arm, a.p.malha)
        ator = a.p.ator
        loc, rot = ator.arm.location.copy(), ator.arm.rotation_quaternion.copy()
        base = a.base(0)
        folga = {"E": 0.0, "D": 0.0}
        fases = [acao.total * k // 9 for k in range(1, 9)]
        for _ in range(10):
            ruins = set()
            for q in fases:
                r = acao(q) or {}
                j = {k: list(v) for k, v in base["juntas"].items()}
                for k, v in r.get("juntas", {}).items():
                    j[k] = _soma(j.get(k, [0, 0, 0]), v)
                for lado in ("E", "D"):
                    b = j.get(f"braco.{lado}", [0, 0, 0])
                    j[f"braco.{lado}"] = [b[0], b[1] + folga[lado], b[2]]
                ator.aplicar({"juntas": j})
                ruins |= PP.proprio_visivel(ator.arm, a.p.malha, j, 0.025)
            if not ruins:
                break
            for lado in ruins:
                folga[lado] = min(10.0, folga[lado] + 4.0)        # 10° maximum: more than that turns hard arm in A
            if all(folga[l] >= 10.0 for l in ruins):
                break
        ator.arm.location, ator.arm.rotation_quaternion = loc, rot
        if any(folga.values()):
            print(f"[movimento] {a.nome}: arms open {folga} during walking (the swing does not enter the body)")
        return folga

    # ---- past
    def preparar(self, camera=None, conferir=True, refinar=True, avisar=print):
        import refinador
        n = self.n
        frames = {a.nome: [] for a in self.atores}
        planos = {}
        # 1) body + walking + spinning (root comes out of the foot lock)
        for a in self.atores:
            ator = a.p.ator
            ator.plantado = None
            rumo = math.radians(a.rumo0)
            a.p.colocar(a.xy0, a.rumo0)
            eventos = []
            xy = Vector(a.xy0)
            a.saltos = []
            for cam in sorted(a.caminhadas, key=lambda c: c["q"]):
                direcao = Vector(cam["ponto"]) - xy
                cam_p = cam
                if cam.get("elipse") and direcao.length > 1e-4:
                    q_corte, metros = cam["elipse"]
                    u = direcao.normalized()
                    cam_p = dict(cam, ponto=tuple(Vector(cam["ponto"]) - u * metros))
                    a.saltos.append((int(q_corte), (u.x * metros, u.y * metros)))
                acao, n_passos, tam, dist = self._plano_caminhada(a, cam_p, xy)
                # direction (giro in Z) that puts the front of the character (-Y local) towards the walk
                rumo_alvo = math.atan2(direcao.x, -direcao.y) if direcao.length > 1e-4 else None
                eventos.append(("anda", cam["q"], acao, rumo_alvo, cam))
                avisar(f"[movimento] {a.nome}: anda {dist:.2f} m em {n_passos} passos de {tam:.2f} "
                       f"(quadros {cam['q']}-{cam['q'] + acao.total})" +
                       (f", elipse de {cam['elipse'][1]:.2f} m no corte do q{cam['elipse'][0]}" if cam_p is not cam
                        else ""))
                xy = Vector(cam["ponto"])
            saltos = dict(a.saltos)
            fins = [(ev[1], ev[1] + ev[2].total) for ev in eventos if ev[0] == "anda"]
            for (qg, graus, quadros) in a.giros:
                for (i0, i1) in fins:
                    if i0 <= qg < i1:
                        avisar(f"[movimento] {a.nome}: giro no quadro {qg} caía no meio da caminhada -> vai para {i1}")
                        qg = i1
                eventos.append(("gira", qg, graus, quadros))
            yaw = rumo
            yaw_alvo = rumo
            yaw_ini_giro = None
            pisc = set(a.piscadas_de_troca())
            planos[a.nome] = eventos
            for q in range(n):
                p = a.base(q)
                ad = a.aditivo(q)
                j = {k: list(v) for k, v in p["juntas"].items()}
                for k, v in ad["juntas"].items():
                    j[k] = _soma(j.get(k, [0, 0, 0]), v)
                passo = None
                # walks
                for ev in eventos:
                    if ev[0] == "anda":
                        _, qa, acao, rumo_alvo, cam = ev
                        if qa <= q < qa + acao.total:
                            r = acao(q - qa) or {}
                            for k, v in r.get("juntas", {}).items():
                                j[k] = _soma(j.get(k, [0, 0, 0]), v)
                            passo = r.get("passo")
                            ativo = min(_liso((q - qa) / 6), _liso((qa + acao.total - q) / 6))
                            for lado, fo in getattr(acao, "folga", {}).items():
                                if fo:
                                    j[f"braco.{lado}"] = _soma(j.get(f"braco.{lado}", [0, 0, 0]), [0, fo, 0], ativo)
                            if rumo_alvo is not None:
                                # turns to the path of walking in the first 2 steps (max. 7° per frame)
                                yaw_alvo = rumo_alvo
                    elif ev[0] == "gira":
                        _, qg, graus, quadros = ev
                        acao = A.passos(2, quadros_por_passo=max(6, quadros // 2), tamanho=0.10)
                        # the window covers the whole steps (were frames+8 = 24 And the little steps 28: at the end of
                        # window the joints and root height zeroed at once, two locks) and the joints exit
                        # ramp in the last 6 frames
                        fim = qg + max(quadros + 8, acao.total)
                        if qg <= q < fim:
                            u = _liso((q - qg) / quadros)
                            if yaw_ini_giro is None or q == qg:
                                yaw_ini_giro = yaw if q == qg else yaw_ini_giro
                            yaw_alvo = yaw_ini_giro + math.radians(graus) * u
                            r = acao(q - qg) or {}
                            ativo = _liso((fim - q) / 6)
                            for k, v in r.get("juntas", {}).items():
                                j[k] = _soma(j.get(k, [0, 0, 0]), v, ativo)
                            passo = r.get("passo") or passo
                dif = (yaw_alvo - yaw + math.pi) % (2 * math.pi) - math.pi
                yaw += max(-math.radians(7), min(math.radians(7), dif))
                rosto = dict(p.get("rosto", {}))
                rosto.update(ad.get("rosto", {}))
                if any(0 <= q - b < 4 for b in pisc):
                    rosto["piscar"] = (0.6, 1.0, 1.0, 0.4)[min(3, min(q - b for b in pisc if 0 <= q - b < 4))]
                ator.arm.rotation_mode = "QUATERNION"
                ator.arm.rotation_quaternion = Quaternion((0, 0, 1), yaw)
                if q in saltos:                              # ellipse: the root jumps in the cut and the foot replants there
                    ator.arm.location.x += saltos[q][0]
                    ator.arm.location.y += saltos[q][1]
                    ator.plantado = None
                ator.aplicar({"juntas": j, "maos": p.get("maos", {})})
                ator.travar_pe(passo)
                ator.aterrar()
                frames[a.nome].append({"q": q, "juntas": j, "maos": p.get("maos", {}), "rosto": rosto,
                                       "raiz": list(ator.arm.location), "rumo": list(ator.arm.rotation_quaternion),
                                       "passo": passo, "contato": p.get("contato", [])})
        # 1b) (off) smoothing the root of the walk took the stop of a frame in each contact, but made the foot of
        # Slip support 2-4 cm — sliding foot is worse. It stays for when the step curve is redone.
        for a in (self.atores if getattr(self, "alisar_raiz", False) else []):
            fr = frames[a.nome]
            andando = [f.get("passo") is not None for f in fr]
            if not any(andando):
                continue
            import numpy as np
            xy = np.array([f["raiz"][:2] for f in fr], float)
            r = 4
            k = np.exp(-0.5 * (np.arange(-r, r + 1) / 1.2) ** 2)
            k /= k.sum()
            pad = np.pad(xy, ((r, r), (0, 0)), mode="edge")
            lis = np.stack([np.convolve(pad[:, i], k, mode="valid") for i in range(2)], 1)
            for i, f in enumerate(fr):
                if andando[i]:
                    f["raiz"] = [float(lis[i, 0]), float(lis[i, 1]), f["raiz"][2]]
        # 2) looks (where each is in each frame)
        for a in self.atores:
            if not a.olhares:
                continue
            # the look is added to the pose: an endless look and the following were added (Jacob looked at the canvas and the front and the front)
            # look without `ate` ends when the next one starts, crossing in 8 frames.
            padrao = (None, None, None, 8, 1.0, False)
            ordem = sorted((tuple(o) + padrao[len(o):] for o in a.olhares), key=lambda o: o[0])
            olhares = []
            for i, (de, ate, alvo, cr, peito, tronco) in enumerate(ordem):
                sai = 8
                if ate is None and i + 1 < len(ordem):
                    sai = ordem[i + 1][3]                         # It comes out at the pace where the next one enters
                    ate = ordem[i + 1][0] + sai
                olhares.append((de, ate, alvo, cr, sai, peito, tronco))

            def rampa2(q, de, ate, r_in, r_out):
                if q < de or (ate is not None and q > ate):
                    return 0.0
                w = _liso((q - de) / max(r_in, 1))
                if ate is not None:
                    w = min(w, _liso((ate - q) / max(r_out, 1)))
                return w
            for q in range(n):
                f = frames[a.nome][q]
                for (de, ate, alvo, cr, sai, peito, tronco) in olhares:
                    w = rampa2(q, de, ate, cr, sai)
                    w_olho = rampa2(q + 2, de, ate, max(4, cr // 2), max(4, sai // 2))   # The eye goes ahead
                    w_peito = rampa2(q - 4, de, ate, cr + 2, sai + 2) * peito          # The chest comes later
                    if max(w, w_olho, w_peito) <= 0:
                        continue
                    ponto = self._ponto_alvo(alvo, q, frames)
                    if ponto is None:
                        continue
                    self._olhar_quadro(a, f, ponto, w, w_olho, w_peito, tronco=tronco)
        # 3) filter: limits and maximum speed per joint; the pass without jumping; and only then the accompaniment (the spring
        # On top of a jump the jump as bell: in the accident the head added 10° after q159)
        for a in self.atores:
            self._filtrar(frames[a.nome])
            if SEM_PULO:
                self._sem_pulo(a, frames[a.nome])
            if ACOMPANHAMENTO:
                self._acompanhamento(a, frames[a.nome])
                self._filtrar(frames[a.nome])
            self._suavizar_rosto(frames[a.nome])
        if conferir:
            frames = self.refinar(frames, None, refinar=refinar, avisar=avisar)
        return frames

    def refinar(self, frames, cams, refinar=True, avisar=print):
        """4) applies, checks for the plan's Camera (which does not appear does not count) and refines what appears:
        collision between them and with the body itself. The correction of a frame is valid for neighbors (without jumping), passes
        again by filter and a final conference goes for review (self. Rapporteur)."""
        import refinador
        n = self.n

        def camera(q):
            if not cams or not cams[q]:
                return None
            return Vector(cams[q]["pos"])
        conferir = True
        relat = []
        deltas = []                                  # (actor, q, junta, delta) of the refiner corrections
        for q in range(n):
            self._por_quadro(frames, q)
            if not conferir:
                continue
            antes = {a.nome: {k: list(v) for k, v in frames[a.nome][q]["juntas"].items()} for a in self.atores}
            cam_loc = camera(q)
            itens_total = []
            for a in self.atores:
                outros = [b.p.malha for b in self.atores if b is not a]
                rel = a.p.ator.conf.quadro(outros=outros, camera=cam_loc, passo=4, tolerar={"Head": 0.06},
                                           pose={"juntas": frames[a.nome][q]["juntas"]})
                cont = set(frames[a.nome][q].get("contato", []))
                # arm with hand on something (swift, chin, object): the refiner does not touch it
                itens = [i for i in rel["itens"] if i["tipo"] != "contato" and not
                         (i.get("osso", "")[:4] in ("Left", "Righ") and ("E" if i["osso"].startswith("Left") else "D") in cont
                          and any(k in i.get("osso", "") for k in ("Arm", "Hand")))]
                rel = dict(rel, itens=itens)
                if itens and refinar:
                    ch = {"juntas": frames[a.nome][q]["juntas"], "maos": frames[a.nome][q]["maos"]}
                    F = Vector((0, -1, 0))
                    L = Vector((0, 0, 1)).cross(F)
                    feitos = refinador.corrigir(rel["itens"], ch, a.p.ator, F, L, fixo=False)
                    # arm that entered someone: the refiner asks for his hand at an outside point; it solves at angles
                    for lado, al in (ch.pop("alcance", None) or {}).items():
                        if al.get("ponto") is None:
                            continue
                        alvo = Vector(al["ponto"]) + Vector(al.get("desvio", (0, 0, 0)))
                        angs, _ = PQ.alcancar(a.p.ator.arm, lado, alvo, pose=ch, iteracoes=300,
                                              evitar=[b.p.ator.bvh() for b in self.atores if b is not a],
                                              raio=al.get("raio", 0.075))
                        ch["juntas"].update(angs)
                    if feitos:
                        frames[a.nome][q]["refino"] = ch.get("refino", [])
                        loc = a.p.ator.arm.location.copy()
                        a.p.ator.aplicar(ch)
                        a.p.ator.arm.location = loc
                        bpy.context.view_layer.update()
                        rel = a.p.ator.conf.quadro(outros=outros, camera=cam_loc, passo=4, tolerar={"Head": 0.06})
                itens_total += [dict(i, ator=a.nome) for i in rel["itens"] if i["tipo"] != "contato"]
            relat.append({"q": q, "itens": itens_total})
            for a in self.atores:
                j = frames[a.nome][q]["juntas"]
                for k, v in j.items():
                    v0 = antes[a.nome].get(k, [0, 0, 0])
                    d = [x - y for x, y in zip(v, v0)]
                    if max(abs(x) for x in d) > 0.5:
                        deltas.append((a.nome, q, k, d))
        if deltas:
            # correction of a frame is valid for neighbors (rampa of 8 frames): without jumping from a single frame
            aplicado = {}
            for (nome, q, k, d) in deltas:
                for dq in range(-8, 9):
                    qq = q + dq
                    if not (0 <= qq < n):
                        continue
                    w = 1 - abs(dq) / 9
                    if TRANSICAO == "quintica":
                        # (rule 540) smooth bell in place of triangle: the triangle has nozzle in the corrected frame and
                        # on both ends (three locks per correction). Smoothstep: in 9 frames it is smoother
                        # by table that the chemical (rule 538)
                        w = _liso(w)
                    d = [max(-8.0, min(8.0, x)) for x in d]          # small collision correction (without flying arm)
                    chave = (nome, qq, k)
                    cur = aplicado.get(chave, [0, 0, 0])
                    novo = [c if abs(c) >= abs(x * w) else x * w for c, x in zip(cur, d)]
                    aplicado[chave] = novo
            diretos = {(x[0], x[1], x[2]): x[3] for x in deltas}
            for (nome, qq, k), d in aplicado.items():
                v = frames[nome][qq]["juntas"].get(k, [0, 0, 0])
                ja = diretos.get((nome, qq, k))
                base = [a - b for a, b in zip(v, ja)] if ja else v
                frames[nome][qq]["juntas"][k] = [a + b for a, b in zip(base, d)]
            for a in self.atores:
                self._filtrar(frames[a.nome])
                if SEM_PULO:
                    self._sem_pulo(a, frames[a.nome])
            avisar(f"[movimento] {len(deltas)} correções do refinador espalhadas nos quadros vizinhos")
            # Final conference (which goes for review)
            relat = []
            for q in range(n):
                self._por_quadro(frames, q)
                itens_total = []
                for a in self.atores:
                    outros = [b.p.malha for b in self.atores if b is not a]
                    rel = a.p.ator.conf.quadro(outros=outros, camera=camera(q), passo=4, tolerar={"Head": 0.06})
                    itens_total += [dict(i, ator=a.nome) for i in rel["itens"] if i["tipo"] != "contato"]
                relat.append({"q": q, "itens": itens_total})
        self.relatorio = relat
        return frames

    def _ponto_alvo(self, alvo, q, frames):
        if isinstance(alvo, Atuacao):
            self._por_quadro(frames, q, so=[alvo])
            return alvo.p.ator.ponto("Head", 0.10)
        if callable(alvo):
            return Vector(alvo(q))
        return Vector(alvo)

    def _olhar_quadro(self, a, f, ponto, w, w_olho=None, w_peito=None, tronco=False):
        """Turn neck, head and a little chest to the point; the rest goes to the pupils. `tronco`: the tilt
        asked the head to take the trunk (column1 + column2 + chest), which already shots the head down."""
        ator = a.p.ator
        self._por_quadro({a.nome: [f]}, 0, so=[a], lista=True)
        cab = ator.ponto("Head", 0.08)
        d = Vector(ponto) - cab
        inv = Quaternion(f["rumo"]).to_matrix().inverted()
        dl = inv @ d
        frente = -dl.y if abs(dl.y) > 1e-6 else 1e-6
        giro = math.degrees(math.atan2(dl.x, frente))
        incl = math.degrees(math.atan2(dl.z, math.hypot(dl.x, frente)))
        giro = max(-100.0, min(100.0, giro))
        j = f["juntas"]
        incl_cab = incl
        if tronco:                                       # (rule 368) the head is on top of a tilted trunk
            incl_cab = incl + sum(j.get(c, [0, 0, 0])[0] for c in ("coluna1", "coluna2", "peito"))
        partes = {"peito": (0.15, 0.0), "pescoco": (0.35, 0.4), "cabeca": (0.45, 0.6)}
        w_olho = w if w_olho is None else w_olho
        w_peito = w if w_peito is None else w_peito
        usado = 0.0
        for nome, (kg, kf) in partes.items():
            ww = w_peito if nome == "peito" else w
            v = j.get(nome, [0, 0, 0])
            lim = PQ.LIMITES[PQ.tipo_de(nome)]
            g = max(lim[2][0], min(lim[2][1], v[2] + giro * kg * ww)) - v[2]
            fl = max(lim[0][0], min(lim[0][1], v[0] - incl_cab * kf * ww)) - v[0]
            j[nome] = [v[0] + fl, v[1], v[2] + g]
            usado += g
        resto = giro * w_olho - usado
        r = f.setdefault("rosto", {})
        ox, oy = r.get("olhar", (0, 0)) if isinstance(r.get("olhar"), (list, tuple)) else (0, 0)
        # olhar_x positive = pupil to the left of the character (measured); olhar_y positive = down
        r["olhar"] = (max(-24, min(24, ox + resto * 0.8)), max(-14, min(14, oy - incl * 0.3 * w)))

    # ---- 1.1: where spring and leapless pass can move
    def _mascara_mola(self, a, fr, rampa=5, cabeca_livre=False):
        """Weight 0..1 per frame for "E" (left arm), "D" (right arm) and "half" (head and neck).
        Zero (with `rampa` ramp frames) where the gesture has to be exact: in the key transitions with spring=False
        (contact, haste) and 8 frames after them; in the arm that is in contact (`contato`); in the arm in `sem_vida`
        (hands pressed on a top). There the hand is at a measured point: to pass from the point is to enter the object.
        `cabeca_livre`: the spring window=False does not lock its head (the leapless pass: the head never touches anything, and the
        jump from the q159 of the accident was the changing target look inside a pick window)."""
        n = len(fr)
        zero = {k: [False] * n for k in ("E", "D", "meio")}
        for (qk, pk, dur, antecipa, mola, com_atraso) in a.chaves[1:]:
            if not mola:
                for q in range(max(0, qk - dur - 4), min(n, qk + 8)):
                    for k in (("E", "D") if cabeca_livre else zero):
                        zero[k][q] = True
        for q in range(n):
            if a._peso_vida(q) < 0.999:
                zero["E"][q] = zero["D"][q] = True
            for lado in fr[q].get("contato") or []:
                if lado in zero:
                    zero[lado][q] = True
        peso = {}
        for k, z in zero.items():
            dist = [rampa] * n
            ult = None
            for q in range(n):
                if z[q]:
                    ult = q
                if ult is not None:
                    dist[q] = min(dist[q], q - ult)
            ult = None
            for q in range(n - 1, -1, -1):
                if z[q]:
                    ult = q
                if ult is not None:
                    dist[q] = min(dist[q], ult - q)
            peso[k] = [_liso5(min(d, rampa) / rampa) for d in dist]
        return peso

    @staticmethod
    def _vibrado(s, janela=None, ampl=0.3):
        """0..1 weight per frame: 0 where the series changes direction 2+ times in ±`janela` frames (shaking laugh,
        The spring and the leapless pass do not move: the shaking of the laughter of the T11 (4)
        frames per round trip) became a blur of 8° when spring and inertia treated each peak as a jump."""
        janela = janela or VIBRADO_JANELA
        n = len(s)
        v = [0.0] + [s[i] - s[i - 1] for i in range(1, n)]
        troca = [0] * n
        for i in range(2, n):
            # the two speeds with force: the jump (down, up 11°, to) has only one change; the laughter goes and goes back
            # ±3° for each 2 frames (with max()), the jump of q159 of the accident counted two exchanges and was without pass)
            if v[i] * v[i - 1] < 0 and min(abs(v[i]), abs(v[i - 1])) > ampl:
                troca[i] = 1
        zero = []
        for q in range(n):
            a, b = max(0, q - janela), min(n, q + janela + 1)
            zero.append(sum(troca[a:b]) >= 2)
        peso = [1.0] * n
        r = 3
        for q in range(n):
            if zero[q]:
                for k in range(max(0, q - r), min(n, q + r + 1)):
                    peso[k] = min(peso[k], _liso(abs(k - q) / r))
        return peso

    def _acompanhamento(self, a, fr):
        """(rule 541) Physical drag and pass-and-seat: each axis of the joints of ACOMPANY follows the curve itself with
        the exact spring; only the rest (zero at constant speed) is added
        Nothing. Out of contact (mask) and out of vibration of purpose (_vibrated). Wheel AFTER the pass
        without jumping: on top of a jump, the spring rings the jump like a bell."""
        import mola_exata as ME
        n = len(fr)
        if n < 3:
            return
        mascara = self._mascara_mola(a, fr)
        nomes = sorted(set().union(*[set(f["juntas"]) for f in fr]))
        maior = 0.0
        for nome in nomes:
            t = _tipo(nome)
            if t not in ACOMPANHA:
                continue
            meia, exc = ACOMPANHA[t]
            lado = nome[-1] if nome[-2:] in (".E", ".D") else None
            w = mascara[lado or "meio"]
            serie = [list(f["juntas"].get(nome, [0, 0, 0])) for f in fr]
            for e in range(3):
                s = [v[e] for v in serie]
                vib = self._vibrado(s)
                resto = ME.acompanhamento(s, self.fps, meia, exc)
                for i in range(n):
                    r = max(-ACOMPANHA_MAX, min(ACOMPANHA_MAX, resto[i])) * w[i] * vib[i]
                    if abs(r) > 1e-3:
                        fr[i]["juntas"].setdefault(nome, [0.0, 0.0, 0.0])[e] += r
                        maior = max(maior, abs(r))
        a.acompanhamento_max = round(maior, 2)

    def _sem_pulo(self, a, fr):
        """(rule 541) Where the series of a joint jumps one frame only (acceleration of the own series above the
        limit of the conference, out of vibrated motion), the joint continues at the pace that came and the deviation (until
        SEM_PULO_MAX) disappears in SEM_PULO_QUADROS frames with the kinetic inertia, without going beyond the point
        Next of the same jump (SEM_PULO_TRAVA) does not fire another. Detection looks at the original series, never output: looking at the
        exit, each frame fired again, the old speed followed forever and the head of the accident reached
        -1.500° at the end of the scene (rule 541). Legs and hips are left out (the lock of the foot is in charge); arm in contact and
        spring transitions=False also (mask), and ellipse frame (`saltos`)."""
        import mola_exata as ME
        n = len(fr)
        if n < 4:
            return
        mascara = self._mascara_mola(a, fr, cabeca_livre=True)
        saltos = {qs for qs, _ in getattr(a, "saltos", [])}
        nomes = sorted(set().union(*[set(f["juntas"]) for f in fr]))
        feitos = []
        for nome in nomes:
            t = _tipo(nome)
            if t in PERNAS:
                continue
            lado = nome[-1] if nome[-2:] in (".E", ".D") else None
            w = mascara[lado or "meio"]
            serie = [list(f["juntas"].get(nome, [0, 0, 0])) for f in fr]
            mudou = False
            for e in range(3):
                s = [v[e] for v in serie]
                ac = [0.0] + [s[i + 1] - 2 * s[i] + s[i - 1] for i in range(1, n - 1)] + [0.0]
                vib = self._vibrado(s)
                o = list(s)
                off, t0 = None, -10 ** 6
                for q in range(2, n - 1):
                    ativo = off is not None and q - t0 < SEM_PULO_TRAVA
                    a1 = ac[q - 1]                                   # original series acceleration in q-1
                    livre = (w[q] >= 0.999 and w[q - 1] >= 0.999 and q not in saltos and q - 1 not in saltos
                             and vib[q - 1] >= 0.999)
                    if livre and not ativo and abs(a1) > SEM_PULO_ACEL:
                        d1 = o[q - 1] - o[q - 2]
                        x0 = max(-SEM_PULO_MAX, min(SEM_PULO_MAX, (o[q - 1] + d1) - s[q]))
                        off = ME.inercia(x0, d1 - (s[q + 1] - s[q]), SEM_PULO_QUADROS)
                        t0 = q
                        feitos.append((q - 1, nome, "xyz"[e], round(a1, 1)))
                    o[q] = s[q] + (off(q - t0) if off is not None else 0.0)
                o[n - 1] = s[n - 1] + (off(n - 1 - t0) if off is not None else 0.0)
                if any(abs(x - y) > 1e-4 for x, y in zip(o, s)):
                    mudou = True
                    for i in range(n):
                        serie[i][e] = o[i]
            if mudou:
                for f, v in zip(fr, serie):
                    f["juntas"][nome] = [round(x, 2) for x in v]
        a.sem_pulo_feitos = feitos
        if feitos:
            print(f"[movimento] {a.nome}: no jump on {len(feitos)} Place(s): "
                  + ", ".join(f"q{q} {j}.{x} {v:+}" for q, j, x, v in feitos[:8]))

    def _filtrar(self, quadros):
        nomes = set()
        for f in quadros:
            nomes |= set(f["juntas"])
        for nome in nomes:
            t = _tipo(nome)
            lim = PQ.LIMITES.get(t)
            vmax = VEL_MAX.get(t, 14)
            serie = [list(f["juntas"].get(nome, [0, 0, 0])) for f in quadros]
            if lim:
                serie = [[min(max(x, lo), hi) for x, (lo, hi) in zip(v, lim)] for v in serie]
            for eixo in range(3):
                s = [v[eixo] for v in serie]
                for _ in range(3):                     # Back and forth: spreads excess
                    for i in range(1, len(s)):
                        d = s[i] - s[i - 1]
                        if abs(d) > vmax:
                            s[i] = s[i - 1] + math.copysign(vmax, d)
                    for i in range(len(s) - 2, -1, -1):
                        d = s[i] - s[i + 1]
                        if abs(d) > vmax:
                            s[i] = s[i + 1] + math.copysign(vmax, d)
                for i, v in enumerate(serie):
                    v[eixo] = s[i]
            for f, v in zip(quadros, serie):
                if nome in f["juntas"] or any(abs(x) > 1e-6 for x in v):
                    f["juntas"][nome] = [round(x, 2) for x in v]

    def _suavizar_rosto(self, quadros):
        """The look of the pupils does not jump more than 6 px per frame (outside the eye jump of 3 frames)."""
        ant = None
        for f in quadros:
            r = f.setdefault("rosto", {})
            o = tuple(r.get("olhar", (0, 0))) if isinstance(r.get("olhar"), (list, tuple)) else (0.0, 0.0)
            if ant is not None:
                o = tuple(a + max(-6, min(6, b - a)) for a, b in zip(ant, o))
            r["olhar"] = o
            ant = o

    def _por_quadro(self, frames, q, so=None, lista=False):
        for a in (so or self.atores):
            f = frames[a.nome][q] if not lista else frames[a.nome][0]
            ator = a.p.ator
            ator.arm.rotation_mode = "QUATERNION"
            ator.arm.rotation_quaternion = Quaternion(f["rumo"])
            ator.aplicar({"juntas": f["juntas"], "maos": f.get("maos", {})})
            ator.arm.location = Vector(f["raiz"])
            ator.rosto(f.get("rosto", {}))
        bpy.context.view_layer.update()

    def aplicar(self, frames, q):
        self._por_quadro(frames, q)


def falar(dur, semente=3, silabas_por_seg=5.0):
    """Speech layer: the mouth alternates A, O and closed at syllable rhythm (2-3 open frames, 1-2 closed);
    The last 3 frames close."""
    rnd = random.Random(semente)
    seq = []
    q = 0
    while q < dur - 3:
        aberta = rnd.choice((2, 3, 3))
        fechada = rnd.choice((1, 1, 2))
        forma = rnd.choice(("a", "a", "o"))
        seq += [forma] * aberta + [0] * fechada
        q += aberta + fechada
    seq = seq[:max(0, dur - 3)] + [0] * 3

    # the head marks the open syllables (short wave of 2,5°): the speech reads even with the mouth under the mustache
    acentos = [i for i in range(1, len(seq)) if seq[i] and not seq[i - 1]][::2]

    def f(qq):
        if qq < 0 or qq >= len(seq):
            return None
        aceno = sum(2.5 * math.exp(-(qq - a0) / 3.0) for a0 in acentos if 0 <= qq - a0 < 9)
        return {"rosto": {"boca": seq[qq]}, "juntas": {"cabeca": [aceno, 0.0, 0.0]}}
    return f


def rumo_para(de, para):
    """Heading in degrees (what Character.putting and Actuation.turning use) to look from `de` to `para` (x, y)."""
    return math.degrees(math.atan2(para[0] - de[0], -(para[1] - de[1])))

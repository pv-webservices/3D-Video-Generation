"""Automatic Refiner (animation base): fixes what the conference accuses, frame by frame, and records in the
The author does not have to point collision by collision.

Rules (one lap at a time, until 6 laps or even nothing visible left):
  arm, forearm or hand crossing the other character
      - the hand that pulls over on purpose (reach on a shoulder, a gun): closes the fingers less and climbs the palm 1 cm
      - arm with range: target exits 2 cm + depth in the direction that removes arm from inside, and arm
        bypass further (radio +2 cm)
      - free arm: gains a range that leads the hand out in the same direction
  body (hip, spine, neck, head, legs) crossing the other
      - who moves away (the character marked "fixed" does not leave the place): depth + 1 cm, on the floor
  arm or hand inside your own body
      - without range: open the arm 6° and take 4° forward; with range: the target leaves the body
  join outside the anatomical range: back to the limit
  visible tear: no pose correction (it is the rig); it is in the report
"""
from mathutils import Vector

import pose_quadro as PQ

CORPO = ("Hips", "Spine", "neck", "Head", "UpLeg", "Leg", "Foot", "Toe")
CONTATO = ("ombro_dir", "arma", "arma:punho", "arma:telha")


def pontuar(*rels):
    """How much visible collision remains (to get the best lap, not the last)."""
    t = 0.0
    for rel in rels:
        for it in rel["itens"]:
            if it["tipo"] in ("atravessa", "proprio"):
                t += it.get("fundo", 0.0) * (it.get("n", 1) ** 0.5)
            elif it["tipo"] == "contato":
                t += 100.0 * it.get("folga", 0.0)      # The hand coming out of the hold is the worst mistake
    return t


def _lado(osso):
    if osso.startswith("Left"):
        return "E"
    if osso.startswith("Right"):
        return "D"
    return None


def _e_braco(osso):
    return any(k in osso for k in ("Arm", "Hand")) and "UpLeg" not in osso


def _e_corpo(osso):
    return not _e_braco(osso) and any(k in osso for k in CORPO)


def _registrar(chave, texto):
    chave.setdefault("refino", [])
    if texto not in chave["refino"]:
        chave["refino"].append(texto)


def corrigir(itens, chave, ator, F, L, fixo=False, outro_move=None):
    """Apply the rules to the `ator` conference items (a Blocking Actor) on his `chave`.
    `outro_move`: (key, actor) of the other character, when this is fixed and it is the other that has to step away.
    Give me back how many corrections you've made."""
    n = 0
    chave.setdefault("alcance", {})
    feitos_corpo = False
    proprio_feito = set()
    for it in sorted(itens, key=lambda x: -x.get("fundo", 0)):
        tipo, osso = it["tipo"], it.get("osso", "")
        e = Vector(it.get("empurra", (0, 0, 1)))
        fundo = it.get("fundo", 0.0)
        if tipo == "atravessa" and _e_braco(osso) and fixo and outro_move is not None:
            # the arm of the fixed character (holding the gun) enters the other: the other one leaves
            ch2, _ = outro_move
            d = -e
            d.z = 0
            if d.length > 1e-6:
                d.normalize()
                passo = fundo + 0.01
                fr, es = ch2.get("aproxima", [0.0, 0.0])
                ch2["aproxima"] = [round(fr + d.dot(F) * passo, 3), round(es + d.dot(L) * passo, 3)]
                _registrar(ch2, f"o braço do outro entrava nele ({osso}) -> afastado {passo * 100:.0f} cm")
                n += 1
            continue
        if tipo == "atravessa" and _e_braco(osso):
            lado = _lado(osso)
            al = chave["alcance"].get(lado)
            if al and al.get("alvo") in CONTATO and "Hand" not in osso:
                al["raio"] = round(al.get("raio", 0.075) + 0.02, 3)      # The target stays; only the arm bypasses
                _registrar(chave, f"braço {lado}: entrava em {it['outro']} -> contorno mais largo (mão no alvo)")
            elif al and al.get("alvo") in CONTATO and "Hand" in osso:
                m = chave.setdefault("maos", {}).setdefault(lado, {})
                m["fecha"] = round(max(0.0, m.get("fecha", 0.0) - 0.12), 2)
                al["folga"] = round(al.get("folga", 0.0) + 0.01, 3)
                _registrar(chave, f"mão {lado}: dedos afundavam em {it['outro']} -> fecha {m['fecha']}, palma +1 cm")
            elif al:
                d = Vector(al.get("desvio", (0, 0, 0))) + e * (fundo + 0.02)
                al["desvio"] = [round(x, 3) for x in d]
                al["raio"] = round(al.get("raio", 0.075) + 0.02, 3)
                _registrar(chave, f"braço {lado}: entrava em {it['outro']} -> alvo desviado e contorno mais largo")
            else:
                p, _ = PQ.palma_mundo(ator.arm, lado)
                chave["alcance"][lado] = {"alvo": "livre", "ponto": [round(x, 3) for x in p + e * (fundo + 0.03)]}
                _registrar(chave, f"braço {lado}: entrava em {it['outro']} -> mão levada para fora")
            n += 1
        elif tipo == "atravessa" and _e_corpo(osso) and not feitos_corpo:
            if fixo and outro_move is not None:
                ch2, _ = outro_move
                d = -e
                alvo_ch = ch2
            elif not fixo:
                d = e
                alvo_ch = chave
            else:
                continue
            d.z = 0
            if d.length < 1e-6:
                continue
            d.normalize()
            passo = fundo + 0.01
            fr, es = alvo_ch.get("aproxima", [0.0, 0.0])
            alvo_ch["aproxima"] = [round(fr + d.dot(F) * passo, 3), round(es + d.dot(L) * passo, 3)]
            _registrar(alvo_ch, f"corpo encostava ({osso}, {fundo * 100:.0f} cm) -> afastado {passo * 100:.0f} cm")
            feitos_corpo = True
            n += 1
        elif tipo == "proprio":
            lado = _lado(osso)
            if lado is None or lado in proprio_feito:
                continue
            proprio_feito.add(lado)                                  # a call-by-arm correction
            al = chave["alcance"].get(lado)
            if al and al.get("alvo") in CONTATO:
                al["evitar_corpo"] = True                                # the hand stays; the elbow comes out of the body
                _registrar(chave, f"braço {lado}: entrava no próprio corpo -> cotovelo por fora (mão no alvo)")
            elif al:
                d = Vector(al.get("desvio", (0, 0, 0))) + e * (fundo + 0.02)
                al["desvio"] = [round(x, 3) for x in d]
                _registrar(chave, f"braço {lado}: entrava no próprio corpo -> alvo para fora")
            else:
                j = chave.setdefault("juntas", {})
                b = list(j.get(f"braco.{lado}", [0, 0, 0]))
                b[0] += 4
                b[1] += 6
                j[f"braco.{lado}"] = [round(x, 1) for x in b]
                _registrar(chave, f"braço {lado}: entrava no próprio corpo -> abre 6° e vai 4° à frente")
            n += 1
    # join out of the range: back to the limit
    j = chave.get("juntas", {})
    for nome, ang in list(j.items()):
        lim = PQ.LIMITES.get(PQ.tipo_de(nome))
        if not lim:
            continue
        novo = [min(max(a, lo), hi) for a, (lo, hi) in zip(ang, lim)]
        if novo != list(ang):
            j[nome] = novo
            _registrar(chave, f"{nome}: fora da faixa -> no limite")
            n += 1
    return n

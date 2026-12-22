"""Ready poses (animation base): a simple pose library (gests, step, look, expression) that
is for the six characters of Levi (and for any base rig).

Posing with your hand on your body (hand on your waist, chin, holding something in front) is not a fixed angle: each mark of the
body (hip side, chin, belly) is measured in the mesh of the character himself, attached to a bone, and the arm comes out
the reach solver (pose_quadro.alcancar). Thus the same pose serves the client (large) and the thin.

    import poses_prontas as PP
    marks = PP.marks(arm, mesh) # once per character (rest pose)
    pose = PP.resolver(arm, mesh, "think.D", milestones) #{"juntas", "maos", "rosto"} ready to record
    PQ.apply(arm, pose)
    PP.mix(pose_a, pose_b, t) #middle-term between two poses (to go from one to the other)
    PP.splash (pose) # the same pose with the other arm (.D <-> .E)

Angle convention: pose_quadro.py ([flexion, side, turn], degrees, from pose A).
"""
import copy
import math

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

import pose_quadro as PQ

# arms loose: the palm facing the thigh (forearm turned inward), not forward as in pose A
BRACOS_BAIXOS = {"braco.E": [8, -40, 0], "braco.D": [8, -40, 0], "antebraco.E": [20, 0, -75],
                 "antebraco.D": [20, 0, -75]}
MAOS_SOLTAS = {"E": {"fecha": 0.35, "polegar": 0.25}, "D": {"fecha": 0.35, "polegar": 0.25}}
DEDO_APONTA = {f"{d}{k}.D": [0, 0, 0] for d in ("indicador",) for k in (1, 2, 3)}

POSES = {
    "parado": {"descricao": "em pé, braços soltos ao lado do corpo",
               "juntas": dict(BRACOS_BAIXOS), "maos": MAOS_SOLTAS},
    "mao_na_cintura.D": {"descricao": "mão direita na cintura, cotovelo para o lado",
                         "juntas": dict(BRACOS_BAIXOS, **{"braco.D": [-10, 40, 15], "antebraco.D": [95, 0, -75]}),
                         "maos": {"E": MAOS_SOLTAS["E"], "D": {"fecha": 0.35, "polegar": 0.1}},
                         "alcance": {"D": {"marco": "cintura.D", "fora": 0.03, "baixo": 0.09, "normal": "dentro",
                                           "peso_normal": 0.5}}},
    "maos_na_cintura": {"descricao": "as duas mãos na cintura (bravo, decidido): cotovelos para o lado",
                        # seed of the open arm (40): with the lower hand the elbow closed (18°, did not read
                        # as hand on waist); thus opens ~46°
                        "juntas": {"braco.E": [-10, 40, 15], "braco.D": [-10, 40, 15], "antebraco.E": [95, 0, -75],
                                   "antebraco.D": [95, 0, -75], "cabeca": [6, 0, 0]},
                        "maos": {"E": {"fecha": 0.35, "polegar": 0.1}, "D": {"fecha": 0.35, "polegar": 0.1}},
                        # the hand 9 cm below the waist (on the upper hip) and 3 cm out: the forearm comes out of the hip
                        # inside the shawl (in client, ~450 vertices of the shawl inside each forearm
                        # for ~20; measured in position search) and the hand achieves better (3 cm error instead of 4-6)
                        "alcance": {"D": {"marco": "cintura.D", "fora": 0.03, "baixo": 0.09, "atras": 0.02,
                                          "normal": "dentro", "peso_normal": 0.5},
                                    "E": {"marco": "cintura.E", "fora": 0.03, "baixo": 0.09, "normal": "dentro",
                                          "peso_normal": 0.5}},
                        "rosto": {"sobrancelha": "brava"}},
    "apontar.D": {"descricao": "aponta para a frente com a direita (braço a 70°, não puxa a roupa)",
                  "juntas": {"braco.E": [8, -40, 0], "antebraco.E": [20, 0, -75], "braco.D": [70, -32, 0],
                             "antebraco.D": [15, 0, -40], **DEDO_APONTA},
                  "maos": {"E": MAOS_SOLTAS["E"], "D": {"fecha": 0.95, "polegar": 0.7}}},
    "acenar.D": {"descricao": "acena com a direita levantada",
                 "juntas": {"braco.E": [8, -40, 0], "antebraco.E": [15, 0, 0], "braco.D": [5, 70, 75],
                            "antebraco.D": [85, 0, 0], "mao.D": [0, 0, 0], "cabeca": [0, -6, 0]},
                 "maos": {"E": MAOS_SOLTAS["E"], "D": {"fecha": 0.0, "abre": 1.0}}, "rosto": {"boca": "sorriso"}},
    "acenar_baixo.D": {"descricao": "acena com a mão na altura do ombro (o braço não sobe acima de ~45°: com o "
                                    "acenar alto a manga da camisa virava balão no ombro)",
                       # 28 side and elbow further forward (with 38 the sleeve reached 3% of the edge; with 22 o
                       # forearm enters 5 cm in chest)
                       "juntas": {"braco.E": [8, -40, 0], "antebraco.E": [20, 0, -75], "braco.D": [36, 28, 70],
                                  "antebraco.D": [105, 0, 0], "mao.D": [0, 0, 0], "cabeca": [0, -6, 0]},
                       "maos": {"E": MAOS_SOLTAS["E"], "D": {"fecha": 0.0, "abre": 1.0}},
                       "rosto": {"boca": "sorriso"}},
    "pensar.D": {"descricao": "mão no queixo, o outro braço cruzado na barriga",
                 "juntas": {"braco.E": [20, -35, 20], "antebraco.E": [100, 0, 0], "braco.D": [30, -30, 15],
                            "antebraco.D": [130, 0, -30], "cabeca": [8, 5, 0]},
                 "maos": {"E": {"fecha": 0.4}, "D": {"fecha": 0.55, "polegar": 0.3}},
                 "alcance": {"D": {"marco": "queixo", "fora": 0.045, "baixo": 0.06, "normal": "cima"},
                             "E": {"marco": "barriga.D", "fora": 0.05, "normal": "dentro_frente"}},
                 "rosto": {"palpebra": "meio", "olhar": [26, -18]}},
    "segurar.frente": {"descricao": "segura algo na frente com as duas mãos (a calça, a carta)",
                       "juntas": dict(BRACOS_BAIXOS, **{"cabeca": [12, 0, 0]}),
                       "maos": {"E": {"fecha": 0.55, "polegar": 0.5}, "D": {"fecha": 0.55, "polegar": 0.5}},
                       "alcance": {"D": {"marco": "frente.D", "fora": 0.0, "normal": "dentro"},
                                   "E": {"marco": "frente.E", "fora": 0.0, "normal": "dentro"}},
                       "rosto": {"olhar": [0, 12]}},
    "ler.frente": {"descricao": "lê uma carta segurando com as duas mãos na frente do peito (a cabeça baixa pouco)",
                   "juntas": dict(BRACOS_BAIXOS, **{"cabeca": [8, 0, 0]}),
                   "maos": {"E": {"fecha": 0.5, "polegar": 0.55}, "D": {"fecha": 0.5, "polegar": 0.55}},
                   "alcance": {"D": {"marco": "leitura.D", "fora": 0.0, "normal": "dentro", "peso_normal": 0.3},
                               "E": {"marco": "leitura.E", "fora": 0.0, "normal": "dentro", "peso_normal": 0.3}},
                   "rosto": {"olhar": [0, 8]}},
    "maos_na_mesa": {"descricao": "as duas mãos apoiadas na mesa na frente dele (palma para baixo)",
                     "juntas": dict(BRACOS_BAIXOS, **{"cabeca": [10, 0, 0], "coluna2": [4, 0, 0]}),
                     "maos": {"E": {"fecha": 0.12, "polegar": 0.2}, "D": {"fecha": 0.12, "polegar": 0.2}},
                     "alcance": {"D": {"marco": "frente.D", "fora": 0.0, "baixo": 0.02, "normal": "baixo",
                                       "peso_normal": 0.4},
                                 "E": {"marco": "frente.E", "fora": 0.0, "baixo": 0.02, "normal": "baixo",
                                       "peso_normal": 0.4}},
                     "rosto": {"olhar": [0, 10]}},
    "mostrar.D": {"descricao": "mostra / explica com a palma da direita para cima, na frente da barriga",
                  "juntas": {"braco.E": [8, -40, 0], "antebraco.E": [20, 0, -75], "braco.D": [30, -28, 10],
                             "antebraco.D": [80, 0, 0], "mao.D": [-10, 0, 0], "cabeca": [0, 0, -8]},
                  "maos": {"E": MAOS_SOLTAS["E"], "D": {"fecha": 0.1, "abre": 0.6}}},     # the mouth comes from speech
    "passo": {"descricao": "passo de caminhada (contato: esquerda na frente)",
              "juntas": {"coxa.E": [26, 0, 0], "canela.E": [8, 0, 0], "pe.E": [-6, 0, 0],
                         "coxa.D": [-16, 0, 0], "canela.D": [24, 0, 0], "pe.D": [10, 0, 0],
                         "braco.E": [-16, -40, 0], "antebraco.E": [18, 0, 0],
                         "braco.D": [22, -40, 0], "antebraco.D": [24, 0, 0], "coluna1": [0, 0, -5], "peito": [0, 0, 6]},
              "maos": MAOS_SOLTAS},
    "olha_lado.E": {"descricao": "vira a cabeça para a esquerda dele",
                    "juntas": dict(BRACOS_BAIXOS, **{"pescoco": [0, 0, 20], "cabeca": [4, 0, 16], "peito": [0, 0, 6]}),
                    "maos": MAOS_SOLTAS, "rosto": {"olhar": [14, 0]}},
    "surpreso": {"descricao": "susto: braços meio levantados, mãos abertas",
                 "juntas": {"braco.E": [30, 15, 0], "braco.D": [30, 15, 0], "antebraco.E": [72, 0, 0],
                            "antebraco.D": [72, 0, 0], "cabeca": [-8, 0, 0], "coluna2": [-6, 0, 0]},
                 "maos": {"E": {"fecha": 0.0, "abre": 1.0}, "D": {"fecha": 0.0, "abre": 1.0}},
                 "rosto": {"sobrancelha": "surpresa", "boca": "o"}},
    "triste": {"descricao": "ombros caídos, cabeça baixa",
               "juntas": dict(BRACOS_BAIXOS, **{"coluna1": [8, 0, 0], "coluna2": [8, 0, 0], "pescoco": [14, 0, 0],
                                                "cabeca": [10, 0, 0], "clavicula.E": [0, -8, 0],
                                                "clavicula.D": [0, -8, 0]}),
               "maos": {"E": {"fecha": 0.15}, "D": {"fecha": 0.15}},
               "rosto": {"sobrancelha": "triste", "boca": "triste", "olhar": [0, 10]}},
    # ---- refining v2 of "The rivet": hand at a point on the counter (target "local": +X = his left, -Y = front,
    # Z = ground height; origin under the hip). Each was measured for the plane mark (levi_filme p1).
    "estender_lona.E": {"descricao": "debruçado no balcão: a direita espalmada no começo do tecido, a esquerda em "
                                     "cima e atrás do rolo de lona, pronta para empurrar o rolo para a esquerda dele",
                        "juntas": {"coluna1": [13, 0, 0], "coluna2": [12, 0, 0], "cabeca": [10, 0, 0]},
                        # v2h (reviewer #3 + measure of the 135 rule): the left spread IN CIMA of the roller (like who
                        # pushes a roll of dough). Behind and at the height of the shaft, the forearm coming from the shoulder passed by
                        # above the back of the roller, below the top (4,7 cm inside, q0-q8)
                        "maos": {"E": {"fecha": 0.2, "polegar": 0.2}, "D": {"fecha": 0.1, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.40, 0.945], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.18, -0.41, 1.19], "normal_local": [0.2, 0, -1],
                                          "peso_normal": 0.6}},
                        "rosto": {"olhar": [0, 10]}},
    "empurrar_lona.E": {"descricao": "o mesmo, com a esquerda esticada: acabou de empurrar o rolo",
                        "juntas": {"coluna1": [13, 0, 0], "coluna2": [12, 0, 0], "cabeca": [10, 0, 0]},
                        # v2h: the hand ends the push on top (z 1,16): the 1,08 she leaned on the roll that moves away
                        "maos": {"E": {"fecha": 0.1, "polegar": 0.2}, "D": {"fecha": 0.1, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.40, 0.945], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.38, -0.41, 1.16], "normal_local": [0.3, 0, -0.95],
                                          "peso_normal": 0.6}},
                        "rosto": {"olhar": [0, 10]}},
    "alisar_lona": {"descricao": "as duas mãos espalmadas no tecido estendido no balcão",
                    "juntas": {"coluna1": [12, 0, 0], "coluna2": [11, 0, 0], "cabeca": [9, 0, 0]},
                    "maos": {"E": {"fecha": 0.08, "polegar": 0.15}, "D": {"fecha": 0.08, "polegar": 0.15}},
                    # the palm 1,5 cm higher and more lying: with 0,945 and normal tilted fingers entered 2 cm in the
                    # cap (refine v2 conference, 103)
                    # v2h: plus 1,5 cm (0,975): in the new camera of the plane 1 the hands are in the middle of the frame and the fingers are in the middle of the frame
                    # still enter 1-2 cm in the top (q64-q66)
                    "alcance": {"D": {"local": [-0.10, -0.40, 0.975], "normal_local": [0, -0.05, -1], "peso_normal": 0.6},
                                "E": {"local": [0.25, -0.40, 0.975], "normal_local": [0, -0.05, -1], "peso_normal": 0.6}},
                    "rosto": {"olhar": [0, 10]}},
    "apoiado_balcao": {"descricao": "as mãos apoiadas perto da beira de trás do balcão, tronco quase reto",
                       "juntas": {"coluna1": [3, 0, 0], "coluna2": [3, 0, 0]},
                       "maos": {"E": {"pega": "apoio"}, "D": {"pega": "apoio"}},
                       # v2h: 2 cm higher (0,985): with the new camera of plane 6b his hands are in the middle of
                       # frame and fingers enter 1-2 cm on top (q352-q372)
                       # v8 (blind reading: "with open arms and elbows out, standing like a dummy"):
                       # hands closer to each other and the body, elbows down
                       # v8b: the palm was down (with weight 0,6 the hand was on the side and from the back read "join")
                       "alcance": {"D": {"local": [-0.15, -0.27, 0.985], "normal_local": [0.05, -0.02, -1],
                                         "peso_normal": 1.4},
                                   "E": {"local": [0.15, -0.27, 0.985], "normal_local": [-0.05, -0.02, -1],
                                         "peso_normal": 1.4}}},
    "trouxa.D": {"descricao": "a direita segura uma trouxa de pano na frente do quadril (cotovelo dobrado)",
                 "juntas": dict(BRACOS_BAIXOS),
                 "maos": {"E": {"fecha": 0.35, "polegar": 0.25}, "D": {"fecha": 0.8, "polegar": 0.65}},
                 "alcance": {"D": {"local": [-0.20, -0.28, 0.92], "normal": "dentro", "peso_normal": 0.3}}},
    "trouxa.E": {"descricao": "a esquerda segura uma trouxa de pano na frente do quadril (cotovelo dobrado; do lado "
                              "da câmera quando ela entra)",
                 "juntas": dict(BRACOS_BAIXOS),
                 "maos": {"E": {"fecha": 0.85, "polegar": 0.65}, "D": {"fecha": 0.35, "polegar": 0.25}},
                 "alcance": {"E": {"local": [0.21, -0.31, 0.93], "normal": "dentro", "peso_normal": 0.3}}},
    "mostrar_calca": {"descricao": "segura uma calça pelo cós com as duas mãos na frente do peito",
                      "juntas": {"cabeca": [-4, 0, 0]},
                      "maos": {"E": {"pega": "pinca"}, "D": {"pega": "pinca"}},
                      # v2f: 1,26 (not 1,30): on the camera over the shoulder the hand of the waist was at chin height
                      # v8b: 1,12 (the waist was at the height of her mouth on the por-upper, reviewer v8)
                      "alcance": {"D": {"local": [-0.21, -0.34, 1.12], "normal_local": [0.25, -0.97, 0],
                                        "peso_normal": 0.3},
                                  "E": {"local": [0.21, -0.34, 1.12], "normal_local": [-0.25, -0.97, 0],
                                        "peso_normal": 0.3}}},
    # v2f: push forward instead of climbing (hands to 1,28 and 13 cm further ahead than show): the 1,40, and
    # 1,34, the left hand would stop at her cheek on the 5 plane (283-294) and read like an ear scratcher
    "sacudir_calca": {"descricao": "o mesmo, mais à frente (mostra para quem está do outro lado), sem subir ao rosto",
                      "juntas": {"cabeca": [-6, 0, 0], "coluna2": [-3, 0, 0]},
                      "maos": {"E": {"pega": "pinca"}, "D": {"pega": "pinca"}},
                      "alcance": {"D": {"local": [-0.21, -0.45, 1.15], "normal_local": [0.25, -0.97, 0],
                                        "peso_normal": 0.3},
                                  "E": {"local": [0.21, -0.45, 1.15], "normal_local": [-0.25, -0.97, 0],
                                        "peso_normal": 0.3}}},
    # refining v2c: the positions of the counter measured in the mark where it stops in fact (root of pose in x 0,163, y 3,195, of
    # front to +Y: the hill falls in front of it, between the standing roller (bead x 0,03) and the end of the counter
    # (x 0,40); the finger and coins go to canvas 11-14 cm to the left of the roller (before they touched the roller and the roller
    # took the insert of coins)
    "juntar_calca": {"descricao": "junta as mãos na frente do peito, embolando a calça pelo cós (vai virar trouxa)",
                     "juntas": {"cabeca": [2, 0, 0]},
                     "maos": {"E": {"pega": "cilindro"}, "D": {"pega": "cilindro"}},
                     "alcance": {"D": {"local": [-0.11, -0.34, 1.22], "normal_local": [0.7, -0.3, -0.6],
                                       "peso_normal": 0.3},
                                 "E": {"local": [0.11, -0.34, 1.22], "normal_local": [-0.7, -0.3, -0.6],
                                       "peso_normal": 0.3}}},
    "erguer_calca": {"descricao": "levanta a trouxa com as duas mãos juntas na frente do peito (vai bater no balcão)",
                     "juntas": {"cabeca": [-4, 0, 0], "coluna2": [-4, 0, 0]},
                     "maos": {"E": {"pega": "cilindro"}, "D": {"pega": "cilindro"}},
                     # hands together and only until 1,42 m: with 1,52 m and the hands separated the right forearm passed in the
                     # face front (the same as the one who wipes the eye, picture 318 of v2b)
                     "alcance": {"D": {"local": [-0.11, -0.32, 1.42], "normal_local": [0.8, -0.2, -0.55],
                                       "peso_normal": 0.3},
                                 "E": {"local": [0.11, -0.32, 1.42], "normal_local": [-0.8, -0.2, -0.55],
                                       "peso_normal": 0.3}}},
    "bater_calca": {"descricao": "as duas mãos em cima da trouxa que ela bateu no balcão, bem na frente dela",
                    "juntas": {"coluna1": [13, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                    "maos": {"E": {"pega": "apoio"}, "D": {"pega": "apoio"}},
                    # the middle of the hands 8 cm to the right of it: with the hands centered the hill entered 2 cm in the roller and,
                    # close to the counter (plan 6), the roll covered the trunk
                    # (the root of the pose for x 0,163, not 0,218: measured in the quick v2c test)
                    # v2d: the palms to 1,04 (not 1,00): the 12 cm trunk is on the flat counter at ~10 cm
                    "alcance": {"D": {"local": [-0.18, -0.43, 1.04], "normal_local": [0, -0.2, -1], "peso_normal": 0.4},
                                "E": {"local": [0.02, -0.43, 1.04], "normal_local": [0, -0.2, -1],
                                      "peso_normal": 0.4}}},
    "tocar_lona.E": {"descricao": "a ponta do indicador esquerdo encosta na lona à esquerda do rolo; a direita na trouxa",
                     "juntas": dict({"coluna1": [14, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                                    **{f"indicador{k}.E": [0, 0, 0] for k in (1, 2, 3)}),
                     "maos": {"E": {"pega": "aponta"}, "D": {"fecha": 0.15, "polegar": 0.2}},
                     "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1], "peso_normal": 0.4},
                                 "E": {"local": [0.46, -0.48, 1.01], "normal_local": [0, -0.35, -1],
                                       "peso_normal": 0.4}}},
    # v2h: after the slap the left hand rises straight from the trunk (above the height of the roll) before going to touch; going
    # straight from the tap to the top of the touch, she would cross the roll in q342
    "tocar_lona_sobe.E": {"descricao": "a mão esquerda sobe reto de cima da trouxa, acima da altura do rolo",
                          "juntas": {"coluna1": [13, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                          "maos": {"E": {"fecha": 0.5, "polegar": 0.4}, "D": {"fecha": 0.15, "polegar": 0.2}},
                          "alcance": {"D": {"local": [-0.18, -0.43, 1.04], "normal_local": [0, -0.2, -1],
                                            "peso_normal": 0.4},
                                      "E": {"local": [0.04, -0.45, 1.24], "normal_local": [0, -0.2, -1],
                                            "peso_normal": 0.4}}},
    # v2h (#6): same touch, with the hand 17 cm above the point: the hand passes over the roller and the finger descends
    "tocar_lona_alto.E": {"descricao": "a mão esquerda por cima do ponto do toque, acima do rolo; a direita na trouxa",
                          "juntas": dict({"coluna1": [14, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                                         **{f"indicador{k}.E": [0, 0, 0] for k in (1, 2, 3)}),
                          "maos": {"E": {"pega": "aponta"}, "D": {"fecha": 0.15, "polegar": 0.2}},
                          "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                            "peso_normal": 0.4},
                                      "E": {"local": [0.46, -0.48, 1.18], "normal_local": [0, -0.35, -1],
                                            "peso_normal": 0.4}}},
    "dar_moedas.E": {"descricao": "o punho esquerdo fechado (com as moedas) por cima da lona, palma para baixo",
                     "juntas": {"coluna1": [14, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                     "maos": {"E": {"fecha": 0.85, "polegar": 0.6}, "D": {"fecha": 0.15, "polegar": 0.2}},
                     "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1], "peso_normal": 0.4},
                                 "E": {"local": [0.48, -0.47, 1.10], "normal_local": [0, -0.1, -1],
                                       "peso_normal": 0.4}}},
    "soltar_moedas.E": {"descricao": "o mesmo, com a mão aberta (as moedas caem)",
                        "juntas": {"coluna1": [14, 0, 0], "coluna2": [12, 0, 0], "cabeca": [6, 0, 0]},
                        "maos": {"E": {"fecha": 0.05, "polegar": 0.15, "abre": 0.3}, "D": {"fecha": 0.15, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.48, -0.47, 1.12], "normal_local": [0, -0.1, -1],
                                          "peso_normal": 0.4}}},
    # v2f: the insert of coins with the hand splattered. View from above, the handle closed (give/soltar_moedas) turned into a
    # pink bubble with a dark hole between thumb and fingers (picture 390 of v2e). The hand goes to the waist at the end of the
    # 6b (where the coins are), comes splattered to the edge of the canvas, lands (the coins under the fingers), retreats and
    # back to waist: coins appear when it retreats. Measured in scratchpad/teste_pose_moedas.py:
    # - without seed the range returned the palm of LADO (normal -0,97 in X, hand standing "of karate") to any target at
    #   left of it; with the forearm starting from -80° of turning the palm is down (normal z -0,90);
    # - the 40 cm to the left and 46 to the front of the hand was 6 cm short and in the air; the 36/40 cm reaches (error 2 cm) and the
    #   Whole hand is 2 cm to the left of the roll, with fingers on the canvas.
    "moedas_cintura.E": {"descricao": "a mão esquerda fechada de leve na frente da cintura (as moedas nela), acima da "
                                      "beira do balcão; a direita na trouxa",
                         "juntas": {"coluna1": [10, 0, 0], "coluna2": [8, 0, 0], "cabeca": [6, 0, 0]},
                         "maos": {"E": {"pega": "pinca"}, "D": {"fecha": 0.15, "polegar": 0.2}},
                         "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                           "peso_normal": 0.4},
                                     "E": {"local": [0.22, -0.22, 1.00], "normal": "dentro", "peso_normal": 0.3}}},
    # v2g (measured in scene, scratchpad/logs/prep_v2f2.log): on the counter the hand was 5 cm above the request (the skin more
    # lowers the 0,983 with the palm requested by 0,975) and, coming straight from the waist, passed 2 cm below the pose when arriving and
    # when backing back (the shoulder walks 1 frame before elbow and 3 before fist)
    # Now, the hand for the splatter 6 cm above ("pair"), it goes straight down, it stays,
    # climb straight up and out; the coins stay in the wood, under the palm, and the target of the palm descends to 0,927 (the skin to
    # ~0,935, on top of the coins).
    # v2g2: with 0,927 the hand stopped 1,3 cm above the wood and the palm 3 cm (the reach was 3 cm short, fingers
    # Dropped): plus 4° of column, almost straight fingers (closes 0,04) and target to 0,915.
    # v2g3: the point of landing 2 cm to the left (up, the side of the thumb entered 1 cm in the roller, q404) and, in the
    # exit, the hand recedes back and upwards before turning to the waist (wheeling on the counter, the
    # fingers enter 2 cm in the top, q406-408).
    # v2g4: leaving the 6 cm straight back, the hand dived 5 cm right after climbing (the shoulder walks before the
    # elbow) and read as one dragging his hand over the coins: now it rises straight ~14 cm ("ergar") and only then
    # Retreat. Target of landing to 0,905 (with 0,915 the skin stopped ~8 mm above the coins).
    "pairar_moedas.E": {"descricao": "a mão esquerda espalmada, palma para baixo, 6 cm acima do ponto onde pousa as "
                                     "moedas (na frente da lona); a direita na trouxa",
                        "juntas": {"coluna1": [18, 0, 0], "coluna2": [16, 0, 0], "cabeca": [8, 0, 0],
                                   "antebraco.E": [60, 0, -80]},
                        "maos": {"E": {"pega": "pinca"}, "D": {"fecha": 0.15, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.38, -0.40, 1.02], "normal_local": [0, -0.05, -1],
                                          "peso_normal": 1.0}}},
    "erguer_moedas.E": {"descricao": "a mesma mão espalmada uns 14 cm acima do ponto do pouso (sobe reto e deixa "
                                     "as moedas à vista antes de recuar); a direita na trouxa",
                        "juntas": {"coluna1": [18, 0, 0], "coluna2": [16, 0, 0], "cabeca": [8, 0, 0],
                                   "antebraco.E": [60, 0, -80]},
                        "maos": {"E": {"fecha": 0.04, "polegar": 0.2}, "D": {"fecha": 0.15, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.38, -0.40, 1.045], "normal_local": [0, -0.05, -1],
                                          "peso_normal": 1.0}}},
    "pousar_moedas.E": {"descricao": "a mão esquerda espalmada no balcão, na frente da lona, palma para baixo (as "
                                     "moedas embaixo da palma); a direita na trouxa",
                        "juntas": {"coluna1": [18, 0, 0], "coluna2": [16, 0, 0], "cabeca": [8, 0, 0],
                                   "antebraco.E": [60, 0, -80]},
                        "maos": {"E": {"pega": "pinca"}, "D": {"fecha": 0.15, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.38, -0.40, 0.965], "normal_local": [0, -0.05, -1],
                                          "peso_normal": 1.0}}},
    "recuar_moedas.E": {"descricao": "a mão esquerda espalmada recuada para perto dela, acima da beira do balcão "
                                     "(sai do inserto sem girar em cima do tampo); a direita na trouxa",
                        "juntas": {"coluna1": [14, 0, 0], "coluna2": [12, 0, 0], "cabeca": [8, 0, 0],
                                   "antebraco.E": [60, 0, -80]},
                        "maos": {"E": {"fecha": 0.15, "polegar": 0.25}, "D": {"fecha": 0.15, "polegar": 0.2}},
                        "alcance": {"D": {"local": [-0.10, -0.45, 1.04], "normal_local": [0, -0.2, -1],
                                          "peso_normal": 0.4},
                                    "E": {"local": [0.28, -0.28, 1.04], "normal_local": [0, -0.05, -1],
                                          "peso_normal": 0.6}}},
}


def _malha_descanso(arm, malha):
    antes = arm.data.pose_position
    arm.data.pose_position = "REST"
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    ev = malha.evaluated_get(dg)
    me = ev.to_mesh()
    vs = [ev.matrix_world @ v.co for v in me.vertices]
    pol = [tuple(p.vertices) for p in me.polygons]
    ev.to_mesh_clear()
    arm.data.pose_position = antes
    bpy.context.view_layer.update()
    return vs, pol


def _borda_do_tronco(vs, z, lado, x_lim, tronco=None):
    """Thread width at a height. With `tronco` (indexes of vertices whose main bone is hip/column):
    the .x. of the percentile 92 only these vertices — the arm leaning on the broad body (client) no longer counts as
    No: the .x. before the first span of 3 cm."""
    if tronco is not None:
        xs = sorted(abs(vs[i].x) for i in tronco if abs(vs[i].z - z) < 0.02 and (vs[i].x * lado) > 0)
        if len(xs) > 8:
            return xs[int(0.92 * (len(xs) - 1))]
    xs = sorted(abs(v.x) for v in vs if abs(v.z - z) < 0.015 and (v.x * lado) > 0 and abs(v.x) < x_lim)
    if not xs:
        return 0.15
    for a, b in zip(xs, xs[1:]):
        if b - a > 0.03:
            return a
    return xs[-1]


def marcos(arm, malha):
    """Body marks measured in the rest mesh, each attached to a bone: {nome: (osso, deslocamento local)}.
    The accounts are made in the frame of the PERSONAGE (origin in the hip, rotated with it): before they were made in
    absolute coordinates, as if he were in the origin looking at -Y, and in a plane with the character in another
    place the lightning that finds the chin didn't even reach it (the range aimed 3 m far: arm flying, hand loose)."""
    from mathutils import Matrix
    vs_m, pol = _malha_descanso(arm, malha)
    amw = arm.matrix_world
    quad = amw @ arm.data.bones["Hips"].head_local
    rot = amw.to_quaternion().to_matrix().to_4x4()
    T = Matrix.Translation(Vector((quad.x, quad.y, 0.0))) @ rot          # character -> world (no scale)
    Ti = T.inverted()
    vs = [Ti @ v for v in vs_m]                                          # mesh in his frame
    bvh = BVHTree.FromPolygons(vs, pol)

    def osso_mundo(n):                      # (in character's referential)
        return Ti @ (amw @ arm.data.bones[n].head_local)

    def preso(osso, p):                     # p in the character reference -> world -> bone
        b = arm.data.bones[osso]
        return osso, (b.matrix_local.inverted() @ (amw.inverted() @ (T @ p)))

    def frente(z, x=0.0):
        hit = bvh.ray_cast(Vector((x, -3.0, z)), Vector((0, 1, 0)), 6.0)
        return hit[0] if hit[0] is not None else Vector((x, -0.12, z))
    out = {}
    zq = osso_mundo("Hips").z
    x_lim = abs(osso_mundo("LeftArm").x) * 2.2
    dom = _conferencia(arm, malha).dom
    tronco = [i for i, d in enumerate(dom) if d in ("Hips", "Spine02", "Spine01", "Spine")]
    for lado, L, s in (("E", "Left", 1), ("D", "Right", -1)):
        xb = _borda_do_tronco(vs, zq, s, x_lim, tronco)
        out[f"quadril.{lado}"] = preso("Hips", Vector((s * xb, osso_mundo("Hips").y, zq)))
        zc = osso_mundo("Spine02").z                      # waist (belt height)
        xc = _borda_do_tronco(vs, zc, s, x_lim, tronco)
        out[f"cintura.{lado}"] = preso("Spine02", Vector((s * xc, osso_mundo("Spine02").y, zc)))
        zb = osso_mundo("Spine02").z
        fb = frente(zb, s * 0.05)
        out[f"barriga.{lado}"] = preso("Spine02", fb)
        fr = frente(zq + 0.04, s * 0.11)
        out[f"frente.{lado}"] = preso("Spine02", fr + Vector((0, -0.22, 0.02)))
        # reading: in front of the chest, ~20 cm below the base of the neck and 28 cm in front (letter to read: with the
        # letter at hip height the head lowered so much that the camera only took the hair)
        zp = osso_mundo("neck").z - 0.20
        fp = frente(zp, s * 0.10)
        out[f"leitura.{lado}"] = preso("Spine02", fp + Vector((0, -0.28, 0.0)))
    zc = osso_mundo("Head").z + 0.005
    out["queixo"] = preso("Head", frente(zc))
    return out


def ponto(arm, marco):
    osso, off = marco
    return arm.matrix_world @ (arm.pose.bones[osso].matrix @ off)


NORMAIS = {"dentro": None, "cima": Vector((0, 0.3, 1)), "dentro_frente": None}


_CONF = {}


def _conferencia(arm, malha):
    """Conference held by object (not by name: the meshes of the Tripo all have the same name and, from a scene to
    the other, the name pointed to an object already deleted)."""
    import conferir_quadro as CQ
    chave = malha.as_pointer()
    c = _CONF.get(chave)
    try:
        ok = c is not None and c.malha.as_pointer() == chave and c.malha.name == malha.name
    except ReferenceError:
        ok = False
    if not ok:
        _CONF[chave] = CQ.Conferencia(arm, malha, malha.name)
    return _CONF[chave]


def bvh_tronco(arm, malha):
    """Surface of the trunk, hip and legs (without arms) in the current pose: what the elbow and forearm do not
    They can cross when the arm goes to a target in the body."""
    import conferir_quadro as CQ
    conf = _conferencia(arm, malha)
    dg = bpy.context.evaluated_depsgraph_get()
    ev = malha.evaluated_get(dg)
    me = ev.to_mesh()
    vs = [ev.matrix_world @ v.co for v in me.vertices]
    corpo = [any(k in d for k in CQ.CORPO_PROPRIO) for d in conf.dom]
    pol = [tuple(pp.vertices) for pp in me.polygons if all(corpo[i] for i in pp.vertices)]
    ev.to_mesh_clear()
    return BVHTree.FromPolygons(vs, pol)


def proprio_visivel(arm, malha, juntas, tol=0.025, minimo=2):
    """Sides (E/D) where the arm enters the body of a JEIT itself that looks like: sees three cameras (front and the
    two three-quarters, the 3 m, at chest height) and only counts if it appears in at least `minimo` of them
    Under the fringe of the shawl does not appear from anywhere: it is no problem."""
    conf = _conferencia(arm, malha)
    peito = arm.matrix_world @ arm.pose.bones["Spine01"].head
    rot = arm.matrix_world.to_3x3().normalized()
    votos = {"E": 0, "D": 0}
    for ang in (-35, 0, 35):
        a = math.radians(ang)
        cam = peito + rot @ Vector((3.0 * math.sin(a), -3.0 * math.cos(a), 0.2))
        rel = conf.quadro(outros=[], pose={"juntas": juntas}, passo=3, camera=cam)
        lados = set()
        for it in rel["itens"]:
            if it["tipo"] == "proprio" and it.get("fundo", 0) > tol:
                lado = "E" if it["osso"].startswith("Left") else ("D" if it["osso"].startswith("Right") else None)
                if lado:
                    lados.add(lado)
        for l in lados:
            votos[l] += 1
    return {l for l, v in votos.items() if v >= minimo}


def afastar_do_corpo(arm, malha, p, lados_livres=("E", "D"), voltas=8, tol=0.025):
    """Targetless arm entering the body itself (forearm inside the skirt, hip, belly): opens 5° and
    shots 2° forward around until exit. Serves for wide body (client) without adjusting pose by character."""
    for volta in range(voltas):
        PQ.aplicar(arm, p)
        bpy.context.view_layer.update()
        lados = proprio_visivel(arm, malha, p["juntas"], tol) & set(lados_livres)
        if not lados:
            return p
        for lado in lados:
            b = p["juntas"].get(f"braco.{lado}", [0, 0, 0])
            p["juntas"][f"braco.{lado}"] = [b[0] + 2, b[1] + 5, b[2]]
        p.setdefault("notas", []).append(f"braço {'/'.join(sorted(lados))} afastado do corpo (volta {volta + 1})")
    return p


# adjustment by character (body very different from the client, in which the reach poses were measured)
AJUSTES = {
    # the woodcutter (2,05 m, wide hip): with open hand 3 cm out the fingers enter 6-13 cm in the very
    # hip. Fist closed on the hip side (his hero pose), a little back and more out
    ("lenhador", "maos_na_cintura"): {"alcance": {"D": {"fora": 0.06, "baixo": 0.06, "atras": 0.04},
                                                  "E": {"fora": 0.06, "baixo": 0.06, "atras": 0.04}},
                                      "maos": {"D": {"fecha": 0.85, "polegar": 0.5},
                                               "E": {"fecha": 0.85, "polegar": 0.5}}},
    # Jacob has the tape roll attached to the left side: with the arm down (sad) the forearm enters 5 cm
    ("jacob", "triste"): {"juntas": {"braco.E": [8, -31, 0]}},
}


def resolver(arm, malha, nome, mc=None, base=None):
    """The `nome` pose ready for this character: the range has turned angles (recorded), the rest goes as it is."""
    p = copy.deepcopy(POSES[nome] if base is None else base)
    ajuste = AJUSTES.get((malha.get("ator"), nome)) if base is None else None
    for lado, extra in ((ajuste or {}).get("alcance") or {}).items():
        if lado in p.get("alcance", {}):
            p["alcance"][lado].update(extra)
    for junta, valor in ((ajuste or {}).get("juntas") or {}).items():
        p.setdefault("juntas", {})[junta] = list(valor)
    for lado, extra in ((ajuste or {}).get("maos") or {}).items():
        p.setdefault("maos", {})[lado] = dict(p.get("maos", {}).get(lado, {}), **extra)
    mc = mc or marcos(arm, malha)
    p["juntas"] = dict(p.get("juntas", {}))
    p["maos"] = dict(p.get("maos", {}))
    alc = p.pop("alcance", {})
    if alc:
        PQ.aplicar(arm, p)
        bpy.context.view_layer.update()
        for lado, a in alc.items():
            s = 1 if lado == "E" else -1
            rot_p = arm.matrix_world.to_quaternion()
            if "local" in a:
                # target in the character reference (refine v2: hand at a counter point, roll, trousers):
                # origin on the floor below the hip, +X = his left, -Y = front, Z = ground height
                from mathutils import Matrix as _Mx
                quad = arm.matrix_world @ arm.data.bones["Hips"].head_local
                T = _Mx.Translation(Vector((quad.x, quad.y, 0.0))) @ rot_p.to_matrix().to_4x4()
                alvo = T @ Vector(a["local"])
            else:
                alvo = ponto(arm, mc[a["marco"]])
                lateral = a["marco"].startswith(("quadril", "cintura"))
                fora = rot_p @ (Vector((s * a.get("fora", 0.03), 0, 0)) if lateral else Vector((0, -a.get("fora", 0.03), 0)))
                alvo = alvo + fora - Vector((0, 0, a.get("baixo", 0.0)))
                alvo = alvo + rot_p @ Vector((0, a.get("atras", 0.0), 0))   # + = back of character (front is -Y)
                alvo = alvo + rot_p @ Vector((a.get("lado", 0.0), 0, 0))    # (v9e) + = to his left
            normal = None                       # in the character's framework (running with him)
            if "normal_local" in a:             # where the palm looks, in his referential
                normal = rot_p @ Vector(a["normal_local"]).normalized()
            elif a.get("normal") == "dentro":
                normal = rot_p @ Vector((-s, 0, 0))
            elif a.get("normal") == "cima":
                normal = rot_p @ Vector((0, 0.25, 1)).normalized()
            elif a.get("normal") == "dentro_frente":
                normal = rot_p @ Vector((-s * 0.3, 0.7, 0.2)).normalized()
            elif a.get("normal") == "baixo":                  # palm facing down (supported on the table)
                normal = rot_p @ Vector((0, -0.2, -1)).normalized()
            angs, erro = PQ.alcancar(arm, lado, alvo, normal=normal, pose=p, peso_normal=a.get("peso_normal", 0.05),
                                     iteracoes=500,
                                     evitar_proprio=bvh_tronco(arm, malha), peso_x0=4e-4, so_semente=True)
            p["juntas"].update(angs)
            onde = a.get("marco", "ponto local")
            p.setdefault("notas", []).append(f"alcance {lado} em {onde}: erro {erro * 100:.1f} cm")
            if a.get("gesto") and erro > 0.025:
                # (v9e) hand in the air, without contact (arms open, hand raised before slap): the target is a course, not a
                # point; NOTICE of 3 cm (rule 268) is for contact (support, catch, slap) 309.
                print(f"[poses] (gesture) {nome}: the hand {lado} the {erro * 100:.0f} cm of the target of the gesture")
            elif a.get("mira") and erro > 0.025:
                # (v9e) footprint sight.registrar_ponto: it passes the target on purpose and is corrected later; what is worth
                # is the "[grab] final error" (before this came out as WARNING and confused the revision, rule 297)
                print(f"[poses] (aim) {nome}: the palm {lado} the {erro * 100:.0f} cm of the sight")
            elif erro > 0.06 or ("local" in a and erro > 0.025):   # hand away from target: bug (wrong mark, unreachable target)
                aviso = f"[poses] AVISO {nome}: a mão {lado} ficou a {erro * 100:.0f} cm de {onde}"
                print(aviso)
                p.setdefault("avisos", []).append(aviso)
            PQ.aplicar(arm, p)
            bpy.context.view_layer.update()
    p["contato"] = sorted(alc)                   # arm with hand on something: the refiner does not open that arm
    livres = tuple(l for l in ("E", "D") if l not in alc)
    if livres:
        p = afastar_do_corpo(arm, malha, p, livres)
    return p


def espelhar(pose):
    """The same pose with the other side (.E <-> .D; in the trunk, tilts and rotates to the other side)."""
    p = copy.deepcopy(pose)
    j = {}
    for k, v in pose.get("juntas", {}).items():
        if k.endswith(".E"):
            j[k[:-2] + ".D"] = list(v)
        elif k.endswith(".D"):
            j[k[:-2] + ".E"] = list(v)
        else:
            j[k] = [v[0], -v[1], -v[2]]
    p["juntas"] = j
    p["maos"] = {("D" if k == "E" else "E"): v for k, v in pose.get("maos", {}).items()}
    if "rosto" in p and "olhar" in p["rosto"]:
        p["rosto"]["olhar"] = [-p["rosto"]["olhar"][0], p["rosto"]["olhar"][1]]
    return p


def misturar(a, b, t):
    """Half-term between two poses (t from 0 to 1); expressions exchange in half."""
    return PQ._mistura(a, b, t)

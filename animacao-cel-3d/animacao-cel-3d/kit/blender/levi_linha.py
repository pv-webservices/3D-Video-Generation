"""Time line of "The rivet" after the pilot (levi/planos.md, 9 to 29), in frames at 24 q/s.

Each group is a scene prepared and rendered alone (levi_filme.py); `uso` is the piece that enters the film (before
his is the pack: who has already walked, the door that has already opened)
Group frames; levi_montar.py joins the pilot and groups in this order.
"""

FPS = 24

GRUPOS = {
    # Refine v2: the pilot remade (1 to 8 planes of levi/refino_v2.md), a scene only in the tailoring
    "p1": {"n": 448, "uso": (0, 448), "cenario": "alfaiataria",
           "tomadas": [("T1 Jacob unwinds the canvas on the counter", 0, 72, 1),
                       ("T2 close: look at us, half a bitter smile", 72, 126, 2),
                       ("T3 camera backs: tailor shop; bell rings, he looks at the door", 126, 192, 3),
                       ("T4 she comes in with her pants wrapped in her hand", 192, 248, 4),
                       ("T5 over his shoulder: she shows his pants torn and complains", 248, 326, 5),
                       ("T6 from her front, from the top: lifts the sucker and hits the counter", 326, 346, 6),
                       ("T6b her finger on the canvas; Jacob looks", 346, 378, 6.5),
                       ("T7 insert: her hand drops three coins", 378, 424, 7),
                       ("T8 close: Jacob looks at coins, surprised", 424, 448, 8)],
           "legendas": [(0, 72, "You must be wearing something I invented."),
                        (72, 126, "Except she's got another man's name on her."),
                        (126, 192, "My name is Jacob Davis, a tailor in Reno."),
                        (192, 248, "One day a woman came into the store."),
                        (248, 326, "Her husband was a big guy and he ended up with all his pants."),
                        (326, 378, "She wanted a strong one."),
                        (378, 424, "And he paid three dollars in advance.")],
           "cartelas": [(196, 240, "Reno, Nevada")],      # v2h: in the 4 plane (empty ceiling); in the 3 it fell on the sign
           # v2c: sounds in the frames of the remade animation (the pants open in 258, shakes on 284, embola in 320; the tapa no
           # 338; the finger leans on 350 and 358). v2g: the hand is splattered down and lands the coins on the counter at ~392-393
           "sons": [("relogio", 0, 448), ("rolo", 6, 58), ("rangido", 175), ("sininho", 178), ("rua", 176, 448, -30),
                    ("passos", "cliente"), ("pano", 258), ("pano", 284), ("pano", 320), ("tapa", 338),
                    ("toc_leve", 350), ("toc_leve", 358), ("moeda", 392), ("moeda", 393), ("moeda", 395)]},
    "r09": {"n": 100, "uso": (8, 100), "cenario": "alfaiataria",
            "tomadas": [("T9 Jacob thinking, look at the desk", 8, 56, 9),
                        ("T9b the horse blanket with riveted straps", 56, 100, 9.5)],
            "legendas": [(8, 100, "I had some copper rivets I used on the horse blankets.")],
            "sons": [("relogio", 8, 100), ("ting", 84)]},
    "r10": {"n": 94, "uso": (0, 94), "cenario": "alfaiataria",
            "tomadas": [("T10 Jacob hammers the corner of his pocket", 0, 40, 10),
                        ("T10b close: the rivet beaten and his hand", 40, 64, 10.5),
                        ("T11 the rivet shines (macro)", 64, 94, 11)],
            "legendas": [(0, 64, "And I stuck them in the corners of their pockets.")],
            "sons": [("relogio", 0, 94), ("toc_leve", 14), ("zunido", 35), ("toc", 40), ("ting", 80)],
            "clarao": 94},                        # the flash peak in the first table of the next plane
    "r12": {"n": 80, "uso": (8, 80), "cenario": "alfaiataria",
            "tomadas": [("T12 the rivet on the hip of the big guy (married cut)", 8, 17, 12),       # (v9e: 22 -> 17)
                        ("T12b he squats and rises; the woman satisfied", 17, 80, 12.5)],
            "legendas": [(8, 80, "The pants didn't tear.")],
            "sons": [("relogio", 8, 80), ("pano", 44), ("pano", 56)]},
    "r13": {"n": 62, "uso": (10, 62), "cenario": "alfaiataria",
            "tomadas": [("T13 the colleague comes in and points out the big guy's pants", 10, 62, 13)],
            "legendas": [(10, 62, "Here comes his partner.")],
            "sons": [("sininho", 10), ("rua", 10, 62), ("passos", "magro")]},
    "r14": {"n": 106, "uso": (28, 106), "cenario": "alfaiataria",
            # (v9e) the longest 14 stack frames: each pull lasts 14 frames (cross the edge in 2)
            "tomadas": [("T14 the old man enters", 28, 50, 14), ("T14b Pile of pants decreases", 50, 106, 14.5)],
            "legendas": [(28, 106, "Then another one.")],
            "sons": [("sininho", 28), ("sininho", 74), ("rua", 28, 50), ("passos", "velho"),
                     ("pano", 56), ("pano", 84)]},
    "r15": {"n": 64, "uso": (0, 64), "cenario": "alfaiataria",
            "tomadas": [("T15 from outside: Jacob behind the glass with the sign, look at the street", 0, 26, 15),
                        ("T15b from his point of view: the store opposite with the trousers copied and the poster", 26, 64, 15.5)],
            "legendas": [(0, 64, "And the other tailors started copying me.")],
            "sons": [("rua", 0, 64, -25), ("cascos", 4, 64)]},
    # (v9e, 5th round: the hand drops the lid and leaves; the T17 won 8 frames for the coin to stay ~20 alone)
    # (5nd past, medium 4: the insert opened with its hand in the middle of the reach and the beard in the corner) cuts in q48 and q98: the
    # T17 opens with the handle already on the lid, the captions change in the cut and the coin wins 4 frames alone
    "r16": {"n": 128, "uso": (8, 128), "cenario": "alfaiataria",
            "tomadas": [("T16 over the shoulder: the patent application in his hands", 8, 48, 16),
                        ("T17 his hand opens the cash box: a coin", 48, 98, 17),
                        ("T18 shoulders fall", 98, 128, 18)],
            # (v9e: 18,7 and 16,3 characters/s; the caption can cross the cut)
            "legendas": [(8, 48, "I needed a patent."), (48, 98, "And I didn't have any paperwork money.")],
            "sons": [("relogio", 8, 128), ("papel", 10), ("rangido", 52)]},
    "r19": {"n": 96, "uso": (0, 96), "cenario": "alfaiataria",
            # (v9e) a single plan: the top insert (T19b) came out, was behind his head; the phrase in two subtitles
            # (3 lines covered the card), divided by the number of letters (16-17 characters per second)
            "tomadas": [("T19 Jacob writes the letter; the camera arrives at the supplier's burden", 0, 96, 19)],
            "legendas": [(0, 68, "So I wrote to the man who sold me the fabric,"), (68, 96, "San Francisco.")],
            "sons": [("relogio", 0, 96), ("pena", 6, 32), ("pena", 42, 70)]},
    # (v9e, 10th pass: both hands come out of the table and go to the belly after the slap; 8 extra frames for the
    # passages fit without jumping and the end last with the nod)
    "s20": {"n": 210, "uso": (0, 210), "cenario": "escritorio",
            "tomadas": [("T20 San Francisco: the bay, the hill and the fog through the window", 0, 44, 20),
                        ("T20b Levi unfolds the card", 44, 92, 20.5),
                        ("T21 Levi reads, surprises, thinks, smiles, knocks on the table and accepts", 92, 210, 21)],
            "legendas": [(44, 92, "His name was Levi Strauss."),
                         # (v9e: 3 lines covered the card; with 2, hands) three subtitles of one line each
                         # (8th past: the legend covered the hand raised in q171-q177) the sentence ends in 170 and the
                         # "He accepted." enters the beat; all ≤ 17 characters per second
                         (92, 118, "I proposed: he paid"), (118, 133, "the paperwork"),
                         (133, 170, "And the rank was both."),
                         (178, 210, "He said yes.")],
            "cartelas": [(4, 42, "San Francisco — 1872")],
            "sons": [("gaivota", 6), ("gaivota", 30), ("papel", 50), ("escritorio", 44, 210), ("papel", 146),
                     ("tapa", 180)]},
    "s23": {"n": 92, "uso": (26, 92), "cenario": "armazem",
            "tomadas": [("T23 Jacob arrives in a suitcase at the gate of the shed, admired", 26, 48, 23),
                        ("T23b the shed: the tables, the beams, the rolls (the look of it)", 48, 68, 23.3),
                        ("T23c Levi with open arms", 68, 92, 23.6)],
            "legendas": [(26, 92, "And he even asked me to take care of the production.")],
            "sons": [("armazem", 26, 92), ("passos", "jacob")]},
    # (v9e, 5th round: the hand now opens on the cable and rises before leaving; the close won 8 frames for the seal to stay ~10
    # frames alone at the end, rule 73)
    "s24": {"n": 64, "uso": (0, 64), "cenario": "escritorio",
            "tomadas": [("T24 Levi stamps the patent", 0, 28, 24), ("T24b the patent seal", 28, 64, 24.5)],
            "legendas": [(0, 64, "Soon afterward,\nthe patent was granted.")],   # (5nd: no "goes out." alone on the 2nd line)
            "sons": [("escritorio", 0, 64), ("carimbo", 28)]},
    "s25": {"n": 68, "uso": (6, 68), "cenario": "armazem", "entardece": (6, 68),
            "tomadas": [("T25 Jacob on the cutting table", 6, 68, 25)],
            "legendas": [(6, 52, "I stayed there until the end of my life.")],
            "sons": [("armazem", 6, 68), ("maquinas", 6, 68), ("tesoura", 30)]},
    "s27": {"n": 48, "uso": (0, 48), "cenario": "fachada",
            "tomadas": [("T27 the board on the facade", 0, 48, 27)],
            "legendas": [(0, 48, "The pants got his name.")],
            "sons": [("rua", 0, 48, -25), ("cascos", 0, 48), ("gaivota", 20)]},
    "s28": {"n": 62, "uso": (6, 62), "cenario": "armazem",
            "tomadas": [("T28 Jacob looks in his pants pocket", 6, 62, 28)],
            "legendas": [(6, 62, "But look at the corner of your pants pocket.")],
            "sons": [("armazem", 6, 62)]},
    "s29": {"n": 86, "uso": (0, 84), "cenario": "jeans",
            "tomadas": [("T29 the rivet of today's pants", 0, 84, 29)],
            "legendas": [(0, 38, "The rivet is mine.")],
            "sons": [("ting", 30), ("acorde", 84)]},
}
ORDEM = ["r09", "r10", "r12", "r13", "r14", "r15", "r16", "r19", "s20", "s23", "s24", "s25", "s27", "s28", "s29"]
PRETO_FINAL = 72                                 # Black frames at the end (the chord sounds; the card)
CARTELA_FINAL = ("Jacob Davis", "(1831–1908)")    # on black (date checked: Wikipedia; Levi Strauss & Co.)


def duracao():
    q = sum(GRUPOS[g]["uso"][1] - GRUPOS[g]["uso"][0] for g in ORDEM)
    return q, q / FPS


if __name__ == "__main__":
    q, s = duracao()
    print(f"9-29 plans: {q} tables = {s:.1f} s; with pilot (390) and black ({PRETO_FINAL}): "
          f"{(q + 390 + PRETO_FINAL) / FPS:.1f} s")

"""Time line of the two 10s tests of the style library (desenho_em_codigo/tests/), in frames at 24 q/s.

Each group is a scene prepared and rendered alone (testes_filme.py); testes_montar.py joins the groups of each
test with the caption IN THE REFERENCE STYLE (yellow, thick, dark contour, 2 to 4 words at a time, in the third of
The subtitles, sounds and shots are in GROUP frames.

narration text: only what the check confirmed (desenho_em_codigo/testes/fatos.md).
  - Popsicle: "Frank Epperson said that as a boy he left a refreshment outside
    In 1924, he won the rank." ("counted": the night of 1905 is only his account; "left", not "forgotten";
    without "Popsicle", which is brand; the mother at the door is dramatization of ours, no source quotes)
  "Percy Spencer worked on radar, and one day the candy in his pocket melted
    It burst. In 1945, he asked for the patent." "the candy" was not chocolate; the year is patent; the boy who goes
    to seek corn is in the 1958 report)
"""

TESTES = {
    # "cartel": (name, years, tables) — the coded closing at the end of assembly (testes_montar), without rendering
    "picole": {"grupos": ["picole_noite", "picole_manha"], "titulo": "The refreshment that froze",
               "cartela": ("Frank Epperson", "1894–1983", 45)},
    "micro": {"grupos": ["micro"], "titulo": "The candy that melted in his pocket",
              "cartela": ("Percy Spencer", "1894–1970", 45)},
    "vidro": {"grupos": ["vidro"], "titulo": "The glass that didn't shatter"},
}

GRUPOS = {
    "picole_noite": {
        "n": 150, "cenario": ("varanda", {"hora": "noite"}),
        # (v8) he moves the handrail (one hand on the glass, the other on the toothpick), the mother calls on a plane of her own, and the insert
        # Shows the hand leaving the glass on the banister and then the snow and frost
        "tomadas": [("T1 night: the boy stirs the refreshment on the balcony railing", 0, 54, 1),
                    ("T2 the mother calls the door: come inside", 54, 100, 2),
                    ("T3 insert: he leaves the glass on the rail and leaves", 100, 122, 3),
                    ("T3b at night: snow and frost in the glass, from inside the balcony", 122, 150, 4)],
        "legendas": [(0, 28, "Frank Epperson counted"), (28, 54, "that, as a boy,"),
                     (56, 84, "left a refreshment"), (98, 120, "Outside."), (124, 150, "In the morning,")],
        "sons": [("noite", 0, 150), ("mexer", 6, 84), ("pousa", 106), ("geada", 122, 146), ("chicote", 145)],
        "borrao": {146: 12, 147: 34, 148: 70, 149: 110},       # whip for the morning (testes_filme.CHICOTE_PN)
        # depth blur (Red E5): (from, up to, mode, radius in px to 1080) — masks of testes_filme "masker"
        "desfoque": [(54, 100, "fundo", 12), (100, 150, "fundo", 12)],
    },
    "picole_manha": {
        # (06/12, 15 s) the close is 0.6 s longer and enters the T6: it raises the popsicle next to the face and admires it; the
        # cartel with the name closes (testes_montar, TESTS["picole"]["cardella"])
        "n": 165, "cenario": ("varanda", {"hora": "manha"}),
        "tomadas": [("T4 morning: he pulls the toothpick and the refreshment comes out frozen", 0, 45, 4),
                    ("T5 close: the popsicle in hand, astonishment and smile", 45, 105, 5),
                    ("T6 he raises the Popsicle next to his face and smiles", 105, 165, 6)],
        "legendas": [(0, 26, "It was frozen"), (26, 45, "on the stick."), (50, 76, "In 1924,"),
                     (76, 104, "You've won the rank."), (108, 134, "He called it"), (134, 164, "Epsicle.")],
        "sons": [("manha", 0, 165), ("gelo", 20), ("sorriso", 62), ("sorriso", 132)],
        "borrao": {0: 110, 1: 70, 2: 34, 3: 12},
        "desfoque": [(0, 45, "fundo", 8), (45, 105, "fundo", 16), (105, 165, "fundo", 14)],
    },
    "micro": {
        "n": 315, "cenario": ("laboratorio", {}),
        # (v8) a clear action by plane (blind reading of v7): turns on the machine, the candy melts in the pocket, the bag goes to
        # the front of the plate, the burst, the laughter
        "tomadas": [("T1 Percy pulls the lever: the radar machine turns on and releases waves", 0, 56, 1),
                    ("T2 the waves pass through it: take out the melted candy and look at the dish", 56, 112, 2),
                    ("T3 leaves the candy on the top and puts the bag of corn in front of the dish", 112, 160, 3),
                    ("T4 insert: the waves hit the bag, it greenhouses and bursts", 160, 206, 4),
                    ("T5 Percy laughs, the popcorn flying", 206, 256, 5),
                    # (06/12, 15 s) the clasp: from the bottom, the whole machine and it looking up at the top of it; then the card
                    ("T6 Percy looks at the top of the machine: the first oven was 1,8 meter", 256, 315, 6)],
        "legendas": [(0, 28, "Percy Spencer"), (28, 56, "He worked on radar."), (62, 88, "One day, the sweet"),
                     (88, 112, "in the pocket melted."), (116, 150, "He tested popcorn:"), (176, 204, "estourou."),
                     (208, 230, "In 1945,"), (230, 255, "He asked for the patent."), (258, 272, "In 1947,"), (272, 290, "the first oven"),
                     (290, 314, "It was 1,8 meter.")],
        "sons": [("alavanca", 22), ("zumbido", 24, 315), ("pegajoso", 86), ("papel", 137), ("papel", 168),
                 ("pipocas", 176, 226)],
        "desfoque": [(56, 160, "fundo", 8), (160, 206, "fundo", 14), (206, 256, "fundo", 7), (256, 315, "fundo", 5)],
    },
    # (06/12, redone after loss of files) the opening of 15 s of "The glass that did not shatter": Paris, 1903, the
    # chemical Édouard Bénédictus drops a glass balloon; it cracks but does not break (the film of colode
    # dry inside held the pieces) — the beginning of laminated glass (patent 1909). An action by plan.
    "vidro": {
        "n": 360, "cenario": ("laboratorio", {}),
        # (2nd test) the T2 -> T3 cut is in action: the balloon exits below the T2 and enters over the insert and beats; the T4
        # is an ellipse (he has already taken the balloon from the ground and holds it in the palm: cracks and film)
        "tomadas": [("T1 Édouard examines a glass balloon raised against light; Henri next door", 0, 110, 1),
                    ("T2 the balloon slips from the hand and falls; it scares itself", 110, 132, 2),
                    ("T3 insert: the balloon hits the floor, cracks and stays whole", 132, 226, 3),
                    ("T4 it holds the balloon cracked in the palm and looks at the film from the inside", 226, 300, 4),
                    ("T5 the face of Édouard: the idea", 300, 360, 5)],
        "legendas": [(0, 30, "Paris, 1903."), (30, 62, "Édouard Bénédictus"), (62, 90, "It was chemical."),
                     (90, 110, "One day,"), (110, 140, "a balloon fell."), (146, 176, "Rachou..."),
                     (176, 226, "But it didn't."), (232, 264, "Inside, there was"),
                     (264, 300, "a dry film."), (304, 332, "It was the beginning"), (332, 360, "from the safety glass.")],
        "sons": [("manha", 0, 360), ("pousa", 136), ("gelo", 137), ("sorriso", 312)],
        "desfoque": [(0, 132, "fundo", 8), (132, 226, "fundo", 14), (226, 300, "fundo", 10), (300, 360, "fundo", 8)],
    },
}

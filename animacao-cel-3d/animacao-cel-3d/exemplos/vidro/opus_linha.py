"""Time line of "The glass that does not shatter" remade by Opus 5.5 (comparison with Neon), in frames to 24 q/s.

What is IGUAL to Neon (vidro_linha.py "PRO v5", his final video script, v8): the 14 taken and where each
the subtitles (text and frames), sounds (type and frame), the blur of the whip between the two scenes, the
blur bands and light beams. What is OUR: the staging, camera, objects and scenery (opus_filme.py,
opus_cenario.py, opus_objetos.py), written without opening his code.

Two groups (scenes) of 360 frames, prepared and rendered by opus_filme.py alone, mounted by opus_montar.py.
Subtitles, sounds and shots are in GROUP frames.

Facts (desenho_em_codigo/vidro/fatos.md): Édouard Bénédictus (1878–1930); the drop of the vial in 1903 is his report;
the french patent is 1909; Henri is dramatization (no source quotes the colleague).
"""

FILME = {"grupos": ["opus_acidente", "opus_teste"], "titulo": "Glass that doesn't shatter"}

GRUPOS = {
    "opus_acidente": {
        "n": 360, "cenario": ("laboratorio_paris", {"hora": "tarde"}),
        "tomadas": [("General T1: Édouard notes in the notebook, reaches hasty and bumps into the bottle", 0, 56, 1),
                    ("T2 close: the scare", 56, 84, 2),
                    ("T3 insert on the floor: the vial falls, cracks whole and does not drop a shard", 84, 138, 3),
                    ("T4 médio 3/4: ele agacha, pega o frasco pelo gargalo e ergue", 138, 190, 4),
                    ("T5 close: the idea (turn the bottle in the sunbeam and smile)", 190, 252, 5),
                    ("T6 macro: the film dry inside the glass", 252, 298, 6),
                    ("Medium T7: Lands the bottle and the camera rises on the whip", 298, 360, 7)],
        "legendas": [(0, 24, "One day, Bénédictus"), (24, 54, "dropped a bottle"), (56, 82, "in the lab."),
                     (88, 120, "The glass cracked all over,"), (120, 138, "but it didn't"), (166, 190, "A piece."),
                     (194, 222, "Inside, there was"), (222, 252, "a dry film"), (256, 294, "plastic."),
                     (304, 350, "He's got this movie on tape")],
        "sons": [("sala", 0, 360), ("esbarra", 38), ("susto", 57), ("vidro_racha", 87), ("passo_leve", 144),
                 ("pega_vidro", 160), ("brilho", 224), ("brilho", 268), ("pousa_vidro", 316), ("chicote", 353)],
        "borrao": {354: 16, 355: 42, 356: 78, 357: 112, 358: 132, 359: 136},
        # (from, until, mode, radius in px to 1080) — masks of opus_filme "masker"
        "desfoque": [(56, 84, "fundo", 14), (84, 138, "fundo", 8), (138, 190, "fundo", 8), (190, 252, "fundo", 13),
                     (252, 298, "fundo", 12),
                     (298, 354, "fundo", 8)],
        # 2D light beams (sunbeams in dust): (from, up to, force)
        # (Judge v1) The strongest T5 beam (0,05 of Neon was weak for "the vial in the sunbeam" with our beams)
        "feixes": [(0, 56, 0.13), (138, 190, 0.06), (190, 252, 0.10)],
    },
    "opus_teste": {
        "n": 360, "cenario": ("laboratorio_paris", {"hora": "dourada"}),
        "tomadas": [("T8 two: Édouard sits the plate on the pant; Henri swings the head, skeptical", 0, 62, 8),
                    ("Average T9: Édouard shots the hammer lying and lifts", 62, 114, 9),
                    ("T10 close: the Henri panic (sweatdrop)", 114, 144, 10),
                    ("T11 insert: hammered; plate cracks in star and hand forehead", 144, 206, 11),
                    ("T12 close: Henri looks again (double-take)", 206, 244, 12),
                    ("T13 two profile in the window: Édouard lifts the whole plate, Henri points", 244, 306, 13),
                    ("T14 close final: Édouard smiles presenting the glass", 306, 360, 14)],
        "legendas": [(8, 36, "between two plates"), (36, 62, "glass."), (66, 110, "Hit the hammer."),
                     (162, 184, "It's broken again,"), (184, 206, "No shrapnel."), (208, 226, "In 1909,"),
                     (226, 244, "patenteou"), (248, 276, "the laminated glass."), (276, 306, "It's the glass that holds"),
                     (310, 356, "The windshield to this day.")],
        "sons": [("sala", 0, 360), ("pousa_vidro", 28), ("pega_martelo", 82), ("susto", 118), ("martelada_vidro", 160),
                 ("pega_vidro", 194), ("espanto", 218), ("ergue_chapa", 258), ("acorde_final", 314), ("brilho", 322)],
        "borrao": {0: 130, 1: 92, 2: 52, 3: 24, 4: 10, 5: 4},
        "desfoque": [(62, 114, "fundo", 9), (114, 144, "fundo", 12), (144, 206, "fundo", 11), (206, 244, "fundo", 13),
                     (306, 360, "fundo", 10)],
        "feixes": [(6, 62, 0.08), (62, 114, 0.09), (244, 306, 0.14), (306, 360, 0.05)],
    },
}

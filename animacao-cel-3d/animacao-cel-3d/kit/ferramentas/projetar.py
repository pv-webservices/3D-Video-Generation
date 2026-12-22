"""Where a point of the world falls on the 9:16 frame of a camera (the same account of Blender: 36 mm sensor vertically,
1080x1920). It serves to put the camera in the caption account (rule 136) and not to drop character on the edge (rule 138).

    python3 projetar.py "<pos>" "<olha>" <lente> "<ponto1>" "<ponto2>" ...
    LEGENDA=caixa python3 projetar.py ...        # a caixa escura de 2 linhas (61-71%); padrão: a legenda amarela (74-84%)
    e.g. python3 projetar.py "(-1.80,2.75,1.58)""(-0.58,3.98,1.05)" 26 "(-1.08,4.30,1.55)"(-0.05,3.90,1.01)"
Output: each point in % of width and height (0,0 = top left corner) and falls into the caption box.
Caption range: one line 63-69%, two 61-71%, three 59-73% of height; width 9-85%.
"""
import math
import os
import re
import sys

W, H, SENSOR = 1080, 1920, 36.0


def vec(s):
    return [float(x) for x in re.findall(r"[-\d.]+", s)]


def proj(p, pos, olha, lente):
    f = [a - b for a, b in zip(olha, pos)]
    n = math.sqrt(sum(x * x for x in f))
    f = [x / n for x in f]
    r = [f[1], -f[0], 0.0]
    nr = math.sqrt(sum(x * x for x in r)) or 1.0
    r = [x / nr for x in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    v = [a - b for a, b in zip(p, pos)]
    xc, yc, zc = (sum(a * b for a, b in zip(v, e)) for e in (r, u, f))
    tv = (SENSOR / 2) / lente
    th = tv * W / H
    return (1 + (xc / zc) / th) / 2, (1 - (yc / zc) / tv) / 2


def main():
    pos, olha, lente = vec(sys.argv[1]), vec(sys.argv[2]), float(sys.argv[3])
    for s in sys.argv[4:]:
        x, y = proj(vec(s), pos, olha, lente)
        if os.environ.get("LEGENDA", "amarela") != "caixa":       # (plugin) default: the yellow caption to 74-84%
            caixa = "NA LEGENDA (amarela, 74-84%)" if 0.74 <= y <= 0.84 and 0.05 <= x <= 0.95 else ""
        else:                                                      # LEGENDA=box: the dark box of 2 lines to 61-71%
            caixa = "NA LEGENDA (caixa, 2 linhas)" if 0.61 <= y <= 0.71 and 0.09 <= x <= 0.85 else ""
        fora = "FORA DO QUADRO" if not (0 <= x <= 1 and 0 <= y <= 1) else ""
        print(f"{s}: {x * 100:5.1f}% x {y * 100:5.1f}%  {caixa}{fora}")


if __name__ == "__main__":
    main()

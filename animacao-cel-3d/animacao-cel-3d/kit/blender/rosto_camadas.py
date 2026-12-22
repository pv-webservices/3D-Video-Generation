"""2D face on the head 3D, step 2: draw the face layers on the front projection (1024 px = the square
rosto_mapa.py), in the reference dash (color plated #141016,).
For each character:
  <n>_olhos.png erases the painted eyes (skin) and draws the white eye with contour
  * _branco.png white mask (pupils only appear inside it)
  <n>_pupilas.png pupils in neutral position (shader displaces)
  <n>_fechado.png closed eyelids (sniff)
  * _boca.png open mouth (scream), deleting the painted mouth
python3 rosto_camadas.py"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

PASTA = Path(__file__).parent / "rosto"
N = 1024
TINTA = (20, 16, 22, 255)
BRANCO = (246, 240, 228, 255)

PERSONAGENS = {
    # eyes: center (x, y) in px of projection, half width, half height, slope (degrees, + = outside corner rises)
    "policial": {"olhos": [((348, 548), 50, 17, -10), ((624, 548), 50, 17, 10)], "pupila": 10,
                 "pele_em": (300, 610), "boca": None, "espessura": 7},
    "menino": {"olhos": [((378, 497), 44, 20, 0), ((586, 493), 44, 20, 0)], "pupila": 9,
               "pele_em": (420, 610), "boca": ((470, 688), 52, 34), "espessura": 6, "cabelo_na_frente": True},
    # Remade boy in pose A (29/11/2026): projection of rosto_mapa.py on tripo_recebidos/menino_rig_apose.glb
    "menino2": {"olhos": [((380, 558), 46, 20, 0), ((597, 562), 46, 20, 0)], "pupila": 9,
                "pele_em": (480, 680), "boca": ((478, 736), 50, 32), "espessura": 6, "cabelo_na_frente": True},
}


def amendoa(c, a, b, incl, n=40):
    """Almond eye contour: upper arch higher than the bottom."""
    cx, cy = c
    t = math.radians(incl)
    pts = []
    for i in range(n + 1):
        u = math.pi * i / n
        x, y = -a * math.cos(u), -b * math.sin(u)             # top arch
        pts.append((x, y))
    for i in range(1, n):
        u = math.pi * i / n
        x, y = a * math.cos(u), b * 0.75 * math.sin(u)        # lower arch, shallower
        pts.append((x, y))
    out = []
    for x, y in pts:
        out.append((cx + x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)))
    return out


def tinta_linha(dr, pts, w, fechar=False):
    seq = pts + ([pts[0]] if fechar else [])
    dr.line(seq, fill=TINTA, width=w, joint="curve")
    for x, y in (seq[0], seq[-1]):
        dr.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=TINTA)


def camadas(nome, cfg):
    base = Image.open(PASTA / f"{nome}_frente.png").convert("RGB")
    pele = base.getpixel(cfg["pele_em"]) + (255,)
    w = cfg["espessura"]
    olhos = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    branco = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    pupilas = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    fechado = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    do, db, dp, df = (ImageDraw.Draw(x) for x in (olhos, branco, pupilas, fechado))
    for (c, a, b, incl) in cfg["olhos"]:
        # erases the eye painted with skin, slightly larger than the new eye
        do.ellipse([c[0] - a * 1.35, c[1] - b * 1.9, c[0] + a * 1.35, c[1] + b * 1.7], fill=pele)
        contorno = amendoa(c, a, b, incl)
        do.polygon(contorno, fill=BRANCO)
        db.polygon(contorno, fill=(255, 255, 255, 255))
        tinta_linha(do, contorno[:41], int(w * 1.3))           # thicker upper eyelid
        tinta_linha(do, contorno[40:] + [contorno[0]], max(2, w // 2))
        r = cfg["pupila"]
        dp.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=TINTA)
        # closed: skin above the whole eye and the line of lashes curved downwards
        df.ellipse([c[0] - a * 1.35, c[1] - b * 1.9, c[0] + a * 1.35, c[1] + b * 1.7], fill=pele)
        cilios = []
        for i in range(21):
            u = i / 20
            x = -a + 2 * a * u
            y = b * 0.45 * math.sin(math.pi * u)
            t = math.radians(incl)
            cilios.append((c[0] + x * math.cos(t) - y * math.sin(t), c[1] + x * math.sin(t) + y * math.cos(t)))
        tinta_linha(df, cilios, int(w * 1.3))
    if cfg.get("cabelo_na_frente"):
        # thick hair lock in front of the eye: wide dark (the thin trace of the eye disappears in morphological opening)
        cinza = base.convert("L")
        escuro = cinza.point(lambda v: 255 if v < 45 else 0)
        mecha = escuro.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(11))
        # only counts as hair the dark attached to the hair (the painted iris is a loose spot and does not enter)
        ImageDraw.floodfill(mecha, (512, 120), 128)
        livre = mecha.point(lambda v: 0 if v == 128 else 255)
        for img in (olhos, pupilas, fechado):
            a = img.getchannel("A")
            img.putalpha(Image.composite(a, Image.new("L", a.size, 0), livre))
    olhos.save(PASTA / f"{nome}_olhos.png")
    branco.filter(ImageFilter.MinFilter(3)).save(PASTA / f"{nome}_branco.png")
    pupilas.save(PASTA / f"{nome}_pupilas.png")
    fechado.save(PASTA / f"{nome}_fechado.png")
    if cfg["boca"]:
        (bx, by), ba, bb = cfg["boca"]
        boca = Image.new("RGBA", (N, N), (0, 0, 0, 0))
        dbo = ImageDraw.Draw(boca)
        dbo.ellipse([bx - ba * 1.25, by - bb * 0.9, bx + ba * 1.25, by + bb * 0.9], fill=pele)   # erases the painted mouth
        forma = [(bx + ba * math.cos(u) * (1 - 0.15 * math.sin(u)), by + bb * 0.75 * math.sin(u) + (6 if math.sin(u) > 0 else 0))
                 for u in [2 * math.pi * k / 48 for k in range(48)]]
        dbo.polygon(forma, fill=(110, 30, 40, 255))
        dbo.polygon([(x, min(y, by - bb * 0.35)) for x, y in forma if y < by], fill=(246, 240, 228, 255))  # Top teeth
        lingua = [(bx + ba * 0.55 * math.cos(u), by + bb * 0.45 + bb * 0.22 * math.sin(u)) for u in [math.pi * k / 20 for k in range(21)]]
        dbo.polygon(lingua, fill=(214, 96, 104, 255))
        tinta_linha(dbo, forma, w, fechar=True)
        boca.save(PASTA / f"{nome}_boca.png")
    print("layers of", nome, "pele", pele[:3])


if __name__ == "__main__":
    for nome, cfg in PERSONAGENS.items():
        camadas(nome, cfg)

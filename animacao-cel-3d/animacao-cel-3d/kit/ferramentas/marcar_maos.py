"""Single-label the finger joints in the hand view that the rig_base.py makes (`folha`) instead of hand-marking.

    python3 marcar_maos.py <prefixo> [saia]       # ex.: picole_mae saia
read blender/base_anim/< prefix>_mao_E.png, _mao_D.png (1000 px, light hand on black)
write blender/base_anim/< prefix>_maos.json (the format that rig_base.py reads: pulse + 4 points per finger + view)
      blender/base_anim/<prefix>_maos_conferir.png (marks above the two views: LOOK before mounting)

As you think ( pose A asks for the five fingers apart, then the silhouette suffices):
  1. Hand silhouette = the largest piece with skin color (smear and shirt fist stand out); the forearm is what
     leans on the edge of the image (hand without forearm in sight: the narrow side of the main axis);
  2. handle = the narrowest point between the middle of the hand and the edge, in the direction of the forearm;
  3. tips = the five maximums of the distance to the center of the palm along the contour (outside the forearm);
  4. valleys = the deepest point of the contour between two neighboring ends;
  5. thumb = the tip of the end of the row with the valley closest to the fist;
  6. base of each finger in the straight wrist -> tip (indicator 52%, medium 50%, ring 52%, minimum 59%, thumb 36%);
     the middle joins the 43,7% and tip to 77,4% base -> tip (point 40,7% and 75,5%): measured proportions in the
     16 hands marked at the hand of Levi, the boy and the policeman; each point is centered on the width of the finger when the
     There is a width of one finger;
  7. view (palm or back) by the side on which the thumb is (left hand palm: thumb to the right of one looking
     from fist to fingers).
If the conference shows point off finger, hand correct on JSON (the coordinates are pixels of view).
"""
import json
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

BASE = Path(__import__("os").environ.get("DESENHO_BLENDER", Path(__file__).resolve().parents[1] / "blender")) / "base_anim"
DEDOS = ("Thumb", "Index", "Middle", "Ring", "Pinky")


MODO_SIL = {"modo": "pele"}


def silhueta(img):
    a = np.asarray(img.convert("RGB")).astype(float)
    soma = a.sum(axis=2) + 1.0
    rc, bc = a[..., 0] / soma, a[..., 2] / soma
    if MODO_SIL["modo"] == "pele":
        # skin (pink, salmon, brunette): dominant red in color without shine; white sleeve, blue or gray stays out
        m = ((a.max(axis=2) > 22) & (rc > 0.36) & (rc - bc > 0.06)).astype(np.uint8)
    else:
        m = (a.max(axis=2) > 22).astype(np.uint8)          # All that is not black background
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == k).astype(np.uint8)
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cheio = np.zeros_like(m)
    cv2.drawContours(cheio, cont, -1, 1, -1)
    return cheio, max(cont, key=cv2.contourArea)[:, 0, :].astype(float)


def largura(m, p, d, maxr=200):
    """Points of silhouette edge from p, in both directions perpendicular to d; returns (half, width)."""
    nrm = np.array([-d[1], d[0]])
    h, w = m.shape
    lados = []
    for s in (1, -1):
        r = 0
        while r < maxr:
            q = p + nrm * s * (r + 1)
            x, y = int(round(q[0])), int(round(q[1]))
            if not (0 <= x < w and 0 <= y < h) or not m[y, x]:
                break
            r += 1
        lados.append(r)
    meio = p + nrm * (lados[0] - lados[1]) / 2.0
    return meio, lados[0] + lados[1]


def marcar(img):
    m, c = silhueta(img)
    h, w = m.shape
    dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    # forearm: what touches the edge
    borda = np.zeros_like(m)
    borda[:6, :] = borda[-6:, :] = borda[:, :6] = borda[:, -6:] = 1
    ys, xs = np.nonzero(m & borda)
    if len(xs) == 0:
        # the forearm does not touch the edge: it is the tip of the silhouette farther from the side of the fingers (the main axis)
        # of silhouette; fingers are on the widest and cut side)
        yy0, xx0 = np.nonzero(m)
        pts0 = np.stack([xx0, yy0], 1).astype(float)
        cen0 = pts0.mean(0)
        u, sv, vt = np.linalg.svd(pts0 - cen0, full_matrices=False)
        eixo0 = vt[0]
        with np.errstate(all='ignore'):
            proj = (pts0 - cen0) @ eixo0
        lado_a = pts0[proj > np.percentile(proj, 80)]
        lado_b = pts0[proj < np.percentile(proj, 20)]
        # the forearm side is the narrowest (less spread perpendicular)
        perp = np.array([-eixo0[1], eixo0[0]])
        larga_a = np.ptp(lado_a @ perp)
        larga_b = np.ptp(lado_b @ perp)
        toque = lado_a.mean(0) if larga_a < larga_b else lado_b.mean(0)
    else:
        toque = np.array([xs.mean(), ys.mean()])
    # center of the palm: the thickest point of the silhouette far from the forearm
    yy, xx = np.mgrid[0:h, 0:w]
    longe = np.hypot(xx - toque[0], yy - toque[1]) > 0.35 * max(h, w) * 0.5
    dd = np.where(longe, dist, 0)
    py, px = np.unravel_index(int(np.argmax(dd)), dd.shape)
    palma = np.array([px, py], float)
    raio_palma = float(dist[py, px])
    ante = toque - palma
    ante /= np.linalg.norm(ante)
    # handle: walking from the middle of the palm to the forearm, the first point where the width falls below 72% of the
    # palm width (the forearm is thinner than the palm; the narrowest of all is on the edge of the image)
    _, larg0 = largura(m, palma, ante, maxr=400)
    punho = None
    L = np.linalg.norm(toque - palma)
    for t in np.linspace(raio_palma * 0.6, min(L - 10, raio_palma * 3.0), 160):
        meio, larg = largura(m, palma + ante * t, ante, maxr=400)
        if 0 < larg < 0.72 * larg0:
            punho = meio
            break
    if punho is None or np.linalg.norm(punho - palma) > 1.4 * raio_palma:   # wide sleeve: width does not fall
        punho, _ = largura(m, palma + ante * raio_palma * 1.0, ante, maxr=400)   # Median handmarks: 0,97 R
    # tips: maximum distance to the center of the palm along the contour, outside the forearm
    v = c - palma
    r = np.hypot(v[:, 0], v[:, 1])
    with np.errstate(all='ignore'):
        ang_ante = np.degrees(np.arccos(np.clip((v @ ante) / np.maximum(r, 1e-6), -1, 1)))
    candidato = (ang_ante > 55) & (r > raio_palma * 1.25)
    n = len(c)
    pontas = []
    janela = 25
    for i in range(n):
        if not candidato[i]:
            continue
        viz = [(i + k) % n for k in range(-janela, janela + 1)]
        if r[i] >= max(r[j] for j in viz):
            pontas.append(i)
    # suppression: tips less than 45 px each other saw one (gets further away)
    pontas.sort(key=lambda i: -r[i])
    escolhidas = []
    for i in pontas:
        if all(np.linalg.norm(c[i] - c[j]) > 45 for j in escolhidas):
            escolhidas.append(i)
        if len(escolhidas) == 5:
            break
    if len(escolhidas) < 5:
        raise SystemExit(f"I found it {len(escolhidas)} Fingertips (need 5): hand dial")
    # order along the contour, starting after the forearm
    ang = np.degrees(np.arctan2(v[escolhidas, 1], v[escolhidas, 0]))
    ref = math.degrees(math.atan2(ante[1], ante[0]))
    rel = [((a - ref) % 360) for a in ang]
    ordem = [escolhidas[k] for k in np.argsort(rel)]
    # valleys between neighboring ends: the point of the contour closest to the center of the palm between the two
    vales = []
    for a, b in zip(ordem, ordem[1:]):
        if (b - a) % n > n / 2:
            a, b = b, a
        idx = [(a + k) % n for k in range(((b - a) % n) + 1)]
        j = min(idx, key=lambda k: r[k])
        vales.append(c[j])
    # thumb: the tip of the end of the row whose valley is closer to the fist
    d0 = np.linalg.norm(vales[0] - punho)
    d1 = np.linalg.norm(vales[-1] - punho)
    if d1 < d0:
        ordem = ordem[::-1]
        vales = vales[::-1]
    pts = {nome: c[i] for nome, i in zip(DEDOS, ordem)}
    juntas = {}
    # measured proportions in the 16 hand-marked hands (Levi, boy, police): base of each finger on the straight
    # wrist -> tip; middle and tip joint along base -> tip
    FR_BASE = {"Index": 0.52, "Middle": 0.50, "Ring": 0.52, "Pinky": 0.59, "Thumb": 0.36}
    FR_JUNTA = {"dedo": (0.437, 0.774), "Thumb": (0.407, 0.755)}

    def recentrar(p, d, ref):
        """Place the point in the middle of the finger width if the width is of a finger only (up to 1.5x the tip)."""
        meio, lg = largura(m, p, d)
        return meio if 0 < lg <= 1.5 * ref else p

    for nome in DEDOS:
        tip = pts[nome]
        base = punho + (tip - punho) * FR_BASE[nome]
        d = tip - base
        d /= np.linalg.norm(d)
        _, ref = largura(m, base + (tip - base) * 0.85, d)
        a, b = FR_JUNTA["Thumb" if nome == "Thumb" else "dedo"]
        cadeia = [base if nome == "Thumb" else recentrar(base, d, ref)]
        for f in (a, b):
            cadeia.append(recentrar(base + (tip - base) * f, d, ref))
        cadeia.append(tip - d * 4.0)                      # the tip is 4 px inside the edge
        juntas[nome] = cadeia
    # view: thumb side relative to the wrist axis -> fingers
    eixo = juntas["Middle"][3] - punho
    lado_pol = juntas["Thumb"][3] - juntas["Pinky"][3]
    cruz = eixo[0] * lado_pol[1] - eixo[1] * lado_pol[0]
    return {"pulso": punho, "juntas": juntas, "cruz": float(cruz), "palma": palma, "vales": vales}


def main(prefixo, saia=False):
    saida = {"_leia": f"Juntas das mãos de {prefixo}, marcadas por marcar_maos.py sobre {prefixo}_mao_E/D.png "
                      "(1000 px). Cada dedo: base, junta do meio, junta da ponta, ponta."}
    folhas = []
    for lado in ("E", "D"):
        img = Image.open(BASE / f"{prefixo}_mao_{lado}.png")
        r = None
        for modo in ("pele", "claro"):                    # the skin separates the sleeve; if it fails, everything that is not black
            MODO_SIL["modo"] = modo
            try:
                r = marcar(img)
                break
            except SystemExit as e:
                print(f"[maos] {prefixo} {lado}: mode {modo} failed ({e})")
        if r is None:
            raise SystemExit(f"{prefixo} {lado}: handmark")
        # left palm: cross < 0 (y down); right palm: cross > 0
        if lado == "E":
            vista = "palma" if r["cruz"] < 0 else "costas"
        else:
            vista = "palma" if r["cruz"] > 0 else "costas"
        L = {"vista": vista, "pulso": [int(round(x)) for x in r["pulso"]]}
        for nome in DEDOS:
            L[nome] = [[int(round(p[0])), int(round(p[1]))] for p in r["juntas"][nome]]
        saida[lado] = L
        im = img.convert("RGB")
        dr = ImageDraw.Draw(im)
        px, py = L["pulso"]
        dr.ellipse((px - 10, py - 10, px + 10, py + 10), outline="red", width=4)
        cores = {"Thumb": "cyan", "Index": "yellow", "Middle": "lime", "Ring": "orange", "Pinky": "magenta"}
        for nome in DEDOS:
            p = L[nome]
            dr.line([tuple(q) for q in p], fill=cores[nome], width=4)
            for q in p:
                dr.ellipse((q[0] - 6, q[1] - 6, q[0] + 6, q[1] + 6), fill="red")
        for q in r["vales"]:
            dr.rectangle((q[0] - 5, q[1] - 5, q[0] + 5, q[1] + 5), outline="white", width=2)
        dr.text((20, 20), f"{prefixo} {lado} ({vista})", fill="white")
        folhas.append(im.resize((600, 600)))
    if saia:
        saida["saia"] = True
    json.dump(saida, open(BASE / f"{prefixo}_maos.json", "w"), indent=1)
    o = Image.new("RGB", (1200, 600))
    o.paste(folhas[0], (0, 0))
    o.paste(folhas[1], (600, 0))
    o.save(BASE / f"{prefixo}_maos_conferir.png")
    print(f"[maos] {prefixo}: E {saida['E']['vista']}, D {saida['D']['vista']} -> {prefixo}_maos.json "
          f"(conferir {prefixo}_maos_conferir.png)")


if __name__ == "__main__":
    main(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == "saia")

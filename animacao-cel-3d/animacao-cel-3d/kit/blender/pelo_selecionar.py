"""Middle step of pelo_branco.py (python3, outside Blender: needs the scicy). Choose the fur vertices
white by the DESIGN OWN: each visible vertex facing falls into a pixel of the approved design (the same view,
affine and projection flow: base_anim/design/<name>_vista.json, _par.json, _flow.npy); where the drawing is white
(shaving, mustache, hair on the side, eyebrow) is fur. The vertices hidden (the back of the ends, under the
beard) copy the visible neighbor closer.

    python3 pelo_selecionar.py levi_velho # reads base_anim/volume/levi_velho_pelo_in.npz, saves _by.npz
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree

AQUI = Path(__file__).parent
DESENHOS = {"levi_velho": AQUI.parent / "levi" / "elenco" / "apose_velho.png"}


def main(nome):
    d = np.load(AQUI / "base_anim" / "volume" / f"{nome}_pelo_in.npz")
    V = d["V"]
    vi, face_de_loop, tot = d["vi"], d["face_de_loop"], d["tot"]
    q = json.load(open(AQUI / "rosto" / f"{nome}_quadro.json"))
    L, c = q["lado"], np.array(q["centro"])
    vista = json.load(open(AQUI / "base_anim" / "desenho" / f"{nome}_vista.json"))
    par = json.load(open(AQUI / "base_anim" / "desenho" / f"{nome}_par.json"))
    fl = np.load(AQUI / "base_anim" / "desenho" / f"{nome}_fluxo.npy").astype(np.float32)
    des = np.asarray(Image.open(DESENHOS[nome]).convert("RGB")).astype(np.float32) / 255
    W, H = vista["res"]
    ppm = max(W, H) / vista["escala"]
    px = W / 2 + (V[:, 0] - vista["cx"]) * ppm
    py = H / 2 - (V[:, 2] - vista["cz"]) * ppm
    # front visible: z-buffer of vertices in a grid of 4 px (the frontmost is the smallest y)
    g = 4
    gx = np.clip((px / g).astype(int), 0, W // g - 1)
    gy = np.clip((py / g).astype(int), 0, H // g - 1)
    prof = np.full((H // g, W // g), np.inf)
    np.minimum.at(prof, (gy, gx), V[:, 1])
    prof = ndimage.minimum_filter(prof, size=3)
    vis = V[:, 1] <= prof[gy, gx] + 0.012
    if "N" in d.files:                    # and facing forward (the edge of the head passed the test)
        vis &= d["N"][:, 1] < -0.15
    xi = np.clip(px.astype(int), 0, W - 1)
    yi = np.clip(py.astype(int), 0, H - 1)
    A = np.array(par["vista_para_desenho"])
    ux, uy = px + fl[yi, xi, 0], py + fl[yi, xi, 1]
    dx = np.clip((A[0, 0] * ux + A[0, 1] * uy + A[0, 2]).astype(int), 0, des.shape[1] - 1)
    dy = np.clip((A[1, 0] * ux + A[1, 1] * uy + A[1, 2]).astype(int), 0, des.shape[0] - 1)
    # drawing color on a disc (3 px): the beard white has fine gray scratches in the middle
    cd = np.zeros((len(V), 3))
    for ox, oy in ((0, 0), (3, 0), (-3, 0), (0, 3), (0, -3)):
        cd += des[np.clip(dy + oy, 0, des.shape[0] - 1), np.clip(dx + ox, 0, des.shape[1] - 1)]
    cd /= 5
    mx, mn = cd.max(1), cd.min(1)
    sat = (mx - mn) / np.maximum(mx, 1e-6)
    # (The background of the drawing is a light gray similar to the cream of the hair: on the edge of the silhouette the vertex may fall
    # in it; this only happens away from the head, and the region below cuts: under and behind is jacket)
    branco_d = (mx > 0.70) & (sat < 0.22)
    rel = (V - c) / L
    regiao = (np.abs(rel[:, 0]) < 0.62) & (rel[:, 2] > -1.05) & (rel[:, 2] < 0.18) & (rel[:, 1] < 0.55)
    regiao &= rel[:, 1] < 0.32            # behind the ears the drawing does not show (nuca and collar of the jacket stay)
    sem = vis & branco_d & regiao
    # hidden (and side): the class of the nearest visible (up to 4 cm)
    idx_vis = np.nonzero(vis & regiao)[0]
    arv = cKDTree(V[idx_vis])
    esc = np.nonzero(~vis & regiao)[0]
    dist, j = arv.query(V[esc], k=1, distance_upper_bound=0.04)
    ok = np.isfinite(dist)
    sel = sem.copy()
    sel[esc[ok]] = sem[idx_vis[j[ok]]]
    # faces: most vertices; then closes small holes around the neighborhood
    nf = len(tot)
    fsel = np.bincount(face_de_loop, weights=sel[vi].astype(float), minlength=nf) >= 0.5 * tot
    regiao_f = np.bincount(face_de_loop, weights=regiao[vi].astype(float), minlength=nf) >= 0.5 * tot
    for _ in range(5):
        vs = np.zeros(len(V))
        np.add.at(vs, vi, fsel[face_de_loop].astype(float))
        frac_v = vs / np.maximum(np.bincount(vi, minlength=len(V)), 1)
        f_viz = np.bincount(face_de_loop, weights=frac_v[vi], minlength=nf) / tot
        fsel = (fsel | ((f_viz > 0.5) & regiao_f)) & ~(f_viz < 0.12)
    # cracks between the ends (turned to the side, away from a visible vertex): dark face or gray leaning on the
    # fur is also fur (skin is not dark brown; the jacket is under the beard, outside this cut)
    cor = d["cor"].astype(np.float64)
    cmx, cmn = cor.max(1), cor.min(1)
    csat = (cmx - cmn) / np.maximum(cmx, 1e-6)
    escuro_v = (cmx < 0.42) | (csat < 0.28)
    escuro_f = np.bincount(face_de_loop, weights=escuro_v[vi].astype(float), minlength=nf) >= 0.67 * tot
    # only within the beard contour seen from the front (closed ~1 cm) and not behind it: the jacket leans on the beard
    # (side and back) and it's also dark brown
    sv = np.zeros(len(V), bool)
    sv[vi[fsel[face_de_loop]]] = True
    cont = np.zeros((H // g, W // g), bool)
    cont[gy[sv], gx[sv]] = True
    cont = ndimage.binary_fill_holes(ndimage.binary_closing(cont, iterations=3))
    cont = ndimage.binary_erosion(cont, iterations=1)
    fundo_b = np.full((H // g, W // g), -np.inf)
    np.maximum.at(fundo_b, (gy[sv], gx[sv]), V[sv, 1])
    fundo_b = ndimage.maximum_filter(fundo_b, size=5)
    dentro_v = cont[gy, gx] & (V[:, 1] <= fundo_b[gy, gx] + 0.01)
    dentro_f = np.bincount(face_de_loop, weights=dentro_v[vi].astype(float), minlength=nf) >= tot - 0.01
    for _ in range(4):
        vs = np.zeros(len(V), bool)
        vs[vi[fsel[face_de_loop]]] = True
        toca = np.bincount(face_de_loop, weights=vs[vi].astype(float), minlength=nf) > 0
        fsel = fsel | (toca & escuro_f & regiao_f & dentro_f)
    sel = sel | np.isin(np.arange(len(V)), vi[fsel[face_de_loop]])
    # straighten only beard/bigod and the hair on the side (the eyebrow is skin drawing, not tip)
    alisar = sel & ((rel[:, 2] < -0.16) | (np.abs(rel[:, 0]) > 0.26))
    np.savez_compressed(AQUI / "base_anim" / "volume" / f"{nome}_pelo.npz", sel=sel, fsel=fsel, alisar=alisar,
                        branco_d=branco_d, vis=vis)
    print(f"[pelo] {nome}: {int(vis.sum())} visible from the front, {int(sem.sum())} white in the drawing, "
          f"{int(sel.sum())} vértices de pelo ({int(alisar.sum())} para alisar), {int(fsel.sum())} faces")


if __name__ == "__main__":
    main(sys.argv[1])

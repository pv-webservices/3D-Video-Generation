"""Step 2 of projetar_desenho.py (python3, outside Blender): pariates the approved design with the front view of
model and prepare the images to bake.

    python3 parear_desenho.py levi_jacob ../levi/elenco/apose_jacob.png

base_anim/design outputs:
  <n>_par.json transformation in pixels of view -> pixel of drawing (silhouette + ECC on image)
  <n>_desenho_ext.png the drawing with the colors extended out of silhouette (the model may pass a little)
  <n>_limpa.png the original texture without stains, with the drawing palette (to the sides and back)
  <n>_conferencia.png drawing
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage

PASTA = Path(__file__).parent / "base_anim" / "desenho"


def mascara_desenho(img):
    bg = np.median(np.concatenate([img[:8].reshape(-1, 3), img[-8:].reshape(-1, 3),
                                   img[:, :8].reshape(-1, 3), img[:, -8:].reshape(-1, 3)]), axis=0)
    d = np.abs(img.astype(int) - bg).sum(2)
    m = d > 36
    m = ndimage.binary_closing(m, iterations=3)
    m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    if n > 1:
        tam = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(tam)))
    return m


def caixa(m):
    ys, xs = np.where(m)
    return xs.min(), ys.min(), xs.max(), ys.max()


def afim_por_caixa(mv, md):
    """view -> drawing, only scale and displacement, by silhouette boxes."""
    a = caixa(mv)
    b = caixa(md)
    sx = (b[2] - b[0]) / (a[2] - a[0])
    sy = (b[3] - b[1]) / (a[3] - a[1])
    return np.array([[sx, 0, b[0] - sx * a[0]], [0, sy, b[1] - sy * a[1]]], np.float32)


def ecc(ref, mov, A, mascara, iters=200):
    """Refine A (view -> drawing) maximizing the correlation of `mov` (drawing) pulled to view with `ref`."""
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, iters, 1e-6)
    W = A.copy()
    try:
        _, W = cv2.findTransformECC(ref, mov, W, cv2.MOTION_AFFINE, crit, mascara.astype(np.uint8), 5)
    except cv2.error as e:
        print("  ECC did not converge:", str(e).splitlines()[-1][:80])
    return W


def iou(mv, md, A):
    h, w = mv.shape
    puxado = cv2.warpAffine(md.astype(np.uint8), A, (w, h), flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP)
    return (puxado & mv).sum() / max((puxado | mv).sum(), 1)


def paleta(img, m, k=28):
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).reshape(-1, 3)[m.reshape(-1)].astype(np.float32)
    amostra = lab[np.random.default_rng(0).choice(len(lab), min(len(lab), 120000), replace=False)]
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_MAX_ITER, 60, 0.5)
    _, _, centros = cv2.kmeans(amostra, k, None, crit, 4, cv2.KMEANS_PP_CENTERS)
    return centros


def quantizar(img, centros):
    """Each Texel goes to the color of the nearest palette (Lab), then shots off the loose dots."""
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float64)
    centros = centros.astype(np.float64)
    h, w, _ = lab.shape
    plano = lab.reshape(-1, 3)
    rot = np.empty(len(plano), np.uint8)
    c2 = (centros ** 2).sum(1)
    for i in range(0, len(plano), 1 << 20):
        b = plano[i:i + (1 << 20)]
        d = c2[None, :] - 2 * b @ centros.T
        rot[i:i + (1 << 20)] = np.argmin(d, 1)
    rot = rot.reshape(h, w)
    # approximate 5x5 fashion: Median filter on label sorted by color clarity
    ordem = np.argsort(centros[:, 0])
    pos = np.empty_like(ordem)
    pos[ordem] = np.arange(len(ordem))
    r2 = cv2.medianBlur(pos[rot].astype(np.uint8), 5)
    rot = ordem[r2]
    cores = cv2.cvtColor(centros[None].astype(np.uint8), cv2.COLOR_LAB2RGB)[0]
    return cores[rot]


def nitida(img, k=3):
    """Increases the drawing k times without blurring the dash: strips the paint (only thin dark line: black-hat), increases the
    Cubic colors and redraw the paint over with smooth edge (the mask enlarged, blurred and cut).
    Large dark regions (hair, hat, pants) are not paint: they come in as color."""
    g = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    forca = np.clip((bh.astype(np.float32) - 14) / 34, 0, 1)
    tinta = forca > 0.3
    sem = cv2.inpaint(img, ndimage.binary_dilation(tinta, iterations=1).astype(np.uint8), 3, cv2.INPAINT_TELEA)
    h, w = g.shape
    up = cv2.resize(sem, (w * k, h * k), interpolation=cv2.INTER_CUBIC)
    m = cv2.resize(forca, (w * k, h * k), interpolation=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (0, 0), 0.5 * k)
    a = np.clip((m - 0.20) / 0.26, 0, 1)
    a = (a * a * (3 - 2 * a))[..., None]
    _, idx = ndimage.distance_transform_edt(~tinta, return_indices=True)
    cor_t = cv2.resize(img[idx[0], idx[1]], (w * k, h * k), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    return np.clip(up.astype(np.float32) * (1 - a) + cor_t * a, 0, 255).astype(np.uint8)


def corrigir_cores(tex, vista, des, dentro, k=40, sigma=9.0):
    lab_v = cv2.cvtColor(vista, cv2.COLOR_RGB2LAB).astype(np.float32)[dentro]
    lab_d = cv2.cvtColor(des, cv2.COLOR_RGB2LAB).astype(np.float32)[dentro]
    rng = np.random.default_rng(1)
    idx = rng.choice(len(lab_v), min(len(lab_v), 150000), replace=False)
    lv, ld = lab_v[idx], lab_d[idx]
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_MAX_ITER, 50, 0.5)
    _, rot, centros = cv2.kmeans(lv, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    rot = rot.ravel()
    geral = np.median(ld - lv, 0)
    desloc = np.zeros((k, 3), np.float32)
    for c in range(k):
        m = rot == c
        desloc[c] = np.median(ld[m] - lv[m], 0) if m.sum() >= 60 else geral
    base = cv2.bilateralFilter(tex, 7, 18, 5)                     # Take some of the dirt, keep the traces
    lab = cv2.cvtColor(base, cv2.COLOR_RGB2LAB).astype(np.float64)
    h, w, _ = lab.shape
    plano = lab.reshape(-1, 3)
    out = np.empty_like(plano)
    C = centros.astype(np.float64)
    c2 = (C ** 2).sum(1)
    for i in range(0, len(plano), 1 << 19):
        b = plano[i:i + (1 << 19)]
        d2 = np.maximum(c2[None, :] - 2 * b @ C.T + (b ** 2).sum(1)[:, None], 0)
        wgt = np.exp(-(d2 - d2.min(1, keepdims=True)) / (2 * sigma * sigma))
        wgt /= wgt.sum(1, keepdims=True)
        out[i:i + (1 << 19)] = b + wgt @ desloc.astype(np.float64)
    out = np.clip(out, 0, 255).reshape(h, w, 3).astype(np.uint8)
    print(f"  colors: {k} groups; mean displacement L {desloc[:, 0].mean():+.1f} a {desloc[:, 1].mean():+.1f} "
          f"b {desloc[:, 2].mean():+.1f}")
    return cv2.cvtColor(out, cv2.COLOR_LAB2RGB)


def main(nome, desenho_png):
    vista = cv2.cvtColor(cv2.imread(str(PASTA / f"{nome}_vista.png"), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    des = cv2.cvtColor(cv2.imread(desenho_png), cv2.COLOR_BGR2RGB)
    mv = vista[..., 3] > 128
    md = mascara_desenho(des)
    A = afim_por_caixa(mv, md)
    print(f"  box: IoU {iou(mv, md, A):.3f}")
    # 1) blurry silhouettes 2) image (thin grey) inside the silhouette
    sv = cv2.GaussianBlur(mv.astype(np.float32), (0, 0), 6)
    sd = cv2.GaussianBlur(md.astype(np.float32), (0, 0), 6)
    A = ecc(sv, sd, A, np.ones_like(mv))
    print(f"  silhouette: IoU {iou(mv, md, A):.3f}")
    gv = cv2.GaussianBlur(cv2.cvtColor(vista[..., :3], cv2.COLOR_RGB2GRAY).astype(np.float32) / 255, (0, 0), 2.5)
    gd = cv2.GaussianBlur(cv2.cvtColor(des, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255, (0, 0), 2.5)
    dentro = ndimage.binary_erosion(mv, iterations=12)
    A2 = ecc(gv, gd, A, dentro, iters=300)
    i1, i2 = iou(mv, md, A), iou(mv, md, A2)
    print(f"  Image: IoU {i2:.3f}")
    if i2 >= i1 - 0.01:
        A = A2
    h, w = mv.shape
    # fine adjustment, point to point: optical flow between the view and the drawing already pulled to the view (the poses differ
    # A little: angle of the arm, position of the head). Bottom equal in both for silhouette also to marry.
    puxado = cv2.warpAffine(des, A, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    mdp = cv2.warpAffine(md.astype(np.uint8), A, (w, h), flags=cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP) > 0
    cinza = lambda im, m: np.where(m, cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), 128).astype(np.uint8)  # noqa: E731
    a8, b8 = cinza(vista[..., :3], mv), cinza(puxado, mdp)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    dis.setFinestScale(1)
    fluxo = dis.calc(a8, b8, None)
    fluxo = cv2.GaussianBlur(fluxo, (0, 0), 4)
    mag = np.linalg.norm(fluxo, axis=2)
    print(f"  flow: median {np.median(mag[mv]):.1f} px, p95 {np.percentile(mag[mv], 95):.1f} px")
    np.save(PASTA / f"{nome}_fluxo.npy", fluxo.astype(np.float16))
    xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    puxado_fino = cv2.remap(puxado, xx + fluxo[..., 0], yy + fluxo[..., 1], cv2.INTER_LINEAR)
    json.dump({"vista_para_desenho": A.tolist(), "tamanho_desenho": [des.shape[1], des.shape[0]],
               "fluxo": f"{nome}_fluxo.npy", "iou": round(float(iou(mv, md, A)), 4)},
              open(PASTA / f"{nome}_par.json", "w"))
    # drawing with the colors extended out (neighbor closer inside the silhouette, a little inside
    # to not pull the paint contour out)
    # only true color of the drawing is worth: nothing gray background stuck between hair strands (the mask closed
    # includes these holes; here the raw mask without closing)
    bg = np.median(des[:8].reshape(-1, 3), axis=0)
    crua = np.abs(des.astype(int) - bg).sum(2) > 48
    dentro_d = ndimage.binary_erosion(md & crua, iterations=2)
    _, idx = ndimage.distance_transform_edt(~dentro_d, return_indices=True)
    ext = des[idx[0], idx[1]]
    ext[dentro_d] = des[dentro_d]
    cv2.imwrite(str(PASTA / f"{nome}_desenho_ext.png"), cv2.cvtColor(nitida(ext, 3), cv2.COLOR_RGB2BGR))
    # texture of the sides and back: the original, with colors corrected for those of the drawing. The correction is
    # learned in the front view (each pixel of the view has the pixel of the drawing that falls there): by color group
    # texture, how much the drawing is lighter/hot; applied softly to all texture (somme the seam)
    tex = cv2.cvtColor(cv2.imread(str(PASTA / f"{nome}_textura.png")), cv2.COLOR_BGR2RGB)
    limpa = corrigir_cores(tex, vista[..., :3], puxado_fino, ndimage.binary_erosion(mv, iterations=10))
    centros = []
    cv2.imwrite(str(PASTA / f"{nome}_limpa.png"), cv2.cvtColor(limpa, cv2.COLOR_RGB2BGR))
    # conference
    fundo = np.full_like(puxado, 60)
    v3 = np.where(mv[..., None], vista[..., :3], fundo)
    meio = v3.copy()
    meio[:, w // 2:] = np.where(mv[:, w // 2:, None], puxado[:, w // 2:], fundo[:, w // 2:])
    fino = v3.copy()
    fino[:, w // 2:] = np.where(mv[:, w // 2:, None], puxado_fino[:, w // 2:], fundo[:, w // 2:])
    conf = np.concatenate([cv2.resize(des, (w, h)), v3, meio, fino], 1)
    conf = cv2.resize(conf, (conf.shape[1] // 4, conf.shape[0] // 4))
    cv2.imwrite(str(PASTA / f"{nome}_conferencia.png"), cv2.cvtColor(conf, cv2.COLOR_RGB2BGR))
    print(f"[parear] {nome}: Final IUU {iou(mv, md, A):.3f}, texture {tex.shape[:2]}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

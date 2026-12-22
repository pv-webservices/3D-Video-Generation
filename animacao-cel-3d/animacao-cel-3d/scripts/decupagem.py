#!/usr/bin/env python3
"""Measure a local vertical video and compare pairs of frames indicated by the director."""
import argparse
import csv
import math
from pathlib import Path
import cv2 as cv
import numpy as np


def movimento(anterior, atual):
    saida = [0, 0, None, None, None, None, None]
    if anterior is None:
        return saida
    saida[0] = round(float(cv.absdiff(anterior, atual).mean()), 2)
    pts = cv.goodFeaturesToTrack(anterior, 100, .012, 7)
    if pts is None or len(pts) < 8:
        return saida
    fim, valido, erro = cv.calcOpticalFlowPyrLK(anterior, atual, pts, None,
                                              winSize=(17, 17), maxLevel=2)
    if fim is None:
        return saida
    usar = (valido[:, 0] == 1) & (erro[:, 0] < 27)
    if usar.sum() < 8:
        return saida
    M, acordo = cv.estimateAffinePartial2D(pts[usar], fim[usar], ransacReprojThreshold=1.6)
    if M is None:
        return saida
    n = int(acordo.sum())
    saida[1:3] = [n, round(n / len(pts), 3)]
    if n >= 8 and n / len(pts) >= .36:
        dx, dy = M @ [90, 113, 1] - [90, 113]
        escala = (math.hypot(M[0, 0], M[1, 0]) - 1) * 100
        giro = math.degrees(math.atan2(M[1, 0], M[0, 0]))
        saida[3:] = [round(float(x), 3) for x in (dx, dy, escala, giro)]
    return saida


def ler(video, arquivo, alvos):
    if not video.is_file():
        raise SystemExit(f"Local video missing in {video}")
    cap = cv.VideoCapture(str(video))
    fps = cap.get(cv.CAP_PROP_FPS)
    if not cap.isOpened() or not math.isfinite(fps) or fps <= 0:
        raise SystemExit(f"Check the codec and frame rate of {video}")
    dados = {}
    anterior = None
    i = 0
    try:
        with arquivo.open("x", newline="", encoding="utf-8") as out:
            w = csv.writer(out)
            w.writerow("frame nominal_seconds luma_delta points fraction dx_px dy_px scale_pct rotation_deg luma saturation median_color".split())
            while True:
                ok, im = cap.read()
                if not ok:
                    break
                if i in alvos:
                    dados[i] = cv.resize(im, (270, 480), interpolation=cv.INTER_AREA)
                img = cv.resize(im, (180, 320), interpolation=cv.INTER_AREA)[:226]
                atual = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
                sat = cv.cvtColor(img, cv.COLOR_BGR2HSV)[:, :, 1]
                rgb = np.median(img[::3, ::3, ::-1], axis=(0, 1)).astype(int)
                w.writerow([i, round(i / fps, 5), *movimento(anterior, atual),
                            round(atual.mean(), 2), round(sat.mean() / 2.55, 2),
                            "#%02x%02x%02x" % tuple(rgb)])
                anterior = atual
                i += 1
    finally:
        cap.release()
    if not i or alvos - dados.keys():
        raise SystemExit(f"Check out the video and the requested indices. Frames read in {video.name} = {i}")
    print(video.name, i, "frames read")
    return dados


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("original", type=Path)
    ap.add_argument("saida", type=Path)
    ap.add_argument("--piloto", type=Path)
    ap.add_argument("--pares", help="The countdown starts at zero.")
    args = ap.parse_args()
    if bool(args.piloto) != bool(args.pares):
        ap.error("Use --piloto and --pares together.")
    pares = []
    if args.pares:
        try:
            for p in args.pares.split(","):
                i, j = map(int, p.split(":"))
                if min(i, j) < 0:
                    raise ValueError
                pares.append((i, j))
        except ValueError:
            ap.error("Valid example for --pares 0:0,72:80,165:157")
    if args.saida.exists():
        ap.error("Choose a new folder to preserve measurements.")
    args.saida.mkdir(parents=True)
    orig = ler(args.original, args.saida / "referencia.csv", {a for a, _ in pares})
    if pares:
        teste = ler(args.piloto, args.saida / "piloto.csv", {b for _, b in pares})
        for i, j in pares:
            nome = args.saida / f"original-{i:05d}_teste-{j:05d}.png"
            if not cv.imwrite(str(nome), np.hstack([orig[i], teste[j]])):
                raise OSError(nome)


if __name__ == "__main__":
    main()

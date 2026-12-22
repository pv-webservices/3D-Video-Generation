"""Refine operator camera v2 (the author: "never dead camera", "in/out curve movement", "cut with camera"
Each outlet is a path by key points with almost constant speed (curve only at the beginning and end)
of SEQUENCE, never in each shot) and a smooth hand swing over (sum of slow sines, straight horizon).

    import camera_viva as CV
    CV.track(cams, a, b, [p0, p1], [o0, o1], lens=40, name="T1", entry=0.0, exit=0.0)
    CV.ballanco(cams, 0, n, degrees=0.3, cm=1.2, seed=3)

`entra`/`sai`: fraction of the shot used to accelerate/freeze (0 = already walk and walk: the cut happens with
The camera in motion). Measured in v1: almost every outlet came out of 0 and returned to 0 cm/q, machine face.
"""
import math

from mathutils import Vector


def _catmull(pts, u):
    """Point in the Catmull-Rom curve passing through `pts` (from 0 to 1 in length of the stretches)."""
    if len(pts) == 1:
        return Vector(pts[0])
    n = len(pts) - 1
    x = min(max(u, 0.0), 1.0) * n
    i = min(int(x), n - 1)
    t = x - i
    p0 = Vector(pts[max(i - 1, 0)])
    p1 = Vector(pts[i])
    p2 = Vector(pts[i + 1])
    p3 = Vector(pts[min(i + 2, n)])
    t2, t3 = t * t, t * t * t
    return 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)


def _tempo(u, entra, sai):
    """Constant speed in the middle; gentle ramp (sene) only on the requested tips. Integral normalized."""
    if entra <= 0 and sai <= 0:
        return u
    import numpy as np
    xs = np.linspace(0, 1, 401)
    v = np.ones_like(xs)
    if entra > 0:
        m = xs < entra
        v[m] = np.sin(0.5 * np.pi * xs[m] / entra) ** 2 * 0.85 + 0.15
    if sai > 0:
        m = xs > 1 - sai
        v[m] = np.minimum(v[m], np.sin(0.5 * np.pi * (1 - xs[m]) / sai) ** 2 * 0.85 + 0.15)
    s = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2)])
    s /= s[-1]
    return float(np.interp(u, xs, s))


def trilha(cams, a, b, posicoes, alvos, lente=40.0, nome="", entra=0.0, sai=0.0, lente_fim=None):
    """Camera of the shot [a, b): passes through `posicoes` looking at `alvos` (lists of the same size or target
    single), constant speed except for ramps `entra`/`sai`."""
    lente_fim = lente if lente_fim is None else lente_fim
    alvos = alvos if isinstance(alvos, (list, tuple)) and len(alvos) and hasattr(alvos[0], "__len__") else [alvos]
    for q in range(a, b):
        u = (q - a) / max(b - a - 1, 1)
        w = _tempo(u, entra, sai)
        pos = _catmull(posicoes, w)
        olha = _catmull(alvos, w)
        cams[q] = {"q": q, "pos": list(pos), "olha": list(olha), "lente": lente + (lente_fim - lente) * w,
                   "tomada": nome}
    return cams


def balanco(cams, a, b, graus=0.3, cm=1.2, semente=0):
    """Hand balance: the aim oscillates `graus` and the camera `cm`, by adding slow sines (0,3 to 1,1 Hz), without rolling the
    horizon (the 'top' continues Z). Continuous between shots (the phase is the global picture)."""
    fs = [(0.31, 0.0), (0.53, 1.7), (0.83, 4.1), (1.07, 2.3)]
    for q in range(a, b):
        c = cams[q]
        if c is None:
            continue
        t = q / 24.0
        pos, olha = Vector(c["pos"]), Vector(c["olha"])
        d = olha - pos
        dist = max(d.length, 0.05)
        f = d.normalized()
        dir_x = f.cross(Vector((0, 0, 1)))
        dir_x = dir_x.normalized() if dir_x.length > 1e-6 else Vector((1, 0, 0))
        dir_y = dir_x.cross(f).normalized()
        nx = sum(math.sin(2 * math.pi * fr * t + ph + semente) for fr, ph in fs) / len(fs)
        ny = sum(math.sin(2 * math.pi * fr * t + 2 * ph + semente * 1.7) for fr, ph in fs) / len(fs)
        px = sum(math.sin(2 * math.pi * fr * 0.7 * t + 3 * ph + semente * 0.6) for fr, ph in fs) / len(fs)
        ang = math.radians(graus)
        olha = olha + dir_x * (math.tan(ang) * dist * nx * 1.6) + dir_y * (math.tan(ang) * dist * ny * 1.6)
        pos = pos + dir_x * (cm / 100.0 * px * 1.6)
        c["pos"], c["olha"] = list(pos), list(olha)
    return cams


def velocidades(cams, a, b):
    """cm/frame of camera in [a, b) (conference: following cannot return to zero at cut)."""
    out = []
    for q in range(a + 1, b):
        out.append((Vector(cams[q]["pos"]) - Vector(cams[q - 1]["pos"])).length * 100)
    return out

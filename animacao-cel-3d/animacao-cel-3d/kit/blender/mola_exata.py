"""Spring cushioned solved by the exact formula (without integration step): the result is the same as 24, 30 or 60 q/s
and does not explode with hard spring. It serves to follow up (overlap/follow-through) of the head, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck, neck,
Forearm and hand in motion.Scene (pass "follow-up").Without Blender: wheel with pure python3.

    import mola_exata as ME
    w0, zeta = ME.parameters(meia_vida=0.05, excess=0.10) # is half-based on 50 ms, passes 10% on a step
    rest = ME.accompaniment(serie_graus, fps=24, meia_vida=0.05, excess=0.10) #which add to the joint

Why Exact: The Ancient Spring (molas.py) walks by Euler with dt = 1/24 S. In rigidity 520 This gives w0·dt 0,95Close, close
stability limit (2): the same character balances different to 24 and 60 q/s, and you need to divide the frame into
Here the target is treated as straight between two frames and the spring is solved analytically in this stretch.

Why "accompaniment" and not pure spring: the pure spring delays everything (a joint turning the 270°/s is 13° back).
Key poses already have the delay drawn (ATRASO in movimento.py: the head arrives 3 frames after the hip)
lack is physics: the drag at the beginning of a quick gesture and the "passes and settles" at the end, greater when the gesture is
fast and null when it's slow, so we only return the rest of the spring with the compensated regime delay:
    rest = x − target + (2./w0)·velocidade_do_alvo
At constant speed the rest is zero; it only appears when the joint accelerates or brakes.

    python3 mola_exata.py            # autoteste: mesma curva em 24, 30 e 60 q/s; a mola de Euler diverge
"""
import math


def parametros(meia_vida=0.05, excesso=0.10):
    """(w0, zeta) spring. meia_vida: seconds for oscillation to drop in half. excess: as the joint passes from
    point on a step (0 = critical damping without passing)."""
    if excesso <= 1e-6:
        zeta = 1.0
    else:
        ln = math.log(excesso)
        zeta = -ln / math.sqrt(math.pi ** 2 + ln ** 2)
    w0 = math.log(2.0) / (zeta * max(meia_vida, 1e-4))
    return w0, zeta


def de_rigidez(k, c):
    """Converts the old spring (rigidity k, damping c, mass 1) to (w0, zeta)."""
    w0 = math.sqrt(k)
    return w0, c / (2.0 * w0)


def passo(x, v, g0, g1, w0, zeta, dt):
    """Advance spring exactly by dt with target going straight from g0 to g1. Returns (x, v)."""
    gv = (g1 - g0) / dt
    lag = 2.0 * zeta / w0 * gv                     # delay of steady speed target regime
    y0 = x - (g0 - lag)                            # deviation of the particular solution
    y1 = v - gv
    a = zeta * w0
    if abs(zeta - 1.0) < 1e-6:
        e = math.exp(-w0 * dt)
        y = e * (y0 + (y1 + w0 * y0) * dt)
        yv = e * (y1 - w0 * (y1 + w0 * y0) * dt)
    elif zeta < 1.0:
        wd = w0 * math.sqrt(1.0 - zeta * zeta)
        e = math.exp(-a * dt)
        cs, sn = math.cos(wd * dt), math.sin(wd * dt)
        y = e * (y0 * cs + (y1 + a * y0) / wd * sn)
        yv = e * (y1 * cs - (a * y1 + w0 * w0 * y0) / wd * sn)
    else:
        s = math.sqrt(zeta * zeta - 1.0)
        r1, r2 = -w0 * (zeta - s), -w0 * (zeta + s)
        c1 = (y1 - r2 * y0) / (r1 - r2)
        c2 = y0 - c1
        e1, e2 = math.exp(r1 * dt), math.exp(r2 * dt)
        y = c1 * e1 + c2 * e2
        yv = c1 * r1 * e1 + c2 * r2 * e2
    return y + (g1 - lag), yv + gv


def seguir(serie, fps=24.0, meia_vida=0.05, excesso=0.10):
    """The position of the spring in each frame, chasing `serie` (the target, one number per frame). Starts at rest
    relative: without lock in the first table."""
    if len(serie) < 2:
        return list(serie)
    w0, zeta = parametros(meia_vida, excesso)
    dt = 1.0 / fps
    gv0 = (serie[1] - serie[0]) / dt
    x, v = serie[0] - 2.0 * zeta / w0 * gv0, gv0
    out = [x]
    for i in range(1, len(serie)):
        x, v = passo(x, v, serie[i - 1], serie[i], w0, zeta, dt)
        out.append(x)
    return out


def acompanhamento(serie, fps=24.0, meia_vida=0.05, excesso=0.10):
    """The rest of the spring with the delayed regime: drag when the joint accelerates, passes-and-sit when it
    brake, zero at constant or stop speed. Add to original series."""
    n = len(serie)
    if n < 3:
        return [0.0] * n
    w0, zeta = parametros(meia_vida, excesso)
    x = seguir(serie, fps, meia_vida, excesso)
    k = 2.0 * zeta / w0 * fps                      # (2./w0)·speed, with speed in degrees per frame
    out = []
    for i in range(n):
        if 0 < i < n - 1:
            vel = (serie[i + 1] - serie[i - 1]) * 0.5
        elif i == 0:
            vel = serie[1] - serie[0]
        else:
            vel = serie[-1] - serie[-2]
        out.append(x[i] - serie[i] + k * vel)
    return out


def inercia(x0, v0, T):
    """Kintic Inertia (Bollo, GDC 2016): a x0 deviation with v0 speed that disappears into T without going from zero.
    Returns f(t) to 0 <= t <= T (f(0)=x0, f'(0)=v0 adjusted, f(T)=f'(T)=0). Free units (tables)."""
    if abs(x0) < 1e-9:
        return lambda t: 0.0
    sinal = 1.0 if x0 > 0 else -1.0
    x0, v0 = abs(x0), v0 * sinal
    if v0 > 0:                                      # Walking away from zero: zero (if not past point)
        v0 = 0.0
    if v0 < 0:
        T = min(T, -5.0 * x0 / v0)
    T = max(T, 1e-3)
    a0 = (-8.0 * v0 * T - 20.0 * x0) / (T * T)
    a0 = max(a0, 0.0)
    A = -(a0 * T * T + 6.0 * v0 * T + 12.0 * x0) / (2.0 * T ** 5)
    B = (3.0 * a0 * T * T + 16.0 * v0 * T + 30.0 * x0) / (2.0 * T ** 4)
    C = -(3.0 * a0 * T * T + 12.0 * v0 * T + 20.0 * x0) / (2.0 * T ** 3)

    def f(t):
        if t >= T:
            return 0.0
        return sinal * (((((A * t + B) * t + C) * t + a0 / 2.0) * t + v0) * t + x0)
    return f


# ---------------------------------------------------------------- autotest
def _euler(serie, fps, k, c):
    dt = 1.0 / fps
    x, v, out = serie[0], 0.0, []
    for g in serie:
        v += ((g - x) * k - v * c) * dt
        x += v * dt
        out.append(x)
    return out


def _autoteste():
    def alvo(t):                                     # rapid gesture: 0 -> 60° in 0,25 s (kinetic) and for
        u = min(max(t / 0.25, 0.0), 1.0)
        return 60.0 * u ** 3 * (u * (6 * u - 15) + 10)
    k, c = 300.0, 16.0                               # the forearm spring in molas.py
    w0, zeta = de_rigidez(k, c)
    meia = math.log(2) / (zeta * w0)
    exc = math.exp(-zeta * math.pi / math.sqrt(1 - zeta * zeta))
    print(f"forearm spring (k={k:.0f}, c={c:.0f}): w0={w0:.1f} rad/s, zeta={zeta:.2f}, "
          f"meia-vida={meia * 1000:.0f} ms, excesso={exc * 100:.0f}%")
    tempos = [0.10, 0.20, 0.30, 0.40, 0.50]
    print("exact24 exactly30 exact60")
    curvas = {}
    for fps in (24, 30, 60):
        n = int(0.6 * fps) + 1
        s = [alvo(i / fps) for i in range(n)]
        curvas[("e", fps)] = (fps, seguir(s, fps, meia, exc))
        curvas[("u", fps)] = (fps, _euler(s, fps, k, c))
    for t in tempos:
        lin = [curvas[("e", f)][1][round(t * f)] for f in (24, 30, 60)]
        eul = [curvas[("u", f)][1][round(t * f)] for f in (24, 60)]
        print(f"{t:.2f}   " + " ".join(f"{x:7.2f}" for x in lin) + " | " + " ".join(f"{x:7.2f}" for x in eul))
    pior_e = max(abs(curvas[("e", 24)][1][round(t * 24)] - curvas[("e", 60)][1][round(t * 60)]) for t in tempos)
    pior_u = max(abs(curvas[("u", 24)][1][round(t * 24)] - curvas[("u", 60)][1][round(t * 60)]) for t in tempos)
    print(f"largest difference 24 x 60 q/s (the target sampled in each fps): exact {pior_e:.2f}°, Euler {pior_u:.2f}°")
    # the same target (the frames of 24 q/s connected by straight) walked in 1 step by frame or in 4: the exact does not change
    s24 = [alvo(i / 24) for i in range(15)]
    fino = []
    for i in range(len(s24) - 1):
        fino += [s24[i] + (s24[i + 1] - s24[i]) * j / 4 for j in range(4)]
    fino.append(s24[-1])
    e1, e4 = seguir(s24, 24, meia, exc), seguir(fino, 96, meia, exc)[::4]
    u1, u4 = _euler(s24, 24, k, c), _euler(fino, 96, k, c)[::4]
    d_e = max(abs(a - b) for a, b in zip(e1, e4))
    d_u = max(abs(a - b) for a, b in zip(u1, u4))
    print(f"same target in 1 or 4 steps per frame: exact {d_e:.6f}°, Euler {d_u:.2f}°")
    f = inercia(10.0, 2.0, 6)
    print("inertia (deviation 10°, disappear in 6 frames):", " ".join(f"{f(t):.2f}" for t in range(8)))
    return pior_e, pior_u


if __name__ == "__main__":
    _autoteste()

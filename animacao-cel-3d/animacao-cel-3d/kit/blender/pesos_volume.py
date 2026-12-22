"""Weights by volume (python3, outside Blender; Blender has no scixy). repesar_volume.py middle step.

Why: Meshy/heat weight gave the bone of the arm half the trunk, shawl and coat (arm up
He lifted the whole body side) and the thigh bone in front of the coat and skirt (squatting turned balloon).

Like (similar to "geodesic voxel binding"):
  1. voxelizes the mesh (shell + fill from within), voxel = height/150 (~1,1 cm)
  2. distance from each bone from the body to each voxel WALKING IN THE volume (Dijkstra in the graph of voxels):
     the arm in pose A does not reach the trunk by the armpit air, only by the shoulder
  3. "joint side": point behind the joint plan (in the father sense -> son) wins a penalty; the trunk
     medial to the shoulder is not of the arm, the thigh below the hip is not of the hip
  4. weight = exp(-(M_osso - M_melhor) / sigma), sigma ~ 0,35 x local radius (gross mix plus)
  5. fingers: the new hand is divided between the hand and fingers in proportion of the old weights (sequence of joints)
  6. spin: forearm and arm gain a spinning bone (half close to the wrist / half close to the shoulder)
  7. loose clothing (config): skirt and coat flap follow the hip, with a fraction of the leg ("profile":
     "quadratic" = the leg pulls only near the bar; shawl (by the color of the texture) follows the trunk, not the forearm
  8. beard: what is in front of the neck, away from his axis, goes with the head

    python3 pesos_volume.py <base_anim/desenho/x_ossos.npz> <saida.npz> [config.json]
"""
import json
import sys

import numpy as np
from scipy import ndimage, sparse
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

DEDOS = ("Thumb", "Index", "Middle", "Ring", "Pinky")
TRONCO = ("Hips", "Spine02", "Spine01", "Spine")
FORA = ("head_end", "headfront")


def e_dedo(n):
    return any(d in n for d in DEDOS)


def voxelizar(V, T, h):
    lo = V.min(0) - 4 * h
    dims = np.ceil((V.max(0) - lo) / h).astype(int) + 5
    casca = np.zeros(dims, bool)
    A, B, C = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    emax = np.maximum.reduce([np.linalg.norm(A - B, axis=1), np.linalg.norm(B - C, axis=1),
                              np.linalg.norm(C - A, axis=1)])
    nsub = np.clip(np.ceil(emax / (0.5 * h)).astype(int), 1, 80)
    for n in np.unique(nsub):
        sel = nsub == n
        i, j = np.meshgrid(np.arange(n + 1), np.arange(n + 1), indexing="ij")
        m = (i + j) <= n
        u, v = i[m] / n, j[m] / n
        w = 1 - u - v
        for k0 in range(0, sel.sum(), 20000):
            a, b, c = A[sel][k0:k0 + 20000], B[sel][k0:k0 + 20000], C[sel][k0:k0 + 20000]
            P = a[:, None] * w[None, :, None] + b[:, None] * u[None, :, None] + c[:, None] * v[None, :, None]
            idx = np.floor((P.reshape(-1, 3) - lo) / h).astype(int)
            casca[idx[:, 0], idx[:, 1], idx[:, 2]] = True
    fechada = ndimage.binary_dilation(casca, iterations=1)
    lab, _ = ndimage.label(~fechada)
    borda = np.unique(np.concatenate([lab[0].ravel(), lab[-1].ravel(), lab[:, 0].ravel(), lab[:, -1].ravel(),
                                      lab[:, :, 0].ravel(), lab[:, :, -1].ravel()]))
    borda = borda[borda > 0]
    solido = ~np.isin(lab, borda)
    return solido, lo, dims


def grafo(solido, h):
    sidx = np.argwhere(solido)
    ids = -np.ones(solido.shape, np.int64)
    ids[tuple(sidx.T)] = np.arange(len(sidx))
    offs = [(dx, dy, dz) for dx in (-1, 0, 1) for dy in (-1, 0, 1) for dz in (-1, 0, 1) if (dx, dy, dz) > (0, 0, 0)]
    rs, cs, ws = [], [], []
    dims = np.array(solido.shape)
    for o in offs:
        nb = sidx + np.array(o)
        ok = (nb >= 0).all(1) & (nb < dims).all(1)
        a = np.nonzero(ok)[0]
        b = ids[tuple(nb[ok].T)]
        g = b >= 0
        rs.append(a[g])
        cs.append(b[g])
        ws.append(np.full(g.sum(), h * float(np.linalg.norm(o))))
    N = len(sidx)
    G = sparse.csr_matrix((np.concatenate(ws), (np.concatenate(rs), np.concatenate(cs))), shape=(N, N))
    return G, ids, sidx


def no_de(pts, lo, h, ids, perto):
    """Solid voxel from each point (the closest, if the point drops out)."""
    idx = np.floor((pts - lo) / h).astype(int)
    idx = np.clip(idx, 0, np.array(ids.shape) - 1)
    near = perto[:, idx[:, 0], idx[:, 1], idx[:, 2]].T
    return ids[near[:, 0], near[:, 1], near[:, 2]]


def seg(P, a, b):
    d = b - a
    L = np.linalg.norm(d)
    t = ((P - a) @ d) / (L * L)
    q = a + np.clip(t, 0, 1)[:, None] * d
    return np.linalg.norm(P - q, axis=1), t, L


def suave(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


CADEIAS = {
    "tronco": ("Hips", "Spine02", "Spine01", "Spine", "neck", "Head"),
    "braco.E": ("LeftShoulder", "LeftArm", "LeftForeArm", "LeftHand"),
    "braco.D": ("RightShoulder", "RightArm", "RightForeArm", "RightHand"),
    "perna.E": ("LeftUpLeg", "LeftLeg", "LeftFoot", "LeftToeBase"),
    "perna.D": ("RightUpLeg", "RightLeg", "RightFoot", "RightToeBase"),
}


def separar_por_fatias(M, V, solido, lo, h, corpo, por_nome, esc, rampa=0.08, modo="antigo"):
    """Anatomical separation: in each horizontal slice of the volume, below the armpit the trunk and arms are pieces
    separated (and below the groin, both legs). Vertex on the torso piece cannot follow the arm; on the piece
    on one leg, neither the other leg nor the arm. Near the height of the pieces are joined (axil, groin) to
    Prohibition goes on a ramp, so the joint doesn't turn into a step."""
    fino = ndimage.binary_erosion(solido, iterations=1)       # turns the shell to the place (the closure gained weight)
    _, perto = ndimage.distance_transform_edt(~fino, return_indices=True)
    nz = fino.shape[2]
    rot = np.zeros(fino.shape, np.int32)
    for k in range(nz):
        lab, n = ndimage.label(fino[:, :, k], structure=np.ones((3, 3), bool))
        rot[:, :, k] = np.where(lab > 0, lab + k * 10000, 0)
    # What piece each chain crosses in each slice
    passa = {c: {} for c in CADEIAS}
    for c, ossos in CADEIAS.items():
        for n in ossos:
            if n not in por_nome:
                continue
            a, b = np.array(por_nome[n]["cabeca"]), np.array(por_nome[n]["cauda"])
            L = np.linalg.norm(b - a)
            pts = a + np.linspace(0, 1, int(np.ceil(L / (0.3 * h))) + 2)[:, None] * (b - a)
            idx = np.clip(np.floor((pts - lo) / h).astype(int), 0, np.array(fino.shape) - 1)
            near = perto[:, idx[:, 0], idx[:, 1], idx[:, 2]].T
            for (i, j, k) in near:
                r = rot[i, j, k]
                if r:
                    passa[c].setdefault(k, set()).add(r)
    # height at which trunk and arm (or two legs) separate
    def separados(c1, c2, k):
        a, b = passa[c1].get(k, set()), passa[c2].get(k, set())
        return bool(a) and bool(b) and not (a & b)

    def z_da_fatia(k):
        return lo[2] + (k + 0.5) * h
    juncao = {}
    for c in ("braco.E", "braco.D"):
        ks = [k for k in passa[c] if separados("tronco", c, k)]
        juncao[c] = z_da_fatia(max(ks)) if ks else None
    ks = [k for k in passa["perna.E"] if separados("perna.E", "perna.D", k)]
    juncao["perna"] = z_da_fatia(max(ks)) if ks else None
    # piece of each vertex
    idx = np.clip(np.floor((V - lo) / h).astype(int), 0, np.array(fino.shape) - 1)
    near = perto[:, idx[:, 0], idx[:, 1], idx[:, 2]].T
    kv = near[:, 2]
    rv = rot[near[:, 0], near[:, 1], near[:, 2]]
    ic = {n: k for k, n in enumerate(corpo)}
    col = {c: [ic[n] for n in ossos if n in ic] for c, ossos in CADEIAS.items()}
    F = {c: np.zeros(len(V)) for c in CADEIAS}
    proibidos = 0
    for vi in range(len(V)):
        k, r = kv[vi], rv[vi]
        if not r:
            continue
        dono = [c for c in CADEIAS if r in passa[c].get(k, ())]
        if not dono:
            continue                               # piece without axle (fingers, loose tab): gets the distance
        for c in CADEIAS:
            if c in dono:
                continue
            if c.startswith("perna") and dono == ["tronco"]:
                continue                           # the pelvis divides with thighs (string of the groin, belt)
            # as below the junction (axil / groin) the vertex is: near it the prohibition enters slowly
            if c.startswith("braco"):
                zj = juncao.get(c)
            elif c.startswith("perna") and any(d.startswith("perna") for d in dono):
                zj = juncao.get("perna")
            else:
                zj = None
            f = 1.0 if zj is None else float(np.clip((zj - V[vi, 2]) / (rampa * esc), 0, 1))
            if f <= 0:
                continue
            M[vi, col[c]] += 0.5 * esc * f        # 50 cm (proportional): in practice, it disappears
            F[c][vi] = max(F[c][vi], f)
            proibidos += 1
    # above the armpit the pieces join: the border is the line of the armpit span to the shoulder joint; what remains
    # inside it is trunk (the arm does not take), what gets out is arm (the column does not take)
    for c, sinal, ombro in (("braco.E", 1, "LeftArm"), ("braco.D", -1, "RightArm")):
        zj = juncao.get(c)
        if zj is None or ombro not in por_nome:
            continue
        k = int((zj - lo[2]) / h)
        rt, rb = passa["tronco"].get(k, set()), passa[c].get(k, set())
        if not rt or not rb:
            continue
        xs_t = lo[0] + (np.argwhere(np.isin(rot[:, :, k], list(rt)))[:, 0] + 0.5) * h
        xs_b = lo[0] + (np.argwhere(np.isin(rot[:, :, k], list(rb)))[:, 0] + 0.5) * h
        x_vao = 0.5 * ((xs_t.max() if sinal > 0 else xs_t.min()) + (xs_b.min() if sinal > 0 else xs_b.max()))
        a = np.array(por_nome[ombro]["cabeca"])
        z0, z1 = zj, a[2]
        faixa = (V[:, 2] >= z0) & (V[:, 2] <= z1 + 0.02 * esc)
        u = np.clip((V[:, 2] - z0) / max(z1 - z0, 1e-3), 0, 1)
        x_fr = x_vao + (a[0] - x_vao) * u
        dentro = sinal * (x_fr - V[:, 0])           # > 0: Into the border (tron)
        larg = 0.05 * esc
        # degrada: just below the armpit the torso side still divides with the arm; 13 cm below the shoulder, no longer
        fundo = suave(z1 - 0.08 * esc, z1 - 0.20 * esc, V[:, 2])
        f_tronco = np.clip(dentro / larg, 0, 1) * faixa * fundo
        f_braco = np.clip(-dentro / (0.02 * esc), 0, 1) * faixa
        braco = [ic[n] for n in CADEIAS[c][1:] if n in ic]     # arm, forearm, hand (the collarbone has its own rule)
        tronco = [ic[n] for n in CADEIAS["tronco"][:4] if n in ic]
        M[:, braco] += (0.5 * esc * f_tronco)[:, None]
        M[:, tronco] += (0.5 * esc * f_braco)[:, None]
        F[c + ":sem_clav"] = np.maximum(F.get(c + ":sem_clav", 0), f_tronco)
        print(f"[volume] axila {c}: go on x {x_vao:.3f} (z {zj:.2f}) up to shoulder x {a[0]:.3f} (z {z1:.2f}); "
              f"{int((f_tronco > 0.5).sum())} vértices do tronco sem braço, {int((f_braco > 0.5).sum())} do braço sem coluna")
    # legs: below the hip joint, the leg on one side does not take what is on the other side of the middle line
    # (only in "volume" mode: in the old weights the groin already divides smooth, and the hard line ripped at kick)
    if modo == "volume" and "LeftUpLeg" in por_nome and "RightUpLeg" in por_nome:
        xm = 0.5 * (por_nome["LeftUpLeg"]["cabeca"][0] + por_nome["RightUpLeg"]["cabeca"][0])
        zq = max(por_nome["LeftUpLeg"]["cabeca"][2], por_nome["RightUpLeg"]["cabeca"][2])
        baixo = V[:, 2] < zq
        larg = 0.01 * esc
        for c, sinal in (("perna.E", 1), ("perna.D", -1)):
            outro_lado = np.clip(-sinal * (V[:, 0] - xm) / larg, 0, 1) * baixo
            M[:, col[c]] += (0.5 * esc * outro_lado)[:, None]
            F[c] = np.maximum(F[c], outro_lado)
    zs = ", ".join(f"{c} {z:.2f}" for c, z in juncao.items() if z is not None)
    print(f"[volume] slices: joins along Z ({zs}); {proibidos} forbidden vertex-chain pairs")
    return M, F


def cirurgia(W_old, nomes_g, W_vol, corpo, F, V, kd, pares):
    """Old weights (Meshy + hands marked) as base: they are smooth and work where there is no loose clothing
    the weight that anatomical separation prohibits (arm on the side of the trunk, shawl, coat; leg on the other side) and it goes
    for the bones allowed in proportion of weights by volume, then softens only the neighborhood of what has changed."""
    ig = {n: k for k, n in enumerate(nomes_g)}
    ic = {n: k for k, n in enumerate(corpo)}
    Wb = np.zeros((len(V), len(corpo)))
    for n, k in ic.items():
        if n in ig:
            Wb[:, k] = W_old[:, ig[n]]
        if n.endswith("Hand"):                    # the old hand includes fingers
            L = n[:-4]
            for m, j in ig.items():
                if m.startswith(L + "Hand") and e_dedo(m):
                    Wb[:, k] += W_old[:, j]
    tot = Wb.sum(1, keepdims=True)
    Wb = np.where(tot > 1e-6, Wb / np.maximum(tot, 1e-9), W_vol)
    if F is None:                                 # variant "just spinning": the old weights as are
        print("[volume] without surgery: old weights kept (only the spinning bones and the mirrored joints)")
        return Wb
    proib = np.zeros_like(Wb)
    for c, ossos in CADEIAS.items():
        for n in ossos:
            if n in ic:
                proib[:, ic[n]] = np.maximum(proib[:, ic[n]], F[c])
    for c in ("braco.E", "braco.D"):
        f = F.get(c + ":sem_clav")
        if f is not None:
            for n in CADEIAS[c][1:]:
                if n in ic:
                    proib[:, ic[n]] = np.maximum(proib[:, ic[n]], f)
    tirado = (Wb * proib).sum(1)
    Wn = Wb * (1 - proib)
    destino = W_vol * (1 - proib)
    sd = destino.sum(1, keepdims=True)
    destino = np.where(sd > 1e-6, destino / np.maximum(sd, 1e-9), 0)
    Wn += destino * tirado[:, None]
    mudou = np.abs(Wn - Wb).sum(1) > 0.05
    # smooths the neighborhood of what has changed (3 past)
    zona = mudou.copy()
    for _ in range(2):
        z2 = zona.copy()
        z2[pares[:, 0]] |= zona[pares[:, 1]]
        z2[pares[:, 1]] |= zona[pares[:, 0]]
        zona = z2
    for _ in range(3):
        acc = Wn.copy()
        cnt = np.ones(len(V))
        np.add.at(acc, pares[:, 0], Wn[pares[:, 1]])
        np.add.at(acc, pares[:, 1], Wn[pares[:, 0]])
        np.add.at(cnt, pares[:, 0], 1)
        np.add.at(cnt, pares[:, 1], 1)
        Wn = np.where(zona[:, None], acc / cnt[:, None], Wn)
    print(f"[volume] cirurgia nos pesos antigos: {int(mudou.sum())} vertices have changed "
          f"(peso proibido tirado: {tirado.sum():.0f} vértices-equivalente)")
    return Wn


def calcular(dados, cfg):
    V = dados["V"].astype(np.float64)
    T = dados["T"].astype(np.int64)
    nomes_g = list(dados["grupos"])
    W_old = dados["W"].astype(np.float64)
    ossos = json.loads(str(dados["ossos"]))
    H = float(V[:, 2].max() - V[:, 2].min())
    esc = H / 1.75
    h = H / 150
    por_nome = {o["nome"]: o for o in ossos}
    corpo = [o["nome"] for o in ossos if o["deforma"] and not e_dedo(o["nome"]) and o["nome"] not in FORA
             and "Twist" not in o["nome"]]
    print(f"[volume] {len(V)} vertices, height {H:.2f} m, voxel {h * 100:.1f} cm, {len(corpo)} bones of the body")
    solido, lo, dims = voxelizar(V, T, h)
    G, ids, sidx = grafo(solido, h)
    _, perto = ndimage.distance_transform_edt(~solido, return_indices=True)
    print(f"[volume] {solido.sum()} solid voxels of {np.prod(dims)}; graph with {G.nnz} edges")
    nv = no_de(V, lo, h, ids, perto)
    centro_v = lo + (sidx[nv] + 0.5) * h
    resto = np.linalg.norm(V - centro_v, axis=1)
    M = np.full((len(V), len(corpo)), np.inf)
    E = np.zeros((len(V), len(corpo)))
    Mz = np.full((len(V), len(corpo)), np.inf)      # trunk metric: height along column
    filhos = {n: [o["nome"] for o in ossos if o["pai"] == n and o["nome"] in corpo] for n in corpo}
    beta = cfg.get("beta", 1.3)
    for k, n in enumerate(corpo):
        o = por_nome[n]
        a, b = np.array(o["cabeca"]), np.array(o["cauda"])
        L = np.linalg.norm(b - a)
        npts = int(np.ceil(L / (0.4 * h))) + 1
        pts = a + np.linspace(0, 1, npts)[:, None] * (b - a)
        sem = np.unique(no_de(pts, lo, h, ids, perto))
        dist = dijkstra(G, directed=False, indices=sem, min_only=True, limit=0.9 * H)
        g = dist[nv] + resto
        e, t, _ = seg(V, a, b)
        E[:, k] = e
        g = np.minimum(g, 2.0 * e + 2 * h)          # loose piece (glasses, tape): without way inside, it is worth the
        #                                             straight distance (double, for air to continue worse than body)
        if n in TRONCO:
            z = V[:, 2]
            Mz[:, k] = np.maximum(0, np.maximum(a[2] - z, z - b[2]))
        pen = np.zeros(len(V))
        pai = o["pai"]
        if pai in por_nome and pai in corpo and n != "Head":
            # side of the joint: behind the plane of the head of the bone, in the direction (head of the father -> head of this)
            nrm = a - np.array(por_nome[pai]["cabeca"])
            if np.linalg.norm(nrm) > 1e-4:
                nrm /= np.linalg.norm(nrm)
                pen += np.maximum(0, -((V - a) @ nrm))
        if "Shoulder" in n:                         # collarbone: below the shoulder line is chest/back
            pen += np.maximum(0, (a[2] - 0.035 * esc) - V[:, 2])
        if len(filhos[n]) == 1:                     # in addition to the joint of the only child ( elbow, knee, fist...)
            c = np.array(por_nome[filhos[n][0]]["cabeca"])
            nrm = c - a
            nrm /= np.linalg.norm(nrm)
            pen += np.maximum(0, (V - c) @ nrm)
        M[:, k] = g + beta * pen
    M, F = separar_por_fatias(M, V, solido, lo, h, corpo, por_nome, esc, modo=cfg.get("base", "antigo"))
    melhor = M.argmin(1)
    Mmin = M[np.arange(len(V)), melhor]
    e_best = E[np.arange(len(V)), melhor]
    sig = np.clip(0.30 * e_best, 0.008 * esc, 0.035 * esc)
    Wc = np.exp(-(M - Mmin[:, None]) / sig[:, None])
    Wc[~np.isfinite(Wc)] = 0
    # only mixes with the relatives of the main bone (father and children; in the column, grandfather and grandson too): the arm does not
    # You go into the chest, the collarbone doesn't go down in the belly, the hip doesn't go up in the chest
    ic0 = {n: k for k, n in enumerate(corpo)}
    parentes = np.zeros((len(corpo), len(corpo)), bool)
    for k, n in enumerate(corpo):
        parentes[k, k] = True
        p = por_nome[n]["pai"]
        if p in ic0:
            parentes[k, ic0[p]] = parentes[ic0[p], k] = True
            pp = por_nome[p]["pai"]
            if n in TRONCO and p in TRONCO and pp in ic0 and pp in TRONCO:
                parentes[k, ic0[pp]] = parentes[ic0[pp], k] = True
    Wc *= parentes[melhor]
    # in the trunk the weight follows the height (the trunk is thick and the bones of the spine are short: by the distance 3D the chest
    # I'd get five bones)
    no_tronco = np.isin(melhor, [ic0[n] for n in TRONCO if n in ic0])
    if no_tronco.any():
        it = [ic0[n] for n in TRONCO if n in ic0]
        comp = np.array([np.linalg.norm(np.array(por_nome[corpo[k]]["cauda"]) - np.array(por_nome[corpo[k]]["cabeca"]))
                         for k in it])
        sz = max(0.45 * float(np.median(comp)), 0.02 * esc)
        Wt = np.exp(-Mz[np.ix_(no_tronco, it)] / sz) * parentes[melhor[no_tronco]][:, it]
        Wc[np.ix_(no_tronco, it)] = Wt
    # up to 4 bones, without crumb
    ordem = np.argsort(-Wc, 1)
    corte = np.zeros_like(Wc, bool)
    np.put_along_axis(corte, ordem[:, :4], True, 1)
    Wc = np.where(corte & (Wc > 0.02), Wc, 0)
    Wc /= Wc.sum(1, keepdims=True)
    # smooths out in space (loose pieces of Tripo mesh take the same weight as neighbors)
    kd = cKDTree(V)
    pares = kd.query_pairs(1.5 * h, output_type="ndarray")
    for _ in range(3):
        acc = Wc.copy()
        cnt = np.ones(len(V))
        np.add.at(acc, pares[:, 0], Wc[pares[:, 1]])
        np.add.at(acc, pares[:, 1], Wc[pares[:, 0]])
        np.add.at(cnt, pares[:, 0], 1)
        np.add.at(cnt, pares[:, 1], 1)
        Wc = acc / cnt[:, None]
    ic = {n: k for k, n in enumerate(corpo)}
    zs = {n: np.array(por_nome[n]["cabeca"]) for n in corpo}
    if cfg.get("base", "antigo") == "antigo":
        Wc = cirurgia(W_old, nomes_g, Wc, corpo, F if cfg.get("cirurgia", True) else None, V, kd, pares)

    # beard (config): in front of the neck, away from the shaft, within the width of the beard -> head; near the chin
    # go whole, on the tip (on the chest) only in part (the beard folds on the chin)
    bc = cfg.get("barba")
    if bc and "neck" in ic and "Head" in ic:
        a, b = zs["neck"], zs["Head"]
        e, t, _ = seg(V, a, b)
        frente = -(V[:, 1] - a[1])                      # The character looks at -Y
        z0 = V[:, 2].min() + bc["z_min"] * H
        meia = bc.get("meia_largura", 0.10) * esc
        faixa = (V[:, 2] > z0) & (V[:, 2] < b[2] + 0.03 * esc) & (np.abs(V[:, 0] - a[0]) < meia)
        perto_eixo = (V[:, 2] > a[2]) & (V[:, 2] < b[2]) & (np.abs(V[:, 0] - a[0]) < 0.12 * esc)
        r_pesc = np.percentile(e[perto_eixo], 15) if perto_eixo.any() else 0.05 * esc
        barba = faixa & (frente > 0.5 * r_pesc) & (e > 1.3 * r_pesc)
        if barba.any():
            fr = suave(1.3 * r_pesc, 1.8 * r_pesc, e[barba])
            fr *= 0.35 + 0.65 * suave(z0, z0 + 0.6 * (b[2] - z0), V[barba, 2])
            fr *= suave(meia, 0.7 * meia, np.abs(V[barba, 0] - a[0]))
            alvo = np.zeros(len(corpo))
            alvo[ic["Head"]] = 1.0
            Wc[barba] = Wc[barba] * (1 - fr[:, None]) + alvo * fr[:, None]
            print(f"[volume] barba: {int((fr > 0.3).sum())} Vertices in front of the neck go with the head "
                  f"(raio do pescoço {r_pesc * 100:.1f} cm, de z {z0:.2f} para cima)")

    # loose clothing: skirt/back cover between hip and bar -> hip, with a fraction of leg
    for chave in ("saia", "casaco"):
        rc = cfg.get(chave)
        if not rc:
            continue
        z_q = zs["Hips"][2]
        z_barra = V[:, 2].min() + rc["barra"] * H
        pernas = [ic[n] for n in corpo if "UpLeg" in n or n.endswith("Leg")]
        eixo = []
        for lado in ("Left", "Right"):
            for n in (lado + "UpLeg", lado + "Leg"):
                o = por_nome[n]
                eixo.append(seg(V, np.array(o["cabeca"]), np.array(o["cauda"]))[0])
        d_perna = np.min(eixo, 0)
        zona = (V[:, 2] > z_barra) & (V[:, 2] < z_q)
        if chave == "casaco":
            # radius of thigh at each height: the inside of the legs (between axles) is trousers, not jacket
            xL = np.array(por_nome["LeftUpLeg"]["cabeca"])[0]
            xR = np.array(por_nome["RightUpLeg"]["cabeca"])[0]
            meio, sep = (xL + xR) / 2, abs(xL - xR)
            dentro = zona & (np.abs(V[:, 0] - meio) < 0.3 * sep)
            zb = np.arange(z_barra - 0.15 * esc, z_q + 0.04, 0.04 * esc)
            rz = []
            for z1 in zb:
                sel = dentro & (np.abs(V[:, 2] - z1) < 0.03 * esc)
                rz.append(np.percentile(d_perna[sel], 30) if sel.sum() > 10 else np.nan)
            rz = np.array(rz)
            ok = np.isfinite(rz)
            if ok.sum() == 0:
                rz = np.full(len(zb), 0.07 * esc)
            else:
                rz = np.interp(zb, zb[ok], rz[ok])
            r_core = np.interp(V[:, 2], zb, rz) * rc.get("folga", 1.2)
            solto = suave(r_core, 1.3 * r_core, d_perna)
            r_core = float(np.median(rz))
        else:
            r_core = 0.0
            solto = np.ones(len(V))
        alt = np.clip((V[:, 2] - z_barra) / max(z_q - z_barra, 1e-3), 0, 1)
        if rc.get("perfil") == "quadratico":
            # the leg pulls the bar, but on the knee almost no longer (the straight line stretched the skirt on the knee at each step)
            f = rc.get("perna_cintura", 0.12) + (rc.get("perna_barra", 0.40) - rc.get("perna_cintura", 0.12)) * (1 - alt) ** 2
        else:
            f = rc.get("perna_barra", 0.45) * (1 - alt) + rc.get("perna_cintura", 0.15) * alt
        tira_frac = (1 - f) * solto * zona
        tira = Wc[:, pernas] * tira_frac[:, None]
        Wc[:, pernas] -= tira
        Wc[:, ic["Hips"]] += tira.sum(1)
        print(f"[volume] {chave}: {int((tira_frac > 0.05).sum())} vertices between the bar (z) {z_barra:.2f}) e o "
              f"quadril passam peso da perna para o quadril (raio da perna {r_core * 100:.1f} cm)")

    # shawl (config by texture color): the part that hangs in front follows the chest and hip, not the forearm
    # nor the hand (hand on the waist pulled the shawl tip through the wrist); near the upper arm it still follows the
    # arm (shawl falls over shoulder)
    xc = cfg.get("xale")
    if xc and "cor" in dados.files:
        cor = dados["cor"].astype(np.float64)
        mx, mn = cor.max(1), cor.min(1)
        sat = (mx - mn) / np.maximum(mx, 1e-6)
        r_, g_, b_ = cor.T
        dlt = np.maximum(mx - mn, 1e-6)
        mat = np.where(mx == r_, ((g_ - b_) / dlt) % 6, np.where(mx == g_, (b_ - r_) / dlt + 2, (r_ - g_) / dlt + 4)) * 60
        mat = np.where(mat > 180, mat - 360, mat)
        zrel = (V[:, 2] - V[:, 2].min()) / H
        e_xale = ((np.abs(mat - xc.get("matiz", 0.0)) < xc.get("matiz_tol", 14)) & (sat > xc.get("sat_min", 0.65))
                  & (mx > xc.get("val_min", 0.15)) & (mx < xc.get("val_max", 0.7))
                  & (zrel > xc.get("z_min", 0.44)) & (zrel < xc.get("z_max", 0.89)))
        for L in ("Left", "Right"):                    # hand skin with the same color (swax, fold) is not shawl
            if L + "Hand" in por_nome:
                o = por_nome[L + "Hand"]
                dm, _, _ = seg(V, np.array(o["cabeca"]), np.array(o["cauda"]))
                e_xale &= dm > 0.05 * esc
        abaixo = [ic[n] for n in corpo if any(k in n for k in ("ForeArm", "Hand"))]
        cima = {L: ic[L + "Arm"] for L in ("Left", "Right") if L + "Arm" in ic}
        tronco = [ic[n] for n in TRONCO if n in ic]
        nV = len(V)
        # fraction of the weight of the arm coming out, by vertex: forearm/whole hand; upper arm according to distance
        # to the bone (the shawl falling over the shoulder still follows the arm) and everything below the elbow
        f_baixo = e_xale.astype(np.float64)
        f_cima = {}
        for L, kb in cima.items():
            o = por_nome[L + "Arm"]
            a, b = np.array(o["cabeca"]), np.array(o["cauda"])
            d, _, _ = seg(V, a, b)
            raio = xc.get("raio_braco", 0.07) * esc
            fr = suave(raio, 1.6 * raio, d)
            fr = np.maximum(fr, suave(b[2] + 0.02 * esc, b[2] - 0.04 * esc, V[:, 2]))   # below the elbow
            f_cima[L] = fr * e_xale
        # the shawl is the same surface of the sleeve: on the skin/smock seam that follows the arm it continues following the
        # arm and passes to the trunk slowly (6 cm rampa through the mesh); without this the amendment torn
        Ei = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], 0), 1), axis=0)
        Lw = np.linalg.norm(V[Ei[:, 0]] - V[Ei[:, 1]], axis=1) + 1e-9
        Gm = sparse.coo_matrix((np.r_[Lw, Lw], (np.r_[Ei[:, 0], Ei[:, 1]], np.r_[Ei[:, 1], Ei[:, 0]])),
                               shape=(nV, nV)).tocsr()
        braco_tot = Wc[:, abaixo].sum(1) + sum(Wc[:, kb] for kb in cima.values())
        ancora = ~e_xale & (braco_tot > 0.15)
        R = xc.get("rampa", 0.06) * esc
        if ancora.any():
            dist = dijkstra(Gm, indices=np.nonzero(ancora)[0], min_only=True, limit=R)
            rampa = suave(0.005 * esc, R, np.minimum(dist, R))
        else:
            rampa = np.ones(nV)
        # smooths the fractions within the shawl (neighbours of shawl and amendment; the amendment is in 0)
        Ab = sparse.coo_matrix((np.ones(2 * len(Ei)), (np.r_[Ei[:, 0], Ei[:, 1]], np.r_[Ei[:, 1], Ei[:, 0]])),
                               shape=(nV, nV)).tocsr()
        conta = (e_xale | ancora).astype(np.float64)
        def alisar(f, it=8):
            f = f * rampa * e_xale
            for _ in range(it):
                viz = Ab @ (f * conta)
                nviz = Ab @ conta
                media = np.where(nviz > 0, viz / np.maximum(nviz, 1e-9), f)
                f = np.where(e_xale, 0.5 * f + 0.5 * media, 0.0)
            return np.clip(f, 0, 1)
        # only below a height (the part that hangs), passing slowly
        if "z_teto" in xc:
            zt0, zt1 = xc["z_teto"]
            teto = suave(zt1, zt0, zrel)
            f_baixo = f_baixo * teto
            f_cima = {L: f * teto for L, f in f_cima.items()}
        it_al = xc.get("alisar", 8)
        f_baixo = alisar(f_baixo, it_al)
        f_cima = {L: alisar(f, it_al) for L, f in f_cima.items()}
        Wx = Wc.copy()
        tira = (Wx[:, abaixo] * f_baixo[:, None]).sum(1)
        Wx[:, abaixo] *= (1 - f_baixo)[:, None]
        for L, kb in cima.items():
            sai = Wx[:, kb] * f_cima[L]
            Wx[:, kb] -= sai
            tira += sai
        # what went out goes to the trunk, in proportion of the trunk that the vertex already had (otherwise, chest/hip by height)
        wt = Wx[:, tronco]
        st = wt.sum(1)
        z_cint = zs["Spine01"][2] if "Spine01" in ic else zs["Hips"][2]
        padrao = np.zeros((len(V), len(tronco)))
        k_peito = tronco.index(ic["Spine02"]) if "Spine02" in ic else 0
        k_quad = tronco.index(ic["Hips"]) if "Hips" in ic else 0
        acima = V[:, 2] > z_cint
        padrao[acima, k_peito] = 1.0
        padrao[~acima, k_quad] = 1.0
        prop = np.where((st > 1e-6)[:, None], wt / np.maximum(st, 1e-9)[:, None], padrao)
        Wx[:, tronco] += prop * tira[:, None]
        Wc = Wx
        print(f"[volume] xale: {int(e_xale.sum())} vertices by color; {int((tira > 0.05).sum())} pass weight of "
              f"braço para o tronco (total {tira.sum():.0f}); emenda com o braço: {int(ancora.sum())} vértices")

    # output: old groups (with fingers) + spin
    saida = list(dict.fromkeys(nomes_g + corpo + [f"{L}{p}Twist" for L in ("Left", "Right")
                                                     for p in ("ForeArm", "Arm")]))
    io = {n: k for k, n in enumerate(saida)}
    W = np.zeros((len(V), len(saida)))
    for n in corpo:
        W[:, io[n]] = Wc[:, ic[n]]
    # fingers: the new hand splits as the old one (hand + fingers)
    ig = {n: k for k, n in enumerate(nomes_g)}
    for L in ("Left", "Right"):
        grupo = [n for n in nomes_g if n == L + "Hand" or (n.startswith(L + "Hand") and e_dedo(n))]
        if not grupo:
            continue
        Wo = W_old[:, [ig[n] for n in grupo]]
        tot = Wo.sum(1)
        tem = tot > 1e-4
        mao = W[:, io[L + "Hand"]].copy()
        for j, n in enumerate(grupo):
            W[tem, io[n]] = mao[tem] * Wo[tem, j] / tot[tem]
    # gyre: forearm (half pulse) and arm (half shoulder)
    for L in ("Left", "Right"):
        for parte, rampa in (("ForeArm", (0.15, 0.95, False)), ("Arm", (0.10, 0.75, True))):
            n = L + parte
            o = por_nome[n]
            _, t, _ = seg(V, np.array(o["cabeca"]), np.array(o["cauda"]))
            s = suave(rampa[0], rampa[1], t)
            if rampa[2]:
                s = 1 - s
            w = W[:, io[n]]
            W[:, io[n + "Twist"]] = w * s
            W[:, io[n]] = w * (1 - s)
    W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
    sem = (W.sum(1) < 0.5).sum()
    print(f"[volume] ready: {len(saida)} groups, {sem} weightless vertices")
    return saida, W.astype(np.float32)


if __name__ == "__main__":
    np.seterr(all="ignore")                     # macOS BLAS warns to nothing in matmul
    dados = np.load(sys.argv[1], allow_pickle=False)
    cfg = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    saida, W = calcular(dados, cfg)
    np.savez_compressed(sys.argv[2], grupos=np.array(saida), W=W)

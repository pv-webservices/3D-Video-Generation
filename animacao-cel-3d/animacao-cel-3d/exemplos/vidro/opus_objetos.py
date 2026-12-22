"""Objects of "The glass that does not shatter" (Opus): what did not exist in the project. The laboratory bottle is the one of the project
(`objetos_testes.frasco`, with film and cracks), increased to read on 9:16; the hammer is Levi's
(`objetos_levi.martelo`).

Catalog rules that apply here: object counts alone (appears before being used, contrasts with background, never disappears
of the hand), transparent glass shows what is inside (147), landed object is actually supported (5 mm above = in the air),
glass glow facing the world (it is from light, not from glass).
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

import kit_blender as K
import objetos_levi as OL
import objetos_testes as OT
import plano_policial as P

_m = OL._m
ESC_FRASCO = 1.45                       # the project balloon has 9 cm; with 13 cm it reads in the vertical general plane


def _vazio(nome, col):
    return OT._vazio(nome, col)


def _filho(o, pai):
    o.parent = pai
    return o


# ------------------------------------------------------------------ the bottle (the project, largest)
def frasco(col, nome="frasco"):
    f = OT.frasco(col, nome, rachaduras=True)
    # (previously 6) the film inside needs to read as a skin inside the glass (in macro the entire balloon read as
    # a beige ball): smaller than the shell, more amber and more covered, with its own contour
    pel = bpy.data.objects.get(nome + "_pelicula")
    if pel is not None:
        pel.scale = (0.90 / 0.96,) * 3
        for sl in pel.material_slots:
            nt = sl.material.node_tree
            for nd in nt.nodes:
                if nd.type == "EMISSION":
                    nd.inputs[0].default_value = K.lin("#eaa24a")
                if nd.type == "MIX_SHADER":
                    nd.inputs[0].default_value = 0.60          # (judge v1: with 0,36 exit beige, saturation 0,34)
    # (reviewer v1, 492) fine zigzag cracks with branches, close to the shell (the design ones were 7 sticks)
    # thick ones that read wheel or umbrella); each segment keeps the normal shell for the script to hide the back
    for o in f["rachaduras"]:
        bpy.data.objects.remove(o, do_unlink=True)
    tinta = OL._m(nome + "_racha2", "#1e2232", "#2a3044")
    r0 = 0.045
    rng = random.Random(11)
    centro = Vector((1.0, 0.0, -0.08)).normalized()
    novas, normais = [], []

    def seg(a, b, raio, nm):
        pa, pb = a.normalized() * r0 * 1.004, b.normalized() * r0 * 1.004
        o = OL._cil(nm, tuple(pa), tuple(pb), raio, tinta, col, 5)
        o.parent = f["pai"]
        o.visible_shadow = False
        o.hide_render = True
        novas.append(o)
        normais.append(((a + b) / 2).normalized())

    eixo1 = centro.orthogonal().normalized()
    eixo2 = centro.cross(eixo1).normalized()
    for k in range(9):
        ang = 2 * math.pi * k / 9 + rng.uniform(-0.2, 0.2)
        dirt = (eixo1 * math.cos(ang) + eixo2 * math.sin(ang))
        p = centro.copy()
        comp = rng.uniform(0.55, 0.95)
        n_ = 5
        for sgi in range(n_):
            jit = (eixo1 * rng.uniform(-1, 1) + eixo2 * rng.uniform(-1, 1)) * 0.06
            q_ = (p + dirt * (comp / n_) + jit).normalized()
            seg(p, q_, 0.00045 if sgi < 2 else 0.00035, f"{nome}_racha{k}_{sgi}")
            if sgi == 2 and rng.random() < 0.6:          # a branch
                dr = (dirt + (eixo1 if k % 2 else eixo2) * 0.8).normalized()
                q2 = (q_ + dr * 0.14).normalized()
                seg(q_, q2, 0.0003, f"{nome}_ramo{k}")
            p = q_
    for k in range(12):                                   # the broken ring around the dot
        if rng.random() < 0.3:
            continue
        a0, a1 = 2 * math.pi * k / 12, 2 * math.pi * (k + 1) / 12
        rr = 0.26 * rng.uniform(0.9, 1.1)
        pa = (centro + (eixo1 * math.cos(a0) + eixo2 * math.sin(a0)) * rr).normalized()
        pb = (centro + (eixo1 * math.cos(a1) + eixo2 * math.sin(a1)) * rr).normalized()
        seg(pa, pb, 0.00032, f"{nome}_anel{k}")
    f["rachaduras"] = novas
    f["rachaduras_n"] = list(zip(novas, normais))
    # the film: clear glass in the middle and stronger amber at the edge (a skin inside, not a liquid)
    if pel is not None:
        for sl in pel.material_slots:
            nt = sl.material.node_tree
            mix = next((nd for nd in nt.nodes if nd.type == "MIX_SHADER"), None)
            if mix is not None:
                lw = nt.nodes.new("ShaderNodeLayerWeight")
                lw.inputs["Blend"].default_value = 0.35
                mr = nt.nodes.new("ShaderNodeMapRange")
                mr.inputs["From Min"].default_value = 0.0
                mr.inputs["From Max"].default_value = 1.0
                mr.inputs["To Min"].default_value = 0.22
                mr.inputs["To Max"].default_value = 0.92
                nt.links.new(lw.outputs["Facing"], mr.inputs["Value"])
                nt.links.new(mr.outputs["Result"], mix.inputs[0])
    vid = bpy.data.objects.get(nome + "_corpo")
    if vid is not None:
        for sl in vid.material_slots:
            for nd in sl.material.node_tree.nodes:
                if nd.type == "EMISSION":
                    nd.inputs[0].default_value = K.lin("#e6f0fb")
    f["pai"].scale = (ESC_FRASCO,) * 3
    f["raio"] = f["raio"] * ESC_FRASCO
    f["gargalo"] = (0.045 * 0.82 + 0.07) * ESC_FRASCO           # from the middle of the body to the mouth
    return f


def frasco_reagente(col, nome="reagente"):
    """Reagent amber glass with stopper (8 cm): what it will fetch when it hits the balloon."""
    ambar = OT._transparente(nome + "_vidro", "#a8622a", 0.78)
    rolha = _m(nome + "_rolha", "#5a4a50", "#c8a07a")
    rotulo = _m(nome + "_rotulo", "#c9b89a", "#f4e8d0")
    pai = _vazio(nome, col)
    c = OL._cil(nome + "_corpo", (0, 0, 0), (0, 0, 0.075), 0.026, ambar, col, 24)
    _filho(c, pai)
    o = OL._cil(nome + "_ombro", (0, 0, 0.075), (0, 0, 0.088), 0.018, ambar, col, 24)
    _filho(o, pai)
    g = OL._cil(nome + "_gargalo", (0, 0, 0.088), (0, 0, 0.102), 0.011, ambar, col, 16)
    _filho(g, pai)
    r = OL._cil(nome + "_rolha", (0, 0, 0.100), (0, 0, 0.118), 0.0125, rolha, col, 16)
    _filho(r, pai)
    rt = OL._cil(nome + "_rotulo", (0, 0, 0.025), (0, 0, 0.055), 0.0265, rotulo, col, 24)
    _filho(rt, pai)
    for x in (c, o, g):
        x.visible_shadow = False
    return {"pai": pai}


# ------------------------------------------------------------------ open notebook and fountain pen
def caderno(col, nome="caderno"):
    """Open notebook (30 x 21 cm), cream pages with half-written lines of ink (nothing readable: scratches),
    wine cover appearing on the edge. Origin in the middle of the spine, on the top; +Y = the top of the pages."""
    papel = _m(nome + "_papel", "#c9b89a", "#f6ecd6")
    capa = _m(nome + "_capa", "#4a2430", "#9a4a50")
    tinta = _m(nome + "_tinta", "#1b1d33", "#2a2c48")
    pai = _vazio(nome, col)
    P.caixa(nome + "_capa", (0, 0, 0.003), (0.31, 0.22, 0.006), capa, col).parent = pai
    for lado in (-1, 1):
        pg = P.caixa(f"{nome}_folhas{lado}", (lado * 0.0755, 0, 0.0085), (0.146, 0.205, 0.006), papel, col,
                     rot=(0, lado * -3.0, 0))
        pg.parent = pai
        for k in range(9 if lado < 0 else 5):           # the right page is still half
            comp = 0.10 - 0.025 * ((k * 3) % 4) / 3
            ln = P.caixa(f"{nome}_linha{lado}_{k}", (lado * 0.075 - (0.10 - comp) / 2 * 0.6, 0.075 - 0.019 * k, 0.0122),
                         (comp, 0.0022, 0.0006), tinta, col, rot=(0, lado * -3.0, 0))
            ln.parent = pai
    return {"pai": pai, "pagina_dir": Vector((0.075, 0.075 - 0.019 * 5, 0.013))}


def caneta(col, nome="caneta"):
    """1903 (14 cm) fountain pen, black with golden rim and feather. Origin at the tip of the feather; +Z = the body."""
    preto = _m(nome + "_corpo", "#141016", "#3a3446")
    ouro = _m(nome + "_aro", "#8a6420", "#e8c060")
    pai = _vazio(nome, col)
    _filho(OL._cil(nome + "_pena", (0, 0, 0.0), (0, 0, 0.018), 0.0035, ouro, col, 10), pai)
    _filho(OL._cil(nome + "_corpo", (0, 0, 0.018), (0, 0, 0.13), 0.0058, preto, col, 14), pai)
    _filho(OL._cil(nome + "_aro", (0, 0, 0.060), (0, 0, 0.066), 0.0062, ouro, col, 14), pai)
    return {"pai": pai}


# ------------------------------------------------------------------ the laminated glass plate and the panty
CHAPA = (0.32, 0.24, 0.009)             # width, background, thickness (two 3,5 mm plates and the film in the middle)


def chapa(col, nome="chapa"):
    """Two sheets of glass with the film in the middle (the laminated glass): clear-blue transparent plate, the thick edge
    shows the three layers (glass, amber film, glass)
    broken) are hidden until the blow. Origin in the middle of the plate; +Z = the top face."""
    W, D, T = CHAPA
    vidro = OT._transparente(nome + "_vidro", "#cfe0f2", 0.42)       # (blind reading: hands turned to balls)
    borda = OT._transparente(nome + "_borda", "#7aa6c8", 0.85)
    pel = _m(nome + "_pelicula", "#c88a3a", "#f2c070")
    brilho = OL._m(nome + "_brilho", "#ffffff", "#ffffff")
    tinta = OL._m(nome + "_racha", "#1e2232", "#2a3044")
    pai = _vazio(nome, col)
    for k, z in enumerate((T / 2 - 0.00175, -T / 2 + 0.00175)):
        v = P.caixa(f"{nome}_vidro{k}", (0, 0, z), (W, D, 0.0035), vidro, col)
        v.parent = pai
        v.visible_shadow = False
    pl = P.caixa(nome + "_pelicula", (0, 0, 0), (W - 0.002, D - 0.002, 0.0016), pel, col)
    pl.parent = pai
    pl.visible_shadow = False
    pl.hide_render = True                 # inside disappears behind the glass; only its edge appears
    for sx, sy, w, d in ((0, D / 2, W, 0.003), (0, -D / 2, W, 0.003), (W / 2, 0, 0.003, D), (-W / 2, 0, 0.003, D)):
        b = P.caixa(f"{nome}_borda{sx:.2f}{sy:.2f}", (sx, sy, 0), (w, d, T), borda, col)
        b.parent = pai
        b.visible_shadow = False
        b2 = P.caixa(f"{nome}_borda_pel{sx:.2f}{sy:.2f}", (sx * 1.002, sy * 1.002, 0),
                     (w * (1.0 if w > 0.01 else 1.3), d * (1.0 if d > 0.01 else 1.3), 0.0018), pel, col)
        b2.parent = pai
        b2.visible_shadow = False
    # the reflection: two thin diagonal bands (the window light) on the top face
    brilhos = []
    for k, (x, larg) in enumerate(()):                           # (blind reading v2: the band did not read; without reflection)
        bb = P.caixa(f"{nome}_brilho{k}", (x, 0.02, T / 2 + 0.0004), (larg, D * 0.72, 0.0004), brilho, col,
                     rot=(0, 0, 32))
        bb.parent = pai
        bb.visible_shadow = False
        brilhos.append(bb)
    # the cracks: 9 rays broken from the point of the blow (a little out of the middle) and two broken rings
    rach = []
    rng = random.Random(7)
    centro = Vector((0.02, -0.01, 0))
    for k in range(9):
        ang = 2 * math.pi * k / 9 + rng.uniform(-0.18, 0.18)
        p = centro.copy()
        comp = rng.uniform(0.09, 0.15)
        passos = 4
        for s in range(passos):
            a2 = ang + rng.uniform(-0.25, 0.25)
            q = p + Vector((math.cos(a2), math.sin(a2), 0)) * (comp / passos)
            q.x = max(-W / 2 + 0.006, min(W / 2 - 0.006, q.x))
            q.y = max(-D / 2 + 0.006, min(D / 2 - 0.006, q.y))
            for zz in (T / 2 + 0.0006, -T / 2 - 0.0006):
                seg = OL._cil(f"{nome}_racha{k}_{s}_{zz > 0:d}", (p.x, p.y, zz), (q.x, q.y, zz), 0.0008, tinta, col, 6)
                seg.parent = pai
                seg.visible_shadow = False
                seg.hide_render = True
                rach.append(seg)
            p = q
    for anel, r in enumerate((0.030, 0.062)):
        n = 11 + anel * 6
        for k in range(n):
            if rng.random() < 0.25:
                continue                      # Broken ring: missing a piece here and there
            a0 = 2 * math.pi * k / n
            a1 = 2 * math.pi * (k + 1) / n
            r0 = r * rng.uniform(0.9, 1.1)
            r1 = r * rng.uniform(0.9, 1.1)
            pa = centro + Vector((math.cos(a0) * r0, math.sin(a0) * r0 * 0.9, 0))
            pb = centro + Vector((math.cos(a1) * r1, math.sin(a1) * r1 * 0.9, 0))
            seg = OL._cil(f"{nome}_anel{anel}_{k}", (pa.x, pa.y, T / 2 + 0.0006), (pb.x, pb.y, T / 2 + 0.0006),
                          0.0007, tinta, col, 6)
            seg.parent = pai
            seg.visible_shadow = False
            seg.hide_render = True
            rach.append(seg)
    return {"pai": pai, "rachaduras": rach, "brilhos": brilhos, "centro_golpe": centro.copy(), "tam": CHAPA}


def calcos(col, nome="calco"):
    """Two wooden pants (5 x 26 x 5 cm) where the plate settles, away from the top wood (the blow is not in the
    capo)."""
    mad = _m(nome + "_madeira", "#4a4058", "#c89a72")
    out = []
    for k in range(2):
        out.append(P.caixa(f"{nome}{k}", (0, 0, 0.025), (0.05, 0.26, 0.05), mad, col))
    return out


def martelo(col, nome="martelo"):
    return OL.martelo(col, nome)


# ------------------------------------------------------------------ drawing effects (2D, camera facing)
def estrela(col, nome="estrela", tam=0.07, cor="#fff4c8", cor_borda="#f3b186"):   # (Judge v1, E51: no black contour)
    """The cartoon impact star: 10 irregular tips, clear plated with thick dark contour (two
    layers: the darkest from behind). Origin in the middle; the script turns to the camera and shows 3-4 frames."""
    rng = random.Random(3)
    pts = []
    for k in range(20):
        a = 2 * math.pi * k / 20
        r = tam * (1.0 if k % 2 == 0 else 0.42) * rng.uniform(0.82, 1.12)
        pts.append((r * math.cos(a), r * math.sin(a), 0.0))
    mat, nt, emi = P._base(nome + "_mat")
    emi.inputs[0].default_value = K.lin(cor)
    mat_b, nt_b, emi_b = P._base(nome + "_borda_mat")
    emi_b.inputs[0].default_value = K.lin(cor_borda)
    pai = _vazio(nome, col)
    o = OL.malha(nome + "_miolo", [(0, 0, 0)] + pts, [(0, 1 + k, 1 + (k + 1) % 20) for k in range(20)], mat, col)
    o.parent = pai
    o.location = (0, 0, 0.002)
    b = OL.malha(nome + "_borda", [(0, 0, 0)] + [(x * 1.16, y * 1.16, 0) for (x, y, _z) in pts],
                 [(0, 1 + k, 1 + (k + 1) % 20) for k in range(20)], mat_b, col)
    b.parent = pai
    for x in (o, b):
        x.visible_shadow = False
        x["sem_colisao"] = True
    return {"pai": pai, "partes": [o, b]}


def gota(col, nome="gota", tam=0.018):
    """Drawing sweat drop: light blue tear with dark outline and a white glow. Flat, facing the
    Camera by script. Origin at the top."""
    azul = P._base(nome + "_mat")
    azul[2].inputs[0].default_value = K.lin("#bfe0f6")
    borda = P._base(nome + "_borda_mat")
    borda[2].inputs[0].default_value = K.lin("#141c30")
    branco = P._base(nome + "_brilho_mat")
    branco[2].inputs[0].default_value = K.lin("#ffffff")
    pts = []
    for k in range(24):
        t = 2 * math.pi * k / 24
        # tear: tip on top (y = 0), belly on bottom
        x = tam * 0.55 * math.sin(t) * (1 - math.cos(t)) / 2 * 1.6
        y = -tam * (1 - math.cos(t)) / 2 * 1.3
        pts.append((x, y, 0))
    cy = sum(p[1] for p in pts) / len(pts)
    pai = _vazio(nome, col)
    b = OL.malha(nome + "_borda", [(0, cy, 0)] + [(x * 1.25, cy + (y - cy) * 1.2, 0) for (x, y, _z) in pts],
                 [(0, 1 + k, 1 + (k + 1) % 24) for k in range(24)], borda[0], col)
    o = OL.malha(nome + "_miolo", [(0, cy, 0)] + pts, [(0, 1 + k, 1 + (k + 1) % 24) for k in range(24)], azul[0],
                 col)
    o.location = (0, 0, 0.0015)
    br = OT._esfera(nome + "_brilho", tam * 0.16, branco[0], col, seg=10, anel=6)
    br.location = (-tam * 0.18, cy - tam * 0.15, 0.003)
    br.scale = (1, 1.6, 0.2)
    for x in (b, o, br):
        x.parent = pai
        x.visible_shadow = False
        x["sem_colisao"] = True
    return {"pai": pai, "partes": [b, o, br]}


def virar_para(obj, ponto, cam_pos, giro=0.0, escala=1.0):
    """Put a flat effect on `ponto`, facing the camera (the +Z of the object for the lens, +Y up)."""
    d = (Vector(cam_pos) - Vector(ponto)).normalized()
    up = Vector((0, 0, 1))
    x = up.cross(d).normalized() if abs(d.z) < 0.97 else Vector((1, 0, 0))
    y = d.cross(x).normalized()
    m = Matrix((x, y, d)).transposed().to_4x4()
    m = m @ Matrix.Rotation(math.radians(giro), 4, "Z") @ Matrix.Diagonal((escala, escala, escala, 1.0))
    m.translation = Vector(ponto)
    obj.matrix_world = m


def mostrar(obj, vis):
    for x in [obj] + list(obj.children_recursive):
        x.hide_render = not vis
        x.hide_viewport = not vis


def vidraria(col, base_xy, z, n=7, semente=5, nome="vidraria"):
    """Season glass on the shelf: crackless balloons, cylindrical flasks and tubes, transparent and
    colored (the same language as the hero jar, smaller)."""
    rng = random.Random(semente)
    cores = ("#dfeaf8", "#cde8d8", "#f0d8b8", "#d8d0f0")
    out = []
    x0, y0 = base_xy
    x = x0
    for k in range(n):
        tipo = rng.choice(("balao", "frasco", "frasco", "tubo"))
        if tipo == "balao":
            g = OT.frasco(col, f"{nome}{k}", rachaduras=False)
            s = rng.uniform(0.85, 1.05)
            g["pai"].scale = (s,) * 3
            g["pai"].location = (x + 0.05, y0, z + g["raio"] * s)
            out.append(g["pai"])
            x += 0.13
        else:
            r = 0.028 if tipo == "frasco" else 0.012
            h = rng.uniform(0.12, 0.20) if tipo == "frasco" else rng.uniform(0.10, 0.14)
            mat = OT._transparente(f"{nome}{k}_vidro", rng.choice(cores), 0.30)
            liq = _m(f"{nome}{k}_liq", "#4a6a8a", rng.choice(("#9ac8e0", "#e0a070", "#a8d8a0")))
            pai = _vazio(f"{nome}{k}", col)
            c = OL._cil(f"{nome}{k}_corpo", (0, 0, 0), (0, 0, h), r, mat, col, 20)
            c.parent = pai
            c.visible_shadow = False
            lq = OL._cil(f"{nome}{k}_liquido", (0, 0, 0.002), (0, 0, h * rng.uniform(0.3, 0.6)), r * 0.88, liq, col,
                         20)
            lq.parent = pai
            pai.location = (x + r + 0.015, y0, z)
            out.append(pai)
            x += 2 * r + 0.05
    return out

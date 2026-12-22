"""Scene objects of the two 10 s (desenho_em_codigo/tests/) tests, in line trace: two-tone plated color,
a brightness per object (original prompt rule: "each lamp, coin or blade wins a brightness"), Freestyle ink.

    import objetos_testes as OT
    c = OT.copo_refresco(col) # glass glass glass with red refreshment and toothpick; c["ice"] grows with geada_em
    p = OT.picole(col) # the frozen block on the toothpick (outside the glass in the morning)
    b = OT.barra_derretida(col) # the soft candy bar on paper, dripping (not chocolate: "the sweet")
    s = OT.saco_milho(col) # paper bag with popcorn corn
    pp = OT.pipocas(col, n=40) # pop popcorn for the pop (pipoca_em puts each in the frame)
Origin of each object: the point by which the hand holds (cup: the middle of the glass; toothpick: the top end; bar: the middle;
bag: the bottom, in the middle). Measurements in meters.
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

import objetos_levi as OL
import plano_policial as P

_m = OL._m


def _esfera(nome, raio, mat, col, seg=16, anel=10):
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=anel, radius=raio)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    o.data.materials.append(mat)
    for pol in o.data.polygons:
        pol.use_smooth = True
    return o


def _vazio(nome, col):
    o = bpy.data.objects.new(nome, None)
    col.objects.link(o)
    return o


def _transparente(nome, cor, alfa, padrao=None):
    """Material plated and transparent (glass, frost): the color as it is (does not receive light), with `alfa` cover.
    `padrao` = (scale, thickness, color) draws the network of frost crystals (Voronoi by the edge of cells, in
    coordinates of the world: does not stretch when frost grows. No projected shadow (whoever uses it puts visible_shadow)."""
    mat = bpy.data.materials.new(nome)
    mat.use_nodes = True
    nt = mat.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs[0].default_value = P.K.lin(cor)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    if padrao:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        vor = nt.nodes.new("ShaderNodeTexVoronoi")
        vor.feature = "DISTANCE_TO_EDGE"
        vor.inputs["Scale"].default_value = padrao[0]
        nt.links.new(geo.outputs["Position"], vor.inputs["Vector"])
        lim = nt.nodes.new("ShaderNodeMath")
        lim.operation = "LESS_THAN"
        lim.inputs[1].default_value = padrao[1]
        nt.links.new(vor.outputs["Distance"], lim.inputs[0])
        cor_mix = nt.nodes.new("ShaderNodeMix")
        cor_mix.data_type = "RGBA"
        cor_mix.inputs[6].default_value = P.K.lin(cor)
        cor_mix.inputs[7].default_value = P.K.lin(padrao[2])
        nt.links.new(lim.outputs[0], cor_mix.inputs[0])
        nt.links.new(cor_mix.outputs[2], emi.inputs[0])
        a = nt.nodes.new("ShaderNodeMath")
        a.operation = "MAXIMUM"
        a.inputs[1].default_value = alfa
        nt.links.new(lim.outputs[0], a.inputs[0])
        fo = nt.nodes.new("ShaderNodeMath")            # (v8b) "strength": the whole frost appears gradually
        fo.operation = "MULTIPLY"
        fo.name = "forca"
        fo.inputs[1].default_value = 1.0
        nt.links.new(a.outputs[0], fo.inputs[0])
        nt.links.new(fo.outputs[0], mix.inputs[0])
    else:
        mix.inputs[0].default_value = alfa
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(emi.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    try:
        mat.surface_render_method = "BLENDED"
    except Exception:
        mat.blend_method = "BLEND"
    return mat


def copo_refresco(col, nome="copo"):
    """Low glass cup (7 cm wide, 11 high) with red refreshment up to 8 cm and wooden toothpick
    standing inside it; the frost (white, with the net of crystals) grows from bottom to top from outside the glass.
    (v3, reviewer and judge 04/12: the glass was an opaque blue cylinder and the refreshment never appeared; now the glass is
    The red one sees, the same red as the popsicle in the morning. The frost stopped in the middle of the glass because the
    `OL._cil` puts the origin in the middle: the frost mesh goes up to the source, which is at the base.)"""
    vidro = _transparente(nome + "_vidro", "#dfeaf8", 0.12)         # (v8) cleaner: red is visible
    refresco = _m(nome + "_refresco", "#a8243a", "#f0465e")       # (v8) the same as the Popsicle
    palito_m = _m(nome + "_palito", "#9a8466", "#e2cfa6")
    brilho = OL._m(nome + "_brilho", "#ffffff", "#ffffff")
    # (v8) grated ice: you can see whether the glass is full or empty (opaca, read "milk cup"); (v8b) plated, without the
    # crystal net (the mosaic, judge)
    geada_m = _transparente(nome + "_geada", "#eef4fc", 0.26)
    pai = _vazio(nome, col)
    r, h = 0.035, 0.11
    v = OL._cil(nome + "_vidro", (0, 0, -h / 2), (0, 0, h / 2), r, vidro, col, 32)
    v.parent = pai
    v.visible_shadow = False
    fundo = OL._cil(nome + "_fundo", (0, 0, -h / 2), (0, 0, -h / 2 + 0.008), r * 0.98, vidro, col, 32)
    fundo.parent = pai
    fundo.visible_shadow = False
    liq = OL._cil(nome + "_liquido", (0, 0, -h / 2 + 0.008), (0, 0, -h / 2 + 0.08), r * 0.93, refresco, col, 32)
    liq.parent = pai
    # (v8) the stick with the mesh centred on the origin and straight (the P.box assa position and spin on the mesh: with the 6° and the
    # roast displacement, the toothpick placed by frame came out crooked and off the axis; the pose of the toothpick comes from the script
    pal = P.caixa(nome + "_palito", (0.0, 0.0, 0.0), (0.012, 0.004, 0.19), palito_m, col)
    pal.parent = pai
    pal.matrix_basis = Matrix.Translation((0.0, 0.0, 0.05))
    for k, (ang, alt, comp) in enumerate(((-40, 0.015, 0.06), (-25, 0.0, 0.035))):
        a = math.radians(ang - 90)
        b = P.caixa(f"{nome}_brilho{k}", (r * 1.01 * math.cos(a), r * 1.01 * math.sin(a), alt),
                    (0.003, 0.0015, comp), brilho, col, rot=(0, 0, ang))
        b.parent = pai
        b.visible_shadow = False
    geada = OL._cil(nome + "_geada", (0, 0, 0), (0, 0, h), r * 1.012, geada_m, col, 32)
    geada.data.transform(Matrix.Translation((0, 0, h / 2)))     # source at the base: grows from bottom to top
    geada.location = (0, 0, -h / 2)
    geada.parent = pai
    geada.scale = (1, 1, 0.001)
    geada.visible_shadow = False
    return {"pai": pai, "geada": geada, "liquido": liq, "palito": pal, "altura": h, "raio": r, "palito_comp": 0.19}


def geada_em(c, f):
    """The frost covers from 0 (nothing) to 1 (the whole cup), from bottom to top."""
    c["geada"].scale = (1, 1, max(0.001, min(1.0, f)))
    c["geada"].hide_render = f <= 0.01


def picole(col, nome="picole"):
    """The frozen refreshment in the shape of the cup, stuck on the toothpick (origin on the top tip of the toothpick): ~5 cm toothpick
    between the handle and the ice. (v3: without white spots and round corner; with pints and live china was read
    like salami or tin.)"""
    gelo = _m(nome + "_gelo", "#a8243a", "#f0465e")             # (v8) the same red as night refreshment
    palito_m = _m(nome + "_palito", "#9a8466", "#e2cfa6")
    geada_m = _transparente(nome + "_geada", "#f6e4ea", 0.0, padrao=(220.0, 0.05, "#ffffff"))
    pai = _vazio(nome, col)
    pal = P.caixa(nome + "_palito", (0, 0, -0.078), (0.014, 0.0045, 0.156), palito_m, col)
    pal.parent = pai
    bl = OL._cil(nome + "_bloco", (0, 0, -0.170), (0, 0, -0.092), 0.0315, gelo, col, 32)     # inside the glass until it comes out
    bv = bl.modifiers.new("quina", "BEVEL")
    bv.width = 0.008
    bv.segments = 3
    bv.limit_method = "ANGLE"
    for pol in bl.data.polygons:
        pol.use_smooth = True
    bl.parent = pai
    # (v8) without the risks of brightness (the "[" read as symbol or tear); (v8b) without the crystal net over (alia
    # "mixed cylinder", judge: ice is the red stone of the refreshment
    return {"pai": pai, "bloco": bl}


def barra_derretida(col, nome="barra"):
    """12 cm candy bar on open, soft wrap paper: the two tips fall 25° and drip (two drops
    Hanging). No mark (cream paper with a smooth red stripe)."""
    papel = _m(nome + "_papel", "#c9b48e", "#f2e6c8")
    faixa = _m(nome + "_faixa", "#8a3a34", "#c85a4a")
    doce = _m(nome + "_doce", "#4a2a20", "#8a5238")
    pai = _vazio(nome, col)
    pai.scale = (1.3, 1.3, 1.3)              # larger than real: in the medium plane to 12 cm disappeared in hand
    # three pieces: the straight middle and the fallen ends (the softened bar folds in the middle of the hand)
    for k, (dx, ang) in enumerate(((-0.045, 25), (0.0, 0), (0.045, -25))):
        seg = P.caixa(f"{nome}_doce{k}", (0, 0, 0), (0.045, 0.034, 0.012), doce, col)
        seg.rotation_euler = (0, math.radians(ang), 0)
        seg.location = (dx, 0, -0.004 - abs(dx) * 0.35)
        seg.parent = pai
        pp = P.caixa(f"{nome}_papel{k}", (0, 0, 0), (0.047, 0.04, 0.004), papel, col)
        pp.rotation_euler = (0, math.radians(ang), 0)
        pp.location = (dx, 0, -0.012 - abs(dx) * 0.35)
        pp.parent = pai
    fx = P.caixa(nome + "_faixa", (0, 0, -0.0115), (0.03, 0.041, 0.005), faixa, col)
    fx.parent = pai
    for k, (x, comp) in enumerate(((-0.064, 0.022), (0.061, 0.03))):
        pg = _esfera(f"{nome}_pingo{k}", 0.006, doce, col)
        pg.scale = (1, 1, comp / 0.012)
        pg.location = (x, 0.004, -0.03 - comp * 0.4)
        pg.parent = pai
    return {"pai": pai}


def barra_pendurada(col, nome="barra"):
    """Soft candy bar hanging from the tip of paper (origin = where fingers pinch): the light paper with the strip
    red on top and the sweet falling soft, bending to the side, with two drops on the tip (13 cm, 30% greater than the
    real to read in the middle plane). (v3: lying in the palm she was behind her hand, because the palm did not turn to the
    camera — forearm to +90° — and reads like straw; hanging, reads from the front.)"""
    papel = _m(nome + "_papel", "#d8cfbf", "#fbf6ea")
    faixa = _m(nome + "_faixa", "#9a2e2a", "#d8483c")
    doce = _m(nome + "_doce", "#4a2a20", "#8a5238")
    pai = _vazio(nome, col)
    pp = P.caixa(nome + "_papel", (0, 0, -0.022), (0.05, 0.008, 0.044), papel, col)
    pp.parent = pai
    fx = P.caixa(nome + "_faixa", (0, 0, -0.03), (0.052, 0.0095, 0.012), faixa, col)
    fx.parent = pai
    x, z, ang = 0.0, -0.044, 0.0
    for k, (comp, dang, larg) in enumerate(((0.03, 5, 0.046), (0.028, 9, 0.044), (0.026, 13, 0.040),
                                            (0.022, 18, 0.034))):
        a0 = math.radians(ang)
        ang += dang
        am = (a0 + math.radians(ang)) / 2
        seg = P.caixa(f"{nome}_doce{k}", (0, 0, 0), (larg, 0.012, comp + 0.004), doce, col)
        seg.rotation_euler = (0, -am, 0)
        seg.location = (x + math.sin(am) * comp / 2, 0, z - math.cos(am) * comp / 2)
        seg.parent = pai
        x += math.sin(am) * comp
        z -= math.cos(am) * comp
    for j, (dx, L) in enumerate(((-0.008, 0.03), (0.009, 0.022))):
        pg = _esfera(f"{nome}_pingo{j}", 0.006, doce, col)
        pg.scale = (1, 1, L / 0.012)
        pg.location = (x + dx, 0, z - L * 0.45)
        pg.parent = pai
    return {"pai": pai}


def saco_milho(col, nome="saco"):
    """Paper bag (12 x 8 x 16 cm) with the sides folded in V (the crease turns trace) and the mouth
    open, the bar facing out; corn appears inside (the popcorn comes out through the mouth, does not cross cover).
    (v3: it was a closed box and read as a crate or brick; the reviewer saw the popcorn crossing the lid.)"""
    papel = _m(nome + "_papel", "#9a8a78", "#e4d2b4")
    dentro = _m(nome + "_dentro", "#5a4c40", "#8a7860")
    milho = _m(nome + "_milho", "#a8781e", "#f2c24a")
    pai = _vazio(nome, col)
    w, d, h, v = 0.06, 0.04, 0.16, 0.028           # half width, half-deep, height, side V smelting
    perfil = [(-w, -d), (w, -d), (w - v, 0.0), (w, d), (-w, d), (-w + v, 0.0)]
    bm = bmesh.new()
    baixo = [bm.verts.new((x, y, 0.0)) for x, y in perfil]
    cima = [bm.verts.new((x, y, h)) for x, y in perfil]
    bm.faces.new(list(reversed(baixo)))
    n = len(perfil)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([baixo[i], baixo[j], cima[j], cima[i]])
    me = bpy.data.meshes.new(nome + "_corpo")
    bm.to_mesh(me)
    bm.free()
    corpo = bpy.data.objects.new(nome + "_corpo", me)
    col.objects.link(corpo)
    corpo.data.materials.append(papel)
    corpo.data.materials.append(dentro)
    sol = corpo.modifiers.new("espessura", "SOLIDIFY")
    sol.thickness = 0.0025
    sol.offset = -1
    sol.material_offset = 1                         # the darker inside (the mouth reads as opening)
    corpo.parent = pai
    # the mouth bar facing out (a strip around, 2 cm), a bit crooked
    bm = bmesh.new()
    k = 1.07
    anel_b = [bm.verts.new((x * k, y * k, h - 0.022)) for x, y in perfil]
    anel_c = [bm.verts.new((x * k, y * k, h + 0.002)) for x, y in perfil]
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([anel_b[i], anel_b[j], anel_c[j], anel_c[i]])
    me2 = bpy.data.meshes.new(nome + "_barra")
    bm.to_mesh(me2)
    bm.free()
    barra = bpy.data.objects.new(nome + "_barra", me2)
    col.objects.link(barra)
    barra.data.materials.append(papel)
    barra.modifiers.new("espessura", "SOLIDIFY").thickness = 0.002
    barra.rotation_euler = (math.radians(2.5), math.radians(-1.5), 0)
    barra.parent = pai
    rnd = random.Random(4)
    for kk in range(11):
        g = _esfera(f"{nome}_grao{kk}", 0.008, milho, col, 8, 6)
        g.location = (rnd.uniform(-0.035, 0.035), rnd.uniform(-0.025, 0.025), h - 0.03 + rnd.uniform(0, 0.012))
        g.parent = pai
    return {"pai": pai, "altura": h + 0.002}


def pipocas(col, n=40, nome="pipoca", semente=7):
    """Popcorns (3 to 4 cm bubbles made of four white gomes) for the burst: pipoca_em(list, q, ...) puts each
    One in a ballistic arc from the mouth of the bag."""
    branco = _m(nome + "_branco", "#d8cdb8", "#fbf6ea")
    miolo = _m(nome + "_miolo", "#c99a3a", "#f0c860")
    rnd = random.Random(semente)
    out = []
    for i in range(n):
        pai = _vazio(f"{nome}{i}", col)
        for k in range(4):
            g = _esfera(f"{nome}{i}_{k}", rnd.uniform(0.008, 0.012), branco, col, 20, 12)
            a = 2 * math.pi * k / 4 + rnd.uniform(-0.4, 0.4)
            g.location = (0.007 * math.cos(a), 0.007 * math.sin(a), rnd.uniform(-0.004, 0.006))
            g.parent = pai
        c = _esfera(f"{nome}{i}_c", 0.005, miolo, col, 12, 8)
        c.location = (0, 0, -0.006)
        c.parent = pai
        # (v3: v.y to the side of the camera, away from Percy; with v.y negative half flew to his face and vest)
        # (v5) lower (up to ~25 cm above the mouth): high, passed in the lens line to the mouth of the two in T5
        dados = {"pai": pai, "t0": rnd.uniform(0, 1), "v": Vector((rnd.uniform(-0.45, 0.45), rnd.uniform(0.05, 0.5),
                                                                    rnd.uniform(1.2, 2.0))),
                 "giro": Vector((rnd.uniform(-9, 9), rnd.uniform(-9, 9), rnd.uniform(-9, 9)))}
        out.append(dados)
    return out


def pipoca_em(lista, q, q0, dur, boca, chao_z, g=9.8, fps=24, tampo=None):
    """Each popcorn comes out of the bag's mouth in the frame q0 + t0*dur and flies in arc (gravity) and to where it hits: on the top
    (`tampo` = (x0, x1, y0, y1) of the rectangle, at the height `chao_z`) or, if you fall outside, on the ground (z = 0); before
    go away. (v3: landed in the air, at the height of the top, off the bench.)"""
    for d in lista:
        qs = q0 + d["t0"] * dur
        o = d["pai"]
        if q < qs:
            for x in [o] + list(o.children):
                x.hide_render = True
            continue
        for x in [o] + list(o.children):
            x.hide_render = False
        t = (q - qs) / fps
        v = d["v"]

        def tempo_ate(z_alvo):
            a, b, c = -0.5 * g, v.z, boca.z - z_alvo
            return (-b - math.sqrt(max(b * b - 4 * a * c, 0.0))) / (2 * a)

        ti = tempo_ate(chao_z + 0.012)
        pi = boca + Vector((v.x * ti, v.y * ti, 0.0))
        no_tampo = tampo is None or (tampo[0] <= pi.x <= tampo[1] and tampo[2] <= pi.y <= tampo[3])
        if not no_tampo:
            ti = tempo_ate(0.012)
        if t >= ti:
            p = boca + Vector((v.x * ti, v.y * ti, 0.0))
            p.z = (chao_z if no_tampo else 0.0) + 0.012
            t = ti
        else:
            p = boca + Vector((v.x * t, v.y * t, v.z * t - 0.5 * g * t * t))
        o.location = p
        o.rotation_euler = (d["giro"].x * t, d["giro"].y * t, d["giro"].z * t)


# The final match was a match for the team04/12): objects that count alone
# (blind reading of v7: the blue machine disappeared on the blue wall, the sweet came out of nowhere and went away from the hand, the bag read as a box
# hard and did not react to the burst; the author: "it is not clear which tool it is using")

def ondas(col, n=4, nome="onda"):
    """Radar waves in the drawing stroke: light yellow arcs "((" that come out of the dish and grow until they disappear. Each arc
    is a flat tape on a ±42° arc around the local axis +X, in the plane XZ (ondas_em turns the plane to the camera)."""
    out = []
    seg = 24
    for i in range(n):
        mat = _transparente(f"{nome}{i}_mat", "#fff3b8", 1.0)
        bm = bmesh.new()
        dentro, fora = [], []
        for k in range(seg + 1):
            a = math.radians(-48 + 96 * k / seg)
            for (lista, r) in ((dentro, 0.94), (fora, 1.06)):
                lista.append(bm.verts.new((r * math.cos(a), 0.0, r * math.sin(a))))
        for k in range(seg):
            bm.faces.new((dentro[k], dentro[k + 1], fora[k + 1], fora[k]))
        me = bpy.data.meshes.new(f"{nome}{i}")
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(f"{nome}{i}", me)
        col.objects.link(o)
        o.data.materials.append(mat)
        o.visible_shadow = False
        o["sem_traco"] = True
        out.append(o)
    return {"arcos": out}


def ondas_em(ond, q, q0, origem, eixo, cam_pos, periodo=14, alcance=0.40, r0=0.06, r1=0.15, larg=0.010,
             ligado=True):
    """Each arc is born in the dish with each `periodo` frames (defaulted), grows from r0 to `alcance` and tunes at the end;
    arc plane contains the axis and faces the camera (read as "((" from any angle)."""
    eixo = Vector(eixo).normalized()
    vis = (Vector(cam_pos) - Vector(origem))
    lado = eixo.cross(vis)
    if lado.length < 1e-6:
        lado = eixo.orthogonal()
    lado.normalize()
    para_cam = eixo.cross(lado).normalized()          # perpendicular to the axis, in the direction of the camera: the normal arc
    # the arc opens in `lado` (front to the lens); v8: opening to the camera, it appeared profile, a risk
    R = Matrix((eixo, para_cam, -lado)).transposed()  # columns: x = axle, y = normal (camera), z = aperture
    n = len(ond["arcos"])
    for i, o in enumerate(ond["arcos"]):
        if not ligado or q < q0:
            o.hide_render = True
            continue
        u = ((q - q0) / periodo + i / n) % 1.0
        if q - q0 < (i / n) * periodo:               # the first cycle of each arc only after connecting
            o.hide_render = True
            continue
        # (v8) the wave front travels: the top of the bow goes from the mouth to `alcance` and the radius grows little (r0 -> r1);
        # Growing from the mouth to 0,78 m, the arches turned huge bands crossing Percy
        r = r0 + (r1 - r0) * u
        topo = alcance * u
        o.hide_render = u > 0.95
        M = R.to_4x4()
        M.translation = Vector(origem) + eixo * (topo - r)
        o.matrix_world = M @ Matrix.Diagonal((r, r, r, 1.0))
        mt = o.data.materials[0]
        for nd in mt.node_tree.nodes:                 # slowly disappear (the big arch is the weakest)
            if nd.type == "MIX_SHADER":
                nd.inputs[0].default_value = max(0.0, 1.0 - u * u) * 0.95


def alavanca(col, nome="alavanca"):
    """Connecting lever on the side of the machine: black plate with the slot, metal rod and red ball
    is the pivot; the rod rotates around the local X (0° = off, down and forward; 110° = on, up)."""
    preto = _m(nome + "_preto", "#141016", "#2e2c36")
    metal = _m(nome + "_metal", "#7a7c88", "#e8e8f0")
    verm = _m(nome + "_vermelho", "#8a1c1c", "#f04a3a")
    brilho = OL._m(nome + "_brilho", "#ffffff", "#ffffff")
    base = _vazio(nome, col)
    placa = P.caixa(nome + "_placa", (0, 0, 0), (0.012, 0.09, 0.26), preto, col)
    placa.parent = base
    piv = _vazio(nome + "_pivo", col)
    piv.parent = base
    haste = OL._cil(nome + "_haste", (0.016, 0, 0), (0.016, 0, 0.20), 0.011, metal, col, 12)
    haste.parent = piv
    bola = _esfera(nome + "_bola", 0.038, verm, col, 24, 14)
    bola.location = (0.016, 0, 0.215)
    bola.parent = piv
    br = _esfera(nome + "_brilho", 0.009, brilho, col, 8, 6)
    br.location = (0.04, -0.016, 0.232)
    br.parent = piv
    return {"pai": base, "pivo": piv, "bola": bola}


def barra_embrulhada(col, nome="barra"):
    """The candy on paper: the bottom half on red paper with the cream strip (without mark), the top of brown candy to the
    shows. `mole` (0 to 1, by barra_mole) folds the candy part to the side and drops two drops. Origin = where the
    fingers pinch (the middle of the paper). 13 cm (30% larger than the real one, to read in the medium plane)."""
    papel = _m(nome + "_papel", "#8e1f22", "#e2463c")
    faixa = _m(nome + "_faixa", "#c8b48e", "#fbf0d6")
    doce = _m(nome + "_doce", "#6a3a1e", "#c88452")          # (v8b) chocolate to milk: against the brown vest
    pai = _vazio(nome, col)
    pp = P.caixa(nome + "_papel", (0, 0, -0.005), (0.052, 0.014, 0.07), papel, col)
    pp.parent = pai
    fx = P.caixa(nome + "_faixa", (0, 0, 0.004), (0.054, 0.0155, 0.018), faixa, col)
    fx.parent = pai
    segs = []
    for k in range(4):
        piv = _vazio(f"{nome}_dobra{k}", col)
        piv.parent = pai if k == 0 else segs[-1]["piv"]
        piv.location = (0, 0, 0.03) if k == 0 else (0, 0, 0.018)
        s = P.caixa(f"{nome}_doce{k}", (0, 0, 0.009), (0.048 - 0.003 * k, 0.012, 0.020), doce, col)
        s.parent = piv
        segs.append({"piv": piv, "seg": s})
    pingos = []
    for j, dx in enumerate((0.004,)):                         # (v8b) a single drop (judge: "one drop")
        pg = _esfera(f"{nome}_pingo{j}", 0.007, doce, col, 12, 8)
        pg.parent = segs[-1]["piv"]
        pg.location = (dx, 0, 0.022)
        pingos.append(pg)
    return {"pai": pai, "segs": segs, "pingos": pingos}


def barra_mole(b, mole, q=0):
    """Soften the sweet: each gome folds soft*22° to the side (+local X) and the drops descend and stretch."""
    for k, s in enumerate(b["segs"]):
        if k > 0:
            s["piv"].rotation_euler = (0, math.radians(22 * mole), 0)
    for j, pg in enumerate(b["pingos"]):
        estica = 1.0 + 2.2 * mole * (0.8 + 0.2 * math.sin(q * 0.3 + j))
        pg.scale = (1, 1, estica)
        pg.location.z = 0.022 + 0.004 * estica
        pg.hide_render = mole < 0.15


def saco_espiga(col, nome="saco"):
    """Brown paper bag with mouth wrapped down (closed, like popcorn corn bag) and a corn cob
    drawn on the front (yellow, with green leaves): reads "maize" without text. The body is a mesh with the sides in
    V; `estufa` (by saco_estufa) swells the middle and opens the mouth in the burst. Origin = the background, in the middle."""
    papel = _m(nome + "_papel", "#8a6a44", "#e8c48e")
    rolo_m = _m(nome + "_rolo", "#7a5a38", "#d8b07c")
    amarelo = _m(nome + "_espiga", "#b8861a", "#ffd24a")
    verde = _m(nome + "_folha", "#2e6a34", "#7cc46a")
    dentro = _m(nome + "_dentro", "#4a3a2c", "#7a6048")
    pai = _vazio(nome, col)
    w, d, h = 0.07, 0.045, 0.17
    me = bpy.data.meshes.new(nome + "_corpo")
    bm = bmesh.new()
    nz, nx = 8, 6
    aneis = []
    for iz in range(nz + 1):
        z = h * iz / nz
        anel = []
        # rounded rectangle (full bag has sides a little bulged)
        for k in range(4 * nx):
            t = 2 * math.pi * k / (4 * nx)
            c, s_ = math.cos(t), math.sin(t)
            x = w * math.copysign(abs(c) ** 0.22, c)       # (v8b) straight sides, round corner (li barrel)
            y = d * math.copysign(abs(s_) ** 0.22, s_)
            anel.append(bm.verts.new((x, y, z)))
        aneis.append(anel)
    for a, b2 in zip(aneis[:-1], aneis[1:]):
        m_ = len(a)
        for k in range(m_):
            bm.faces.new((a[k], a[(k + 1) % m_], b2[(k + 1) % m_], b2[k]))
    bm.faces.new(list(reversed(aneis[0])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)      # normal out (Solidify shell goes in)
    bm.to_mesh(me)
    bm.free()
    corpo = bpy.data.objects.new(nome + "_corpo", me)
    col.objects.link(corpo)
    corpo.data.materials.append(papel)
    corpo.data.materials.append(dentro)
    sol = corpo.modifiers.new("espessura", "SOLIDIFY")
    sol.thickness = 0.0025
    sol.offset = -1
    sol.material_offset = 1
    corpo.parent = pai
    base_co = [v.co.copy() for v in me.vertices]
    # the roll of the mouth (folded out twice): a flat tube around
    rolo = OL._cil(nome + "_rolo", (-w * 1.06, 0, 0), (w * 1.06, 0, 0), 0.016, rolo_m, col, 16)
    rolo.scale = (1, 1, 0.75)
    rolo.location = (0, 0, h - 0.004)
    rolo.parent = pai
    rolo2 = OL._cil(nome + "_rolo2", (0, -d * 1.08, 0), (0, d * 1.08, 0), 0.015, rolo_m, col, 16)
    rolo2.scale = (1, 1, 0.75)
    rolo2.location = (0, 0, h - 0.004)
    rolo2.parent = pai
    # the cob drawn on both broad faces (the back camera of the counter sees +Y, the insert sees -Y): grains in
    # grid in a yellow drop, with two green leaves
    grao_m = _m(nome + "_grao", "#8a5a10", "#d89a28")
    deco_pai = _vazio(nome + "_deco", col)
    deco_pai.parent = pai
    deco = []
    for lado_f, sy in (("f", -1), ("t", 1)):
        frente = sy * (d * 1.0 + 0.0035)
        # (v8b) large ear and ear (alia "prediozinho or battery with a green check"): high and rounded drop,
        # unfounded rows of grains, two long straw leaves rising from the sides
        esp = P.caixa(f"{nome}_espiga_{lado_f}", (0, frente, 0.088), (0.046, 0.003, 0.112), amarelo, col)
        bv = esp.modifiers.new("quina", "BEVEL")
        bv.width = 0.021
        bv.segments = 6
        esp.parent = deco_pai
        deco.append(esp)
        for iz in range(7):
            for ix in range(4):
                xg = (ix - 1.5) * 0.0095 + (0.0047 if iz % 2 else 0.0)
                if abs(xg) > 0.017:
                    continue
                g = P.caixa(f"{nome}_g{lado_f}{iz}{ix}", (xg, frente + sy * 0.0020, 0.050 + iz * 0.0118),
                            (0.0062, 0.001, 0.0078), grao_m, col)
                bvg = g.modifiers.new("quina", "BEVEL")
                bvg.width = 0.0025
                bvg.segments = 2
                g.parent = deco_pai
                deco.append(g)
        for j, (sx, ang) in enumerate(((-1, -12), (1, 12))):
            f = P.caixa(f"{nome}_folha{lado_f}{j}", (sx * 0.024, frente + sy * 0.0042, 0.062), (0.014, 0.002, 0.10),
                        verde, col, rot=(0, ang, 0))
            bv = f.modifiers.new("quina", "BEVEL")
            bv.width = 0.0065
            bv.segments = 3
            f.parent = deco_pai
            deco.append(f)
    return {"pai": pai, "corpo": corpo, "base_co": base_co, "rolos": [rolo, rolo2], "altura": h, "w": w, "d": d,
            "deco": deco, "deco_pai": deco_pai}


def saco_estufa(s, f, abre=0.0):
    """Swelling the bag (f from 0 to 1: the medium grows up to 18%) and with `abre` > 0, the roll of the mouth unfolds (sobe and disappear)."""
    me = s["corpo"].data
    h = s["altura"]
    for v, co in zip(me.vertices, s["base_co"]):
        u = co.z / h
        k = 1.0 + 0.14 * f * math.sin(math.pi * min(max(u, 0.0), 1.0))
        v.co = Vector((co.x * k, co.y * k, co.z))
    me.update()
    k_meio = 1.0 + 0.18 * f
    if s.get("deco_pai"):                            # the drawing of the ear accompanies the face that greenhouses the
        s["deco_pai"].scale = (1.0 + 0.12 * f, k_meio, 1.0)
    for rl in s["rolos"]:
        rl.location.z = h - 0.004 + 0.03 * abre
        rl.scale = (1, 1, 0.75 * (1.0 - 0.85 * abre))
        rl.hide_render = abre > 0.9


def flocos(col, n=36, nome="floco", semente=3):
    """Snowflakes (white records from 5 to 8 mm, plated, untraced) for the night that freezes: flocos_em puts each
    falling slowly, swinging sideways, inside a box (back to the top when it arrives below)."""
    mat = _transparente(nome + "_mat", "#f4f8ff", 0.95)
    rnd = random.Random(semente)
    out = []
    for i in range(n):
        o = _esfera(f"{nome}{i}", rnd.uniform(0.0035, 0.0055), mat, col, 8, 6)
        o.visible_shadow = False
        out.append({"o": o, "u": Vector((rnd.random(), rnd.random(), rnd.random())), "fase": rnd.uniform(0, 6.28),
                    "v": rnd.uniform(0.16, 0.28)})
    return out


def flocos_em(lista, q, q0, caixa, fps=24, q1=None):
    """Each flake falls in the box (x0, x1, y0, y1, z0, z1) from the q0 frame (before, and after q1, hidden)."""
    x0, x1, y0, y1, z0, z1 = caixa
    for d in lista:
        o = d["o"]
        if q < q0 or (q1 is not None and q >= q1):
            o.hide_render = True
            continue
        o.hide_render = False
        t = (q - q0) / fps
        u = d["u"]
        z = z1 - ((u.z * (z1 - z0) + d["v"] * t) % (z1 - z0))
        x = x0 + u.x * (x1 - x0) + 0.02 * math.sin(d["fase"] + 2.2 * t)
        y = y0 + u.y * (y1 - y0) + 0.015 * math.cos(d["fase"] + 1.7 * t)
        o.location = (x, y, z)


def geada_corrimao(col, centro, comp=0.9, larg=0.11, nome="geada_trilho"):
    """White frost on the rail (draws from glass to side with geada_corrimao_em): the cold of the night seen
    No thermometer required."""
    mat = _transparente(nome + "_mat", "#f2f6fe", 0.85)          # (v8b) white plated, not mosaicd (judge)
    o = P.caixa(nome, (0, 0, 0), (comp, larg * 1.02, 0.006), mat, col)
    o.location = Vector(centro)
    o.visible_shadow = False
    o.scale = (0.001, 1, 1)
    return o


def geada_corrimao_em(o, f, teto=1.0):
    """(v8b) the frost of the entire handrail appears gradually (growing from the glass it was born as a white rectangle
    Under it, "a cup rest"); `teto` limits strength (in the morning, weaker: the white glass disappeared in it)."""
    o.scale = (1, 1, 1)
    f = max(0.0, min(1.0, f)) * teto
    for nd in o.data.materials[0].node_tree.nodes:
        if nd.name == "forca":
            nd.inputs[1].default_value = f
        elif nd.type == "MIX_SHADER" and not nd.inputs[0].is_linked:
            nd.inputs[0].default_value = 0.85 * f
    o.hide_render = f <= 0.01


def frasco(col, nome="frasco", rachaduras=True):
    """(glass, 06/12) Laboratory glass balloon (round body of 9 cm and neck of 7 cm), transparent, with the
    dry film inside (the collodium that let the glass crack without breaking: a thin amber veil) and, if
    `rachaduras`, star cracks from the outside (hidden to impact; script shows).
    Origin in the center of the body; +Z = the neck."""
    vidro = _transparente(nome + "_vidro", "#dfeaf8", 0.14)
    veu = _transparente(nome + "_pelicula", "#e8c890", 0.20)
    brilho = OL._m(nome + "_brilho", "#ffffff", "#ffffff")
    pai = _vazio(nome, col)
    r = 0.045
    corpo = _esfera(nome + "_corpo", r, vidro, col, seg=28, anel=18)
    corpo.parent = pai
    corpo.visible_shadow = False
    gargalo = OL._cil(nome + "_gargalo", (0, 0, r * 0.82), (0, 0, r * 0.82 + 0.07), 0.014, vidro, col, 20)
    gargalo.parent = pai
    gargalo.visible_shadow = False
    boca = OL._cil(nome + "_boca", (0, 0, r * 0.82 + 0.066), (0, 0, r * 0.82 + 0.074), 0.017, vidro, col, 20)
    boca.parent = pai
    boca.visible_shadow = False
    pel = _esfera(nome + "_pelicula", r * 0.96, veu, col, seg=24, anel=14)
    pel.parent = pai
    pel.visible_shadow = False
    # brightness: two curved risks (elipsoids lying on the shell) at the top, left and front (the side of the cameras,
    # -Y.) (1st test: 3 mm boxes were running along with the balloon and with it lying on the floor, they turned two dashes
    # whites loose on the floor.) `brilhos` saves the local matrix of each: the script keeps the brightness turned to the
    # world (just walks with the balloon, not spins) — the reflection is of light, not glass.
    brilhos = []
    # (blind reading 06/12: the long risk with the point below reads a "!"; the second goes to the side, small and round)
    for k, (d, esc) in enumerate((((-0.52, -0.55, 0.65), (0.0042, 0.0016, 0.0125)),
                                  ((-0.22, -0.72, 0.62), (0.0024, 0.0014, 0.0030)))):
        n = Vector(d).normalized()
        b = _esfera(f"{nome}_brilho{k}", 1.0, brilho, col, seg=12, anel=8)
        q = n.to_track_quat("Y", "Z")
        b.matrix_basis = Matrix.Translation(n * r * 1.004) @ q.to_matrix().to_4x4() @ Matrix.Diagonal((*esc, 1.0))
        b.parent = pai
        b.visible_shadow = False
        brilhos.append((b, b.matrix_basis.copy()))
    rach = []
    if rachaduras:
        tinta = OL._m(nome + "_racha", "#1e2232", "#2a3044")
        # a star of 7 traces broken from a point on the side (which hits the ground), covering the middle of the body
        centro = Vector((r, 0.0, -0.005))
        for k in range(7):
            ang = math.radians(-70 + k * 22)
            comp = 0.022 + 0.008 * ((k * 5) % 3)
            pts = [centro]
            for s in range(1, 4):
                t = s / 3.0
                d = Vector((-0.55 * t, math.cos(ang) * t, math.sin(ang) * t)).normalized()
                p = d * r * 1.004
                p = centro.lerp(p, t) if s < 3 else p
                pts.append((centro + (p - centro) * (comp / r) * 1.6).normalized() * r * 1.006)
            for s in range(len(pts) - 1):
                a_, b_ = pts[s], pts[s + 1]
                seg = OL._cil(f"{nome}_racha{k}_{s}", tuple(a_), tuple(b_), 0.0009, tinta, col, 6)
                seg.parent = pai
                seg.visible_shadow = False
                seg.hide_render = True
                rach.append(seg)
    return {"pai": pai, "raio": r, "rachaduras": rach, "brilhos": brilhos}

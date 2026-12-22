"""Scene objects and object animations of the inserts of "The rivet" (levi/planos.md: 10, 11, 15, 17, 19, 24, 29),
in line trace: color plated with light and shadow, ink contour (Freestyle) only in what is in "scene".

    import objetos_levi as OL
    b = OL.bolso(col, "lonna", origin, spin) # corner of the pocket of the pants lying on the table (+ rivet)
    m = OL.martelo(col); OL.martellar(m, b["rebite_topo"], q_bate=46)
    s = OL.Brightness(effects); OL.Brightness(s, dot, q0, camera_pos) #Drawing brightness (star) without ink
    cx = OL.caixa_dinheiro(col, origin, spin); OL.moeda_girando(cx["currency"], cx["fund"], q0, q1)
    c = OL.carta(col, text, origin, gyro); OL.scrit (c, q0, q1); OL.dobrar(c, q0)
    p = OL.patent(col, text, origin, gyro); OL.carimbar(p, q_bate)
    OL.calca_vitrine(col, center) # the pants copied in the store window across the street
    OL.bolso(col, "jeans", ...) #to today's jeans (plan 29)

Text that is written on time is in the collection `textos` (outside ink lines: the letter is not yet written
transparent and cannot be contoured).
"""
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector

import kit_blender as K
import plano_policial as P

FONTES = os.environ.get("DESENHO_FONTES", "/System/Library/Fonts/Supplemental/")   # macOS; in Windows/Linux, point to the source folder
TINTA = "#1b1d33"


def _m(nome, sombra, luz=None, **kw):
    return P.mat_chapado(nome, sombra, luz, **kw)


def _para(o, col):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    col.objects.link(o)
    return o


def _fonte(arquivo):
    return bpy.data.fonts.load(FONTES + arquivo, check_existing=True)


def malha(nome, verts, faces, mat, col):
    me = bpy.data.meshes.new(nome)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    me.update()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    if mat:
        o.data.materials.append(mat)
    return o


def placa(nome, contorno, espessura, mat, col, chanfro=0.0):
    """2D polygon (x, y) extruded upwards (0 to `espessura`), border with optional chamfer."""
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, 0.0)) for x, y in contorno]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    topo = [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, espessura), verts=topo)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    o.data.materials.append(mat)
    if chanfro:
        bv = o.modifiers.new("chanfro", "BEVEL")
        bv.width = chanfro
        bv.segments = 2
        bv.limit_method = "ANGLE"
    return o


def texto(nome, txt, tam, mat, col, fonte="Times New Roman.ttf", alinhar="LEFT", extrude=0.0, espaco=1.0,
          alinhar_y="CENTER"):
    cu = bpy.data.curves.new(nome, "FONT")
    cu.body = txt
    cu.align_x = alinhar
    cu.align_y = alinhar_y
    cu.size = tam
    cu.extrude = extrude
    cu.space_line = espaco
    cu.font = _fonte(fonte)
    o = bpy.data.objects.new(nome, cu)
    col.objects.link(o)
    o.data.materials.append(mat)
    return o


def _arco(c, rx, ry, a0, a1, n):
    return [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * k / (n - 1))),
             c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * k / (n - 1)))) for k in range(n)]


def _pontos_ao_longo(pts, passo):
    """Points equally spaced along a polyline, with each one's direction."""
    out = []
    seg = [(Vector(a), Vector(b)) for a, b in zip(pts, pts[1:])]
    resto = 0.0
    for a, b in seg:
        d = b - a
        L = d.length
        if L < 1e-9:
            continue
        t = resto
        while t < L:
            out.append((a + d * (t / L), d.normalized()))
            t += passo
        resto = t - L
    return out


def pesponto(nome, pts, mat, col, z, passo=0.005, comp=0.0031, larg=0.00075, alt=0.0002):
    """Stitched along the polyline `pts` (x, y), at height z (one object only)."""
    verts, faces = [], []
    for p, d in _pontos_ao_longo(pts, passo):
        n = Vector((-d.y, d.x))
        a = p - d * (comp / 2)
        b = p + d * (comp / 2)
        base = len(verts)
        for q in (a - n * larg / 2, b - n * larg / 2, b + n * larg / 2, a + n * larg / 2):
            verts.append((q.x, q.y, z))
        for q in (a - n * larg / 2, b - n * larg / 2, b + n * larg / 2, a + n * larg / 2):
            verts.append((q.x, q.y, z + alt))
        faces += [(base + 4, base + 5, base + 6, base + 7), (base, base + 1, base + 5, base + 4),
                  (base + 1, base + 2, base + 6, base + 5), (base + 2, base + 3, base + 7, base + 6),
                  (base + 3, base, base + 4, base + 7)]
    return malha(nome, verts, faces, mat, col)


def _cil(nome, a, b, r, mat, col, n=32):
    a, b = Vector(a), Vector(b)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=(b - a).length, location=(a + b) / 2, vertices=n)
    o = bpy.context.active_object
    o.name = nome
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    o.data.materials.append(mat)
    _para(o, col)
    return o


def _assar(o):
    """Puts the transformation of the object within the mesh (the origin stays where the parent is): the object can be rotated
    for whole quaternion, or to be a son without inverse, without losing the spin that laid him."""
    o.data.transform(o.matrix_basis)
    o.matrix_basis = Matrix.Identity(4)


def _liso_malha(o):
    o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    o.data.update()


def _sem_sombra(*objs):
    for o in objs:
        o.visible_shadow = False


# ------------------------------------------------------------------ rivet and pocket

ESTILOS = {
    # raw canvas of 1873 (almost white), straw line, new copper rivet
    "lona": {"tecido": ("#c9b994", "#f1e6cc"), "trama": "#e9dfc4", "trama_sombra": "#c3b28d",
             "forro": ("#bba983", "#e0d2ae"), "linha": ("#a0702c", "#cf933c"), "cobre": ("#a85a32", "#f2a56c"),
             "trama_escala": 190.0, "diagonal": False},
    # today's blue brim (without mark: bowless in the back pocket, without label), golden seam, aged rivet
    "jeans": {"tecido": ("#1d3357", "#3c6194"), "trama": "#4569a0", "trama_sombra": "#24406a",
              "forro": ("#1a2f52", "#34598c"), "linha": ("#a76a20", "#dca04a"), "cobre": ("#6a3420", "#d98a52"),
              "trama_escala": 360.0, "diagonal": True},
}


def mat_tecido(nome, estilo, forro=False):
    """Fabric with the fabric appearing only closely: thin wires in both directions (lone) or diagonally (sarja of the
    brim), with color almost equal to that of the fabric (in light a lighter tone, in shade a darker tone)."""
    e = ESTILOS[estilo]
    cores = e["forro"] if forro else e["tecido"]
    mat, nt, emi = P._base(nome)
    ramp = P._luz_ramp(nt, [(0.0, cores[0]), (0.45, cores[1])])
    fio = P._luz_ramp(nt, [(0.0, e["trama_sombra"]), (0.45, e["trama"])])
    tc = nt.nodes.new("ShaderNodeTexCoord")

    def bandas(direcao, limiar):
        wv = nt.nodes.new("ShaderNodeTexWave")
        wv.wave_type = "BANDS"
        wv.bands_direction = direcao
        wv.inputs["Scale"].default_value = e["trama_escala"]      # period = 0,314 / scale
        wv.inputs["Distortion"].default_value = 0.0
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
        gt = nt.nodes.new("ShaderNodeMath")
        gt.operation = "GREATER_THAN"
        gt.inputs[1].default_value = limiar
        nt.links.new(wv.outputs["Fac"], gt.inputs[0])
        return gt.outputs[0]
    if e["diagonal"]:
        cor = P._mix(nt, ramp.outputs[0], fio.outputs[0], bandas("DIAGONAL", 0.72))
        if estilo == "jeans" and not forro:
            # (v9) the white web appearing in dots between the diagonals (brim bed: the blue on top, the wire
            # raw underneath); without it the brim close was a smooth blue with stripes
            ns = nt.nodes.new("ShaderNodeTexNoise")
            ns.inputs["Scale"].default_value = e["trama_escala"] * 2.4          # (v9b: x0,55 gave 5 mm stains)
            ns.inputs["Detail"].default_value = 1.0
            nt.links.new(tc.outputs["Object"], ns.inputs["Vector"])
            gt = nt.nodes.new("ShaderNodeMath")
            gt.operation = "GREATER_THAN"
            gt.inputs[1].default_value = 0.68
            nt.links.new(ns.outputs["Fac"], gt.inputs[0])
            claro = P._luz_ramp(nt, [(0.0, "#4e668e"), (0.45, "#8ea4c6")])
            cor = P._mix(nt, cor, claro.outputs[0], gt.outputs[0])
    else:
        cor = P._mix(nt, ramp.outputs[0], fio.outputs[0], bandas("X", 0.86))
        cor = P._mix(nt, cor, fio.outputs[0], bandas("Y", 0.9))
    nt.links.new(cor, emi.inputs[0])
    return mat


def rebite(nome, col, mat, raio=0.0052, solto=False, brilho_col=None, escuro=None, luz_dir=(-0.6, -0.3, 0.75)):
    """Rivet: the dome head over the ring (the darker washer) and a small glow on the side of the light.
    `solto`: before hammering (higher, the entire dome)."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=raio, segments=32, ring_count=16)
    cab = bpy.context.active_object
    cab.name = nome
    cab.scale = (1.0, 1.0, 0.95 if solto else 0.48)
    cab.data.materials.append(mat)
    _para(cab, col)
    _liso_malha(cab)
    bpy.ops.mesh.primitive_cylinder_add(radius=raio * 1.22, depth=raio * 0.26, vertices=32,
                                        location=(0, 0, -raio * 0.04))
    anel = bpy.context.active_object
    anel.name = nome + "_anel"
    anel.data.materials.append(escuro or mat)
    _para(anel, col)
    anel.parent = cab
    anel.matrix_parent_inverse = Matrix.Identity(4)
    if brilho_col is not None:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=raio * 0.3, segments=16, ring_count=8)
        bl = bpy.context.active_object
        bl.name = nome + "_brilho"
        mb, nt, emi = P._base(nome + "_brilho_mat")
        emi.inputs[0].default_value = K.lin("#ffe2c4")
        bl.data.materials.append(mb)
        _para(bl, brilho_col)
        d = Vector(luz_dir).normalized()
        bl.location = (d.x * raio * 0.42, d.y * raio * 0.42, raio * 0.82)
        bl.scale = (1.0, 0.7, 0.35)
        bl.visible_shadow = False
        bl.parent = cab
        bl.matrix_parent_inverse = Matrix.Identity(4)
    return cab


def bolso(col, estilo, origem, giro=0.0, nome=None, rebite_solto=False, sem_tinta=None):
    """Corner of front pocket of a lying pants (the front panel with the curved opening, the waist, the seam
    side, double pespoint and rivet in the bottom corner, where the opening meets the seam). Origin = corner of
    panel bottom-left (side edge), on top. 30 x 26 cm panel."""
    nome = nome or f"bolso_{estilo}"
    e = ESTILOS[estilo]
    tec = mat_tecido(nome + "_tecido", estilo)
    forro = mat_tecido(nome + "_forro", estilo, forro=True)
    linha = _m(nome + "_linha", *e["linha"])
    cobre = _m(nome + "_cobre", *e["cobre"])
    cobre_esc = _m(nome + "_cobre_esc", "#4a2214", "#8e4a2a")
    col_costura = sem_tinta or col                 # line sewing has no paint contour
    W, H, CB = 0.30, 0.26, 0.22                     # width, height, where the waist begins
    esp = 0.0028
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    # pocket lining (which appears inside the opening) and the bottom panel
    fundo = placa(nome + "_fundo", [(0, 0), (W, 0), (W, CB), (0, CB)], esp, forro, col, chanfro=0.0012)
    fundo.parent = pai
    # front panel with the opening in ellipse room (from the waist to the side seam)
    arco = _arco((0.0, CB), 0.115, 0.125, 0, -90, 24)            # A (0,115; 0,22) to B (0; 0,095)
    cont = [(0.0, 0.0), (W, 0.0), (W, CB)] + arco[:-1] + [arco[-1]]
    frente = placa(nome + "_frente", cont, esp, tec, col, chanfro=0.0015)
    frente.location.z = esp
    frente.parent = pai
    # Cos
    cos = placa(nome + "_cos", [(0, CB), (W, CB), (W, H), (0, H)], esp * 1.6, tec, col, chanfro=0.0018)
    cos.location.z = esp * 0.6
    cos.parent = pai
    z_topo = esp * 2
    # double pespoint accompanying the opening (5 and 10 mm into the panel), the waist and the side seam
    for k, dd in enumerate((0.006, 0.0115)):
        pts = _arco((0.0, CB), 0.115 + dd, 0.125 + dd, -2, -88, 30)
        pe = pesponto(f"{nome}_pesp_bolso{k}", pts, linha, col_costura, z_topo + 0.00005)
        pe.parent = pai
    pe = pesponto(f"{nome}_pesp_cos", [(0.004, CB + 0.006), (W - 0.004, CB + 0.006)], linha, col_costura,
                  esp * 0.6 + esp * 1.6 + 0.00005)
    pe.parent = pai
    pe = pesponto(f"{nome}_pesp_lado", [(0.007, 0.004), (0.007, 0.095 - 0.022)], linha, col_costura,
                  z_topo + 0.00005)
    pe.parent = pai
    # rivet in the bottom corner of the opening (on the side seam)
    rb = rebite(nome + "_rebite", col, cobre, solto=rebite_solto, brilho_col=sem_tinta, escuro=cobre_esc)
    rb.location = (0.0135, 0.095 + 0.004, z_topo + (0.0032 if rebite_solto else 0.0006))
    rb.parent = pai
    # the other rivet, in the top corner (on the waist), already beaten
    rb2 = rebite(nome + "_rebite_cima", col, cobre, brilho_col=sem_tinta, escuro=cobre_esc)
    rb2.location = (0.115 - 0.004, CB - 0.0105, z_topo + 0.0006)
    rb2.parent = pai
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    bpy.context.view_layer.update()
    return {"pai": pai, "rebite": rb, "topo": z_topo, "rebite_cima": rb2,
            "rebite_mundo": lambda: rb.matrix_world.translation.copy()}


def bater_rebite(rb, q_bate, z_topo):
    """The loose rivet flat on the hammered (high dome -> low) and settles."""
    for q, sz, dz in ((q_bate - 1, 0.95, 0.0032), (q_bate, 0.42, 0.0004), (q_bate + 2, 0.55, 0.0007),
                      (q_bate + 4, 0.5, 0.0006)):
        rb.scale = (1.0, 1.0, sz)
        rb.location.z = z_topo + dz
        rb.keyframe_insert("scale", frame=q)
        rb.keyframe_insert("location", frame=q)


# ------------------------------------------------------------------ hammer

def martelo(col, nome="martelo_anim"):
    """Tailor/sealer hammer: wooden handle and iron head. The pivot (the handle, outside the frame) is the
    origin; the cable goes to -X and the head-beating face looks at -Z."""
    madeira = _m(nome + "_madeira", "#7d5440", "#c08a60")
    ferro = _m(nome + "_ferro", "#3a4258", "#9aa4ba")
    piv = bpy.data.objects.new(nome, None)
    col.objects.link(piv)
    cabo = P.cilindro(nome + "_cabo", (-0.02, 0, 0), (-0.29, 0, 0), 0.0115, madeira, col)
    cabo.parent = piv
    cab = P.caixa(nome + "_cabeca", (-0.30, 0, -0.02), (0.032, 0.03, 0.11), ferro, col)
    cab.parent = piv
    face = P.cilindro(nome + "_face", (-0.30, 0, -0.072), (-0.30, 0, -0.082), 0.017, ferro, col)
    face.parent = piv
    for o in (cabo, cab, face):
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    return {"pivo": piv, "face_local": Vector((-0.30, 0, -0.082))}


def martelar(m, alvo, q_bate, rumo=0.0, sai_q=7, batidinha=None):
    """Hammered: the hammer is already on the frame, on top of the rivet (mirando); `batidinha` (frame): a light beat
    to hit the rivet; then climbs out of the frame (anticipation), descends fast (3 frames), hits
    `q_bate` (the face on the target), bounces and rises. `rumo`: from where it comes (degrees on Z)."""
    piv = m["pivo"]
    piv.rotation_mode = "XYZ"
    rz = math.radians(rumo)
    # with the 0 turn the face is 0,082 below and 0,30 to the left of the pivot: the pivot is on top and to the right of the target
    off = Matrix.Rotation(rz, 4, "Z") @ Vector((0.30, 0.0, 0.082))
    base = Vector(alvo) + off
    chaves = [(0, 10, 0.0), (8, 12, 0.0)]           # (frame, wrist turn in degrees (+ = head up), rises)
    if batidinha:
        b = batidinha
        chaves += [(b - 6, 18, 0.0), (b, 0, 0.0), (b + 3, 7, 0.0), (b + 8, 12, 0.0)]
    chaves += [(q_bate - 14, 55, 0.02), (q_bate - 5, 60, 0.012),       # climbs out of the picture and anticipates
               (q_bate - 2, 30, 0.004), (q_bate, 0, 0.0),             # come down fast and knock
               (q_bate + 2, 9, 0.0), (q_bate + 4, 3, 0.0),            # chica
               (q_bate + 6, 10, 0.01), (q_bate + 6 + sai_q, 72, 0.18)]
    for q, g, sobe in chaves:
        piv.location = base + Vector((0, 0, sobe))
        piv.rotation_euler = (0, math.radians(g), rz)
        piv.keyframe_insert("location", frame=q)
        piv.keyframe_insert("rotation_euler", frame=q)
    for fc in _fcurves(piv):
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.easing = "AUTO"
            if q_bate - 2 <= kp.co.x < q_bate or (batidinha and batidinha - 2 <= kp.co.x < batidinha):
                kp.interpolation = "LINEAR"                            # The blow goes straight down


def _fcurves(o):
    ad = o.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves") and len(getattr(act, "fcurves", [])):
        return list(act.fcurves)
    out = []
    for layer in getattr(act, "layers", []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                out += list(cb.fcurves)
    return out


# ------------------------------------------------------------------ drawing brightness

def brilho(col, nome="brilho", tam=0.02, cor="#fffbea"):
    """Drawing brightness: eight-pointed star (four long, thin rays, four short diagonal), plated,
    without ink and without shadow; `brilhar` turns to the camera and anima."""
    pts = []
    for k in range(16):
        a = math.radians(22.5 * k + 90)
        if k % 4 == 0:
            r = tam
        elif k % 4 == 2:
            r = tam * 0.42
        else:
            r = tam * 0.075
        pts.append((r * math.cos(a), r * math.sin(a), 0.0))
    mat, nt, emi = P._base(nome + "_mat")
    emi.inputs[0].default_value = K.lin(cor)
    emi.inputs[1].default_value = 1.0
    o = malha(nome, [(0, 0, 0)] + pts, [(0, 1 + k, 1 + (k + 1) % 16) for k in range(16)], mat, col)
    o.visible_shadow = False
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=0)
    return o


def brilhar(o, ponto, q0, cam_pos, dur=12, pico=1.25, giro=40):
    """The brightness lights up in `q0`, grows up to `pico` in 3 frames, rotates and disappears in `dur`."""
    o.location = Vector(ponto)
    o.rotation_mode = "QUATERNION"
    d = (Vector(cam_pos) - Vector(ponto)).normalized()
    base_q = d.to_track_quat("Z", "Y")
    for q, s, g, oculto in ((q0 - 1, 0.0, 0, True), (q0, 0.2, 0, False), (q0 + 3, pico, giro * 0.4, False),
                            (q0 + dur * 0.55, 1.0, giro * 0.75, False), (q0 + dur, 0.0, giro, False),
                            (q0 + dur + 1, 0.0, giro, True)):
        o.scale = (s, s, s)
        o.rotation_quaternion = base_q @ Matrix.Rotation(math.radians(g), 4, "Z").to_quaternion()
        o.hide_render = oculto
        o.keyframe_insert("scale", frame=int(round(q)))
        o.keyframe_insert("rotation_quaternion", frame=int(round(q)))
        o.keyframe_insert("hide_render", frame=int(round(q)))


# ------------------------------------------------------------------ cash box

def caixa_dinheiro(col, origem, giro=0.0, nome="caixa_dinheiro"):
    """Wooden box with the back cover open, three divisions and a coin only at the bottom of the middle."""
    mad = _m(nome + "_mad", "#4e3020", "#86563a")
    dentro = _m(nome + "_dentro", "#2f1d16", "#5a3a2a")
    latao = _m(nome + "_latao", "#9a6a28", "#e0ad4c")
    prata = _m(nome + "_prata", "#7d8698", "#e3e7ef")
    face_m = _m(nome + "_prata_face", "#9aa3b4", "#f4f6fa")
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    L, F, A, e = 0.28, 0.18, 0.075, 0.011
    pecas = [P.caixa(nome + "_fundo", (0, 0, e / 2), (L, F, e), dentro, col),
             P.caixa(nome + "_frente", (0, -F / 2 + e / 2, A / 2), (L, e, A), mad, col),
             P.caixa(nome + "_tras", (0, F / 2 - e / 2, A / 2), (L, e, A), mad, col),
             P.caixa(nome + "_esq", (-L / 2 + e / 2, 0, A / 2), (e, F, A), mad, col),
             P.caixa(nome + "_dir", (L / 2 - e / 2, 0, A / 2), (e, F, A), mad, col)]
    for dx in (-L / 6, L / 6):
        pecas.append(P.caixa(nome + f"_div{dx:.2f}", (dx, 0, A * 0.42), (0.006, F - 2 * e, A * 0.84), mad, col))
    for p in pecas:
        p.parent = pai
    # open cap (bending at the back edge), a little beyond 90°
    tampa_piv = bpy.data.objects.new(nome + "_tampa_piv", None)
    col.objects.link(tampa_piv)
    tampa_piv.parent = pai
    tampa_piv.location = (0, F / 2, A)
    tampa = P.caixa(nome + "_tampa", (0, -F / 2, e / 2), (L, F, e), mad, col)
    tampa.parent = tampa_piv
    fecho = P.caixa(nome + "_fecho", (0, -F + 0.004, -0.004), (0.03, 0.006, 0.02), latao, col)
    fecho.parent = tampa_piv
    tampa_piv.rotation_euler = (math.radians(-104), 0, 0)
    # the currency (with the face in relief), at the bottom of the division of the middle
    bpy.ops.mesh.primitive_cylinder_add(radius=0.019, depth=0.0026, vertices=32)
    mo = bpy.context.active_object
    mo.name = nome + "_moeda"
    mo.data.materials.append(prata)
    _para(mo, col)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0145, depth=0.0006, vertices=32, location=(0, 0, 0.0015))
    mf = bpy.context.active_object
    mf.name = nome + "_moeda_face"
    mf.data.materials.append(face_m)
    _para(mf, col)
    mf.parent = mo
    mo.parent = pai
    mo.location = (0.0, -0.01, e + 0.0013)
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    bpy.context.view_layer.update()
    return {"pai": pai, "moeda": mo, "z_fundo": e, "centro_moeda": Vector((0.0, -0.01))}


def moeda_girando(mo, z_fundo, centro, q0, q1, raio=0.019, esp=0.0026, inclina0=28.0):
    """The coin that rotates itself until it lies (Euler's disc): the slope falls, the precession accelerates and in the end it
    beats lying (a little shake). Everything in the father's referential (the box)."""
    mo.rotation_mode = "XYZ"
    n = q1 - q0
    fase = 0.0
    for k in range(n + 6):
        q = q0 + k
        t = min(k / n, 1.0)
        a = inclina0 * (1 - t) ** 1.6
        if k >= n:                                     # lying: tingling 2°
            a = 2.0 * math.exp(-(k - n) / 1.5) * (1 if (k - n) % 2 == 0 else -1)
        w = 0.55 + 2.6 * t ** 1.8                      # Radians per frame (precession accelerating)
        fase += w
        rot = Matrix.Rotation(fase, 4, "Z") @ Matrix.Rotation(math.radians(abs(a)), 4, "X")
        # the lowest point of the border is at the bottom: up x x sine x half thickness x cosine
        h = raio * math.sin(math.radians(abs(a))) + esp / 2 * math.cos(math.radians(a))
        # the center walks in a small circle (the edge rolls)
        rr = raio * 0.35 * math.sin(math.radians(abs(a)))
        pos = Vector((centro[0] + rr * math.cos(fase), centro[1] + rr * math.sin(fase), z_fundo + h))
        mo.location = pos
        mo.rotation_euler = rot.to_euler("XYZ")
        mo.keyframe_insert("location", frame=q)
        mo.keyframe_insert("rotation_euler", frame=q)


# ------------------------------------------------------------------ card

def mat_escrita(nome, cor=TINTA):
    """Ink that appears from left to right: x of the object < "reveal" is ink; the rest is transparent."""
    mat = bpy.data.materials.new(nome)
    mat.use_nodes = True
    nt = mat.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs[0].default_value = K.lin(cor)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    val = nt.nodes.new("ShaderNodeValue")
    val.name = "revela"
    val.outputs[0].default_value = 99.0
    lt = nt.nodes.new("ShaderNodeMath")
    lt.operation = "LESS_THAN"
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nt.links.new(sep.outputs[0], lt.inputs[0])
    nt.links.new(val.outputs[0], lt.inputs[1])
    nt.links.new(lt.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(emi.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    return mat, val


def carta(col, textos, origem, giro=0.0, nome="carta", eixo_local=(0.5, -0.35, 0.75)):
    """Letter sheet (two halves: the top folds over the bottom), the lines that the pen writes, the feather and the
    Ink. Origin = leaf center, on top; the sheet has 21 x 27 cm, the crease in the middle."""
    papel = _m(nome + "_papel", "#d8c8a4", "#f3e9d0")
    madeira = _m(nome + "_pena_cabo", "#3a2418", "#7a4a2e")
    metal = _m(nome + "_pena_bico", "#3a4258", "#aab2c4")
    vidro = _m(nome + "_tinteiro", "#1c2236", "#3a4668")
    Wp, Hp, e = 0.21, 0.27, 0.0004
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    baixo = P.caixa(nome + "_baixo", (0, -Hp / 4, e / 2), (Wp, Hp / 2, e), papel, col)
    baixo.parent = pai
    dob = bpy.data.objects.new(nome + "_dobra", None)        # The crease: the top half revolves around it
    col.objects.link(dob)
    dob.parent = pai
    dob.location = (0, 0, e)
    cima = P.caixa(nome + "_cima", (0, Hp / 4, e / 2 + 0.0001), (Wp, Hp / 2, e), papel, col)
    cima.parent = dob
    # the lines (Snell Roundhand: the round English letter of the cards of the time), at half above
    linhas = []
    for k, (txt, tam, x, y) in enumerate((("Reno, 1872", 0.015, 0.03, 0.112),
                                         ("Mr. Levi Strauss,", 0.031, -0.075, 0.074),
                                         ("San Francisco", 0.031, -0.05, 0.034))):
        mt, val = mat_escrita(f"{nome}_tinta{k}")
        t = texto(f"{nome}_linha{k}", txt, tam, mt, textos, fonte="SnellRoundhand.ttc")
        t.parent = dob
        t.location = (x, y, e * 2 + 0.0002)
        linhas.append({"obj": t, "val": val, "txt": txt})
    # date is already written when plan starts
    linhas[0]["val"].outputs[0].default_value = 99.0
    # feather: wooden handle, virola and nozzle; the nozzle (tip) is the origin of the object "pena"
    pena = bpy.data.objects.new(nome + "_pena", None)
    col.objects.link(pena)
    # From the tip to the top, to the right of the person who writes and to his side (the hand is outside the board)
    eixo = (Matrix.Rotation(math.radians(giro), 3, "Z") @ Vector(eixo_local)).normalized()
    bpy.ops.mesh.primitive_cone_add(radius1=0.0002, radius2=0.0019, depth=0.022, vertices=12,
                                    location=tuple(eixo * 0.011))
    bico = bpy.context.active_object
    bico.name = nome + "_bico"
    bico.rotation_euler = eixo.to_track_quat("Z", "Y").to_euler()
    bico.data.materials.append(metal)
    _para(bico, col)
    virola = P.cilindro(nome + "_virola", tuple(eixo * 0.021), tuple(eixo * 0.034), 0.0029, metal, col)
    bpy.ops.mesh.primitive_cone_add(radius1=0.0033, radius2=0.0021, depth=0.15, vertices=12,
                                    location=tuple(eixo * (0.033 + 0.075)))
    cabo = bpy.context.active_object
    cabo.name = nome + "_cabo"
    cabo.rotation_euler = eixo.to_track_quat("Z", "Y").to_euler()
    cabo.data.materials.append(madeira)
    _para(cabo, col)
    for o in (bico, virola, cabo):
        o.parent = pena
    tint = P.cilindro(nome + "_tinteiro", (0.21, 0.19, 0.0), (0.21, 0.19, 0.045), 0.026, vidro, col)
    tint.parent = pai
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    bpy.context.view_layer.update()
    for ln in linhas:
        ln["largura"] = ln["obj"].dimensions.x
    return {"pai": pai, "dobra": dob, "cima": cima, "linhas": linhas, "pena": pena,
            "eixo_pena": eixo}


def escrever(c, trechos, sai_q):
    """`trechos`: [(Line Index, q0, q1)] — Line appears from left to right and Pen Beak
    accompanies (sobe and descends in letters); between the lines the lap raised; in `sai_q` exits on the right."""
    pena = c["pena"]
    for ln in c["linhas"][1:]:
        ln["val"].outputs[0].default_value = -1.0
        ln["val"].outputs[0].keyframe_insert("default_value", frame=0)
    ultimo = None
    for (i, q0, q1) in trechos:
        ln = c["linhas"][i]
        t, val, Lx = ln["obj"], ln["val"], ln["largura"]
        x0 = -0.004
        for q in range(q0, q1 + 1):
            u = (q - q0) / max(q1 - q0, 1)
            x = x0 + (Lx + 0.006) * u
            val.outputs[0].default_value = x if q < q1 else 99.0
            val.outputs[0].keyframe_insert("default_value", frame=q)
            onda = 0.0045 * math.sin(q * 2.3) + 0.002 * math.sin(q * 5.1)
            ponta = t.matrix_world @ Vector((x, onda, 0.0004))
            pena.location = ponta
            pena.keyframe_insert("location", frame=q)
        if ultimo is not None:
            pass
        ultimo = (i, q1)
    # exits: lifts and leaves by the shaft itself (to the hand, outside the frame)
    p_fim = pena.location.copy()
    eixo = c["eixo_pena"]
    for q, dv in ((sai_q, Vector((0, 0, 0.012))), (sai_q + 8, eixo * 0.32 + Vector((0, 0, 0.02)))):
        pena.location = p_fim + dv
        pena.keyframe_insert("location", frame=q)
    pena.rotation_mode = "QUATERNION"
    pena.rotation_quaternion = (1, 0, 0, 0)


def dobrar(c, q0, dur=14):
    """The top half folds over the bottom (180° around the crease) and ends over it; the lines written
    they disappear when the half passes from 90° (they are turned down)."""
    dob = c["dobra"]
    dob.rotation_mode = "XYZ"
    for q in range(q0, q0 + dur + 1):
        u = (q - q0) / dur
        u = u * u * (3 - 2 * u)
        dob.rotation_euler = (math.radians(180 * u * 0.996), 0, 0)
        dob.location.z = 0.0004 + 0.0009 * u + 0.003 * math.sin(math.pi * u)
        dob.keyframe_insert("rotation_euler", frame=q)
        dob.keyframe_insert("location", frame=q)
    meio = q0 + dur // 2
    for ln in c["linhas"]:
        o = ln["obj"]
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=meio - 1)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=meio)


# ------------------------------------------------------------------ patent

def patente(col, textos, origem, giro=0.0, nome="patente"):
    """The patent card as it was (the lines of the legible header, the rest of the text in lines), with the
    fine frame, and the stamp (cable and base) that descends and leaves the seal red."""
    papel = _m(nome + "_papel", "#d9c9a2", "#f4ead0")
    tinta = _m(nome + "_tinta", "#1c1a26", "#2a2734")
    cinza = _m(nome + "_linhas", "#8f8673", "#b3a98f")
    verm = _m(nome + "_selo", "#8e1f1c", "#c8332b")
    madeira = _m(nome + "_carimbo_mad", "#4e3020", "#8e5c3c")
    borr = _m(nome + "_carimbo_borracha", "#3a1414", "#6e2420")
    Wd, Hd, e = 0.22, 0.42, 0.0005
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    folha = P.caixa(nome + "_folha", (0, 0, e / 2), (Wd, Hd, e), papel, col)
    folha.parent = pai
    z = e + 0.0002
    # double frame
    for k, m in enumerate((0.012, 0.017)):
        th = 0.0012 if k == 0 else 0.0006
        for (cx, cy, sx, sy) in ((0, Hd / 2 - m, Wd - 2 * m, th), (0, -Hd / 2 + m, Wd - 2 * m, th),
                                 (Wd / 2 - m, 0, th, Hd - 2 * m), (-Wd / 2 + m, 0, th, Hd - 2 * m)):
            o = P.caixa(f"{nome}_moldura{k}_{cx:.2f}_{cy:.2f}", (cx, cy, z), (sx, sy, 0.0002), tinta, col)
            o.parent = pai
    # short lines: in the vertical frame the whole sheet does not fit in width; the header is that of the patent card
    # Printed (Google Patents US139121A; DocsTeach, U.S. National Archive)
    linhas = [("UNITED STATES", 0.0118, 0.170, "Times New Roman Bold.ttf"),
              ("PATENT OFFICE.", 0.0118, 0.154, "Times New Roman Bold.ttf"),
              ("JACOB W. DAVIS, OF RENO, NEVADA,", 0.0071, 0.131, "Times New Roman.ttf"),
              ("ASSIGNOR TO HIMSELF AND", 0.0071, 0.120, "Times New Roman.ttf"),
              ("LEVI STRAUSS & COMPANY,", 0.0088, 0.107, "Times New Roman Bold.ttf"),
              ("OF SAN FRANCISCO, CALIFORNIA.", 0.0071, 0.094, "Times New Roman.ttf"),
              ("IMPROVEMENT IN FASTENING", 0.0078, 0.074, "Times New Roman Bold.ttf"),
              ("POCKET-OPENINGS.", 0.0078, 0.063, "Times New Roman Bold.ttf"),
              ("Letters Patent No. 139,121,", 0.0072, 0.044, "Times New Roman Italic.ttf"),
              ("dated May 20, 1873.", 0.0072, 0.033, "Times New Roman Italic.ttf")]
    objs_t = []
    for k, (txt, tam, y, fonte) in enumerate(linhas):
        t = texto(f"{nome}_t{k}", txt, tam, tinta, textos, fonte=fonte, alinhar="CENTER")
        t.parent = pai
        t.location = (0, y, z + 0.0001)
        objs_t.append(t)
    bpy.context.view_layer.update()
    for t in objs_t:                                   # no line passes 12,5 cm
        if t.dimensions.x > 0.125:
            s_ = 0.125 / t.dimensions.x
            t.scale = (s_, s_, s_)
    # the rest of the text: gray lines (illigible, as small text seen from afar)
    y = 0.016
    k = 0
    while y > -0.17:
        larg = 0.165 if (k % 7) != 6 else 0.09
        o = P.caixa(f"{nome}_corpo{k}", (-0.0825 + larg / 2, y, z), (larg, 0.0016, 0.0002), cinza, col)
        o.parent = pai
        y -= 0.0068 if (k % 7) != 6 else 0.0105
        k += 1
    # Seal (appears in beat): two rings and text
    selo = bpy.data.objects.new(nome + "_selo", None)
    col.objects.link(selo)
    selo.parent = pai
    selo.location = (0.0, 0.022, z + 0.0003)            # in the number, above the date (the legend is below)
    pecas_selo = []
    for r0, r1 in ((0.0235, 0.026), (0.0185, 0.0195)):
        n = 48
        vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), 0.0) for r in (r0, r1)
              for i in range(n)]
        fs = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        anel = malha(f"{nome}_selo_anel{r1:.3f}", vs, fs, verm, col)
        anel.parent = selo
        pecas_selo.append(anel)
    for txt, tam, yy in (("PATENTED", 0.0062, 0.003), ("MAY 20, 1873", 0.0038, -0.0065)):
        t = texto(f"{nome}_selo_{txt[:3]}", txt, tam, verm, textos, fonte="Times New Roman Bold.ttf", alinhar="CENTER")
        t.parent = selo
        t.location = (0, yy, 0.0001)
        pecas_selo.append(t)
    selo.rotation_euler = (0, 0, math.radians(-8))
    # stamp: rubber base and cable (outside the frame)
    car = bpy.data.objects.new(nome + "_carimbo", None)
    col.objects.link(car)
    base = _cil(nome + "_carimbo_base", (0, 0, 0.004), (0, 0, 0.02), 0.029, madeira, col)
    borracha = _cil(nome + "_carimbo_borracha", (0, 0, 0.0), (0, 0, 0.0045), 0.0275, borr, col)
    # (v9e, blind reading: "the round gripper crosses the back of the hand") the highest 2 cm cable: the ball (before the
    # 10,7-14,1 cm) was at the height of the upper of the closed wrist (~12,5 cm) and appeared on the back of the hand
    # (2a: with the handle until 13 cm the tip was close to the top of the fist and, seen from above, read as a girdle on the back of the
    # hand) the handle exits 3-4 cm above the closed handle
    # (3a, 4a revisionist pass, 337 rule: leaving 3-4 cm above the handle, the tip read as pin on the back of the hand seen
    # from above) the cable ends inside the closed handle (~4,5-12,5 cm above the paper on the beat)
    cabo = _cil(nome + "_carimbo_cabo", (0, 0, 0.02), (0, 0, 0.115), 0.009, madeira, col, 20)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.017, segments=24, ring_count=12, location=(0, 0, 0.129))
    bola = bpy.context.active_object
    bola.name = nome + "_carimbo_bola"
    bola.data.materials.append(madeira)
    _para(bola, col)
    _liso_malha(bola)
    for o in (base, borracha, cabo, bola):
        o.parent = car
    car.parent = pai
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    bpy.context.view_layer.update()
    return {"pai": pai, "selo": selo, "pecas_selo": pecas_selo, "carimbo": car, "z": z}


def carimbar(p, q_bate, entra=10, sai=4):
    """The stamp goes down quickly, hits `q_bate` (the seal appears in this frame) and rises."""
    car, selo = p["carimbo"], p["selo"]
    alvo = selo.location.copy()
    car.rotation_mode = "XYZ"
    # it goes in and out the top edge of the frame, side to the lens (going straight up towards the top camera
    # and turned a huge block by 1 frame)
    for q, dz, rot, fundo in ((q_bate - entra - 4, 0.20, 0, 0.35), (q_bate - 4, 0.07, -6, 0.06),
                              (q_bate - 1, 0.012, -8, 0.0), (q_bate, 0.0, -8, 0.0), (q_bate + 1, 0.003, -8, 0.0),
                              (q_bate + 2, 0.02, -8, 0.01), (q_bate + 2 + sai, 0.18, -4, 0.35)):
        car.location = alvo + Vector((0.004, fundo, dz))
        car.rotation_euler = (0, 0, math.radians(rot))
        car.keyframe_insert("location", frame=q)
        car.keyframe_insert("rotation_euler", frame=q)
    for o in p["pecas_selo"]:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=q_bate)


# ------------------------------------------------------------------ pant of the window (the copied)

def calca_vitrine(col, centro, nome="calca_vitrine", virada=180.0):
    """Canvas trousers hanging in the store window in front (front view): silhouette with hip and legs
    by tuning, the folded bar, the waist with the buttons of the suspender, the fly, the opening of pockets and rivets
    copper in the corners — like Jacob's. Hanging from a bar hanger."""
    tec = mat_tecido(nome + "_tecido", "lona")
    sombra = _m(nome + "_sombra", "#a8966e", "#cdbb94")
    linha_m = _m(nome + "_vinco", "#7a6a4a", "#9a8862")
    cobre = _m(nome + "_cobre", *ESTILOS["lona"]["cobre"])
    cobre_esc = _m(nome + "_cobre_esc", "#4a2214", "#8e4a2a")
    metal = _m(nome + "_barra", "#3a4258", "#8892a8")
    osso = _m(nome + "_botao", "#4a3a2a", "#7a6448")
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    W2, Hc, G = 0.22, 1.0, 0.31
    # (x, z) with waist on top; hip a little wider, leg tuning up to the bar
    cont = [(-W2, 0.0), (W2, 0.0), (W2 + 0.012, -0.16), (W2 + 0.006, -0.36), (W2 - 0.03, -Hc), (0.035, -Hc),
            (0.016, -G), (-0.016, -G), (-0.035, -Hc), (-W2 + 0.03, -Hc), (-W2 - 0.006, -0.36), (-W2 - 0.012, -0.16)]
    painel = placa(nome + "_painel", cont, 0.022, tec, col, chanfro=0.004)
    painel.rotation_euler = (math.radians(90), 0, 0)
    painel.parent = pai
    frente = -0.024                                   # the front face of the panel (local y)
    cos = P.caixa(nome + "_cos", (0, frente + 0.003, -0.028), (2 * W2 + 0.012, 0.008, 0.056), tec, col)
    cos.parent = pai
    for s_, x0, x1 in ((-1, -W2 + 0.03, -0.035), (1, 0.035, W2 - 0.03)):
        barra = P.caixa(f"{nome}_barra{s_}", ((x0 + x1) / 2 + s_ * 0.004, frente + 0.002, -Hc + 0.045),
                        (abs(x1 - x0) + 0.014, 0.008, 0.07), sombra, col)
        barra.parent = pai
        # crease from inside the leg (long shadow)
        vz = P.caixa(f"{nome}_vinco_perna{s_}", (s_ * 0.06, frente + 0.001, -0.62), (0.006, 0.004, 0.5), linha_m,
                     col, rot=(0, s_ * 3.5, 0))
        vz.parent = pai
    brag = P.caixa(nome + "_braguilha", (0.012, frente, -0.15), (0.005, 0.004, 0.19), linha_m, col)
    brag.parent = pai
    for (x, z, r) in ((-0.15, -0.026, 0.009), (0.15, -0.026, 0.009), (0.0, -0.026, 0.008)):
        b = P.cilindro(f"{nome}_botao{x:.2f}", (x, frente + 0.001, z), (x, frente - 0.004, z), r, osso, col)
        b.parent = pai
    for s_ in (-1, 1):
        pts = _arco((s_ * W2, -0.056), 0.105, 0.115, 180 if s_ > 0 else 0, 270 if s_ > 0 else -90, 10)
        for i, (p_, q_) in enumerate(zip(pts, pts[1:])):
            c = ((p_[0] + q_[0]) / 2, frente, (p_[1] + q_[1]) / 2)
            L = math.hypot(q_[0] - p_[0], q_[1] - p_[1])
            ang = math.degrees(math.atan2(q_[1] - p_[1], q_[0] - p_[0]))
            o = P.caixa(f"{nome}_bolso{s_}_{i}", c, (L + 0.002, 0.004, 0.006), linha_m, col, rot=(0, -ang, 0))
            o.parent = pai
        for (x, z) in ((s_ * (W2 - 0.105), -0.066), (s_ * (W2 - 0.008), -0.168)):
            r = rebite(f"{nome}_rebite{s_}_{z:.2f}", col, cobre, raio=0.0095, escuro=cobre_esc)
            r.rotation_euler = (math.radians(90), 0, 0)
            r.location = (x, frente - 0.003, z)
            r.parent = pai
    barra = P.cilindro(nome + "_barra", (-0.30, 0, 0.03), (0.30, 0, 0.03), 0.006, metal, col)
    barra.parent = pai
    for s_ in (-1, 1):
        f = P.cilindro(f"{nome}_fio{s_}", (s_ * 0.2, 0, 0.03), (s_ * 0.2, 0, 0.0), 0.002, metal, col)
        f.parent = pai
    pai.location = centro
    pai.rotation_euler = (0, 0, math.radians(virada))
    return pai


# ------------------------------------------------------------------ Refine v2: canvas roll, torn pants, coins

def rolo_lona(col, inicio, direcao, z_tampo, raio=0.08, largura=0.50, nome="rolo_lona", origem_faixa=None):
    """Raw canvas roll lying on the counter (axis perpendicular to `direcao`, center in `inicio`) and cloth strip
    already unrolled, from `origem_faixa` to under the roller. `rolo_em(r, s)` puts the roller to `s` meters from the top (gira
    like a wheel, without slipping, and the band accompanies; the tip of the roll shows the spiral of the cloth (rings)."""
    tec = mat_tecido(nome + "_tecido", "lona")
    lado = _m(nome + "_lado", "#b3a27e", "#e3d6b4")
    d = Vector((direcao[0], direcao[1], 0.0)).normalized()
    eixo = Vector((-d.y, d.x, 0.0))
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    rolo = _cil(nome + "_rolo", tuple(-eixo * largura / 2), tuple(eixo * largura / 2), raio, tec, col, 40)
    _liso_malha(rolo)
    # the turn of the _cil (which drops the cylinder on the shaft) goes into the mesh: rolo_em writes the quaternion
    # whole, and with the turn out of the mesh the roll stood and the rings (sons without inverse) floated
    # (review of the refining v2, found 102)
    _assar(rolo)
    for s in (-1, 1):                                  # spiral rings on both ends
        for k, r in enumerate((raio * 0.82, raio * 0.6, raio * 0.38, raio * 0.18)):
            p = eixo * (s * (largura / 2 + 0.0008 + 0.0006 * k))      # Each ring a little out (without z-fighting)
            an = _cil(f"{nome}_anel{s}{k}", tuple(p - eixo * 0.0004), tuple(p + eixo * 0.0004), r,
                      lado if k % 2 == 0 else tec, col, 40)
            _assar(an)
            an.parent = rolo
    rolo.parent = pai
    rolo.rotation_mode = "QUATERNION"
    ini = Vector((inicio[0], inicio[1], 0.0))
    orig = Vector((origem_faixa[0], origem_faixa[1], 0.0)) if origem_faixa else ini.copy()
    # the strip that is on the counter: a thin plane with the origin at the beginning of the cloth (increases along d until roll)
    me = bpy.data.meshes.new(nome + "_faixa")
    w2 = largura / 2 - 0.005
    vs = [(0, -w2, 0), (1, -w2, 0), (1, w2, 0), (0, w2, 0)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)])
    faixa = bpy.data.objects.new(nome + "_faixa", me)
    col.objects.link(faixa)
    faixa.data.materials.append(tec)
    faixa.rotation_euler = (0, 0, math.atan2(d.y, d.x))
    faixa.location = Vector((orig.x, orig.y, z_tampo + 0.0015))
    r = {"pai": pai, "rolo": rolo, "faixa": faixa, "dir": d, "eixo": eixo, "raio": raio, "inicio": ini,
         "z": z_tampo + raio, "l0": max((ini - orig).dot(d), 0.0)}
    rolo_em(r, 0.0)
    return r


def rolo_em(r, s):
    """The roll at `s` meters from the beginning along the direction, rotated as wheel (s/ray), the track up below it."""
    r["pai"].location = Vector((r["inicio"].x, r["inicio"].y, r["z"])) + r["dir"] * s
    r["rolo"].rotation_quaternion = Quaternion(r["eixo"], s / r["raio"])
    r["faixa"].scale = (max(0.0005, r["l0"] + s), 1.0, 1.0)


def desenrolar(r, q0, q1, distancia):
    """With keys: the roller walks `distancia` from q0 to q1 (starts and stops slowly)."""
    for q in range(q0 - 1, q1 + 2):
        u = min(max((q - q0) / max(q1 - q0, 1), 0.0), 1.0)
        rolo_em(r, distancia * u * u * (3 - 2 * u))
        r["pai"].keyframe_insert("location", frame=q)
        r["rolo"].keyframe_insert("rotation_quaternion", frame=q)
        r["faixa"].keyframe_insert("scale", frame=q)


def rolo_empurrado(s_mao, total, ate=None):
    """Distance of the roller in each frame when the hand pushes and drops: `s_mao[q]` is how much the palm walked in the direction
    The roller goes together (never back) to the frame where the hand moves faster (there the hand starts to brake and the
    roll comes out of it) and then rolls alone, braking evenly, until it stops at `total`. Returns the list per frame."""
    n = len(s_mao) if ate is None else ate
    vel = [0.0] + [s_mao[q] - s_mao[q - 1] for q in range(1, n)]
    q_sol = max(range(1, n), key=lambda q: vel[q])
    out, s = [], 0.0
    for q in range(q_sol + 1):
        s = max(s, s_mao[q])
        out.append(s)
    v0 = max(vel[q_sol], 1e-4)
    resto = max(total - s, 0.0)
    t_para = 2 * resto / v0 if resto > 0 else 0.0
    a = v0 / t_para if t_para > 0 else 0.0
    for q in range(q_sol + 1, len(s_mao)):
        t = min(q - q_sol, t_para)
        out.append(s + v0 * t - 0.5 * a * t * t)
    return out, q_sol, t_para


def _x_fora(z, W2, Hc):
    """The edge of the outside of the pants (right side) at height z: hip slightly wider, leg tuning."""
    pts = [(W2, 0.0), (W2 + 0.015, -0.18), (W2 + 0.008, -0.40), (W2 - 0.04, -Hc)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if z1 <= z <= z0:
            return x0 + (x1 - x0) * (z0 - z) / (z0 - z1)
    return pts[-1][0]


def _painel_calca(nome, W2, Hc, G, esp, mat, col, abaulado):
    """The pants as squares mesh (not a polygon only): the hip bulging forward (-Y) carries light and
    shadow as cloth; legs separate on hook (z = -G). Front in y = -esp - bulged, back behind."""
    n1, n2, M = 14, 28, 9
    zs = [-G * k / n1 for k in range(n1 + 1)] + [-G - (Hc - G) * k / n2 for k in range(1, n2 + 1)]
    bm = bmesh.new()
    V = {}
    for k, z in enumerate(zs):
        xo = _x_fora(z, W2, Hc)
        xi = 0.02 if k <= n1 else 0.02 + 0.02 * (-z - G) / (Hc - G)
        for j in range(-M, M + 1):
            if j == 0 and k > n1:
                continue
            x = 0.0 if j == 0 else math.copysign(xi + (abs(j) - 1) / (M - 1) * (xo - xi), j)
            V[k, j] = bm.verts.new((x, -esp - abaulado(x, z), z))
    faces = []
    for k in range(len(zs) - 1):
        for j in range(-M, M):
            if k >= n1 and j in (-1, 0):                 # under the hook no face leans on the middle column
                continue
            q4 = (V.get((k, j)), V.get((k + 1, j)), V.get((k + 1, j + 1)), V.get((k, j + 1)))
            if None not in q4:
                faces.append(bm.faces.new(q4))           # in this order the normal looks at -Y (the front)
    r = bmesh.ops.extrude_face_region(bm, geom=faces)
    novos = [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, esp, 0), verts=novos)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    for e in bm.edges:                                   # the edge of the cloth stays alive (without blurry shadow in the corner)
        if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > math.radians(50):
            e.smooth = False
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    o.data.materials.append(mat)
    return o


def _seguir_pano(o, abaulado, passo=0.025):
    """Piece sewn into the pants (sow, pusher, pocket, tear): the transformation goes to the mesh, long edges
    they get cuts and each vertex moves forward with the bulge of the cloth (if not the cloth crossed the waist)."""
    _assar(o)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    longas = [e for e in bm.edges if e.calc_length() > 0.06]
    if longas:
        cortes = int(max(e.calc_length() for e in longas) / passo)
        bmesh.ops.subdivide_edges(bm, edges=longas, cuts=max(1, cortes), use_grid_fill=True)
    for v in bm.verts:
        v.co.y -= abaulado(v.co.x, v.co.z)
    bm.to_mesh(o.data)
    bm.free()


def calca_rasgada(col, nome="calca_rasgada"):
    """The old pair's pants (spent, huge: 1,05 m). The damage that matters is BOLSO: the corner of the pocket
    front (left side of it) cracked, a dark hole with light lining of pocket hanging out
    and garnet; it is exactly the corner that the rivet will hold (10 and 28), and it is above the counter when it
    He shows Jacob his pants (the knee was hidden behind the counter)
    fly and spots. Knitted cloth (not plate), 1,2 cm thick. Origin in the middle of the waist; hung
    to -Z; the front looks at -Y local; +X local is the left side of the wearer."""
    tec = _m(nome + "_tecido", "#7a5a3a", "#b8925f", linhas=(1.0 / 0.007, 0.10, "#9a7850", "XZ"))   # Weapon on the face of standing
    escuro = _m(nome + "_buraco", "#140c0a", "#2a1a14")
    fiapo = _m(nome + "_fiapo", "#bfa47c", "#dcc8a0")          # thread of the cloth itself (white looked like nail)
    forro = _m(nome + "_forro", "#bdb193", "#f4ecd8")
    mancha = _m(nome + "_mancha", "#6a5038", "#9c7a52")
    cosm = _m(nome + "_cos", "#5a4230", "#8c6c4a")
    risco = _m(nome + "_risco", "#3e2c1e", "#5a4230")
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    W2, Hc, G, esp, B = 0.29, 1.05, 0.34, 0.012, 0.035

    def abaulado(x, z):
        xo = _x_fora(z, W2, Hc)
        s = 1.0 if z >= -0.16 else (0.0 if z <= -G else _liso_simples((z + G) / (G - 0.16)))
        return B * max(0.0, 1.0 - (x / xo) ** 2) * s

    painel = _painel_calca(nome + "_painel", W2, Hc, G, esp, tec, col, abaulado)
    painel.parent = pai
    pecas = []
    frente, tras = -esp - 0.0015, 0.0015
    for yy, sg in ((frente, -1), (tras, 1)):
        pecas.append(P.caixa(f"{nome}_cos{sg}", (0, yy + sg * 0.004, -0.03), (2 * W2 + 0.016, 0.01, 0.06), cosm, col))
        for k, x in enumerate((-0.24, -0.12, 0.12, 0.24)):          # belt passers
            pecas.append(P.caixa(f"{nome}_pass{sg}{k}", (x, yy + sg * 0.010, -0.035), (0.018, 0.006, 0.075), cosm,
                                 col))
    # (v8b) Clothes creases on both legs, in front (the chapped pants read "paper", blind reading and reviewer v8)
    for sg in (-1, 1):
        for k, (dx, z0, comp, ang) in enumerate(((0.10, -0.42, 0.30, 4), (0.19, -0.58, 0.34, -3), (0.14, -0.86, 0.18, 6))):
            pecas.append(P.caixa(f"{nome}_vinco{sg}{k}", (sg * dx, frente - 0.002, z0 - comp / 2),
                                 (0.004, 0.003, comp), risco, col, rot=(0, sg * ang, 0)))
    # fly and mouth of pockets (dark risks): from the waist, near the middle, descending to the seam on the side
    pecas.append(P.caixa(nome + "_braguilha", (0.018, frente - 0.002, -0.17), (0.006, 0.003, 0.20), risco, col))
    a_bolso, b_bolso = Vector((0.14, -0.065)), Vector((0.287, -0.20))
    meio, d = (a_bolso + b_bolso) / 2, (b_bolso - a_bolso)
    ang = math.degrees(math.atan2(-d.y, d.x))
    for sg in (-1, 1):
        pecas.append(P.caixa(f"{nome}_bolso{sg}", (sg * meio.x, frente - 0.002, meio.y), (d.length, 0.003, 0.006),
                             risco, col, rot=(0, sg * ang, 0)))
    # the corner of the left pocket (her) broken: irregular dark hole under the pocket mouth, until sewing
    buraco = [(0.175, -0.10), (0.205, -0.115), (0.232, -0.138), (0.262, -0.158), (0.293, -0.19), (0.299, -0.225),
              (0.289, -0.248), (0.296, -0.275), (0.281, -0.305), (0.262, -0.29), (0.247, -0.262), (0.229, -0.255),
              (0.214, -0.222), (0.2, -0.205), (0.193, -0.168), (0.176, -0.142)]
    bu = placa(nome + "_bolso_rasgo", buraco, 0.003, escuro, col)
    bu.rotation_euler = (math.radians(90), 0, 0)
    bu.location = (0, frente + 0.0005, 0)
    pecas.append(bu)
    # the lining of the pocket (clear) hanging out of the hole, the bottom tip a little forward
    fo = placa(nome + "_bolso_forro", [(0.206, -0.19), (0.268, -0.205), (0.281, -0.312), (0.258, -0.338),
                                       (0.228, -0.33), (0.214, -0.295)], 0.003, forro, col)
    fo.rotation_euler = (math.radians(90 - 9), 0, 0)          # 9° tilted: the bottom end 2,4 cm forward
    fo.location = (0, frente + 0.0284, -0.0023)               # (the top edge leaning against the hole, in z -0,195)
    pecas.append(fo)
    for k in range(10):                                          # Loose garnets at the edge of the tear
        x, z = buraco[(k * 3 + 1) % len(buraco)]
        cx, cz = 0.238, -0.205
        a = math.atan2(z - cz, x - cx)
        pecas.append(P.caixa(f"{nome}_fiapo_bolso{k}", (x + 0.005 * math.cos(a), frente - 0.003, z + 0.005 * math.sin(a)),
                             (0.0025, 0.002, 0.014 + 0.004 * (k % 3)), fiapo, col, rot=(0, 90 - math.degrees(a), 0)))
    # the tear on the knee of the right leg (her), on both sides
    cx, cz = -0.155, -0.62
    pts = []
    for k in range(18):
        a = 2 * math.pi * k / 18
        r = 0.06 * (1 + 0.28 * math.sin(3 * a + 0.7) + 0.18 * math.sin(7 * a))
        pts.append((cx + r * math.cos(a) * 1.15, cz + r * math.sin(a)))
    for yy, sg in ((frente, -1), (tras, 1)):
        bur = placa(f"{nome}_rasgo{sg}", pts, 0.003, escuro, col)
        bur.rotation_euler = (math.radians(90), 0, 0)
        bur.location = (0, yy + 0.0005 if sg < 0 else yy + 0.0035, 0)
        pecas.append(bur)
        for k in range(9):                                        # fipos around the hole
            a = 2 * math.pi * (k + 0.3) / 9
            r = 0.067 * (1 + 0.28 * math.sin(3 * a + 0.7))
            x, z = cx + r * math.cos(a) * 1.15, cz + r * math.sin(a)
            pecas.append(P.caixa(f"{nome}_fiapo{sg}{k}", (x, yy + sg * 0.003, z), (0.003, 0.002, 0.018 + 0.005 * (k % 2)),
                                 fiapo, col, rot=(0, math.degrees(a) + 90, 0)))
    # spots: irregular blurs (retangle seemed to be pasted tag; refining v2c)
    for j, (x0, z0, w, h) in enumerate(((0.16, -0.70, 0.09, 0.07), (-0.12, -0.25, 0.06, 0.05), (-0.18, -0.95, 0.07, 0.04))):
        borrao = []
        for k in range(14):
            a = 2 * math.pi * k / 14
            r = 1 + 0.22 * math.sin(2 * a + 1.3 * j) + 0.12 * math.sin(5 * a + 0.4 * j)
            borrao.append((x0 + 0.5 * w * r * math.cos(a), z0 + 0.5 * h * r * math.sin(a)))
        ma = placa(f"{nome}_mancha{j}", borrao, 0.002, mancha, col)
        ma.rotation_euler = (math.radians(90), 0, 0)
        ma.location = (0, frente + 0.0003, 0)
        pecas.append(ma)
    for o in pecas:
        o.parent = pai
        _seguir_pano(o, abaulado)
    return {"pai": pai, "largura": 2 * W2, "altura": Hc, "bolso": Vector((0.245, frente - 0.01, -0.21))}


def _liso_simples(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def trouxa(col, nome="trouxa", tam=(0.27, 0.18, 0.12), semente=3):
    """The pants are wrapped: flat cakes of khaki cloth (the contours between them read as folds), a leg
    exiting and dark tear with garnets over. Origin below, in the middle; length along local X."""
    import random
    rnd = random.Random(semente)
    tec = _m(nome + "_tecido", "#7a5a3a", "#b8925f", linhas=(1.0 / 0.007, 0.10, "#9a7850"))   # lying: X and Y grid
    escuro = _m(nome + "_buraco", "#140c0a", "#2a1a14")
    fiapo = _m(nome + "_fiapo", "#bfa47c", "#dcc8a0")          # thread of the cloth itself (white looked like nail)
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    L, W, H = tam
    bolos = [(0.0, 0.0, 0.55, 0.62, 1.0), (-0.28, 0.12, 0.42, 0.45, 0.78), (0.27, -0.10, 0.40, 0.48, 0.74),
             (0.05, 0.30, 0.36, 0.34, 0.62), (-0.10, -0.30, 0.34, 0.36, 0.6)]
    topo = 0.0
    for k, (fx, fy, sx, sy, sz) in enumerate(bolos):
        me = bpy.data.meshes.new(f"{nome}_bolo{k}")
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1.0)
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new(f"{nome}_bolo{k}", me)
        col.objects.link(o)
        o.data.materials.append(tec)
        for pol in o.data.polygons:
            pol.use_smooth = True
        o.scale = (L * sx, W * sy, H * sz * 0.5)
        o.location = (L * fx, W * fy, H * sz * 0.5)
        o.rotation_euler = (0, 0, math.radians(rnd.uniform(-20, 20)))
        o.parent = pai
        topo = max(topo, H * sz)
    # one leg coming out side (the pant bar): flat tube with round ends (v2h, rule 139: the boring box
    # with the cloth grid turned wooden board side)
    me = bpy.data.meshes.new(nome + "_perna")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1.0)
    bm.to_mesh(me)
    bm.free()
    perna = bpy.data.objects.new(nome + "_perna", me)
    col.objects.link(perna)
    perna.data.materials.append(tec)
    for pol in perna.data.polygons:
        pol.use_smooth = True
    perna.scale = (0.11, 0.032, 0.026)
    perna.location = (L * 0.50, W * 0.05, 0.03)
    perna.rotation_euler = (0, math.radians(-6), math.radians(14))
    perna.parent = pai
    # the tear on top of the bigger cake, with garnets
    pts = []
    for k in range(16):
        a = 2 * math.pi * k / 16
        r = 0.045 * (1 + 0.3 * math.sin(3 * a + 0.4) + 0.15 * math.sin(7 * a))
        pts.append((r * math.cos(a) * 1.2, r * math.sin(a)))
    bur = placa(nome + "_rasgo", pts, 0.003, escuro, col)
    bur.location = (-L * 0.08, W * 0.02, topo - 0.004)
    bur.rotation_euler = (math.radians(-8), math.radians(6), 0)
    bur.parent = pai
    # v2h (rule 139): without the garnets around the tear (from above read as stick sticks)
    return {"pai": pai, "tam": tam, "topo": topo}


def moedas_detalhe(col, n=3, nome="moeda_v2"):
    """Silver coins with ring and the face in relief (star in the middle and points around): close up look like coin, no
    Each one is an object with children; the origin in the center."""
    # (v8, 04/12) gold: silver with star read "button or medal" (blind reading); three dollars of gold existed
    prata = _m(nome + "_ouro", "#8a5a12", "#f2c24a")
    aro = _m(nome + "_aro", "#6a4410", "#d8a63a")
    relevo = _m(nome + "_relevo", "#a87420", "#ffe08a")
    out = []
    for i in range(n):
        base = _cil(f"{nome}{i}", (0, 0, -0.0013), (0, 0, 0.0013), 0.019, prata, col, 40)
        _liso_malha(base)
        # ring
        vs, fs = [], []
        m = 40
        for k in range(m):
            a = 2 * math.pi * k / m
            for r in (0.0165, 0.019):
                vs.append((r * math.cos(a), r * math.sin(a), 0.0015))
        for k in range(m):
            i0, i1 = 2 * k, 2 * ((k + 1) % m)
            fs.append((i0, i1, i1 + 1, i0 + 1))
        ar = malha(f"{nome}{i}_aro", vs, fs, aro, col)
        ar.parent = base
        # five-pointed relief star and 13 dots around
        est = []
        for k in range(10):
            a = math.radians(90 + 36 * k)
            r = 0.0075 if k % 2 == 0 else 0.0031
            est.append((r * math.cos(a), r * math.sin(a)))
        st = placa(f"{nome}{i}_estrela", est, 0.0004, relevo, col)
        st.location = (0, 0, 0.0013)
        st.parent = base
        for k in range(13):
            a = 2 * math.pi * k / 13
            dp = _cil(f"{nome}{i}_ponto{k}", (0.0128 * math.cos(a), 0.0128 * math.sin(a), 0.0013),
                      (0.0128 * math.cos(a), 0.0128 * math.sin(a), 0.0017), 0.0009, relevo, col, 8)
            dp.parent = base
        base.rotation_mode = "XYZ"
        out.append(base)
    return out


def soltar_moedas(moedas, inicio, alvos, q_solta, giros=(8, -14, 25)):
    """The coins are hidden in the hand until `q_solta` (in point `inicio`, the palm) and fall into `alvos` (in the top),
    one after the other (2 frames of difference), beat, bounce and lie down."""
    for k, (mo, alvo) in enumerate(zip(moedas, alvos)):
        q0 = q_solta + 2 * k
        r = 0.019
        h0 = lambda t: r * abs(math.sin(math.radians(t))) + 0.0014
        topo = Vector(inicio) + Vector((0.006 * k, -0.004 * k, -0.01 * k))
        alvo = Vector(alvo)
        chaves = [(q0 - 1, topo, 0, True), (q0, topo, 20, False),
                  (q0 + 5, alvo + Vector((0, 0, h0(14))), 14, False),
                  (q0 + 7, alvo + Vector((0, 0, 0.012)), -8, False),
                  (q0 + 9, alvo + Vector((0, 0, h0(4))), 4, False),
                  (q0 + 12, alvo + Vector((0, 0, 0.0014)), 0, False)]
        for q, p, tilt, oculta in chaves:
            mo.location = p
            mo.rotation_euler = (math.radians(tilt), math.radians(tilt * 0.6), math.radians(giros[k % len(giros)]))
            mo.keyframe_insert("location", frame=q)
            mo.keyframe_insert("rotation_euler", frame=q)
            for ob in [mo] + list(mo.children):
                ob.hide_render = oculta
                ob.keyframe_insert("hide_render", frame=q)


def moedas_no_quadro(moedas, q, inicio, alvos, q_solta, giros=(8, -14, 25), raio=0.019):
    """The same as `soltar_moedas`, calculated for the `q` frame (no keys: serves to render in pieces
    parallels). Hidden in the hand until `q_solta`; fall one after the other (2 frames), accelerate the fall, beat,
    They just... they just... they just... they just... they just... they just... they just... they just... they just..."""
    def h0(t):
        return raio * abs(math.sin(math.radians(t))) + 0.0014
    for k, (mo, alvo) in enumerate(zip(moedas, alvos)):
        q0 = q_solta + 2 * k
        topo = Vector(inicio) + Vector((0.006 * k, -0.004 * k, -0.01 * k))
        alvo = Vector(alvo)
        chaves = [(q0, topo, 20.0), (q0 + 5, alvo + Vector((0, 0, h0(14))), 14.0),
                  (q0 + 7, alvo + Vector((0, 0, 0.012)), -8.0), (q0 + 9, alvo + Vector((0, 0, h0(4))), 4.0),
                  (q0 + 12, alvo + Vector((0, 0, 0.0014)), 0.0)]
        oculta = q < q0
        if q <= q0:
            p, tilt = topo, 20.0
        elif q >= chaves[-1][0]:
            p, tilt = chaves[-1][1], 0.0
        else:
            for (qa, pa, ta), (qb, pb, tb) in zip(chaves, chaves[1:]):
                if qa <= q < qb:
                    u = (q - qa) / (qb - qa)
                    if qa == q0:                                  # the fall: z accelerates (gravity), xy walks straight
                        p = Vector((pa.x + (pb.x - pa.x) * u, pa.y + (pb.y - pa.y) * u, pa.z + (pb.z - pa.z) * u * u))
                    else:
                        w = math.sin(math.pi * u) if qa == q0 + 5 else u      # The bounce goes up and down
                        p = pa.lerp(pb, u)
                        if qa == q0 + 5:
                            p.z = alvo.z + h0(14) * (1 - u) + 0.012 * u + 0.004 * w
                    tilt = ta + (tb - ta) * u
                    break
        mo.location = p
        mo.rotation_mode = "XYZ"
        mo.rotation_euler = (math.radians(tilt), math.radians(tilt * 0.6), math.radians(giros[k % len(giros)]))
        for ob in [mo] + list(mo.children):
            ob.hide_render = oculta


# ------------------------------------------------------------------ v9 (9-29): pants lying down and pile of trousers

def calca_deitada(col, origem, giro=0.0, nome="calca_deitada", estilo="lona", rebite_solto=True, sem_tinta=None,
                  raio_rebite=0.006):
    """Canvas pants lying in front of a top (the one in the 10 plane: Jacob holds the corner of his pocket with the rivet).
    Reference: x in width (the side seam of the pocket close in x = -W2), y in length (the cós in y = 0, a
    bar in y = -1,0), z up from the top. The pocket close up has the opening cut (the lining appears) and the
    low-loose rivet (`bater_rebite` flat; the faraway is just pegpoint and rivets beaten."""
    e = ESTILOS[estilo]
    tec = mat_tecido(nome + "_tecido", estilo)
    forro = mat_tecido(nome + "_forro", estilo, forro=True)
    linha = _m(nome + "_linha", *e["linha"])
    cobre = _m(nome + "_cobre", *e["cobre"])
    cobre_esc = _m(nome + "_cobre_esc", "#4a2214", "#8e4a2a")
    vinco = _m(nome + "_vinco", "#a8966e", "#cdbb94")
    col_costura = sem_tinta or col
    W2, L, G, CB = 0.22, 1.0, 0.31, -0.056          # half width, length, hook, bottom edge of the waistline
    rx, ry = 0.105, 0.115                            # the pocket opening (ellipse room from the corner)
    esp = 0.0032
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    # liner under the opening
    fr = placa(nome + "_forro", [(-W2 + 0.002, CB - ry - 0.01), (-W2 + rx + 0.01, CB - ry - 0.01),
                                 (-W2 + rx + 0.01, CB), (-W2 + 0.002, CB)], esp * 0.6, forro, col)
    fr.parent = pai
    # front of the pants with close-cut pocket opening
    arco = _arco((-W2, CB), rx, ry, 0, -90, 20)      # from (-W2+rx, CB) to (-W2, CB-ry)
    cont = [(W2, CB), (W2 + 0.012, -0.20), (W2 + 0.006, -0.38), (W2 - 0.03, -L), (0.035, -L), (0.016, -G),
            (-0.016, -G), (-0.035, -L), (-W2 + 0.03, -L), (-W2 - 0.006, -0.38), (-W2 - 0.012, -0.20)]
    cont += list(reversed(arco))                     # climbs the side seam until the end of the bow and returns by the arch
    frente = placa(nome + "_frente", cont, esp, tec, col, chanfro=0.0012)
    frente.parent = pai
    cos = placa(nome + "_cos", [(-W2, CB), (W2, CB), (W2, 0.0), (-W2, 0.0)], esp * 1.5, tec, col, chanfro=0.0015)
    cos.location.z = esp * 0.5
    cos.parent = pai
    z_topo = esp
    zc = z_topo + 0.00005
    # pespoints: the close opening (double), the far opening, the cous, the side seam, the fly and the bars
    for k, dd in enumerate((0.006, 0.0115)):
        pe = pesponto(f"{nome}_pesp_bolso{k}", _arco((-W2, CB), rx + dd, ry + dd, -2, -88, 24), linha, col_costura, zc)
        pe.parent = pai
        pe = pesponto(f"{nome}_pesp_bolso_longe{k}", _arco((W2, CB), rx + dd, ry + dd, 182, 268, 24), linha,
                      col_costura, zc)
        pe.parent = pai
    pe = pesponto(f"{nome}_pesp_cos", [(-W2 + 0.004, CB + 0.006), (W2 - 0.004, CB + 0.006)], linha, col_costura,
                  esp * 0.5 + esp * 1.5 + 0.00005)
    pe.parent = pai
    pe = pesponto(f"{nome}_pesp_lado", [(-W2 + 0.007, CB - ry - 0.004), (-W2 + 0.002, -0.36)], linha, col_costura, zc)
    pe.parent = pai
    brag = [(0.03, CB - 0.004), (0.03, -0.17), (0.022, -0.19), (0.004, -0.2)]
    pe = pesponto(f"{nome}_pesp_braguilha", brag, linha, col_costura, zc)
    pe.parent = pai
    for s_ in (-1, 1):
        x0, x1 = (-W2 + 0.04, -0.045) if s_ < 0 else (0.045, W2 - 0.04)
        pe = pesponto(f"{nome}_pesp_barra{s_}", [(x0, -L + 0.045), (x1, -L + 0.045)], linha, col_costura, zc)
        pe.parent = pai
        vz = P.caixa(f"{nome}_vinco{s_}", (s_ * 0.075, -0.66, zc), (0.006, 0.52, 0.0006), vinco, col,
                     rot=(0, 0, -s_ * 1.6))
        vz.parent = pai
    # rivets: the bottom pocket close (the hammered one), the top and the two pocket far
    rb = rebite(nome + "_rebite", col, cobre, raio=raio_rebite, solto=rebite_solto, brilho_col=sem_tinta,
                escuro=cobre_esc)
    rb.location = (-W2 + 0.0135, CB - ry + 0.004, z_topo + (0.0032 if rebite_solto else 0.0006))
    rb.parent = pai
    outros = []
    for k, (x, y) in enumerate(((-W2 + rx - 0.004, CB - 0.0105), (W2 - rx + 0.004, CB - 0.0105),
                                (W2 - 0.0135, CB - ry + 0.004))):
        r2 = rebite(f"{nome}_rebite{k}", col, cobre, raio=raio_rebite, brilho_col=sem_tinta, escuro=cobre_esc)
        r2.location = (x, y, z_topo + 0.0006)
        r2.parent = pai
        outros.append(r2)
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    bpy.context.view_layer.update()
    return {"pai": pai, "rebite": rb, "topo": z_topo, "outros": outros,
            "rebite_local": Vector((-W2 + 0.0135, CB - ry + 0.004, 0.0))}


def calca_dobrada(col, origem, giro=0.0, nome="calca_dobrada", estilo="lona", sem_tinta=None):
    """Pants of canvas folded as in the stack of one store: one leg over the other and bent on the knee. View of
    top is a wide leg (22 cm on the waist, 17 on the knee, 42 long) with the waist and the two buttons on the tip of +y, the
    pocket opening and rivet in the corner, the seam of the side and the round bend of the knee on the tip of -y.
    (v9b: the rectangular package of the v9a looked board.) Origin in the middle, below."""
    e = ESTILOS[estilo]
    tec = mat_tecido(nome + "_tecido", estilo)
    sombra = _m(nome + "_sombra", "#a8966e", "#cdbb94")
    linha = _m(nome + "_linha", *e["linha"])
    cobre = _m(nome + "_cobre", *e["cobre"])
    cobre_esc = _m(nome + "_cobre_esc", "#4a2214", "#8e4a2a")
    osso = _m(nome + "_botao", "#4a3a2a", "#7a6448")
    col_costura = sem_tinta or col
    Wc, Wj, Lp, H = 0.22, 0.17, 0.42, 0.028
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    cont = [(-Wc / 2, Lp / 2), (-Wj / 2, -Lp / 2), (Wj / 2, -Lp / 2), (Wc / 2, Lp / 2)]
    corpo = placa(nome + "_corpo", cont, H, tec, col, chanfro=0.009)
    corpo.parent = pai
    # knee bend: a half cylinder lying on the tip of -y (the round edge of the folded cloth)
    dob = P.cilindro(nome + "_dobra", (-Wj / 2 + 0.004, -Lp / 2 + 0.004, H / 2), (Wj / 2 - 0.004, -Lp / 2 + 0.004, H / 2),
                     H / 2, tec, col)
    dob.parent = pai
    cos = placa(nome + "_cos", [(-Wc / 2 + 0.004, Lp / 2 - 0.038), (Wc / 2 - 0.004, Lp / 2 - 0.038),
                                (Wc / 2 - 0.004, Lp / 2 - 0.003), (-Wc / 2 + 0.004, Lp / 2 - 0.003)], 0.003, tec, col,
                chanfro=0.001)
    cos.location.z = H
    cos.parent = pai
    zc = H + 0.00005
    pe = pesponto(nome + "_pesp_cos", [(-Wc / 2 + 0.008, Lp / 2 - 0.033), (Wc / 2 - 0.008, Lp / 2 - 0.033)], linha,
                  col_costura, H + 0.003 + 0.00005)
    pe.parent = pai
    for k, x in enumerate((-0.035, 0.05)):
        bt = P.cilindro(f"{nome}_botao{k}", (x, Lp / 2 - 0.02, H + 0.003), (x, Lp / 2 - 0.02, H + 0.0062), 0.0065, osso,
                        col)
        bt.parent = pai
    # the pocket opening (in the corner of -x of the cois) with the pespont and the two rivets
    pe = pesponto(nome + "_pesp_bolso", _arco((-Wc / 2, Lp / 2 - 0.038), 0.075, 0.085, -2, -88, 18), linha,
                  col_costura, zc)
    pe.parent = pai
    arco = _arco((-Wc / 2, Lp / 2 - 0.038), 0.068, 0.078, -2, -88, 18)
    for i, (p_, q_) in enumerate(zip(arco, arco[1:])):
        c = ((p_[0] + q_[0]) / 2, (p_[1] + q_[1]) / 2, zc)
        L = math.hypot(q_[0] - p_[0], q_[1] - p_[1])
        ang = math.degrees(math.atan2(q_[1] - p_[1], q_[0] - p_[0]))
        o = P.caixa(f"{nome}_abertura{i}", c, (L + 0.001, 0.0035, 0.0004), sombra, col, rot=(0, 0, ang))
        o.parent = pai
    for k, (x, y) in enumerate(((-Wc / 2 + 0.072, Lp / 2 - 0.046), (-Wc / 2 + 0.011, Lp / 2 - 0.118))):
        r = rebite(f"{nome}_rebite{k}", col, cobre, raio=0.0058, brilho_col=sem_tinta, escuro=cobre_esc)
        r.location = (x, y, H + 0.0006)
        r.parent = pai
    # the seam of the side (near the x- border) and the shade of the crease in the middle
    pe = pesponto(nome + "_pesp_lado", [(-Wc / 2 + 0.010, Lp / 2 - 0.13), (-Wj / 2 + 0.010, -Lp / 2 + 0.02)], linha,
                  col_costura, zc)
    pe.parent = pai
    vz = P.caixa(nome + "_vinco", (0.03, -0.03, zc), (0.004, Lp * 0.62, 0.0004), sombra, col, rot=(0, 0, 2.0))
    vz.parent = pai
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    return {"pai": pai, "altura": H, "comprimento": Lp}


def formulario(col, nome="formulario"):
    """(v9, 16 plane) The blank patent application: 20 x 28 cm paper with printed header ("APPLICATION FOR
    LETTERS PATENT"), the round seal, the lines to fill and the signature — unwritten value. Origin in the middle of
    sheet; text reads looking from +Z with the top in +Y."""
    papel = _m(nome + "_papel", "#d9c9a2", "#f4ead0")
    tinta = _m(nome + "_tinta", "#1c1a26", "#2a2734")
    cinza = _m(nome + "_linhas", "#8f8673", "#b3a98f")
    W, H, e = 0.20, 0.28, 0.0006
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    folha = P.caixa(nome + "_folha", (0, 0, 0), (W, H, e), papel, col)
    folha.parent = pai
    z = e / 2 + 0.0002
    for k, (txt, tam, y, fonte) in enumerate((("APPLICATION FOR", 0.013, 0.105, "Times New Roman Bold.ttf"),
                                              ("LETTERS PATENT", 0.016, 0.085, "Times New Roman Bold.ttf"))):
        t = texto(f"{nome}_titulo{k}", txt, tam, tinta, col, fonte=fonte, alinhar="CENTER")
        t.location = (0, y, z)
        t.parent = pai
    # the seal (two rings and the star)
    for k, (r0, r1) in enumerate(((0.020, 0.023), (0.012, 0.0135))):
        n = 40
        vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), 0.0) for r in (r1, r0)
              for i in range(n)]
        fs = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        anel = malha(f"{nome}_selo{k}", vs, fs, tinta, col)
        anel.location = (0, 0.045, z)
        anel.parent = pai
    est = placa(nome + "_estrela", [(0.009 * math.cos(math.radians(90 + 36 * i)) * (1.0 if i % 2 == 0 else 0.42),
                                     0.009 * math.sin(math.radians(90 + 36 * i)) * (1.0 if i % 2 == 0 else 0.42))
                                    for i in range(10)], 0.0002, tinta, col)
    est.location = (0, 0.045, z - 0.0001)
    est.parent = pai
    # lines to fill (short and long) and the signature
    for k, (x0, x1, y) in enumerate(((-0.08, 0.08, 0.012), (-0.08, 0.05, -0.004), (-0.08, 0.08, -0.020),
                                     (-0.08, 0.02, -0.036), (-0.08, 0.08, -0.052), (-0.08, 0.06, -0.068),
                                     (0.01, 0.08, -0.105))):
        o = P.caixa(f"{nome}_linha{k}", ((x0 + x1) / 2, y, z), (x1 - x0, 0.0012, 0.0002), cinza, col)
        o.parent = pai
    for k, y in enumerate((0.012, -0.020, -0.052)):        # labels printed before lines (dark traces)
        o = P.caixa(f"{nome}_rotulo{k}", (-0.072, y + 0.004, z + 0.0001), (0.016, 0.0024, 0.0002), tinta, col)
        o.parent = pai
    return {"pai": pai, "W": W, "H": H}


def mala(col, nome="mala"):
    """(v9, plane 23) Travel leather case: 46 x 15 x 32 cm box with rounded corners, two belts
    with buckle, the leather strap on top. Origin in the middle of the handle (where the hand holds); the case hangs to -Z, the
    X width."""
    couro = _m(nome + "_couro", "#4a2a1c", "#8a5434")
    escuro = _m(nome + "_correia", "#2a1812", "#5a3424")
    metal = _m(nome + "_fivela", "#8a6a28", "#e0b85a")
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    W, D, H = 0.46, 0.15, 0.32
    corpo = placa(nome + "_corpo", [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, D / 2), (-W / 2, D / 2)], H, couro, col,
                  chanfro=0.03)
    corpo.location.z = -0.045 - H
    corpo.parent = pai
    for x in (-0.12, 0.12):
        for (cy, sy, cz, sz) in ((-D / 2 - 0.002, 0.006, -0.045 - H / 2, H), (D / 2 + 0.002, 0.006, -0.045 - H / 2, H),
                                 (0.0, D + 0.008, -0.043, 0.006)):
            o = P.caixa(f"{nome}_correia{x:.2f}_{cy:.2f}_{cz:.2f}", (x, cy, cz), (0.035, sy, sz), escuro, col)
            o.parent = pai
        fv = P.caixa(f"{nome}_fivela{x:.2f}", (x, -D / 2 - 0.006, -0.045 - H * 0.72), (0.04, 0.006, 0.03), metal, col)
        fv.parent = pai
    # the handle: leather bow with both straps
    for x in (-0.07, 0.07):
        o = P.caixa(f"{nome}_presilha{x:.2f}", (x, 0, -0.04), (0.03, 0.03, 0.012), metal, col)
        o.parent = pai
    pts = [(-0.07 + 0.14 * t, 0.0, -0.035 + 0.04 * math.sin(math.pi * t)) for t in [i / 10 for i in range(11)]]
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        o = P.cilindro(f"{nome}_alca{k}", a, b, 0.009, escuro, col)
        o.parent = pai
    return {"pai": pai}


def fardo(col, origem, giro=0.0, nome="fardo", estilo="lona", tam=(0.62, 0.42, 0.40), texto_frente=True):
    """(v9, plane 27) Fabric uniform tied as exits warehouse: the cloth folded in block of round corners, two
    strings around and the card stamped "LEVI STRAUSS & CO. / SAN FRANCISCO" in front (-y local)."""
    tec = mat_tecido(nome + "_tec", estilo)
    corda = _m(nome + "_corda", "#6a5232", "#a88a58")
    cartao = _m(nome + "_cartao", "#d8c8a0", "#f6ecd0")
    tinta = _m(nome + "_tinta", "#1c1a26", "#2a2734")
    W, D, H = tam
    pai = bpy.data.objects.new(nome, None)
    col.objects.link(pai)
    corpo = placa(nome + "_corpo", [(-W / 2, -D / 2), (W / 2, -D / 2), (W / 2, D / 2), (-W / 2, D / 2)], H, tec, col,
                  chanfro=0.045)
    corpo.parent = pai
    for x in (-W * 0.27, W * 0.27):
        for (cy, cz, sy, sz) in ((0, H + 0.003, D + 0.012, 0.008), (-D / 2 - 0.004, H / 2, 0.008, H),
                                 (D / 2 + 0.004, H / 2, 0.008, H)):
            o = P.caixa(f"{nome}_corda{x:.2f}_{cy:.2f}_{cz:.2f}", (x, cy, cz), (0.022, sy, sz), corda, col)
            o.parent = pai
    if texto_frente:
        c = P.caixa(nome + "_cartao", (0, -D / 2 - 0.004, H * 0.52), (W * 0.42, 0.003, H * 0.36), cartao, col)
        c.parent = pai
        for k, (txt, tam_t, z) in enumerate((("LEVI STRAUSS & CO.", W * 0.036, H * 0.60), ("SAN FRANCISCO", W * 0.028,
                                                                                           H * 0.44))):
            t = texto(f"{nome}_t{k}", txt, tam_t, tinta, col, fonte="Copperplate.ttc", alinhar="CENTER")
            t.rotation_euler = (math.radians(90), 0, 0)
            t.location = (0, -D / 2 - 0.0062, z)
            t.parent = pai
    pai.location = origem
    pai.rotation_euler = (0, 0, math.radians(giro))
    return {"pai": pai}

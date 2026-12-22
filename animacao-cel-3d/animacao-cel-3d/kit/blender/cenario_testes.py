"""Scenarios of the two style library 10 s (desenho_em_codigo/tests/) tests, made to hit with the ruler
reference (estilo/referencia/regua.md), not Levi:
  - environment in desaturated blue-jeans (#34497, #293b5d, #61729, #7b98c9), sea-blue shadow (#141c2f);
  - A motivated light (window, door, sun down) that enters in peach spots (#f3b186) hard edge;
  - little brown (wood pulls to the blue gray; in Levi the brown took 31% of the frame and the ruler has ~1%).

    import cenario_testes as CT
    col, pers, cam, info = CT.varanda(scene, pct, hour="night") # 1905: balcony of the house (night or "morning")
    col, pers, cam, info = CT.laboratorio(cena, pct) # 1945: magnetron radar laboratory
info["marks"]: positions on the ground and points of view; info["limits"]: camera box.

Balcony plant (meters): x to the right, y to the bottom (the facade of the house in y = 2,0), z to the top
balcony is the 0,45 m of the yard, from y 0 to 2; the ladder descends in the middle of the front; the body guard runs in front.
Laboratory plant: background wall in y = 3,2, large window on left wall (x = -2,4); benchtop with the
magnetron is leaning on the bottom, on the left side; the floor is tiled.
"""
import math

import bpy
from mathutils import Matrix, Vector

import cenario_alfaiataria as CA
import objetos_levi as OL
import plano_policial as P

_m = CA._m
PISO = 0.0                                    # the floor of the balcony is the floor (feet lock in z = 0)
QUINTAL = -0.45                               # the backyard is 45 cm below the balcony floor


FILETE_ANG = 0.0            # hard and clean edge (with 1,5° the penumbra of the Eevee comes out dotted); the fillet is
#                             designed in the assembly by the light mask (testes_filme "light", ruler E3)


def _base(cena, pct, sol, energia=4.0, angulo=None, nome_sol="sol"):
    angulo = FILETE_ANG if angulo is None else angulo
    col = bpy.data.collections.new("cenario")
    cena.collection.children.link(col)
    paredes = bpy.data.collections.new("paredes_sem_traco")
    cena.collection.children.link(paredes)
    textos = bpy.data.collections.new("textos")
    cena.collection.children.link(textos)
    efeitos = bpy.data.collections.new("efeitos")
    cena.collection.children.link(efeitos)
    s = bpy.data.objects.new(nome_sol, bpy.data.lights.new(nome_sol, "SUN"))
    s.data.energy = energia
    s.data.angle = math.radians(angulo)               # 0 = hard edge spot (E3 rule)
    if hasattr(s.data, "shadow_filter_radius"):
        s.data.shadow_filter_radius = 0.0
    if hasattr(s.data, "shadow_jitter"):
        s.data.shadow_jitter = False
    if hasattr(s.data, "shadow_maximum_resolution"):
        s.data.shadow_maximum_resolution = 0.0004          # hard edge without serrated step (v3, bag insert)
    if hasattr(cena.eevee, "shadow_resolution_scale"):
        cena.eevee.shadow_resolution_scale = 1.0
    s.rotation_euler = Vector(sol).normalized().to_track_quat("-Z", "Y").to_euler()
    cena.collection.objects.link(s)
    mundo = bpy.data.worlds.new("mundo")
    mundo.use_nodes = True
    mundo.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
    cena.world = mundo
    pers = bpy.data.collections.new("personagens")
    cena.collection.children.link(pers)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cena.collection.objects.link(cam)
    cena.camera = cam
    cam.data.sensor_fit = "VERTICAL"
    cam.data.sensor_height = 36
    cam.data.clip_start = 0.02
    cam.data.clip_end = 300
    r = cena.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pct
    cena.view_settings.view_transform = "Standard"
    cena.eevee.taa_render_samples = 16
    r.image_settings.file_format = "PNG"
    r.use_freestyle = True
    return col, paredes, textos, efeitos, pers, cam, s


def _para_paredes(objs, col, paredes):
    for o in objs:
        o.visible_shadow = True
        if o.name in col.objects:
            col.objects.unlink(o)
        paredes.objects.link(o)


def _emissao(nome, cor, forca=1.0):
    """Material that does not receive light (heaven, moon, glass lit): the color as it is."""
    import kit_blender as K
    mat = bpy.data.materials.new(nome)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs[0].default_value = K.lin(cor)
    emi.inputs[1].default_value = forca
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(emi.outputs[0], out.inputs[0])
    return mat


def _m3(nome, sombra, luz, linhas=None, pontos=None, filete="#e0603e"):
    """Two-tone material with the reddish orange fillet on the edge of the light spot (such as the reference floor and the
    Kit `mat_chao`: shade up to 0,42, 0,42 to 0,47, light after."""
    mat, nt, emi = P._base(nome)
    # (v4, judge: with the shadow hard the value jumped from 0 to full light and never passed through the range 0,42-0,47; the floor of
    # morning, with full light of 0,46, came out all red) strip at the foot of the ramp + narrow sun penumbra (FILETE_ANG)
    ramp = P._luz_ramp(nt, [(0.0, sombra), (0.03, filete), (0.10, luz)])
    cor = ramp.outputs[0]
    if linhas:
        cor = P._mix(nt, cor, linhas[2], P._grade(nt, linhas[0], linhas[1]))
    if pontos:
        cor = P._mix(nt, cor, pontos[2], P._pontos(nt, pontos[0], pontos[1]))
    if getattr(P, "PINCEL", False):
        cor = P.pincel(nt, cor, forca=1.0)
    nt.links.new(cor, emi.inputs[0])
    return mat


def _tabuas(nome, sombra, luz, larg=0.11, esp=0.05, cor_linha="#1a2442"):
    """Floor boards along Y (the cracks follow X): the "line" of the kit is grid in both directions (turned
    tile) and the "listrum" sum X+Y (diagonal on the ground)."""
    mat, nt, emi = P._base(nome)
    ramp = P._luz_ramp(nt, [(0.0, sombra), (0.03, "#e0603e"), (0.10, luz)])      # (the actual filet: assembly)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 1.0 / larg
    nt.links.new(sep.outputs[0], mul.inputs[0])
    fr = nt.nodes.new("ShaderNodeMath")
    fr.operation = "FRACT"
    nt.links.new(mul.outputs[0], fr.inputs[0])
    lt = nt.nodes.new("ShaderNodeMath")
    lt.operation = "LESS_THAN"
    lt.inputs[1].default_value = esp
    nt.links.new(fr.outputs[0], lt.inputs[0])
    cor = P._mix(nt, ramp.outputs[0], cor_linha, lt.outputs[0])
    if getattr(P, "PINCEL", False):
        cor = P.pincel(nt, cor, forca=1.0)
    nt.links.new(cor, emi.inputs[0])
    return mat


def _disco(nome, centro, raio, mat, col, normal=(0, -1, 0), seg=48):
    import bmesh
    me = bpy.data.meshes.new(nome)
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, radius=raio, segments=seg)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    o.data.materials.append(mat)
    o.location = centro
    o.rotation_euler = Vector(normal).to_track_quat("Z", "Y").to_euler()
    return o


def _subdividir(*prefixos, niveis=5):
    """Simple subdivision (without changing shape) on long-faced pieces: Freestyle misses visibility behind face
    long and draws over it the trace of what is behind (corrimão, bench; found and tested by the reviewer, v5)."""
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name.startswith(prefixos):
            md = o.modifiers.new("faces_curtas", "SUBSURF")
            md.subdivision_type = "SIMPLE"
            md.levels = niveis
            md.render_levels = niveis


def _telhado(nome, base_c, larg, fund, alt, mat, col):
    """Two-water roof (triangular prism) with the ridge along X, the base on `base_c` (half)."""
    import bmesh
    x, y, z = base_c
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((-larg / 2, -fund / 2, 0), (larg / 2, -fund / 2, 0), (larg / 2, fund / 2, 0),
                                   (-larg / 2, fund / 2, 0), (-larg / 2 + 0.2, 0, alt), (larg / 2 - 0.2, 0, alt))]
    for f in ((0, 1, 2, 3), (0, 4, 5, 1), (3, 2, 5, 4), (0, 3, 4), (1, 5, 2)):
        bm.faces.new([v[i] for i in f])
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(nome, me)
    col.objects.link(o)
    o.data.materials.append(mat)
    o.location = (x, y, z)
    return o


def _halo(nome, cor, alfa):
    """Moon halo: the light color in the middle going to transparent on the edge of the disc (radial gradient), without receiving light."""
    import kit_blender as K
    mat = bpy.data.materials.new(nome)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ln = nt.nodes.new("ShaderNodeVectorMath")
    ln.operation = "LENGTH"
    nt.links.new(tc.outputs["Object"], ln.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.4
    mr.inputs["From Max"].default_value = 2.2
    mr.inputs["To Min"].default_value = alfa
    mr.inputs["To Max"].default_value = 0.0
    nt.links.new(ln.outputs["Value"], mr.inputs["Value"])
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs[0].default_value = K.lin(cor)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(emi.outputs[0], mix.inputs[2])
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(mix.outputs[0], out.inputs[0])
    try:
        mat.surface_render_method = "BLENDED"
    except Exception:
        mat.blend_method = "BLEND"
    return mat


# ===================================================================== 1905: the balcony (the Popsicle)
VAR_SOL_NOITE = (0.30, -0.95, -0.55)        # The light from inside the house comes out through the door and through the window to the backyard
VAR_SOL_MANHA = (0.55, 0.62, -0.42)         # morning sun down, coming from the left-front
VAR_LIMITES = ((-2.8, 2.8), (-5.0, 1.7), (-0.2, 2.6))


def varanda(cena, pct=40, hora="noite"):
    noite = hora == "noite"
    col, paredes, textos, efeitos, pers, cam, sol = _base(cena, pct, VAR_SOL_NOITE if noite else VAR_SOL_MANHA,
                                                          energia=4.0)
    if noite:
        # cobalt night (the original prompt: salmon/peach light against cobalt shadow, light moon with halo); in the
        # first test the sea blue night gave value 0,3 (the reference rule is ~0,5)
        # (Judge 04/12: the cobalt night of the v2 was a royal blue only, saturation 0,60-0,66; the reference uses jeans blue in
        # three values, ~0,5)
        pal = {"fachada": ("#3a4c7e", "#e19a70"), "tabua": ("#2f3e66", "#f3b486"), "corrimao": ("#55689a", "#eca878"),
               "quintal": ("#2c3a5e", "#3a4a70"), "escada": ("#34446e", "#e9a676"), "batente": ("#2a3860", "#d89068"),
               "telhado": ("#26324f", "#3a4a72"), "ceu": "#3e5182", "ceu_baixo": "#7486b4", "dentro": "#f5c492",
               "dentro2": "#eaa876", "cerca": ("#26345a", "#34446e")}
    else:
        pal = {"fachada": ("#4a6496", "#a9bfe0"), "tabua": ("#4c5f8c", "#f3c6a0"), "corrimao": ("#3e5282", "#e9c4a4"),
               "quintal": ("#4e6a80", "#9db4a6"), "escada": ("#4a5c88", "#efc29c"), "batente": ("#3c4e7c", "#dfbd9e"),
               "telhado": ("#3e4c74", "#56688f"), "ceu": "#b7cde8", "ceu_baixo": "#e8d8c8", "dentro": "#2a3352",
               "dentro2": "#36406a", "cerca": ("#4a5e74", "#8aa0a8")}
    m = {k: _m("var_" + k, *v) for k, v in pal.items() if isinstance(v, tuple)}
    import kit_blender as K
    # the bottom of the world is the sky only for the camera (on the whip it rises beyond the plane of the sky and via black); to the light the
    # world continues black: clear sky as ambient light quenched the shadows of morning (v3)
    nt = cena.world.node_tree
    lp = nt.nodes.new("ShaderNodeLightPath")
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.inputs[6].default_value = (0, 0, 0, 1)
    mx.inputs[7].default_value = K.lin(pal["ceu"])
    nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nt.links.new(mx.outputs[2], nt.nodes["Background"].inputs[0])
    m["tabua"] = _tabuas("var_tabua", *pal["tabua"], cor_linha="#1a2442" if noite else "#3a4a74")
    m["fachada"] = _m3("var_fachada", *pal["fachada"], linhas=(1.0 / 0.16, 0.035, "#1e2a4e" if noite else "#3c527e"))
    m["telhado"] = _tabuas("var_telhado", *pal["telhado"], larg=0.14, esp=0.07,
                           cor_linha="#18223e" if noite else "#33426a")       # strips in one direction only (the grid read mesh)
    m["ceu"] = _emissao("var_ceu", pal["ceu"])
    m["ceu_baixo"] = _emissao("var_ceu_baixo", pal["ceu_baixo"])
    m["dentro"] = _emissao("var_dentro", pal["dentro"])
    m["dentro2"] = _emissao("var_dentro2", pal["dentro2"])
    m["lua"] = _emissao("var_lua", "#f4eedb")
    m["halo"] = _emissao("var_halo", "#3e5490")
    m["vidro"] = _m("var_vidro", "#9fb6d8", "#e8f0fa")
    # ---- yard and sky
    P.plano("quintal", (0, -6, QUINTAL), (40, 20), (0, 0, 0), m["quintal"], col)
    ceu = P.plano("ceu", (0, 16, 8), (60, 30), (90, 0, 0), m["ceu"], col)
    ceu.visible_shadow = False
    baixo = P.plano("ceu_baixo", (0, 15.9, 1.2), (60, 4.0), (90, 0, 0), m["ceu_baixo"], col)
    baixo.visible_shadow = False
    # the sky on the side of the yard (where he looks who is on the balcony) with the moon and the halo; in the distance, the line of houses
    # and trees across the street in silhouette (gives the horizon and depth)
    ceu_f = P.plano("ceu_frente", (0, -16.5, 6), (60, 26), (90, 0, 180), m["ceu"], col)
    ceu_f.visible_shadow = False
    longe = _emissao("var_longe", "#2a3a64" if noite else "#7f97bf")
    longe2 = _emissao("var_longe2", "#24325a" if noite else "#6f88b2")
    acesa = _emissao("var_janela_longe", "#f3b880" if noite else "#9fb2d4")
    # (v3, judge: the houses were plain boxes) houses in silhouette with roof of two waters, chimney and windows lit,
    # and canopy trees cut between them
    for k, (x, w_, h_) in enumerate(((-9, 3.0, 2.2), (-5.5, 2.4, 3.0), (-2.2, 3.4, 1.8), (1.4, 2.6, 2.6),
                                     (4.6, 3.2, 2.0), (8.0, 2.8, 2.9))):
        yv = -15.0
        cs = P.caixa(f"casa_longe{k}", (x, yv, QUINTAL + h_ / 2), (w_, 0.3, h_), longe, col)
        tel = _telhado(f"telhado_longe{k}", (x, yv, QUINTAL + h_), w_ + 0.3, 0.34, 0.45 * w_ / 2.5, longe, col)
        ch = P.caixa(f"chamine{k}", (x + w_ * 0.22, yv, QUINTAL + h_ + 0.55), (0.24, 0.24, 0.7), longe, col)
        for o in (cs, tel, ch):
            o.visible_shadow = False
        for j in range(2 if w_ > 2.7 else 1):
            jx = x + (j - 0.5) * w_ * 0.45 if w_ > 2.7 else x - w_ * 0.15
            jw = P.caixa(f"janela_longe{k}{j}", (jx, yv + 0.16, QUINTAL + h_ * 0.55), (0.32, 0.01, 0.42), acesa, col)
            jw.visible_shadow = False
    for k, (x, h_) in enumerate(((-7.2, 2.6), (-3.9, 3.3), (2.9, 2.9), (6.4, 3.6))):
        tr = P.caixa(f"tronco_longe{k}", (x, -14.6, QUINTAL + h_ * 0.3), (0.16, 0.16, h_ * 0.6), longe2, col)
        tr.visible_shadow = False
        for j, (dx, dz, r) in enumerate(((0, 0.75, 0.7), (-0.45, 0.45, 0.5), (0.45, 0.5, 0.55))):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r * h_ / 3.0, segments=12, ring_count=8,
                                                 location=(x + dx, -14.6, QUINTAL + h_ * dz + h_ * 0.35))
            cp = bpy.context.active_object
            cp.name = f"copa_longe{k}{j}"
            cp.data.materials.append(longe2)
            for c in list(cp.users_collection):
                c.objects.unlink(cp)
            col.objects.link(cp)
            cp.visible_shadow = False
    if noite:
        # without trace (collection "effects"): the light plated moon and the halo in gradient, transparent (judge: two discs with
        # outline did not read as moonlight)
        lua = _disco("lua", (1.0, -16.2, 3.0), 0.55, m["lua"], efeitos, normal=(0, 1, 0))
        halo = _disco("halo", (1.0, -16.3, 3.0), 2.2, _halo("var_halo", "#9fb0dc", 0.75), efeitos, normal=(0, 1, 0))
        for o in (lua, halo):
            o.visible_shadow = False
    # the surrounding to the bottom of the sides (deep in the open planes)
    for k in range(18):
        x = -7.0 + k * 0.8
        if -3.2 < x < 3.2:
            continue
        P.caixa(f"cerca{k}", (x, 1.0, QUINTAL + 0.6), (0.09, 0.05, 1.2), m["cerca"], col)
    P.caixa("cerca_trav_e", (-5.2, 1.0, QUINTAL + 0.9), (4.0, 0.04, 0.07), m["cerca"], col)
    P.caixa("cerca_trav_d", (5.2, 1.0, QUINTAL + 0.9), (4.0, 0.04, 0.07), m["cerca"], col)
    # ---- the house: front with door (x -0,55 to 0,45) and window (x 1,0 to 1,9)
    Y = 2.0
    H = 2.95                                  # top of the visible facade (above, the roof of the balcony)
    Z0 = QUINTAL
    porta = (-0.55, 0.45, PISO, PISO + 2.1)
    jan = (0.95, 2.05, PISO + 0.8, PISO + 2.05)            # bigger: more peach light on the table (judge)
    pecas = []
    pecas.append(P.caixa("fach_esq", ((-3.0 + porta[0]) / 2, Y, (Z0 + H) / 2), (porta[0] + 3.0, 0.2, H - Z0),
                         m["fachada"], col))
    pecas.append(P.caixa("fach_meio_t", ((porta[0] + porta[1]) / 2, Y, (porta[3] + H) / 2),
                         (porta[1] - porta[0], 0.2, H - porta[3]), m["fachada"], col))
    pecas.append(P.caixa("fach_meio_b", ((porta[0] + porta[1]) / 2, Y, (Z0 + PISO) / 2),
                         (porta[1] - porta[0], 0.2, PISO - Z0), m["fachada"], col))
    pecas.append(P.caixa("fach_entre", ((porta[1] + jan[0]) / 2, Y, (Z0 + H) / 2), (jan[0] - porta[1], 0.2, H - Z0),
                         m["fachada"], col))
    pecas.append(P.caixa("fach_jan_b", ((jan[0] + jan[1]) / 2, Y, (Z0 + jan[2]) / 2), (jan[1] - jan[0], 0.2, jan[2] - Z0),
                         m["fachada"], col))
    pecas.append(P.caixa("fach_jan_t", ((jan[0] + jan[1]) / 2, Y, (jan[3] + H) / 2), (jan[1] - jan[0], 0.2, H - jan[3]),
                         m["fachada"], col))
    pecas.append(P.caixa("fach_dir", ((jan[1] + 3.0) / 2, Y, (Z0 + H) / 2), (3.0 - jan[1], 0.2, H - Z0),
                         m["fachada"], col))
    _para_paredes(pecas, col, paredes)
    # inside the house: the room lit (which is seen by the door and window); in the morning, dark (against the outside sun)
    dentro = P.caixa("dentro_fundo", (0.6, Y + 2.4, 1.6), (5.0, 0.1, 3.2), m["dentro"], col)
    dentro2 = P.caixa("dentro_chao", (0.6, Y + 1.2, PISO - 0.01), (5.0, 2.4, 0.02), m["dentro2"], col)
    for o in (dentro, dentro2):
        o.visible_shadow = False
    # the door leaf, opened inside
    folha = P.caixa("porta_folha", (porta[0] + 0.03, Y + 0.5, (porta[2] + porta[3]) / 2), (0.05, 0.98, 2.08),
                    m["batente"], col)                # open to 90° (inside): the entire span lit
    for k, (x0, x1) in enumerate(((porta[0], porta[0]), (porta[1], porta[1]))):
        P.caixa(f"batente{k}", (x0, Y - 0.11, (porta[2] + porta[3]) / 2), (0.1, 0.06, porta[3] - porta[2]),
                m["batente"], col)
    P.caixa("batente_t", ((porta[0] + porta[1]) / 2, Y - 0.11, porta[3]), (porta[1] - porta[0] + 0.1, 0.06, 0.1),
            m["batente"], col)
    # window: frame and cross
    P.caixa("jan_caix_t", ((jan[0] + jan[1]) / 2, Y - 0.11, jan[3]), (jan[1] - jan[0] + 0.1, 0.07, 0.08),
            m["batente"], col)
    P.caixa("jan_caix_b", ((jan[0] + jan[1]) / 2, Y - 0.13, jan[2]), (jan[1] - jan[0] + 0.16, 0.12, 0.06),
            m["batente"], col)
    for x in (jan[0], (jan[0] + jan[1]) / 2, jan[1]):
        P.caixa(f"jan_mon{x:.2f}", (x, Y - 0.11, (jan[2] + jan[3]) / 2), (0.05, 0.05, jan[3] - jan[2]), m["batente"], col)
    P.caixa("jan_trav", ((jan[0] + jan[1]) / 2, Y - 0.11, (jan[2] + jan[3]) / 2), (jan[1] - jan[0], 0.05, 0.05),
            m["batente"], col)
    # ---- the balcony floor, the ladder and the body guard
    P.caixa("piso", (0, Y / 2, (QUINTAL + PISO) / 2), (6.0, Y + 0.1, PISO - QUINTAL), m["tabua"], col)
    for k in range(2):                                         # 2 steps, in the middle of the front (x -0,55 to 0,55)
        topo_d = PISO - (k + 1) * (PISO - QUINTAL) / 3
        P.caixa(f"degrau{k}", (0, -0.16 - 0.28 * k, (QUINTAL + topo_d) / 2), (1.1, 0.28, topo_d - QUINTAL),
                m["escada"], col)
    trilho_z = PISO + 0.82
    for x in [-2.9 + 0.32 * k for k in range(19)]:
        if -0.62 < x < 0.62:
            continue
        # (v5) ends under the railing without entering it (pieces that intersect confuse the visibility of the trace)
        P.caixa(f"balaustre{x:.2f}", (x, 0.06, PISO + 0.39), (0.05, 0.05, 0.78), m["corrimao"], col)
    for s in (-1, 1):
        P.caixa(f"corrimao{s}", (s * 1.78, 0.06, trilho_z), (2.3, 0.11, 0.07), m["corrimao"], col)
        P.caixa(f"poste{s}", (s * 0.63, 0.06, (PISO + 2.3) / 2), (0.12, 0.12, 2.3 - PISO + 0.02), m["corrimao"], col)
        P.caixa(f"poste_canto{s}", (s * 2.9, 0.06, (PISO + 2.3) / 2), (0.12, 0.12, 2.3 - PISO + 0.02),
                m["corrimao"], col)
    teto = P.caixa("teto_varanda", (0, 1.0, 2.35), (6.2, 2.4, 0.1), m["telhado"], col)
    viga = P.caixa("viga_varanda", (0, 0.06, 2.27), (6.0, 0.14, 0.14), m["corrimao"], col)
    teto.visible_shadow = True
    viga.visible_shadow = True
    _subdividir("corrimao", "balaustre", "poste", "piso", "viga")
    marcas = {"frank": (0.95, 0.75), "mae": (-0.05, 1.72), "corrimao_copo": Vector((1.45, 0.06, trilho_z + 0.035)),
              "porta": Vector((-0.05, Y, PISO + 1.3)), "lua": Vector((2.6, 15.6, 7.2))}
    return col, pers, cam, {"marcas": marcas, "limites": VAR_LIMITES, "textos": textos, "efeitos": efeitos,
                            "piso": PISO, "trilho_z": trilho_z, "porta_folha": folha, "sol": sol}


# ===============================Screen========1945: The Laboratory (the microwave)
LAB_SOL = (0.62, -0.35, -0.70)              # highest sun through the left window (judge 04/12), forward of the room:
#                                             Lights the face of those who look at the counter (the camera is behind it)
LAB_LIMITES = ((-2.2, 2.6), (-1.2, 3.0), (0.4, 2.8))


def laboratorio(cena, pct=40):
    col, paredes, textos, efeitos, pers, cam, sol = _base(cena, pct, LAB_SOL, energia=4.0)
    m = {
        "parede": _m3("lab_parede", "#34497a", "#f0b48a"),
        "rodape": _m("lab_rodape", "#1e2c4c", "#c98e6a"),
        "chao": _m3("lab_chao", "#34466e", "#f2b688", linhas=(1.0 / 0.3, 0.025, "#1c2848")),
        "teto": _m("lab_teto", "#3a4a72", "#4a5a86", linhas=(1.0 / 0.6, 0.02, "#1e2a48"), pontos=(50, 0.17, "#25335a")),     # (points from ~5 px to 2 m, as in 030.5s)
        "metal": _m("lab_metal", "#4a5a7c", "#d9c2b0"),
        "metal_escuro": _m("lab_metal_esc", "#1c2438", "#4a5674"),
        "bancada": _m3("lab_bancada", "#3e507a", "#e8b896"),
        "tampo": _m3("lab_tampo", "#46587f", "#efc09a"),
        "cobre": _m("lab_cobre", "#7a3e2a", "#e08a5a"),
        "papel": _m("lab_papel", "#c9b89a", "#f4e8d0"),
        "vidro": _m("lab_vidro", "#9fb6d8", "#e8f0fa"),
        "mostrador": _m("lab_mostrador", "#d8d0bc", "#f6f0e2"),
        "fio": _m("lab_fio", "#141c30", "#232c44"),
        "caixa": _m("lab_caixa", "#3c4c74", "#cfae96"),
    }
    m["ceu"] = _emissao("lab_ceu", "#f6dcc0")
    m["tubo"] = _emissao("lab_tubo", "#ff9a52", 1.0)
    m["lampada"] = _emissao("lab_lampada", "#fff2d6", 1.0)
    ALT = 3.0
    FUNDO = 3.2
    ESQ = -2.4
    DIR = 2.8
    JAN = (0.2, 2.2, 0.9, 2.3)                # y0, y1, z0, z1 on the left wall
    P.plano("chao", (0.2, 0.5, 0), (5.6, 6.0), (0, 0, 0), m["chao"], col)
    teto = P.plano("teto", (0.2, 0.5, ALT), (5.6, 6.0), (180, 0, 0), m["teto"], col)
    teto.visible_shadow = False
    pf = [P.caixa("parede_fundo", (0.2, FUNDO, ALT / 2), (DIR - ESQ, 0.16, ALT), m["parede"], col),
          P.caixa("parede_dir", (DIR, 0.5, ALT / 2), (0.16, 6.0, ALT), m["parede"], col)]
    y0, y1, z0, z1 = JAN
    pe = [P.caixa("parede_esq_a", (ESQ, (-2.5 + y0) / 2, ALT / 2), (0.16, y0 + 2.5, ALT), m["parede"], col),
          P.caixa("parede_esq_b", (ESQ, (y1 + FUNDO) / 2, ALT / 2), (0.16, FUNDO - y1, ALT), m["parede"], col),
          P.caixa("parede_esq_baixo", (ESQ, (y0 + y1) / 2, z0 / 2), (0.16, y1 - y0, z0), m["parede"], col),
          P.caixa("parede_esq_cima", (ESQ, (y0 + y1) / 2, (z1 + ALT) / 2), (0.16, y1 - y0, ALT - z1), m["parede"], col)]
    # front wall (the camera behind the counter looks at it): door, blackboard with radar drawing, clock
    FRENTE = -1.35
    PORTA_X = (1.55, 2.45)
    pfr = [P.caixa("parede_frente_a", ((ESQ + PORTA_X[0]) / 2, FRENTE, ALT / 2), (PORTA_X[0] - ESQ, 0.16, ALT),
                   m["parede"], col),
           P.caixa("parede_frente_b", ((PORTA_X[1] + DIR) / 2, FRENTE, ALT / 2), (DIR - PORTA_X[1], 0.16, ALT),
                   m["parede"], col),
           P.caixa("parede_frente_c", (sum(PORTA_X) / 2, FRENTE, (2.2 + ALT) / 2), (PORTA_X[1] - PORTA_X[0], 0.16,
                                                                                   ALT - 2.2), m["parede"], col)]
    _para_paredes(pf + pe + pfr, col, paredes)
    P.caixa("porta_lab", (sum(PORTA_X) / 2, FRENTE + 0.02, 1.1), (PORTA_X[1] - PORTA_X[0] - 0.04, 0.05, 2.18),
            m["metal_escuro"], col)
    P.caixa("porta_lab_vidro", (sum(PORTA_X) / 2, FRENTE + 0.05, 1.55), (0.45, 0.02, 0.5), m["vidro"], col)
    quadro_m = _m("lab_quadro", "#1e3a34", "#2e5248")
    giz = _m("lab_giz", "#c8d0cc", "#eef2ee")
    P.caixa("quadro_negro", (-0.55, FRENTE + 0.09, 1.55), (1.7, 0.03, 0.95), quadro_m, col)
    P.caixa("quadro_moldura", (-0.55, FRENTE + 0.08, 1.55), (1.78, 0.02, 1.03), m["metal_escuro"], col)
    # (v8) without the chalk waves: they confused with the machine waves (the "((("really); only beads and a scheme
    for k in range(6):
        P.caixa(f"giz_conta_e{k}", (-1.05 + 0.05 * (k % 2), FRENTE + 0.11, 1.85 - 0.11 * k), (0.34 - 0.04 * (k % 3), 0.005,
                0.012), giz, col)
    for k, (x, z) in enumerate(((-0.15, 1.85), (0.05, 1.7), (-0.05, 1.45), (0.15, 1.3))):
        P.caixa(f"giz_conta{k}", (x, FRENTE + 0.11, z), (0.22 - 0.03 * k, 0.005, 0.012), giz, col)
    OL._cil("relogio_lab", (1.0, FRENTE + 0.09, 2.3), (1.0, FRENTE + 0.12, 2.3), 0.16, m["mostrador"], col, 32)
    OL._cil("relogio_lab_aro", (1.0, FRENTE + 0.085, 2.3), (1.0, FRENTE + 0.1, 2.3), 0.18, m["metal_escuro"], col, 32)
    ceu = P.plano("ceu_lab", (ESQ - 3.0, 1.2, 1.6), (8, 6), (90, 0, 90), m["ceu"], col)
    ceu.visible_shadow = False
    for k in range(4):                                           # window frame
        y = y0 + k * (y1 - y0) / 3
        P.caixa(f"lab_jan_m{k}", (ESQ + 0.02, y, (z0 + z1) / 2), (0.06, 0.05, z1 - z0), m["metal_escuro"], col)
    for z in (z0, (z0 + z1) / 2, z1):
        P.caixa(f"lab_jan_t{z:.2f}", (ESQ + 0.02, (y0 + y1) / 2, z), (0.06, y1 - y0 + 0.05, 0.05), m["metal_escuro"], col)
    for nome_, (cx, cy, sx, sy) in {"rod_fundo": (0.2, FUNDO - 0.09, DIR - ESQ, 0.02),
                                    "rod_dir": (DIR - 0.09, 0.5, 0.02, 6.0)}.items():
        P.caixa(nome_, (cx, cy, 0.06), (sx, sy, 0.12), m["rodape"], col)
    # ---- the bench is an island in the middle of the room (the camera can stand behind it and see the face of the one who looks the
    # magnetron); the cabinet on the left end, the horn pointing to the right along the top, and the place of the
    # Corn bag in front of her mouth, near the edge of standing
    BX, BY, BZ = -0.3, 1.75, 0.92             # middle of the bench (top to 0,92 m), from y 1,35 to 2,15
    P.caixa("bancada_tampo", (BX, BY, BZ - 0.025), (2.4, 0.8, 0.05), m["tampo"], col)
    P.caixa("bancada_corpo", (BX, BY, (BZ - 0.05) / 2), (2.3, 0.7, BZ - 0.05), m["bancada"], col)
    for k in range(3):
        for lado in (-1, 1):
            yy = BY + lado * 0.36
            P.caixa(f"gaveta{k}{lado}", (BX - 0.75 + 0.75 * k, yy, 0.62), (0.62, 0.02, 0.22), m["metal"], col)
    # (v8, 04/12) the radar machine redesigned to read alone (blind reading of v7: blue on blue wall, "I don't know what
    # that it is not even connected"): cream cabinet with black friezes, dish antenna cream with copper horn in the
    # medium, orange valve on top lighting, red ball lever on the side and yellow warning plate
    # points forward and right to the place of the bag in front of Percy (the waves pass through him too).
    import objetos_testes as OT
    creme = _m("lab_creme", "#b3a283", "#f8eed6")
    preto = _m("lab_preto", "#141016", "#34323e")
    cobre = _m("lab_cobre2", "#8a4a22", "#f2a05a")
    amarelo = _m("lab_aviso", "#b88a10", "#ffd23a")
    GX, GY = BX - 0.75, BY + 0.10             # the cabinet (front y 1,60; lateral +X x -0,65)
    P.caixa("gabinete", (GX, GY, BZ + 0.45), (0.8, 0.5, 0.9), creme, col)
    P.caixa("gabinete_topo", (GX, GY, BZ + 0.92), (0.85, 0.55, 0.05), preto, col)
    P.caixa("gabinete_pe", (GX, GY, BZ + 0.025), (0.83, 0.53, 0.05), preto, col)
    for k in range(4):                         # ventilation grid in front
        P.caixa(f"grade{k}", (GX - 0.12, GY - 0.252, BZ + 0.58 + 0.05 * k), (0.40, 0.008, 0.018), preto, col)
    # back panel (what the camera behind the counter sees): lit window and two dials
    yp = GY + 0.255
    P.caixa("janelinha1", (GX - 0.15, yp + 0.003, BZ + 0.62), (0.26, 0.01, 0.16), m["tubo"], col)
    P.caixa("janelinha_aro1", (GX - 0.15, yp, BZ + 0.62), (0.3, 0.008, 0.2), preto, col)
    for k, dx in enumerate((0.10, 0.27)):
        OL._cil(f"mostrador1{k}", (GX + dx, yp, BZ + 0.62), (GX + dx, yp + 0.012, BZ + 0.62), 0.065, m["mostrador"],
                col, 32)
        OL._cil(f"mostrador1{k}_aro", (GX + dx, yp - 0.002, BZ + 0.62), (GX + dx, yp + 0.008, BZ + 0.62), 0.075, preto,
                col, 32)
        P.caixa(f"ponteiro1{k}", (GX + dx, yp + 0.016, BZ + 0.63), (0.004, 0.004, 0.055), m["fio"], col,
                rot=(0, 25 - 50 * k, 0))
    for k in range(5):
        P.caixa(f"botao1{k}", (GX - 0.28 + 0.12 * k, yp + 0.004, BZ + 0.3), (0.05, 0.02, 0.05), preto, col)
    # Side +X: window lit on top, warning board and lever on front
    xp = GX + 0.40
    P.caixa("janelinha_x", (xp + 0.006, GY + 0.12, BZ + 0.74), (0.01, 0.20, 0.12), m["tubo"], col)
    P.caixa("janelinha_x_aro", (xp + 0.003, GY + 0.12, BZ + 0.74), (0.008, 0.24, 0.16), preto, col)
    av = P.caixa("aviso", (xp + 0.004, GY - 0.10, BZ + 0.74), (0.006, 0.11, 0.11), amarelo, col, rot=(45, 0, 0))
    P.caixa("aviso_aro", (xp + 0.002, GY - 0.10, BZ + 0.74), (0.005, 0.13, 0.13), preto, col, rot=(45, 0, 0))
    for k, (dy, dz, ang) in enumerate(((0.008, 0.016, 25), (-0.006, -0.014, 25))):      # the bloody warning
        P.caixa(f"aviso_raio{k}", (xp + 0.009, GY - 0.10 + dy, BZ + 0.74 + dz), (0.004, 0.012, 0.036), preto, col,
                rot=(ang, 0, 0))
    alav = OT.alavanca(col)
    PIVO = Vector((xp, GY - 0.13, BZ + 0.42))
    alav["pai"].location = PIVO
    # the valve above (glass with orange filament, which lights with lever)
    OL._cil("valvula_base", (GX - 0.18, GY, BZ + 0.945), (GX - 0.18, GY, BZ + 0.99), 0.075, preto, col, 24)
    vid = OL._cil("valvula_vidro", (GX - 0.18, GY, BZ + 0.99), (GX - 0.18, GY, BZ + 1.17), 0.06, m["vidro"], col, 24)
    vid.visible_shadow = False
    OL._cil("valvula_filamento", (GX - 0.18, GY, BZ + 1.00), (GX - 0.18, GY, BZ + 1.15), 0.035, m["tubo"], col, 16)
    # dish of the antenna: paraboloid cream (inside a darker tone), black hoop, arm to the side and horn
    # copper in front of the center
    PRATO = Vector((xp + 0.16, GY + 0.15, BZ + 0.22))     # (v8b) lower and back: do not hide your hand on the lever
    ALVO_SACO = Vector((BX + 0.10, BY - 0.25, BZ))          # in front of Percy, within range of the right hand
    eixo = (ALVO_SACO + Vector((0, 0, 0.085)) - PRATO).normalized()
    import bmesh
    me = bpy.data.meshes.new("prato")
    bm = bmesh.new()
    R_, F_ = 0.17, 0.06
    aneis = []
    for i in range(9):
        r = R_ * i / 8
        z = F_ * (r / R_) ** 2
        if i == 0:
            aneis.append([bm.verts.new((0, 0, 0))])
            continue
        aneis.append([bm.verts.new((r * math.cos(2 * math.pi * k / 40), r * math.sin(2 * math.pi * k / 40), z))
                      for k in range(40)])
    for k in range(40):
        bm.faces.new((aneis[0][0], aneis[1][k], aneis[1][(k + 1) % 40]))
    for a_, b_ in zip(aneis[1:-1], aneis[2:]):
        for k in range(40):
            bm.faces.new((a_[k], b_[k], b_[(k + 1) % 40], a_[(k + 1) % 40]))
    bm.to_mesh(me)
    bm.free()
    prato = bpy.data.objects.new("prato", me)
    col.objects.link(prato)
    # inside (the shell, facing the bag) a darker and colder tone: reads as concave; on the outside, cream
    prato.data.materials.append(_m("lab_prato_dentro", "#8f877a", "#e2d8c4"))   # (v8b) less dark: "changed color"
    prato.data.materials.append(creme)
    sp = prato.modifiers.new("espessura", "SOLIDIFY")
    sp.thickness = 0.012
    sp.material_offset = 1
    sp.material_offset_rim = 1
    for pl in prato.data.polygons:
        pl.use_smooth = True
    # +Z of the plate = the shaft (the mouth of the paraboloid opens to +Z)
    q_ = Vector((0, 0, 1)).rotation_difference(eixo)
    prato.matrix_world = Matrix.Translation(PRATO) @ q_.to_matrix().to_4x4()
    # the ring is a ring (v8: the closed cylinder covered the mouth of the dish and it read as a black disc)
    bpy.ops.mesh.primitive_torus_add(major_radius=R_ + 0.004, minor_radius=0.011, major_segments=48, minor_segments=10,
                                     location=PRATO + eixo * F_)
    aro = bpy.context.active_object
    aro.name = "prato_aro"
    aro.rotation_mode = "QUATERNION"
    aro.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(eixo)
    aro.data.materials.append(preto)
    OL._para(aro, col)
    OL._cil("prato_cubo", PRATO - eixo * 0.06, PRATO + eixo * 0.01, 0.05, preto, col, 20)
    OL._cil("prato_braco", PRATO - eixo * 0.03, Vector((xp + 0.005, PRATO.y, PRATO.z)), 0.022, preto, col, 12)
    for k in range(3):                         # three rods hold the horn in front of the center
        a_ = 2 * math.pi * k / 3
        u = eixo.orthogonal().normalized()
        v_ = eixo.cross(u).normalized()
        borda = PRATO + eixo * (F_ * 0.9) + (u * math.cos(a_) + v_ * math.sin(a_)) * (R_ * 0.92)
        OL._cil(f"prato_haste{k}", borda, PRATO + eixo * 0.16, 0.005, preto, col, 8)
    OL._cil("corneta2", PRATO + eixo * 0.14, PRATO + eixo * 0.20, 0.03, cobre, col, 16)
    OL._cil("corneta2_boca", PRATO + eixo * 0.19, PRATO + eixo * 0.205, 0.042, cobre, col, 16)
    BOCA_ONDA = PRATO + eixo * 0.21
    alvo_milho = ALVO_SACO
    # (v8b) without the cables: in the back camera they crossed the dials (judge)
    # ---- shelf on the bottom wall with boxes and valves; a warning board; hanging lamp
    P.caixa("prateleira", (0.9, FUNDO - 0.2, 1.75), (1.6, 0.3, 0.04), m["metal"], col)
    for k in range(5):
        P.caixa(f"pcaixa{k}", (0.3 + 0.3 * k, FUNDO - 0.2, 1.77 + 0.09 + 0.03 * (k % 2)), (0.22, 0.22, 0.18 + 0.06 * (k % 2)),
                m["caixa"], col)
    for k in range(3):
        OL._cil(f"valvula{k}", (0.35 + 0.5 * k, FUNDO - 0.2, 1.77), (0.35 + 0.5 * k, FUNDO - 0.2, 1.97), 0.05,
                m["vidro"], col, 24)
    P.caixa("quadro_avisos", (1.6, FUNDO - 0.09, 1.25), (0.8, 0.02, 0.55), m["papel"], col)
    for k in range(4):
        P.caixa(f"aviso{k}", (1.35 + 0.18 * k, FUNDO - 0.1, 1.3 - 0.06 * (k % 2)), (0.14, 0.01, 0.2), m["mostrador"], col)
    OL._cil("pendente_fio", (0.2, 1.4, ALT), (0.2, 1.4, 2.35), 0.006, m["fio"], col, 8)
    OL._cil("pendente", (0.2, 1.4, 2.35), (0.2, 1.4, 2.22), 0.16, m["metal_escuro"], col, 32)
    lamp = _disco("lampada", (0.2, 1.4, 2.215), 0.1, m["lampada"], col, normal=(0, 0, -1))
    lamp.visible_shadow = False
    _subdividir("bancada_tampo", "bancada_corpo")
    # (v8) Percy 4 cm further from the corner of the cabinet and 3 cm from the top (the fingers entered both)
    marcas = {"percy": (BX - 0.06, 1.17), "milho": alvo_milho, "prato": PRATO, "prato_eixo": eixo,
              "boca_onda": BOCA_ONDA, "alavanca": PIVO, "janelinha": Vector((xp, GY + 0.12, BZ + 0.74)),
              "valvula": Vector((GX - 0.18, GY, BZ + 1.08)),
              "bancada_z": BZ, "bancada_y": (BY - 0.4, BY + 0.4), "bancada_x": (BX - 1.2, BX + 1.2)}
    return col, pers, cam, {"marcas": marcas, "limites": LAB_LIMITES, "textos": textos, "efeitos": efeitos,
                            "sol": sol, "alavanca": alav, "tubo_mat": m["tubo"]}

"""2D face adjustments on the 3D head that were born from real revisions (rules in
skills/rosto-e-expressao/references/regras_rosto.md). Call at the beginning of the scene (after loading the character):

    import rosto_ajustes as RA
    RA._sem_traco_boca(pers) # the stroke of the mustache/mouth 3D does not cut the mouth drawn
    RA._boca_sem_rosa(pers) # faces under the mustache: without the pink lip and with the projection of the face
    RA._glabela_lisa(pers) # Smooth forehead between eyebrows (normal and a single tone)

`pers` is a `personagem.Personagem` (use `pers.malha` and `pers.arm`). Test environment variables: S20_DIAG_BOCA=1
(paint the candidate faces green on a render), S20_GLABELA_TIPO/REP/FACTOR, S20_GLABELA_TOM=0, S20_BOCA_PROJETA=0.
"""
import math
import os

import bpy
from mathutils import Vector

def _mascara_cabeca(pers, peso=0.5):
    import numpy as np
    me = pers.malha.data
    gi = {g.name: g.index for g in pers.malha.vertex_groups}.get("Head")
    cab = np.zeros(len(me.vertices), bool)
    if gi is None:
        return cab
    for v in me.vertices:
        for g in v.groups:
            if g.group == gi and g.weight >= peso:
                cab[v.index] = True
                break
    return cab


def _raster_tri(mask, p0, p1, p2):
    """Marks the mask (down-up lines, such as `Image.pixels`) the triangle pixels in px."""
    import numpy as np
    H, W = mask.shape
    xs, ys = (p0[0], p1[0], p2[0]), (p0[1], p1[1], p2[1])
    x0, x1 = max(int(math.floor(min(xs))) - 1, 0), min(int(math.ceil(max(xs))) + 1, W - 1)
    y0, y1 = max(int(math.floor(min(ys))) - 1, 0), min(int(math.ceil(max(ys))) + 1, H - 1)
    if x1 < x0 or y1 < y0:
        return
    d = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
    if abs(d) < 1e-12:
        return
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
    a = ((p1[1] - p2[1]) * (gx - p2[0]) + (p2[0] - p1[0]) * (gy - p2[1])) / d
    b = ((p2[1] - p0[1]) * (gx - p2[0]) + (p0[0] - p2[0]) * (gy - p2[1])) / d
    e = -0.05
    mask[y0:y1 + 1, x0:x1 + 1] |= (a >= e) & (b >= e) & (1 - a - b >= e)


def _sem_traco_boca(pers, caixa_uv=(0.36, 0.62, 0.15, 0.31)):
    """(13th pass of the s20, rules 399 and 416) the faces of the head whose middle falls in the region of the mouth on the map "face" (u0, u1,
    v0, v1) without trace inside: the contour of the 3D mustache cut the teeth of the smile drawn in "V". Only in the
    group that calls (mesh in character would rephrase all his plans, rule 297)."""
    import numpy as np
    me = pers.malha.data
    uvl = me.uv_layers.get("rosto")
    gi = {g.name: g.index for g in pers.malha.vertex_groups}.get("Head")
    if uvl is None or gi is None:
        print("[mouth] no face map or group 'Head': nothing marked")
        return 0
    cab = np.zeros(len(me.vertices), bool)
    for v in me.vertices:
        for g in v.groups:
            if g.group == gi and g.weight >= 0.5:
                cab[v.index] = True
                break
    u0, u1, v0, v1 = caixa_uv
    att = me.attributes.get("freestyle_face") or me.attributes.new("freestyle_face", "BOOLEAN", "FACE")
    n = 0
    for poly in me.polygons:
        if not all(cab[i] for i in poly.vertices):
            continue
        us = [uvl.data[li].uv for li in poly.loop_indices]
        cu = sum(u.x for u in us) / len(us)
        cv = sum(u.y for u in us) / len(us)
        if u0 <= cu <= u1 and v0 <= cv <= v1:
            att.data[poly.index].value = True
            n += 1
    me.update()
    print(f"[boca] {pers.malha.name}: {n} faces of the mouth without trace inside")
    return n


def _boca_sem_rosa(pers, caixa_uv=(0.36, 0.62, 0.15, 0.31), folga=(0.010, 0.020, 0.010, 0.003)):
    """(16th pass of s20, high 1, 437 rule) the faces of the mouth that do NOT enter the front projection (UV "face" in -4: a
    bottom of the mustache, facing down) have the pink lip in the texture of the Tripo. With their head held high
    The pink would scratch an "X" to the left of the mouth, over the teeth
    saw the median color of their beard, in the image IN MEMORY (the file does not change: only the group that calls, rule 297).
    The region is the 3D box of front faces of the mouth (the same box on the `_sem_traco_boca` "face" map, with clearance
    (x, y, z below, z above) in meters, and only faces facing down (normal z < -0,15); on top the slack is small:
    nostrils (skin, facing down) are out.
    S20_DIAG_BOCA=1 paints the light green and dark blue Texels to find the region in a render."""
    import numpy as np
    ob = pers.malha
    me = ob.data
    uvr = me.uv_layers.get("rosto")
    uvo = next((u for u in me.uv_layers if u.name != "rosto" and u.active_render), None) or \
        next((u for u in me.uv_layers if u.name != "rosto"), None)
    if uvr is None or uvo is None:
        print("[mouth] no map 'face' or UV texture: nothing painted")
        return 0
    cab = _mascara_cabeca(pers)
    mw = ob.matrix_world
    u0, u1, v0, v1 = caixa_uv
    frente, fora = [], []
    for poly in me.polygons:
        if not all(cab[i] for i in poly.vertices):
            continue
        us = [uvr.data[li].uv for li in poly.loop_indices]
        cu = sum(u.x for u in us) / len(us)
        cv = sum(u.y for u in us) / len(us)
        if cu < -1.0:
            fora.append(poly.index)
        elif u0 <= cu <= u1 and v0 <= cv <= v1:
            frente.append(mw @ poly.center)
    if not frente:
        print("[mouth] No front face in the box: nothing painted")
        return 0
    lo = Vector([min(p[k] for p in frente) for k in range(3)])
    hi = Vector([max(p[k] for p in frente) for k in range(3)])
    fx, fy, fz0, fz1 = folga
    lo -= Vector((fx, fy, fz0))
    hi += Vector((fx, fy, fz1))
    # (diagnosis with colors: the whole "X" is on faces facing down; the sides, on the edge of the beard with the
    # cheek, were skin and blackened the cheek)
    sel = []
    for i in fora:
        c_ = mw @ me.polygons[i].center
        if all(lo[k] <= c_[k] <= hi[k] for k in range(3)) and \
                (mw.to_3x3() @ me.polygons[i].normal).normalized().z < -0.15:
            sel.append(i)
    # (17th past, medium 1, rule 452: painted of the color of the beard, these faces remained IN THE FRONT of the mouth drawn and
    # They traded the "X" for a dark cut that erased the hook from the closed smile and broke their teeth in step) they
    # also gain the front projection (the UV "face" by the same account of `rosto_mapa.projetar_rosto`, with the center of the
    # head and side taken from UV already existing: the 2D mouth is drawn on them as well, and it becomes whole
    if sel and os.environ.get("S20_BOCA_PROJETA", "1") == "1":
        import rosto_mapa
        import numpy as np
        c0 = rosto_mapa.centro_cabeca(pers.arm)
        est = []
        for poly in me.polygons:
            if not all(cab[i] for i in poly.vertices):
                continue
            for li in poly.loop_indices:
                uv = uvr.data[li].uv
                if uv.x < -1.0 or abs(uv.x - 0.5) < 0.15:
                    continue
                co = mw @ me.vertices[me.loops[li].vertex_index].co
                est.append((co.x - c0.x) / (uv.x - 0.5))
            if len(est) > 400:
                break
        lado = float(np.median(est)) if est else 0.40
        for i in sel:
            for li in me.polygons[i].loop_indices:
                co = mw @ me.vertices[me.loops[li].vertex_index].co
                uvr.data[li].uv = ((co.x - c0.x) / lado + 0.5, (co.z - c0.z) / lado + 0.5)
        me.update()
        print(f"[boca] {len(sel)} face of the moustache with the front projection (side {lado:.3f} m, "
              f"de {len(est)} cantos)")
    # the color image of the material (the largest that is not a layer of the face)
    por_img = {}
    for i in sel:
        poly = me.polygons[i]
        mat = ob.material_slots[poly.material_index].material if poly.material_index < len(ob.material_slots) else None
        if mat is None or not mat.node_tree:
            continue
        cand = [n.image for n in mat.node_tree.nodes if n.type == "TEX_IMAGE" and n.image is not None
                and "/rosto/" not in bpy.path.abspath(n.image.filepath or "").replace("\\", "/")]
        if not cand:
            continue
        img = max(cand, key=lambda im: im.size[0] * im.size[1])
        por_img.setdefault(img.name, (img, []))[1].append(i)
    diag = os.environ.get("S20_DIAG_BOCA") == "1"
    total = 0
    for nome_img, (img, faces) in por_img.items():
        W, H = img.size
        buf = np.empty(W * H * 4, np.float32)
        img.pixels.foreach_get(buf)
        px = buf.reshape(H, W, 4)
        mask = np.zeros((H, W), bool)
        for i in faces:
            poly = me.polygons[i]
            pts = [(uvo.data[li].uv.x * W, uvo.data[li].uv.y * H) for li in poly.loop_indices]
            for k in range(1, len(pts) - 1):
                _raster_tri(mask, pts[0], pts[k], pts[k + 1])
        for _ in range(2):                                    # 2 plus: the amendment of UV islands
            m2 = mask.copy()
            m2[1:] |= mask[:-1]
            m2[:-1] |= mask[1:]
            m2[:, 1:] |= mask[:, :-1]
            m2[:, :-1] |= mask[:, 1:]
            mask = m2
        rgb = px[..., :3]
        claro = mask & (rgb.max(axis=2) > 0.38) & (rgb[..., 0] - rgb[..., 2] > 0.10)
        escuro = mask & (rgb.max(axis=2) < 0.30)
        barba = np.median(rgb[escuro], axis=0) if escuro.any() else np.array([49, 36, 34], np.float32) / 255.0
        if diag:
            px[claro, :3] = (0.0, 1.0, 0.0)
            px[escuro, :3] = (0.0, 0.2, 1.0)
        else:
            px[claro, :3] = barba
        img.pixels.foreach_set(px.ravel())
        img.update()
        total += int(claro.sum())
        print(f"[boca] {ob.name}: {len(faces)} faces off the projection under the mustache, {int(mask.sum())} Texels, "
              f"{int(claro.sum())} claros pintados com a barba {tuple(int(v * 255) for v in barba)} em {nome_img} "
              f"({W}x{H}){' [DIAG]' if diag else ''}")
    return total


def _glabela_lisa(pers, centro_px=(467, 425), raio_px=(62, 80), fator=1.5, repeticoes=20, borda=1.7):
    """(16th pass of the s20, medium 2, rule 442) the vertical wrinkles between the eyebrows are of the BETTER (the stroke and the step
    of the shadow of the toon in the creases), not of the layer: the layer "content" only cleans the painting
    (elipse on 1024 square of the map "face": center and rays in px, weight 1 in and falling 0 in `borda` rays)
    They get a Laplatian Smooth that keeps the volume before the skeleton, and the faces from there are left untraceable inside
    in the group that calls. (Testation: the simple Smooth, 24 x 1,0 and up to 6 x 0,5, sank the glabela and opened black holes;
    just taking the dash doesn't change anything: the lines are the step of the toon in the creases.)"""
    import numpy as np
    ob = pers.malha
    me = ob.data
    uvr = me.uv_layers.get("rosto")
    if uvr is None:
        print("[tests] no face map: nothing done")
        return 0
    n = len(me.vertices)
    acc = np.zeros((n, 2))
    cnt = np.zeros(n)
    for li, lp in enumerate(me.loops):
        uv = uvr.data[li].uv
        if uv.x < -1.0:
            continue
        acc[lp.vertex_index] += (uv.x, uv.y)
        cnt[lp.vertex_index] += 1
    ok = cnt > 0
    uvv = np.zeros((n, 2))
    uvv[ok] = acc[ok] / cnt[ok][:, None]
    x = uvv[:, 0] * 1024.0
    y = (1.0 - uvv[:, 1]) * 1024.0
    d = np.sqrt(((x - centro_px[0]) / raio_px[0]) ** 2 + ((y - centro_px[1]) / raio_px[1]) ** 2)
    w = np.clip((borda - d) / (borda - 1.0), 0.0, 1.0) * ok * _mascara_cabeca(pers)
    vg = ob.vertex_groups.get("glabela_lisa") or ob.vertex_groups.new(name="glabela_lisa")
    for i in np.nonzero(w > 0.001)[0]:
        vg.add([int(i)], float(w[i]), "REPLACE")
    tipo = os.environ.get("S20_GLABELA_TIPO", "LAPLACIANSMOOTH")
    repeticoes = int(os.environ.get("S20_GLABELA_REP", repeticoes))
    fator = float(os.environ.get("S20_GLABELA_FATOR", fator))
    if repeticoes > 0:
        md = ob.modifiers.new("glabela_lisa", tipo)
        md.vertex_group = vg.name
        md.iterations = repeticoes
        if tipo == "SMOOTH":
            md.factor = fator
        else:                                                    # LAPLACIANSMOOTH: smooths without shrinking
            md.lambda_factor = fator
            md.lambda_border = 0.0
            md.use_volume_preserve = True
            md.use_normalized = True
        ob.modifiers.move(len(ob.modifiers) - 1, 0)              # before the skeleton (alisa in the resting pose)
        # applied once in the mesh (the 20 Laplacian passed in each evaluation left the preparation 2,5 times more
        # slow); the "face" map and weights become
        try:
            with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
                bpy.ops.object.modifier_apply(modifier=md.name)
        except Exception as e_:                                  # (Stay modifier: same result, slower)
            print(f"[testa] não apliquei o alisamento ({e_}); stays as modifier")
    # (Render of the 17th round: with smoothed vertices the serrated step of the shadow was between the eyebrows) the mesh
    # Tripo has PERSONALIZED STANDARDS (attribute "custom_normal"), which keep wrinkles and send in the shade of the toon:
    # in the region, the normal of each corner turns the vertex of the already smoothed mesh (mixed by weight)
    if os.environ.get("S20_GLABELA_NORMAIS", "1") == "1" and len(ob.modifiers) and ob.modifiers[0].name != "glabela_lisa":
        me.update()
        cn = [lp.vector.copy() for lp in me.corner_normals]
        vn = [v.vector.copy() for v in me.vertex_normals]
        novas = []
        trocadas = 0
        for li, lp in enumerate(me.loops):
            wv = float(w[lp.vertex_index])
            if wv > 0.001:
                n_ = (cn[li] * (1.0 - wv) + vn[lp.vertex_index] * wv).normalized()
                trocadas += 1
            else:
                n_ = cn[li]
            novas.append(n_[:])
        me.normals_split_custom_set(novas)
        me.update()
        print(f"[testa] {trocadas} corners with normal smoothed mesh")
    # (17th past, medium 3, 456 rule: smoothed and untraited, the glabella still drew the step of the toon, a mauve spot
    # in star that v9 read "machado or scar") the region shots a single tone, of course: the weight goes to an attribute of the
    # vertex and, in the material, the entrance of the toon ramp is the maximum between the light and that weight
    if os.environ.get("S20_GLABELA_TOM", "1") == "1":
        at_ = me.attributes.get("glabela_peso") or me.attributes.new("glabela_peso", "FLOAT", "POINT")
        at_.data.foreach_set("value", w.astype(np.float32))
        n_mat = 0
        for slot in ob.material_slots:
            mat = slot.material
            if not mat or not mat.node_tree:
                continue
            nt = mat.node_tree
            s2r = next((n_ for n_ in nt.nodes if n_.type == "SHADERTORGB"), None)
            ramp = next((n_ for n_ in nt.nodes if n_.type == "VALTORGB" and n_.inputs[0].is_linked
                         and n_.inputs[0].links[0].from_node == s2r), None)
            if s2r is None or ramp is None:
                continue
            atn = nt.nodes.new("ShaderNodeAttribute")
            atn.attribute_type = "GEOMETRY"
            atn.attribute_name = "glabela_peso"
            mx_ = nt.nodes.new("ShaderNodeMath")
            mx_.operation = "MAXIMUM"
            nt.links.new(s2r.outputs[0], mx_.inputs[0])
            nt.links.new(atn.outputs["Fac"], mx_.inputs[1])
            nt.links.new(mx_.outputs[0], ramp.inputs[0])
            n_mat += 1
        print(f"[testa] tom claro fixo na glabela em {n_mat} material(s)")
    att = me.attributes.get("freestyle_face") or me.attributes.new("freestyle_face", "BOOLEAN", "FACE")
    nf = 0
    for poly in me.polygons:
        if all(w[i] > 0.5 for i in poly.vertices):
            att.data[poly.index].value = True
            nf += 1
    me.update()
    print(f"[testa] {ob.name}: {int((w > 0.001).sum())} Vertices smoothed in the glabella ({int((w >= 0.999).sum())} with weight "
          f"1), {nf} faces sem traço; modificadores: {[m.name for m in ob.modifiers]}")
    return nf

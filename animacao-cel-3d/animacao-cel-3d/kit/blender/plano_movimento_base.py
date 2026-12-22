"""Animation aids for Rigged characters (Meshy, 24 bones): feet, hip, walking in place and foot lock.

foot lock: the walk is touched in place and the character advances exactly what the foot backs in relation to
The planted foot is standing on the ground at any rate of reproduction (without slipping)."""
import bpy
from mathutils import Vector

PES = {"L": ("LeftToeBase", "LeftFoot"), "R": ("RightToeBase", "RightFoot")}


def _ir(cena, t):
    cena.frame_set(int(t), subframe=t - int(t))
    bpy.context.view_layer.update()


def pos_pes(cena, arm, t):
    """Position in the tip world (ToeBase) of each foot in time t of action."""
    _ir(cena, t)
    out = {}
    for lado, (ponta, tornozelo) in PES.items():
        pb = arm.pose.bones.get(ponta) or arm.pose.bones.get(tornozelo)
        out[lado] = arm.matrix_world @ pb.head
    return out


def quadril_xy(cena, arm, t):
    _ir(cena, t)
    for pb in arm.pose.bones:
        if "hip" in pb.name.lower():
            p = arm.matrix_world @ pb.head
            return Vector((p.x, p.y))
    p = arm.matrix_world @ arm.pose.bones[0].head
    return Vector((p.x, p.y))


def _fcurves(acao):
    if hasattr(acao, "fcurves") and len(acao.fcurves):
        return list(acao.fcurves)
    out = []
    for layer in getattr(acao, "layers", []):
        for strip in layer.strips:
            for bag in getattr(strip, "channelbags", []):
                out.extend(bag.fcurves)
    return out


def no_lugar(acao):
    """It shots the linear advancement of the hip (walked in place) and makes all curves repeat."""
    curvas = _fcurves(acao)
    for fc in curvas:
        if fc.data_path == 'pose.bones["Hips"].location':
            pts = fc.keyframe_points
            t0, t1 = pts[0].co[0], pts[-1].co[0]
            v0, v1 = pts[0].co[1], pts[-1].co[1]
            for kp in pts:
                d = (v1 - v0) * (kp.co[0] - t0) / (t1 - t0)
                kp.co[1] -= d
                kp.handle_left[1] -= d
                kp.handle_right[1] -= d
            fc.update()
    for fc in curvas:
        if not any(m.type == "CYCLES" for m in fc.modifiers):
            fc.modifiers.new("CYCLES")


def trilha_pela_trava(cena, arm, f0, vel, n, direcao, raiz=None):
    """For each output frame i (time f0 + i*vel), as the character advanced, locking the foot support.
    Measures with the object stopped at source; returns the displacement list (Vector 3D) to add to the base position."""
    if raiz is not None:
        guard = raiz.location.copy()
        raiz.location = (0, 0, 0)
    d2 = Vector((direcao.x, direcao.y)).normalized()
    amostras = [pos_pes(cena, arm, f0 + i * vel) for i in range(n)]
    zmin = min(min(p["L"].z, p["R"].z) for p in amostras)
    trilha = [Vector((0, 0, 0))]
    media = []
    for i in range(1, n):
        a, b = amostras[i - 1], amostras[i]
        # support foot: the lowest (and close to the ground)
        lado = "L" if b["L"].z <= b["R"].z else "R"
        if min(b[lado].z, a[lado].z) < zmin + 0.04:
            recuo = Vector((a[lado].x - b[lado].x, a[lado].y - b[lado].y)).dot(d2)
            recuo = max(recuo, 0.0)
            media.append(recuo)
        else:
            recuo = sum(media[-6:]) / max(len(media[-6:]), 1)      # the two feet in the air: follows on the clutch
        trilha.append(trilha[-1] + Vector((d2.x, d2.y, 0)) * recuo)
    if raiz is not None:
        raiz.location = guard
    return trilha

"""Body tracking (overlap/follow-through) by cushioned spring, such as "wiggle Bones":
the tip of each chosen bone follows the tip of the posis animated with spring; the bone rotates to the tip with spring.
The hip leads; the head, neck and forearms arrive later, pass a little and sit down.

    tab = springs.simular(scene, arm, times, MOLAS) #times: time of action in each output frame
    ...in table i, after scene.frame_set(...): springs.apply(arm, tab[i])
"""
import bpy
from mathutils import Vector

# bone: (rigidity, damping). More stiffness = arrives before; less damping = passes more from the point.
MOLAS = {
    "Spine": (520.0, 30.0),
    "neck": (380.0, 24.0),
    "Head": (260.0, 18.0),
    "LeftForeArm": (300.0, 16.0),
    "RightForeArm": (300.0, 16.0),
    "LeftHand": (240.0, 14.0),
    "RightHand": (240.0, 14.0),
}


def _ir(cena, t):
    cena.frame_set(int(t), subframe=t - int(t))
    bpy.context.view_layer.update()


def simular(cena, arm, tempos, molas=MOLAS, fps=24.0, raiz=None, trilha=None, alavanca=0.6):
    """Rotate the spring from the first to the last frame and return by frame the extra spin (Quaternion in the space of the
    skeleton) of each bone. track: position of the object root per frame, if it walks (the spring feels the displacement)."""
    dt = 1.0 / fps
    ordem = [pb.name for pb in arm.pose.bones if pb.name in molas]      # parents before children
    estado = {}
    tab = []
    for i, t in enumerate(tempos):
        if raiz is not None and trilha is not None:
            raiz.location = trilha[i]
        _ir(cena, t)
        mw = arm.matrix_world
        giros = {}
        for nome in ordem:
            pb = arm.pose.bones[nome]
            cab = mw @ pb.head
            alvo = cab + ((mw @ pb.tail) - cab).normalized() * alavanca   # tip to 60 cm: does not depend on bone
            if nome not in estado:
                estado[nome] = [alvo.copy(), Vector((0, 0, 0))]
            x, v = estado[nome]
            k, c = molas[nome]
            acc = (alvo - x) * k - v * c
            v = v + acc * dt
            x = x + v * dt
            # keeps the length of the bone
            x = cab + (x - cab).normalized() * (alvo - cab).length
            estado[nome] = [x, v]
            q_mundo = (alvo - cab).rotation_difference(x - cab)
            giros[nome] = (mw.to_quaternion().inverted() @ q_mundo @ mw.to_quaternion())
        tab.append(giros)
    return tab


def aplicar(arm, giros):
    """Add the spring spin to the current pose (call after the frame_set of each frame)."""
    for pb in arm.pose.bones:
        q = giros.get(pb.name)
        if q is None:
            continue
        m = pb.matrix.copy()
        cab = m.translation.copy()
        rot = (q @ m.to_quaternion()).to_matrix().to_4x4()
        rot.translation = cab
        esc = m.to_scale()
        for k in range(3):
            rot.col[k][:3] = (Vector(rot.col[k][:3]) * esc[k])[:]
        pb.matrix = rot
        bpy.context.view_layer.update()


def simular_com(arm, n, por_pose, molas=MOLAS, fps=24.0, passos=4, alavanca=0.6):
    """How to simulate(), but the pose of each frame comes from a function (pose made by code, without action):
    por_pose(i) deixa o esqueleto na pose do quadro i. Cada quadro é dividido em `passos` (mola dura fica estável).
    The tip that the spring pursues is the `alavanca` meters towards the bone: the effect does not depend on the length of the bone
    bone (short bone + fast ascent turned huge turn; 25 bone of glTF did not move anything)."""
    dt = 1.0 / fps / passos
    ordem = [pb.name for pb in arm.pose.bones if pb.name in molas]
    estado, tab, antes = {}, [], {}
    for i in range(n):
        por_pose(i)
        bpy.context.view_layer.update()
        mw = arm.matrix_world
        giros = {}
        for nome in ordem:
            pb = arm.pose.bones[nome]
            cab, cauda = mw @ pb.head, mw @ pb.tail
            alvo = cab + (cauda - cab).normalized() * alavanca
            if nome not in estado:
                estado[nome] = [alvo.copy(), Vector((0, 0, 0))]
                antes[nome] = (cab.copy(), alvo.copy())
            x, v = estado[nome]
            k, c = molas[nome]
            cab0, alvo0 = antes[nome]
            for p in range(1, passos + 1):
                u = p / passos
                cab_p, alvo_p = cab0.lerp(cab, u), alvo0.lerp(alvo, u)
                v = v + ((alvo_p - x) * k - v * c) * dt
                x = x + v * dt
                x = cab_p + (x - cab_p).normalized() * (alvo_p - cab_p).length
            antes[nome] = (cab.copy(), alvo.copy())
            estado[nome] = [x, v]
            q_mundo = (alvo - cab).rotation_difference(x - cab)
            giros[nome] = (mw.to_quaternion().inverted() @ q_mundo @ mw.to_quaternion())
        tab.append(giros)
    return tab

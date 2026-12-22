"""Camera always in motion (animation base), with automatic framing for vertical 9:16.

Each shot is: size (by the height of the main character), angle around it (rule of the 180°: all of the same
side), height, movement and the list of what you have to appear (heads, hands). `enquadrar` checks in several frames of
Take if everything is inside the safe area and, if not, pull the camera away and recentralize until it fits — without anyone
point the problem.

Vertical rule: the frame is narrow (37° horizontal opening in a 30 mm). Two characters fit only together if
They're behind each other in relation to the camera; on the side, one comes out. So the two-way plane is "in depth": the camera
looks along the line between them (as in reference: the boy in front, the policeman behind).

Sizes (refaction of the main character's height that fits at frame height):
    General American 1.35 0.70 medium 0.48 close 0.24
Movements: approximates, separates, bypasses (arch of 16°), slides (0,35 m side), rises (0,3 m), follows.
"""
import math

from mathutils import Vector

Z = Vector((0, 0, 1))
TAMANHOS = {"geral": 1.35, "americano": 0.70, "medio": 0.48, "close": 0.24}


def _liso(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


class Tomada:
    def __init__(self, ini, fim, tamanho, alvo, altura_ref, angulo=-30.0, altura=0.0, movimento="aproxima",
                 lente=40.0, intensidade=1.0, frente=Vector((0, -1, 0)), mostrar=()):
        """`alvo(q)`: point of the main character (eyes in a close-up, breast in a general), in the world.
        `altura_ref`: height of this character (m). `angulo`: around it from where it looks (`frente`);
        `mostrar`: q-> functions that have to appear in the frame."""
        self.ini, self.fim = ini, fim
        self.tamanho, self.alvo, self.href = tamanho, alvo, altura_ref
        self.angulo, self.altura, self.movimento = angulo, altura, movimento
        self.lente, self.k = lente, intensidade
        self.frente = frente.normalized()
        self.mostrar = list(mostrar)
        self.mult = 1.0                       # Autoframemaging increases distance
        self.desloc = Vector()                # and recentralizes the target
        self.notas = []

    def contem(self, q):
        return self.ini <= q < self.fim

    def em(self, q):
        u = _liso((q - self.ini) / max(self.fim - self.ini - 1, 1))
        vfov = 2 * math.atan(18.0 / self.lente)
        h = TAMANHOS[self.tamanho] * self.href
        dist = h / (2 * math.tan(vfov / 2)) * self.mult
        ang = math.radians(self.angulo)
        alt, lado_x, k = self.altura, 0.0, self.k
        if self.movimento == "aproxima":
            dist *= 1.0 - 0.18 * k * u
        elif self.movimento == "afasta":
            dist *= 0.85 + 0.18 * k * u
        elif self.movimento == "contorna":
            ang += math.radians(16 * k) * (u - 0.5)
        elif self.movimento == "desliza":
            lado_x = 0.35 * k * (u - 0.5)
        elif self.movimento == "sobe":
            alt += 0.30 * k * (u - 0.3)
        sujeito = self.alvo(q) + self.desloc
        f = self.frente
        lateral = Z.cross(f)
        direcao = f * math.cos(ang) + lateral * math.sin(ang)
        pos = sujeito + direcao * dist + Z * alt + direcao.cross(Z) * lado_x
        olha = sujeito - Z * (h * 0.15)       # the main point on the top third
        t = q / 24.0
        pos += Vector((0.0015 * math.sin(2 * math.pi * 0.7 * t + 0.3), 0.001 * math.sin(2 * math.pi * 0.5 * t),
                       0.0012 * math.sin(2 * math.pi * 0.9 * t + 1.1)))
        return pos, olha, self.lente


def em(tomadas, q):
    for t in tomadas:
        if t.contem(q):
            return t.em(q)
    return tomadas[-1].em(q)


def enquadrar(tomada, cena, cam, por_quadro, margem=(0.10, 0.07), voltas=25):
    """Checks what has to appear in 3 frames of the shot (start, middle, end) and, if something leaves the safe area,
    recentralizes the target in the direction of what has left and removes 7% around. `por_quadro(q)` puts the scene in the q frame."""
    from bpy_extras.object_utils import world_to_camera_view
    import bpy
    amostras = [tomada.ini, (tomada.ini + tomada.fim) // 2, tomada.fim - 1]
    mx, my = margem
    for volta in range(voltas):
        fora_total, puxa = 0, Vector()
        for q in amostras:
            por_quadro(q)
            pos, olha, lente = tomada.em(q)
            cam.location = pos
            cam.rotation_mode = "XYZ"
            cam.rotation_euler = (olha - pos).to_track_quat("-Z", "Y").to_euler()
            cam.data.lens = lente
            bpy.context.view_layer.update()
            for f in tomada.mostrar:
                p = f(q)
                v = world_to_camera_view(cena, cam, p)
                if v.z <= 0 or not (mx < v.x < 1 - mx and my < v.y < 1 - my):
                    fora_total += 1
                    puxa += (p - (tomada.alvo(q) + tomada.desloc)) * 0.25
        if fora_total == 0:
            if volta:
                tomada.notas.append(f"enquadramento: afastou {int((tomada.mult - 1) * 100)}% e recentralizou "
                                    f"{tomada.desloc.length * 100:.0f} cm até tudo caber")
            return True
        tomada.desloc += puxa / max(fora_total, 1)
        tomada.mult *= 1.07
    tomada.notas.append("enquadramento: não coube tudo mesmo afastando; rever o ângulo")
    return False

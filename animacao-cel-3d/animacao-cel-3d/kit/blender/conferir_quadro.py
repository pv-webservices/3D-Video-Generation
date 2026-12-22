"""Conference of each frame (animation base): which the image cannot have, measured in the mesh, frame by frame.

    c = Conferencia(arm, mesh) # keeps the length of edges at rest
    rel = c.frame(others=[malha_menino], contacts=[...], pose=pose)
    rel["ok"], rel["problems"] # short sentence list, in Portuguese

Measure:
  - cross: vertices of one character within the other (deeper than 1,5 cm), by bone;
  - to cross the body itself: hand and forearm inside the trunk, head or legs;
  - tear: edge (of 3 mm or more at rest) stretched more than 2,5x or shrunk less than 0,3x;
  - contact: the palm to more than N cm from the surface it should touch;
  - limit: join outside the anatomical range (pose_quadro.LIMITIS).
"""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

import pose_quadro as PQ

CORPO_PROPRIO = ("Hips", "Spine", "neck", "Head", "UpLeg", "Leg")       # what the hand cannot cross
MAO_BRACO = ("Hand", "ForeArm")


def _dominante(malha):
    """Bone that rules most in each vertex (only groups that are bones that deform: the group 'juntas_suaves' of
    smoothing doesn't count)."""
    nomes = [g.name for g in malha.vertex_groups]
    arm = malha.find_armature()
    ossos = {b.name for b in arm.data.bones if b.use_deform} if arm else set(nomes)
    validos = {i for i, n in enumerate(nomes) if n in ossos}
    dom = []
    for v in malha.data.vertices:
        gs = [g for g in v.groups if g.group in validos]
        dom.append(nomes[max(gs, key=lambda g: g.weight).group] if gs else "-")
    return dom


def _malha_mundo(obj, dg):
    ev = obj.evaluated_get(dg)
    me = ev.to_mesh()
    mw = ev.matrix_world
    verts = [mw @ v.co for v in me.vertices]
    polys = [tuple(p.vertices) for p in me.polygons]
    edges = np.array([tuple(e.vertices) for e in me.edges], dtype=np.int64)
    ev.to_mesh_clear()
    return verts, polys, edges


def _arestas(verts, edges):
    co = np.array([v[:] for v in verts])
    return np.linalg.norm(co[edges[:, 0]] - co[edges[:, 1]], axis=1)


class Conferencia:
    def __init__(self, arm, malha, nome="policial"):
        import bpy
        self.arm, self.malha, self.nome = arm, malha, nome
        self.dom = _dominante(malha)
        arm.data.pose_position = "REST"
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        v, _, e = _malha_mundo(malha, dg)
        self.L0 = _arestas(v, e)                      # in meters, in the world (the scale of the object does not change afterwards)
        self.edges = e
        arm.data.pose_position = "POSE"
        bpy.context.view_layer.update()

    def quadro(self, outros=(), contatos=(), pose=None, passo=2, tol=0.015, camera=None, tolerar=None,
               tol_proprio=0.035):
        """`camera`: camera position (world). With it, what the camera does not see (to cross the other's back,
        Astrella stretched behind the body) comes out as 'hidden' and does not fail the picture.
        `tolerar`: {prefixo do osso: metros} — the hand that pulls over on purpose (on the shoulder) may sink a little
        (pane, hair). In addition to the phrases, returns rel["items"]: each collision with bone, depth and direction that
        Take the bone out of the inside (the automatic refiner uses this)."""
        import bpy
        dg = bpy.context.evaluated_depsgraph_get()
        verts, polys, edges = _malha_mundo(self.malha, dg)
        rel = {"problemas": [], "medidas": {}, "escondidos": [], "itens": []}
        tolerar = tolerar or {}

        def tol_de(osso):
            for k, v in tolerar.items():
                if osso.startswith(k):
                    return max(tol, v)
            return tol
        bvh_eu = BVHTree.FromPolygons(verts, polys) if camera is not None else None
        bvhs_outros = []
        for outro in outros:
            vb, pb, _ = _malha_mundo(outro, dg)
            bvhs_outros.append((outro, vb, pb, BVHTree.FromPolygons(vb, pb)))

        def visivel(p, barreiras, folga=0.012):
            if camera is None:
                return True
            d = p - camera
            dist = d.length
            if dist < 1e-6:
                return True
            d = d / dist
            for b in barreiras:
                hit = b.ray_cast(camera, d, dist - folga)
                if hit[0] is not None:
                    return False
            return True
        # tear
        L = _arestas(verts, edges)
        ok = self.L0 > 0.003          # Slips less than 3 mm from Tripo mesh stretch without appearing: off account
        r = np.where(ok, L / np.maximum(self.L0, 1e-9), 1.0)
        ruins = np.where((r > 2.5) | (ok & (r < 0.3)))[0]
        barreiras = [bvh_eu] + [b for (_, _, _, b) in bvhs_outros] if camera is not None else []
        vis = [k for k in ruins if visivel((verts[edges[k][0]] + verts[edges[k][1]]) / 2, barreiras)]
        rel["medidas"]["estica_max"] = round(float(r.max()), 2)
        if len(vis) >= 15:                # less than that are loose chips of the Tripo mesh, do not appear
            pior = max(vis, key=lambda k: r[k])
            rel["problemas"].append(f"rasgo visível: {len(vis)} arestas (pior {r[pior]:.1f}x perto de "
                                    f"{self.dom[edges[pior][0]]})")
        if len(ruins) > len(vis):
            rel["escondidos"].append(f"rasgo escondido: {len(ruins) - len(vis)} arestas")
        # cross the other character
        for outro, vb, pb, bvh in bvhs_outros:
            fundo, fundo_esc, empurra = {}, {}, {}
            for i in range(0, len(verts), passo):
                loc, nor, _, d = bvh.find_nearest(verts[i], 0.25)
                if loc is None:
                    continue
                s = (verts[i] - loc).dot(nor)
                osso = self.dom[i]
                if s < -tol_de(osso):
                    # visible if the point of the surface of the other where it enters appears to the camera
                    if visivel(loc, [bvh]):
                        fundo.setdefault(osso, []).append(-s)
                        empurra[osso] = empurra.get(osso, Vector()) + nor * (-s)
                    else:
                        fundo_esc.setdefault(osso, []).append(-s)
            nome_outro = outro.get('ator', outro.name)
            for osso, ds in sorted(fundo.items(), key=lambda x: -max(x[1])):
                if len(ds) >= 3:
                    rel["problemas"].append(f"atravessa o {nome_outro}: {osso} "
                                            f"({len(ds) * passo} vért., até {max(ds) * 100:.1f} cm)")
                    e = empurra[osso]
                    rel["itens"].append({"tipo": "atravessa", "outro": nome_outro, "osso": osso, "n": len(ds) * passo,
                                         "fundo": max(ds), "empurra": list(e.normalized()) if e.length else [0, 0, 1]})
            esc = sum(len(ds) for ds in fundo_esc.values())
            if esc >= 3:
                rel["escondidos"].append(f"encosta escondido no {outro.get('ator', outro.name)}: {esc * passo} vért. "
                                         f"(até {max(max(ds) for ds in fundo_esc.values()) * 100:.1f} cm)")
        # cross your own body (hand and forearm against trunk, head and legs)
        corpo = set(i for i, d in enumerate(self.dom) if any(k in d for k in CORPO_PROPRIO) and "Hand" not in d)
        pc = [p for p in polys if all(v in corpo for v in p)]
        if pc:
            bvh = BVHTree.FromPolygons(verts, pc)
            fundo, empurra, osso_de = {}, {}, {}
            for i in range(0, len(verts), passo):
                d = self.dom[i]
                if not any(k in d for k in MAO_BRACO):
                    continue
                loc, nor, _, dist = bvh.find_nearest(verts[i], 0.25)
                if loc is None:
                    continue
                s = (verts[i] - loc).dot(nor)
                if s < -tol_proprio:          # arm leaning on body (fat, coat) sinks a little: normal
                    nome = d.replace("Left", "").replace("Right", "") + (".E" if "Left" in d else ".D")
                    if visivel(loc, [bvh_eu] if bvh_eu else []):
                        fundo.setdefault(nome, []).append(-s)
                        empurra[nome] = empurra.get(nome, Vector()) + nor * (-s)
                        osso_de[nome] = d
                    else:
                        rel["escondidos"].append(f"{nome} encosta no próprio corpo (escondido)")
            for osso, ds in fundo.items():
                if len(ds) >= 3:
                    rel["problemas"].append(f"entra no próprio corpo: {osso} (até {max(ds) * 100:.1f} cm)")
                    e = empurra[osso]
                    rel["itens"].append({"tipo": "proprio", "osso": osso_de[osso], "n": len(ds) * passo,
                                         "fundo": max(ds), "empurra": list(e.normalized()) if e.length else [0, 0, 1]})
            rel["escondidos"] = sorted(set(rel["escondidos"]))
        # contacts
        for c in contatos:
            alvo = c["superficie"]
            vb, pb, _ = _malha_mundo(alvo, dg)
            bvh = BVHTree.FromPolygons(vb, pb)
            p = c["ponto"]()
            loc, nor, _, d = bvh.find_nearest(p, 1.0)
            folga = (d if loc is not None else 1.0) - c.get("espessura", 0.0)
            rel["medidas"][f"contato {c['nome']}"] = round(folga * 100, 1)
            if folga * 100 > c.get("max_cm", 1.5):
                rel["problemas"].append(f"contato {c['nome']}: a palma está a {folga * 100:.1f} cm")
                rel["itens"].append({"tipo": "contato", "nome": c["nome"], "lado": c.get("lado"), "folga": folga})
        # limits
        if pose is not None:
            rel["problemas"] += [f"limite: {e}" for e in PQ.fora_do_limite(pose)]
        rel["ok"] = not rel["problemas"]
        return rel

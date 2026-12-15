"""Une feuille de figuier lyre, modèle unique (instancié par Plants.tsx) : lyre (étranglée puis large), nervure en relief, nervures latérales
en couleur, bombée et arquée vers la pointe. Repère de `Leaf` : la feuille part le long de +z (longueur 1), demi-largeur 1 en x, dessus vers +y.
Couleurs de sommets : le vert de base, les nervures claires, le bord un peu plus foncé ; la teinte finale vient du matériau."""
from deco import *
from deco import _mesh_obj, _keep, T2B
import bmesh
from mathutils import Vector

NU, NS = 12, 6


def width(u):
    t = min(1, max(0, (u - 0.28) / 0.45))
    sm = t * t * (3 - 2 * t)
    return (0.36 + 0.64 * sm) * math.sin(math.pi * min(1, u ** 0.8)) ** 0.5 if u < 0.97 else 0.0


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def hexf(h):
    return (((h >> 16) & 255) / 255, ((h >> 8) & 255) / 255, (h & 255) / 255)


GREEN, DARK, VEIN = hexf(0x4aa062), hexf(0x2f7a4a), hexf(0xb5e29a)
reset()
bm = bmesh.new()
rows = {}
for side in (1, -1):
    for i in range(NU + 1):
        u = i / NU
        w = width(u)
        for j in range(NS * 2 + 1):
            s = j / NS - 1
            x = s * w
            ridge = 0.022 * max(0, 1 - abs(s) * 4)
            y = -0.12 * abs(x) ** 1.2 - 0.14 * u * u + side * (0.045 * (1 - s * s) * math.sqrt(max(w, 0)) + (ridge if side > 0 else 0))
            rows[(side, i, j)] = bm.verts.new(T2B @ Vector((x, y, u)))
for side in (1, -1):
    for i in range(NU):
        for j in range(NS * 2):
            a, b, c, d = rows[(side, i, j)], rows[(side, i + 1, j)], rows[(side, i + 1, j + 1)], rows[(side, i, j + 1)]
            bm.faces.new((a, b, c, d) if side > 0 else (a, d, c, b))
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
obj = _mesh_obj('feuille', bm)
_keep(obj, 0x4aa062, 0, 1)
attr = obj.data.color_attributes['Col']
for p in obj.data.polygons:
    for li in p.loop_indices:
        v = obj.data.vertices[obj.data.loops[li].vertex_index].co
        x, u = v.x, v.z if False else v.y * -1  # repère Blender : y = -z three ; z = y three
        # u = z three = -y blender ; s = x / largeur
        uu = max(0, min(1, -v.y))
        w = max(width(uu), 1e-3)
        s = abs(v.x) / w
        col = mix(GREEN, DARK, max(0, s - 0.55) * 1.6)
        if s < 0.07:
            col = mix(col, VEIN, 0.95)
        attr.data[li].color = (*col, 1.0)
print(save('figleaf'))

"""Outils communs aux modèles du phare (le gummy.py partagé reste intact). Un script lance `save('objet', bake=…)` : le .glb brut va
dans public/models/lighthouse/ (ou dans le dossier de LH_OUT pour les essais) ; build.py le compresse ensuite."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bpy
import bmesh
from mathutils import Vector
import gummy
from gummy import *
from gummy import _mesh_obj, _place, _keep

PI, PI2, TAU = math.pi, math.pi / 2, math.tau
OUT = os.environ.get('LH_OUT') or os.path.join(os.path.dirname(__file__), '../../../public/models/lighthouse/')

# la palette du phare (src/scene/lighthouse/materials.ts)
NAVY, NAVY_D = 0x2b4a6f, 0x1f3552
CREAM, ROPE, ROPE_D = 0xf4efe3, 0xd6c096, 0xa89066
OAK, OAK_D, OAK_P = 0xb27c52, 0x6e4a32, 0xd2a678
LEATHER, LEATHER_D = 0xa65a38, 0x7a3e26
BRASS, BRASS_D = 0xe0b050, 0xb98c3e
IRON, IRON_L = 0x3b3b48, 0x5c5c6c
RUST, RUST_D = 0xa8683f, 0x7a4a30
RED = 0xd8404a


def save(name, **kw):
    os.makedirs(OUT, exist_ok=True)
    if 'LH_BAKE' in os.environ:  # essais rapides : LH_BAKE=0 saute la cuisson
        kw['bake'] = int(os.environ['LH_BAKE'])
    n = gummy.export(os.path.join(OUT, name + '.glb'), **kw)
    print(name, n, 'faces')
    return n


def tube(name, pts, rad, color, seg=8, kind=None, cap=True):
    """Tube rond le long d'une ligne brisée (repère three)."""
    P = [Vector(p) for p in pts]
    bm = bmesh.new()
    rings = []
    up = Vector((0, 1, 0))
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        a = t.cross(up)
        if a.length < 1e-4:
            a = t.cross(Vector((1, 0, 0)))
        a.normalize()
        b = t.cross(a).normalized()
        rr = rad[i] if isinstance(rad, (list, tuple)) else rad
        rings.append([bm.verts.new(Vector((q.x, -q.z, q.y))) for q in (p + a * (rr * math.cos(TAU * k / seg)) + b * (rr * math.sin(TAU * k / seg)) for k in range(seg))])
    for i in range(len(rings) - 1):
        for k in range(seg):
            k2 = (k + 1) % seg
            bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    if cap:
        for ring, end in ((rings[0], 0), (rings[-1], 1)):
            q = P[0] if end == 0 else P[-1]
            c = bm.verts.new(Vector((q.x, -q.z, q.y)))
            for k in range(seg):
                bm.faces.new((c, ring[(k + 1) % seg], ring[k]) if end == 0 else (c, ring[k], ring[(k + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


# ——— seconde passe (2026-12-16) : groupes, rotations dans l'ordre de three, prismes ———
from mathutils import Euler, Matrix
from gummy import T2B


def eul(rx=0.0, ry=0.0, rz=0.0):
    """Une rotation donnée dans l'ordre de three (Rx·Ry·Rz), convertie pour le `rot` de gummy (qui suit l'ordre de Blender)."""
    m = Euler((rx, 0, 0)).to_matrix() @ Euler((0, ry, 0)).to_matrix() @ Euler((0, 0, rz)).to_matrix()
    return tuple(m.to_euler('XYZ'))


class grp:
    """`with grp((x, y, z), ry=…, s=…):` place tout ce qui est créé dedans dans un repère local (comme un <group> de three).
    Les groupes s'emboîtent ; la rotation suit l'ordre de three."""
    def __init__(self, pos=(0, 0, 0), rx=0.0, ry=0.0, rz=0.0, s=1.0):
        self.pos, self.r, self.s = pos, (rx, ry, rz), s

    def __enter__(self):
        self.n = len(gummy._objs)
        return self

    def __exit__(self, *a):
        rx, ry, rz = self.r
        R = Euler((rx, 0, 0)).to_matrix() @ Euler((0, ry, 0)).to_matrix() @ Euler((0, 0, rz)).to_matrix()
        M = Matrix.Translation(T2B @ Vector(self.pos)) @ (T2B @ R @ T2B.inverted()).to_4x4() @ Matrix.Scale(self.s, 4)
        for o in gummy._objs[self.n:]:
            o.matrix_basis = M @ o.matrix_basis


def prism(name, pts, depth, pos, color, r=0.004, rot=(0, 0, 0), kind=None, seg=2):
    """Un contour plat (x, y) extrudé de `depth` selon z, centré sur `pos`, arêtes arrondies (fanions, voiles, nageoires)."""
    bm = bmesh.new()
    vs = [bm.verts.new(Vector((x, depth / 2, y))) for x, y in pts]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]:
        v.co.y -= depth
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    gummy._place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)

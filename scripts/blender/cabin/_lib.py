"""Outils communs aux modèles de la cabane (le gummy.py partagé reste intact). Un script lance `save('objet', bake=…)` : le .glb brut va
dans public/models/cabin/ (ou dans le dossier de CABIN_OUT, pour les essais) ; build.py le compresse ensuite."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bpy
import bmesh
from mathutils import Vector
import gummy
from gummy import *
from gummy import _mesh_obj, _place, _keep

PI, PI2, TAU = math.pi, math.pi / 2, math.tau
OUT = os.environ.get('CABIN_OUT') or os.path.join(os.path.dirname(__file__), '../../../public/models/cabin/')

CRAN, CRAN_L, CRAN_D = 0xc94560, 0xdb6a82, 0xa8344f
HONEY, BEAM, LOG = 0xd9a05b, 0xb9794f, 0x9a6244
CREAM, WOOL = 0xf4e4cf, 0xfffaf3
PINE, PINE_L, GOLD = 0x3f9474, 0x6db492, 0xf4c75a


def save(name, **kw):
    os.makedirs(OUT, exist_ok=True)
    if 'CABIN_BAKE' in os.environ:  # essais rapides : CABIN_BAKE=0 saute la cuisson
        kw['bake'] = int(os.environ['CABIN_BAKE'])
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
        rings.append([bm.verts.new(Vector((q.x, -q.z, q.y))) for q in (p + a * (rr * math.cos(math.tau * k / seg)) + b * (rr * math.sin(math.tau * k / seg)) for k in range(seg))])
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


def strip(name, pts, side, w, th, color, bevel=0.004, kind=None):
    """Bande souple (écharpe, ruban) : une section rectangulaire de largeur `w` (le long de `side`) et d'épaisseur `th`, balayée le long de `pts`."""
    P = [Vector(p) for p in pts]
    S = Vector(side).normalized()
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        n = S.cross(t).normalized()
        rings.append([bm.verts.new(Vector((q.x, -q.z, q.y))) for q in (p + S * (sx * w / 2) + n * (sn * th / 2) for sx, sn in ((-1, 1), (1, 1), (1, -1), (-1, -1)))])
    for i in range(len(rings) - 1):
        for k in range(4):
            k2 = (k + 1) % 4
            bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    for ring, rev in ((rings[0], False), (rings[-1], True)):
        bm.faces.new(ring[::-1] if rev else ring)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, bevel, 2, kind)


def hash(i):
    v = math.sin(i * 12.9898) * 43758.5453
    return v - math.floor(v)

"""Briques en plus pour le coin bibliothèque du café (le gummy.py partagé reste intact) : maillage libre, tube le long d'une courbe, anneau tourné."""
import math
import bpy
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bmesh
from mathutils import Vector
import gummy
from gummy import _mesh_obj, _place, _keep, reset, rbox, lathe, cyl, ell, torus, export

WALNUT, OAK, OAK_L, BRASS, CREAM = 0x6e4430, 0xb07a52, 0xc48f63, 0xd9a84a, 0xf6ead6
BURG, GREEN, NAVY, TEAL, MUSTARD, ROSE = 0x8e2f3a, 0x2c5a4c, 0x25365e, 0x37a3b5, 0xd9a441, 0xe8a0b4


def _b(p):
    """point three (x, y, z) -> Blender"""
    return Vector((p[0], -p[2], p[1]))


def raw(name, verts, faces, color, pos=(0, 0, 0), rot=(0, 0, 0), r=0.0, seg=3, kind=None):
    """Maillage libre : sommets en repère three, faces = listes d'indices (sens trigonométrique vu de l'extérieur)."""
    bm = bmesh.new()
    vs = [bm.verts.new(_b(v)) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)


def tube(name, pts, rad, color, pos=(0, 0, 0), rot=(0, 0, 0), seg=8, cap=True, kind=None):
    """Tube de section ronde qui suit la ligne brisée `pts` (repère three)."""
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
        ring = []
        for k in range(seg):
            ang = math.tau * k / seg
            ring.append(bm.verts.new(_b(p + a * (rad * math.cos(ang)) + b * (rad * math.sin(ang)))))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for k in range(seg):
            k2 = (k + 1) % seg
            bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    if cap:
        for ring, end in ((rings[0], 0), (rings[-1], 1)):
            c = bm.verts.new(_b(P[0] if end == 0 else P[-1]))
            for k in range(seg):
                bm.faces.new((c, ring[(k + 1) % seg], ring[k]) if end == 0 else (c, ring[k], ring[(k + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, 0, 1, kind)


def arc(cx, cy, r, a0, a1, n=10):
    """Points d'un arc de cercle dans un plan (deux coordonnées) : [(x, y)...]."""
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def rng(seed):
    """mulberry32, comme le seeded() du TSX."""
    a = [seed]
    M = 0xFFFFFFFF

    def imul(x, y):
        return (x * y) & M

    def f():
        a[0] = (a[0] + 0x6D2B79F5) & M
        t = a[0]
        t = imul(t ^ (t >> 15), t | 1)
        t ^= (t + imul(t ^ (t >> 7), t | 61)) & M
        return ((t ^ (t >> 14)) & M) / 4294967296
    return f


def prism(name, poly, thick, color, pos=(0, 0, 0), rot=(0, 0, 0), r=0.0, seg=1, kind=None):
    """Polygone (x, y) extrudé en z sur `thick` (sens trigonométrique, vu de +z)."""
    n = len(poly)
    verts = [(x, y, thick / 2) for x, y in poly] + [(x, y, -thick / 2) for x, y in poly]
    faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
    for i in range(n):
        j = (i + 1) % n
        faces.append([i, n + i, n + j, j])
    return raw(name, verts, faces, color, pos, rot, r, seg, kind)


def assign_kinds(rules, default=None):
    """Marque la matière de chaque objet selon le début de son nom : rules = [('planche', 'wood'), ...] ; le premier qui correspond gagne."""
    n = 0
    for o in gummy._objs:
        for pref, kind in rules:
            if o.name.startswith(pref):
                if kind == 'alt':
                    n += 1
                    gummy.set_kind(o, 'leather' if n % 2 else 'fabric')
                else:
                    gummy.set_kind(o, kind)
                break
        else:
            if default:
                gummy.set_kind(o, default)


def BK(n):
    """Taille du bake : seulement avec BAKE=1 dans l'environnement (les itérations se font sans texture)."""
    return n if os.environ.get('BAKE') else 0

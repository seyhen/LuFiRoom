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


# --- passe 2 (2026-12-16) : sortie, palette du train et petites pièces partagées ---
OUT = os.environ.get('TRAIN_OUT') or os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
MAHO, MAHO_D, MAHO_L = 0x7a3528, 0x5a2418, 0x96452f
BR, GOLD, IRON, STEEL = 0xd9a84a, 0xe2b25a, 0x2a2730, 0xc9ccd2
VEL, VEL_D, TEAL_V, NAVY_B = 0x8e2f3a, 0x6a1f2a, 0x2f6b6b, 0x2c3f6b
SHEET_W, CREAM_W, WOOL_W, LEATH, LEATH_D = 0xfbf8f2, 0xf3e6cf, 0xe8dcc6, 0x8a5a3a, 0x5e3a26
PORC, PORC_IN, RIM_B, INK = 0xf4f0e6, 0xe4dfd2, 0x2f4a8a, 0x2e2438
LEAF_G, ROSE_R, ROSE_D, MUST, LILAC = 0x4f8a5a, 0xd9536a, 0x9c2f48, 0xd9a441, 0xb9a2d8
PI2 = math.pi / 2


def save(name, bake, **kw):
    """Écrit public/models/train/<name>.glb (ou TRAIN_OUT) : texture cuite seulement avec BAKE=1."""
    opts = dict(normal=0.5, pattern=0.3, bake_ao=0.45)
    opts.update(kw)
    print(name, export(OUT + name + '.glb', bake=BK(bake), **opts))


def knob(name, x, y, z, color=0xd9a84a, r=0.02, axis='z'):
    """Un bouton de tiroir : une rosace plate et une boule."""
    rot = (PI2, 0, 0) if axis == 'z' else (0, 0, PI2)
    d = r * 0.35
    off = {'z': (0, 0, d), 'x': (d, 0, 0)}[axis]
    cyl(name + '_ros', r * 1.25, r * 0.4, (x, y, z), color, rot=rot, seg=14, kind='metal')
    ell(name, (r, r, r), (x + off[0] * 2.2, y, z + off[2] * 2.2), color, seg=12, kind='metal')


def panel(name, w, h, center, color, face='z', depth=0.02, r=0.015, frame=None):
    """Un panneau en relief (porte, tiroir) posé sur une façade : cadre mouluré et plate-bande."""
    x, y, z = center
    if face == 'z':
        rbox(name, (w, h, depth), (x, y, z + depth / 2), color, r=r, seg=3, kind='wood')
        rbox(name + '_pb', (w - 0.06, h - 0.06, depth), (x, y, z + depth / 2 + 0.008), frame or color, r=r * 1.5, seg=3, kind='wood')
    else:
        rbox(name, (depth, h, w), (x + depth / 2, y, z), color, r=r, seg=3, kind='wood')
        rbox(name + '_pb', (depth, h - 0.06, w - 0.06), (x + depth / 2 + 0.008, y, z), frame or color, r=r * 1.5, seg=3, kind='wood')

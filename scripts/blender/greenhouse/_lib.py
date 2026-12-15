"""Briques communes aux modèles de la serre : le repère de three.js, la palette de la pièce, un pot de terre cuite tourné, un tube
le long d'une courbe, des tubes d'un point à un autre. Les .glb bruts vont dans GH_OUT (par défaut public/models/greenhouse/)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import bpy
import bmesh
from mathutils import Matrix, Vector
from gummy import *
from gummy import _mesh_obj, _keep, T2B

OUT = os.environ.get('GH_OUT') or os.path.join(HERE, '../../../public/models/greenhouse')
BAKE = int(os.environ.get('BAKE', '256'))
PI = math.pi

# la palette de la serre (src/scene/greenhouse/materials.ts)
IRON, IRON_D = 0x2f5d4a, 0x1f3d32
BRASS = 0xd9a84a
WOOD, WOOD_D, WOOD_L = 0xc4985f, 0x8a6240, 0xd2aa72
TERRA, TERRA_D = 0xee9d86, 0xd9836c
SOIL = 0x4e3a2c
STEEL, ZINC = 0xb8bec8, 0xa9b3bb
HONEY, HONEY_D = 0xd9a95c, 0xb98840
CREAM, RUST, PLAID = 0xe9dfc6, 0xc8553d, 0x3f7a5e
LEMON = 0xf2d24a
LEAF, LEAF_L = 0x4f9a5e, 0x8dc26e


def eul(rx=0.0, ry=0.0, rz=0.0):
    """Rotation de three.js (Euler XYZ : Rx·Ry·Rz) sous forme de matrice 3x3 dans le repère three."""
    return Matrix.Rotation(rx, 3, 'X') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rz, 3, 'Z')


def place(o, pos, R3=None):
    o.location = T2B @ Vector(pos)
    if R3 is not None:
        o.rotation_euler = (T2B @ R3 @ T2B.inverted()).to_euler('XYZ')
    return o


def rot_to(d):
    y = Vector(d).normalized()
    up = Vector((0, 0, 1))
    if abs(y.dot(up)) > 0.99:
        up = Vector((1, 0, 0))
    x = y.cross(up).normalized()
    z = x.cross(y)
    return Matrix(((x.x, y.x, z.x), (x.y, y.y, z.y), (x.z, y.z, z.z)))


def link(name, a, b, r, color, r1=None, seg=10, bevel=0.0, kind=None):
    """Tube de `a` à `b` (repère three) ; `r` au bout a, `r1` au bout b."""
    a, b = Vector(a), Vector(b)
    h = (b - a).length
    o = cyl(name, r, h, (0, 0, 0), color, seg=seg, bevel=bevel, r_top=r if r1 is None else r1, kind=kind)
    return place(o, (a + b) / 2, rot_to(b - a))


def tube(name, pts, r, color, seg=8, closed=False, r_end=None, caps=True, steps=6, kind=None):
    """Tube de rayon `r` (puis `r_end` au bout) le long de points (repère three), en courbe douce (Catmull-Rom)."""
    P = [Vector(p) for p in pts]
    dense = []
    n = len(P)
    for i in (range(n) if closed else range(n - 1)):
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[0]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        for s in range(steps):
            t = s / steps
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not closed:
        dense.append(P[-1])
    m = len(dense)
    bm = bmesh.new()
    rings = []
    up = Vector((0, 1, 0))
    for i, c in enumerate(dense):
        tg = (dense[(i + 1) % m] - dense[(i - 1) % m]) if closed else (dense[min(i + 1, m - 1)] - dense[max(i - 1, 0)])
        tg.normalize()
        ref = up if abs(tg.dot(up)) < 0.95 else Vector((1, 0, 0))
        nx = tg.cross(ref).normalized()
        ny = tg.cross(nx).normalized()
        rr = r if r_end is None else r + (r_end - r) * i / max(1, m - 1)
        rings.append([bm.verts.new(T2B @ (c + (nx * math.cos(math.tau * j / seg) + ny * math.sin(math.tau * j / seg)) * rr)) for j in range(seg)])
    for i in range(m if closed else m - 1):
        a, b = rings[i], rings[(i + 1) % m]
        for j in range(seg):
            bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if not closed and caps:
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _keep(_mesh_obj(name, bm), color, 0, 1, kind)


def arc_pts(c, rx, rz, a0, a1, n, y=None):
    """Points d'un arc d'ellipse horizontal autour de c = (x, y, z)."""
    return [(c[0] + rx * math.cos(a0 + (a1 - a0) * i / n), c[1] if y is None else y, c[2] + rz * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


POT = [(0.001, 0), (0.68, 0), (0.73, 0.03), (0.78, 0.18), (0.87, 0.5), (0.94, 0.8), (0.955, 0.855), (1.08, 0.87), (1.13, 0.915), (1.12, 0.97), (1.07, 1.0), (1.0, 0.99), (0.95, 0.97), (0.92, 0.9)]


def pot(x, y, z, r, h, color=TERRA, soil=True, seg=24, kind=None):
    """Un pot de terre cuite tourné (même profil que `potGeo` du TSX : pied, ventre, gros bourrelet) ; pied en (x, y, z). La terre est
    un monticule qui arrive à 0,89 h (les tiges des plantes en TSX y plantent leur pied)."""
    o = lathe('pot', [(a * r, b * h) for a, b in POT], (x, y, z), color, seg=seg, bevel=0.0, kind=kind)
    if soil:
        ell('terre', (r * 0.9, h * 0.1, r * 0.9), (x, y + h * 0.88, z), SOIL, seg=14)
    return o


def saucer(x, y, z, r, color=TERRA_D):
    """Une soucoupe à bord roulé pour un pot de rayon `r`."""
    return lathe('soucoupe', [(0.001, 0), (r * 0.75, 0), (r * 0.9, 0.01), (r * 1.2, 0.03), (r * 1.22, 0.04), (r * 1.18, 0.044), (r * 1.1, 0.034), (r * 0.9, 0.018), (0.001, 0.016)], (x, y, z), color, seg=24)

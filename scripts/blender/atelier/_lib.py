"""Aides communes des objets de la rue du café (lampadaires, vélo, bancs, bacs…) : tubes d'un point à un autre, rotations à la façon de three.js.

Le module `gummy` ne fait pas tourner plusieurs axes à la manière de three (ordre XYZ de three = Rx·Ry·Rz) : ici `place` le fait.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
from mathutils import Matrix, Vector

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/atelier')


def eul(rx=0.0, ry=0.0, rz=0.0):
    """Rotation de three.js (Euler XYZ : Rx·Ry·Rz) sous forme de matrice 3x3 dans le repère three."""
    return Matrix.Rotation(rx, 3, 'X') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rz, 3, 'Z')


def place(o, pos, R3=None):
    o.location = T2B @ Vector(pos)
    if R3 is not None:
        o.rotation_euler = (T2B @ R3 @ T2B.inverted()).to_euler('XYZ')
    return o


def rot_to(d):
    """Rotation qui met l'axe y le long de `d`."""
    y = Vector(d).normalized()
    up = Vector((0, 0, 1))
    if abs(y.dot(up)) > 0.99:
        up = Vector((1, 0, 0))
    x = y.cross(up).normalized()
    z = x.cross(y)
    return Matrix(((x.x, y.x, z.x), (x.y, y.y, z.y), (x.z, y.z, z.z)))


def link(name, a, b, r, color, r1=None, seg=10, bevel=0.0):
    """Tube de `a` à `b` ; `r` au bout a, `r1` au bout b (cône si différent)."""
    a, b = Vector(a), Vector(b)
    h = (b - a).length
    o = cyl(name, r, h, (0, 0, 0), color, seg=seg, bevel=bevel, r_top=r if r1 is None else r1)
    return place(o, (a + b) / 2, rot_to(b - a))


def ball(name, r, pos, color, seg=14, sy=1.0):
    return ell(name, (r, r * sy, r), pos, color, seg=seg)


def band(name, R, r, y, color, pos=(0, 0, 0), seg=32, minor=8):
    """Anneau horizontal (tore d'axe y) à la hauteur y."""
    return torus(name, R, r, (pos[0], y, pos[2]), color, seg=seg, minor=minor)


def at(o, pos, R3=None):
    return place(o, pos, R3)


def arc_pts(cx, cy, R, a0, a1, n):
    return [(cx + R * math.cos(a0 + (a1 - a0) * i / n), cy + R * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


# ---- balayages le long d'une courbe (volutes, anses, fils) : un tube de section ronde qui suit un Catmull-Rom à travers `pts`
import bmesh
from gummy import _mesh_obj, _keep


def curve(pts, sub=6):
    pts = [Vector(p) for p in pts]
    P = [pts[0] * 2 - pts[1]] + pts + [pts[-1] * 2 - pts[-2]]
    out = []
    for i in range(1, len(pts)):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(sub):
            t = k / sub
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1])
    return out


def sweep(name, pts, r, color, r1=None, seg=8, sub=6, kind=None, round_end=True):
    """Tube de rayon r (r1 au bout) le long de la courbe qui passe par `pts` (repère three)."""
    path = curve(pts, sub)
    r1 = r if r1 is None else r1
    bm = bmesh.new()
    t0 = (path[1] - path[0]).normalized()
    ref = Vector((0, 0, 1)) if abs(t0.z) < 0.9 else Vector((1, 0, 0))
    nrm = t0.cross(ref).normalized()
    rings = []
    n = len(path)
    for i, p in enumerate(path):
        tan = (path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized()
        nrm = (nrm - tan * nrm.dot(tan)).normalized()
        bi = tan.cross(nrm)
        rad = r + (r1 - r) * i / (n - 1)
        rings.append([bm.verts.new(T2B @ (p + (nrm * math.cos(a) + bi * math.sin(a)) * rad)) for a in [j / seg * math.tau for j in range(seg)]])
    for i in range(n - 1):
        for j in range(seg):
            bm.faces.new((rings[i][j], rings[i][(j + 1) % seg], rings[i + 1][(j + 1) % seg], rings[i + 1][j]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


def spiral(plane_u, plane_v, c, R0, R1, a0, turns, n=7):
    """Points d'une spirale dans le plan (u, v) centré en c : le rayon va de R0 à R1 en `turns` tours depuis l'angle a0."""
    u, v, c = Vector(plane_u), Vector(plane_v), Vector(c)
    return [tuple(c + u * (R0 + (R1 - R0) * k / (n - 1)) * math.cos(a0 + turns * math.tau * k / (n - 1)) + v * (R0 + (R1 - R0) * k / (n - 1)) * math.sin(a0 + turns * math.tau * k / (n - 1))) for k in range(n)]


def slat_box(name, size, pos, color, r=0.02, seg=3, kind='wood', rot=(0, 0, 0)):
    return rbox(name, size, pos, color, r=r, seg=seg, kind=kind, rot=rot)


# ---- atelier : sortie et palette (valeurs de src/scene/atelier/materials.ts) -----------------------------------------------------
OAK, OAK_D, OAK_L = 0xc89a68, 0x8a5e3a, 0xdcb584
WHITE, CREAM, PAPER = 0xf6f2ea, 0xf6ead6, 0xe9dcc0
SAGE, OCHRE, OCHRE_D, TERRA, PRUSS, BLUSH = 0x9db59a, 0xd9a441, 0xb8842e, 0xc7703e, 0x2c4a6e, 0xf0c4bc
STEEL, BRASS, INK = 0x26262c, 0xd9a84a, 0x2a2a30


def save(name, bake=None, **kw):
    """Écrit public/models/atelier/<name>.glb ; BAKE=0 dans l'environnement coupe la cuisson (essais de forme)."""
    b = int(os.environ.get('BAKE', bake if bake is not None else 256))
    if b:
        kw.setdefault('normal', 0.5)
        kw.setdefault('pattern', 0.35)
    n = export(os.path.join(OUT, name + '.glb'), bake=b, **kw)
    print(name, n, 'faces')
    return n


def post(name, a, b, w, d, color, r=0.02, seg=3, kind='wood'):
    """Montant à section rectangulaire arrondie de `a` à `b` (largeur w selon x, épaisseur d)."""
    a, b = Vector(a), Vector(b)
    o = rbox(name, (w, (b - a).length, d), (0, 0, 0), color, r=r, seg=seg, kind=kind)
    return place(o, (a + b) / 2, rot_to(b - a))


def put(o, pos, rx=0.0, ry=0.0, rz=0.0):
    """Pose un objet déjà créé (rotation à la façon de three.js)."""
    return place(o, pos, eul(rx, ry, rz))


def raw(name, verts, faces, color, pos=(0, 0, 0), r=0.0, seg=3, kind=None, R3=None):
    """Maillage libre : sommets en repère three, faces = listes d'indices ; posé en `pos` avec la rotation R3 (matrice three)."""
    bm = bmesh.new()
    vs = [bm.verts.new(T2B @ Vector(v)) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    place(obj, pos, R3)
    return _keep(obj, color, r, seg, kind)


def prism(name, poly, thick, color, pos=(0, 0, 0), R3=None, r=0.0, seg=1, kind=None):
    """Polygone (x, y) extrudé en z sur `thick` (sens trigonométrique, vu de +z)."""
    n = len(poly)
    verts = [(x, y, thick / 2) for x, y in poly] + [(x, y, -thick / 2) for x, y in poly]
    faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
    for i in range(n):
        j = (i + 1) % n
        faces.append([i, n + i, n + j, j])
    return raw(name, verts, faces, color, pos, r, seg, kind, R3)


def hollow(name, pts, pos, color, seg=22, kind=None, rot=(0, 0, 0)):
    """Récipient ouvert tourné : `pts` = [(rayon, hauteur)…] dans l'ordre extérieur du bas vers le bord, puis intérieur du bord vers le fond."""
    return lathe(name, [(0.0001, pts[0][1])] + pts, pos, color, rot=rot, seg=seg, kind=kind)

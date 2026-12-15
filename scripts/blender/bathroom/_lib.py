"""Aides communes des objets de la rue du café (lampadaires, vélo, bancs, bacs…) : tubes d'un point à un autre, rotations à la façon de three.js.

Le module `gummy` ne fait pas tourner plusieurs axes à la manière de three (ordre XYZ de three = Rx·Ry·Rz) : ici `place` le fait.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
from mathutils import Matrix, Vector

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/bathroom')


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


# ---- la salle de bain : stades, lofts et tubes fermés (la baignoire) ----
def stadium(ax, az, m=12, c=4):
    """Points d'un stade (rectangle aux bouts ronds) de demi-longueur ax et demi-largeur az, dans le plan (x, z)."""
    s = max(0.0, ax - az)
    pts = []
    for k in range(m + 1):
        a = -math.pi / 2 + math.pi * k / m
        pts.append((s + az * math.cos(a), az * math.sin(a)))
    for j in range(1, c):
        pts.append((s - 2 * s * j / c, az))
    for k in range(m + 1):
        a = math.pi / 2 + math.pi * k / m
        pts.append((-s + az * math.cos(a), az * math.sin(a)))
    for j in range(1, c):
        pts.append((-s + 2 * s * j / c, -az))
    return pts


def loft(name, rings, color, cap=False, flip=False, kind=None):
    """Surface par anneaux : rings = [(y, [(x, z), ...]), ...] de même longueur ; cap ferme le premier anneau par un éventail."""
    bm = bmesh.new()
    V = [[bm.verts.new(T2B @ Vector((x, y, z))) for (x, z) in pts] for (y, pts) in rings]
    n = len(V[0])
    for r in range(len(V) - 1):
        for i in range(n):
            a, b, c2, d = V[r][i], V[r][(i + 1) % n], V[r + 1][(i + 1) % n], V[r + 1][i]
            bm.faces.new((a, d, c2, b) if flip else (a, b, c2, d))
    if cap:
        y0 = rings[0][0]
        ctr = bm.verts.new(T2B @ Vector((0, y0, 0)))
        for i in range(n):
            bm.faces.new((ctr, V[0][(i + 1) % n], V[0][i]) if flip else (ctr, V[0][i], V[0][(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if flip:
        for f in bm.faces:
            f.normal_flip()
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


def loop_tube(name, pts, y, r, color, seg=10, kind=None):
    """Tube de rayon r qui suit une boucle fermée horizontale `pts` (x, z) à la hauteur y."""
    bm = bmesh.new()
    n = len(pts)
    rings = []
    for i, (x, z) in enumerate(pts):
        px, pz = pts[i - 1]
        nx, nz = pts[(i + 1) % n]
        t = Vector((nx - px, 0, nz - pz)).normalized()
        out = Vector((t.z, 0, -t.x))  # vers l'extérieur du stade (sens horaire en x,z)
        up = Vector((0, 1, 0))
        ring = []
        for j in range(seg):
            a = j / seg * math.tau
            p = Vector((x, y, z)) + (out * math.cos(a) + up * math.sin(a)) * r
            ring.append(bm.verts.new(T2B @ p))
        rings.append(ring)
    for i in range(n):
        for j in range(seg):
            bm.faces.new((rings[i][j], rings[i][(j + 1) % seg], rings[(i + 1) % n][(j + 1) % seg], rings[(i + 1) % n][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


def carve(obj, cutter):
    """Creuse `obj` avec le volume `cutter` (une brique gummy : on la retire de l'export)."""
    import gummy
    if cutter in gummy._objs:
        gummy._objs.remove(cutter)
    m = obj.modifiers.new('cut', 'BOOLEAN')
    m.operation = 'DIFFERENCE'
    m.object = cutter
    m.solver = 'EXACT'
    cutter.hide_render = True
    return obj


def ellipse_ring(name, cx, cy, cz, ry, rz, r, color, plane='yz', n=28, seg=8, kind=None):
    """Anneau de section ronde (rayon r) en forme d'ellipse dans le plan yz (ou xy)."""
    pts = []
    for i in range(n + 3):
        a = i / n * math.tau
        pts.append((cx, cy + ry * math.cos(a), cz + rz * math.sin(a)) if plane == 'yz' else (cx + ry * math.cos(a), cy + rz * math.sin(a), cz))
    return sweep(name, pts, r, color, seg=seg, sub=2, kind=kind)


def lathe_p(name, prof, pos, color, seg=28, kind=None, rot=(0, 0, 0)):
    """Pièce tournée : prof = [(rayon, hauteur), ...] ; rayon 0.001 ferme le bout."""
    return lathe(name, [(max(r, 0.0001), y) for r, y in prof], pos, color, rot=rot, seg=seg, kind=kind)


def rolled(name, pos, r, length, color, color2=None, rot=(0, 0, 0)):
    """Serviette roulée d'axe z : un boudin et une spirale de couleur sur chaque bout."""
    cyl(name, r, length, pos, color, rot=(math.pi / 2,) + (0, 0) if rot == (0, 0, 0) else rot, seg=16, bevel=0.012, kind='fabric')

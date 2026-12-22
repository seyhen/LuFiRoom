"""Aides communes des objets de l igloo (tubes, balayages, rotations à la façon de three.js)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
from mathutils import Matrix, Vector

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/igloo')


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


# ---- les couleurs de l'igloo (src/scene/igloo/materials.ts)
CRATE, CRATE_D, WOOD, LEATHER_D, RUST, ORANGE, ROPE, BRASS = 0xc89a62, 0x9a6e44, 0x8a5a3a, 0x6e4228, 0xc4552e, 0xf07a2a, 0xd8b878, 0xc9a24a
STEEL, STEEL_D, STEEL_IN, SNOW, PAPER, CANVAS = 0x9aa6b0, 0x3e464e, 0x56606a, 0xf2f7fc, 0xf6efe0, 0x6f7a52


def slat_crate(w, d, top, brass=True):
    """La caisse à claire-voie (voir `SlatCrate`, Soft.tsx) : âme, quatre montants, lattes, cadre de couvercle, planches, clous."""
    n = max(2, round((top - 0.05) / 0.13))
    sh = (top - 0.06 - (n - 1) * 0.014) / n
    rbox('ame', (w - 0.06, top - 0.06, d - 0.06), (0, (top - 0.06) / 2 + 0.005, 0), CRATE_D, r=0.01, seg=3, kind='wood')
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('montant', (0.05, top - 0.03, 0.05), (sx * (w / 2 - 0.03), (top - 0.03) / 2, sz * (d / 2 - 0.03)), CRATE_D, r=0.012, seg=3, kind='wood')
    for i in range(n):
        y = 0.012 + sh / 2 + i * (sh + 0.014)
        for s in (-1, 1):
            rbox('latte', (w - 0.1, sh, 0.024), (0, y, s * (d / 2 - 0.026)), CRATE, r=0.008, seg=3, kind='wood')
            rbox('latte', (0.024, sh, d - 0.1), (s * (w / 2 - 0.026), y, 0), CRATE, r=0.008, seg=3, kind='wood')
    rbox('cadre', (w + 0.02, 0.03, d + 0.02), (0, top - 0.015, 0), CRATE_D, r=0.012, seg=3, kind='wood')
    for k in (-1, 0, 1):
        rbox('planche', (w / 3 - 0.012, 0.012, d + 0.01), (k * (w / 3), top - 0.004, 0), CRATE, r=0.004, seg=2, kind='wood')
    if brass:
        for sx in (-1, 1):
            for sz in (-1, 1):
                ell('clou', (0.008, 0.005, 0.008), (sx * (w / 2 - 0.03), top + 0.004, sz * (d / 2 - 0.025)), BRASS, seg=8)


# ---- seconde passe (2026-12-15) : boudins à rayon variable (sac de couchage, couverture, corps d'animaux) et peinture par sommet
def repaint(obj, fn):
    """Repeint chaque coin du maillage : `fn(p, c)` reçoit la position du sommet (repère three, avant placement) et la couleur hex
    actuelle de la pièce, et rend une couleur hex (ou None pour garder)."""
    me = obj.data
    attr = me.color_attributes['Col']
    inv = T2B.inverted()
    base = obj.get('gummy_color', 0xffffff)
    for li, loop in enumerate(me.loops):
        p = inv @ me.vertices[loop.vertex_index].co
        c = fn(p, base)
        if c is not None:
            attr.data[li].color = (((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255, 1.0)
    return obj


def mix(a, b, t):
    """Mélange de deux couleurs hex (t de 0 à 1)."""
    t = max(0.0, min(1.0, t))
    out = 0
    for sh in (16, 8, 0):
        ca, cb = (a >> sh) & 255, (b >> sh) & 255
        out |= int(round(ca + (cb - ca) * t)) << sh
    return out


def puff(name, pts, rfn, color, up=1.0, down=1.0, n=48, radial=20, phi0=None, phi1=None, thick=0.0, kind=None, sub=8):
    """Un boudin qui suit la courbe passant par `pts` (repère three), de rayon `rfn(u)` (u de 0 à 1) ; section en ellipse aplatie
    (`up` au-dessus, `down` en dessous). `phi0`/`phi1` ouvrent la section (une couverture jetée), `thick` lui donne une épaisseur.
    Fermé, ses deux bouts sont bouchés."""
    path = curve(pts, sub)
    # rééchantillonne à pas régulier
    L = [0.0]
    for a, b in zip(path, path[1:]):
        L.append(L[-1] + (b - a).length)
    tot = L[-1]
    P = []
    j = 0
    for i in range(n + 1):
        s = tot * i / n
        while j < len(L) - 2 and L[j + 1] < s:
            j += 1
        t = (s - L[j]) / max(1e-9, L[j + 1] - L[j])
        P.append(path[j].lerp(path[j + 1], t))
    closed = phi0 is None
    if closed:
        phi0, phi1 = -math.pi / 2, 1.5 * math.pi
    bm = bmesh.new()
    Y = Vector((0, 1, 0))
    rings = []
    for i, p in enumerate(P):
        u = i / n
        T = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized()
        N = (Y - T * Y.dot(T)).normalized()
        B = T.cross(N).normalized()
        r = rfn(u)
        ring = []
        cnt = radial if closed else radial + 1
        for k in range(cnt):
            f = phi0 + (phi1 - phi0) * k / radial
            c, s = math.cos(f), math.sin(f)
            kk = up if s > 0 else down
            ring.append(bm.verts.new(T2B @ (p + B * (r * c) + N * (r * s * kk))))
        rings.append(ring)
    cnt = len(rings[0])
    for i in range(n):
        for k in range(cnt if closed else cnt - 1):
            k2 = (k + 1) % cnt
            bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
    if closed:
        for ring, rev in ((rings[0], True), (rings[-1], False)):
            c = bm.verts.new(sum((v.co for v in ring), Vector()) / len(ring))
            for k in range(cnt):
                a, b = ring[k], ring[(k + 1) % cnt]
                bm.faces.new((c, b, a) if rev else (c, a, b))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    if thick:
        m = obj.modifiers.new('solid', 'SOLIDIFY')
        m.thickness = thick
        m.offset = 0
    return _keep(obj, color, 0, 1, kind)

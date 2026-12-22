"""Aides communes des objets de la rue du café (lampadaires, vélo, bancs, bacs…) : tubes d'un point à un autre, rotations à la façon de three.js.

Le module `gummy` ne fait pas tourner plusieurs axes à la manière de three (ordre XYZ de three = Rx·Ry·Rz) : ici `place` le fait.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
from mathutils import Matrix, Vector

# ATELIER_OUT : un autre dossier de sortie, pour regarder un modèle brut (preview.py) sans toucher à public/
OUT = os.environ.get('ATELIER_OUT') or os.path.join(os.path.dirname(__file__), '../../../public/models/atelier')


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


# ---- seconde passe : modèles en couleurs de sommets (sans texture), qui partagent un seul matériau, donc un seul tracé -----------
import random
import bpy
PI = math.pi
LEAF, LEAF_D, LEAF_L, SOIL = 0x5fa46c, 0x3f8058, 0x86c08a, 0x5a4030
ZINC, ZINC_L, TRIM, PLASTER, IRON = 0x8f9aa8, 0xaab4c0, 0xf4ede0, 0xf2dcb8, 0x2a2b32


def savev(name, ao=0.42, ao_dist=0.16, vary=0.05, edge=0.12, maxlen=0, cap=9000, blend=None, **kw):
    """Écrit le modèle en couleurs de sommets, l'ombre ambiante et les arêtes claires cuites dans les sommets."""
    n = export(os.path.join(OUT, name + '.glb'), polish=True, ao=ao, ao_rays=16, ao_dist=ao_dist, vary=vary, edge=edge, maxlen=maxlen, cap=cap, blend=blend, **kw)
    print(name, n, 'faces')
    return n


def recolor(o, fn):
    """Repeint un objet face par face : `fn(x, y, z, i)` rend un hex ; (x, y, z) = centre de la face dans le repère three de l'objet."""
    from gummy import _rgb
    me = o.data
    col = me.color_attributes['Col']
    for p in me.polygons:
        c = p.center
        rgb = _rgb(fn(c.x, c.z, -c.y, p.index))
        for l in p.loop_indices:
            col.data[l].color = rgb
    return o


def warp(o, fn):
    """Déplace les sommets : `fn(x, y, z)` rend (x, y, z), repère three de l'objet."""
    for v in o.data.vertices:
        x, y, z = fn(v.co.x, v.co.z, -v.co.y)
        v.co = (x, -z, y)
    return o


def leaf(base, d, up, L, W, color, bend=0.25, heart=True, n=10):
    """Une feuille charnue : contour arrondi (en cœur), bombée, la pointe qui retombe. 2 n triangles."""
    d = Vector(d).normalized()
    side = d.cross(Vector(up))
    if side.length < 1e-3:
        side = d.cross(Vector((1, 0, 0)))
    side.normalize()
    nrm = side.cross(d)
    pts = []
    for i in range(n):
        a = i / n * math.tau
        t = 0.5 - 0.5 * math.cos(a)
        w = math.sin(a) * (1.25 - 0.75 * t if heart else 1.0)
        pts.append(Vector(base) + d * (L * t) + side * (W * 0.5 * w) - nrm * (bend * L * t * t))
    c = Vector(base) + d * (L * 0.42) - nrm * (bend * L * 0.18)
    verts = [tuple(p) for p in pts] + [tuple(c + nrm * W * 0.13), tuple(c - nrm * W * 0.05)]
    faces = [[i, (i + 1) % n, n] for i in range(n)] + [[(i + 1) % n, i, n + 1] for i in range(n)]
    return raw('feuille', verts, faces, color)


def vine(pts, L, rnd, cols=(LEAF, LEAF_D, LEAF_L), r=0.006, step=0.055, W=None):
    """Une liane : tige fine qui suit `pts`, feuilles en cœur alternées, plus petites au bout."""
    sweep('tige', pts, r, LEAF_D, r1=r * 0.5, seg=5, sub=4)
    path = curve(pts, 10)
    acc, side = 0.0, 1
    tot = sum((b - a).length for a, b in zip(path, path[1:]))
    run = 0.0
    for a, b in zip(path, path[1:]):
        s = (b - a).length
        acc += s
        run += s
        if acc < step:
            continue
        acc, side = 0.0, -side
        t = (b - a).normalized()
        out = Vector((rnd.uniform(-1, 1) + side * 0.8, rnd.uniform(-0.1, 0.5), abs(rnd.uniform(0.2, 1.0))))
        k = 1.0 - 0.45 * run / tot
        leaf(b, out + t * 0.4, (0.3, 1, 0.4), L * k * rnd.uniform(0.85, 1.15), (W or L * 0.85) * k, rnd.choice(cols), bend=0.35)


def potv(x, y, z, r, h, color, soil=True, seg=20):
    """Pot tourné à gros bourrelet ; la terre à 0,88 h."""
    lathe('pot', [(0.001, 0), (r * 0.7, 0), (r * 0.78, h * 0.15), (r * 0.92, h * 0.78), (r * 1.08, h * 0.8), (r * 1.12, h * 0.92), (r * 1.06, h), (r * 0.94, h * 0.97), (r * 0.9, h * 0.86), (0.001, h * 0.86)], (x, y, z), color, seg=seg)
    if soil:
        ell('terre', (r * 0.9, h * 0.07, r * 0.9), (x, y + h * 0.86, z), SOIL, seg=12)


def mug(x, y, z, color, a=0.0, r=0.042, h=0.08, tea=0x9a5a2a, seg=18):
    """Une tasse ouverte à lèvre ronde, son thé, son anse dans la direction `a` (angle autour de y, 0 = +x)."""
    hollow('tasse', [(r * 0.72, 0), (r * 0.9, h * 0.12), (r, h * 0.55), (r, h * 0.94), (r * 0.96, h), (r * 0.88, h * 0.96), (r * 0.86, h * 0.2), (0.0001, h * 0.14)], (x, y, z), color, seg=seg)
    cyl('the', r * 0.87, 0.006, (x, y + h * 0.78, z), tea, seg=seg)
    put(torus('anse', h * 0.28, r * 0.17, (0, 0, 0), color, seg=14, minor=6), (x + math.cos(a) * r * 1.12, y + h * 0.5, z - math.sin(a) * r * 1.12), PI / 2, 0, -a)


def book(x, y, z, w, h, d, color, ry=0.0, page=PAPER):
    """Un livre à plat : couverture, tranche de papier en retrait, dos rond (côté -x) ; y = dessous."""
    R = eul(0, ry, 0)
    def P(dx, dy, dz):
        v = R @ Vector((dx, dy, dz))
        return (x + v.x, y + v.y, z + v.z)
    put(rbox('pages', (w * 0.94, h * 0.72, d * 0.94), (0, 0, 0), page, r=0.004, seg=1, kind='fabric'), P(-0.004, h / 2, 0), 0, ry)
    for s in (0, 1):
        put(rbox('plat', (w, h * 0.17, d), (0, 0, 0), color, r=h * 0.06, seg=2, kind='leather'), P(0, h * (0.09 + 0.82 * s), 0), 0, ry)
    put(rbox('dos', (h * 0.4, h, d), (0, 0, 0), color, r=h * 0.18, seg=3, kind='leather'), P(-w / 2 + h * 0.1, h / 2, 0), 0, ry)


def pencils(x, y, z, r, h, rnd, n=6, L=0.2, cols=(OCHRE, PRUSS, TERRA, SAGE, BLUSH), brush=False):
    """Des crayons (ou des pinceaux à virole de laiton et touffe ronde) plantés dans un pot ouvert de rayon r et de hauteur h."""
    for i in range(n):
        a = i / n * math.tau + rnd.uniform(-0.3, 0.3)
        b = Vector((x + math.cos(a) * r * 0.35, y + h * 0.25, z + math.sin(a) * r * 0.35))
        t = Vector((x + math.cos(a) * r * 1.15, y + h * 0.25 + L * rnd.uniform(0.85, 1.12), z + math.sin(a) * r * 1.15))
        c = cols[i % len(cols)]
        link('crayon', b, t, 0.0065, c if not brush else (OAK if i % 2 else OAK_D), seg=6)
        u = (t - b).normalized()
        if brush:
            link('virole', t - u * 0.004, t + u * 0.024, 0.008, BRASS, seg=6)
            place(ell('touffe', (0.012, 0.024, 0.012), (0, 0, 0), c, seg=8), t + u * 0.04, rot_to(u))
        else:
            link('mine', t, t + u * 0.016, 0.0065, 0xf0d9b0, r1=0.002, seg=6)


def cup_open(x, y, z, r, h, color, seg=18, inner=None, kind=None):
    """Un bocal ou un pot à pinceaux ouvert, à lèvre ronde."""
    hollow('pot_ouvert', [(r * 0.86, 0), (r * 0.98, h * 0.08), (r, h * 0.5), (r * 0.97, h * 0.93), (r, h), (r * 0.88, h * 0.98), (r * 0.86, h * 0.2), (0.0001, h * 0.15)], (x, y, z), color, seg=seg, kind=kind)
    cyl('fond', r * 0.84, 0.006, (x, y + h * 0.5, z), inner or 0x6a5a50, seg=12)


def cloth(w, h, color, pos, ry=0.0, amp=0.018, waves=2.5, nx=14, ny=7, th=0.014, taper=0.0):
    """Un tissu pendu par le haut (y = 0 en haut), ondulé, épais ; face +z."""
    vs, fs = [], []
    for s in (1, -1):
        for j in range(ny + 1):
            v = j / ny
            for i in range(nx + 1):
                u = i / nx - 0.5
                z = amp * (0.25 + v) * math.sin(u * waves * math.tau + v * 0.7) + s * th / 2
                vs.append((u * w * (1 - taper * v) , -h * v - 0.012 * math.cos(u * 9) * v, z))
    N = (nx + 1) * (ny + 1)
    f = lambda i, j, s: s * N + j * (nx + 1) + i
    for j in range(ny):
        for i in range(nx):
            fs.append([f(i, j + 1, 0), f(i + 1, j + 1, 0), f(i + 1, j, 0), f(i, j, 0)])
            fs.append([f(i, j, 1), f(i + 1, j, 1), f(i + 1, j + 1, 1), f(i, j + 1, 1)])
    for i in range(nx):
        for j in (0, ny):
            q = [f(i, j, 0), f(i + 1, j, 0), f(i + 1, j, 1), f(i, j, 1)]
            fs.append(q)
    for j in range(ny):
        for i in (0, nx):
            fs.append([f(i, j, 0), f(i, j + 1, 0), f(i, j + 1, 1), f(i, j, 1)])
    return raw('tissu', vs, fs, color, pos, R3=eul(0, ry, 0), kind='fabric')

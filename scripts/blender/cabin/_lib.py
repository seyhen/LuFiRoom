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
    print(name, n, 'faces', sum(len(p.vertices) - 2 for p in bpy.context.active_object.data.polygons), 'triangles')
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


# ---- Seconde passe (2026-12-22) : repères emboîtés, rotations de three, rameaux, finition des couleurs de sommets.
from contextlib import contextmanager
from mathutils import Matrix
from gummy import T2B

_T4 = T2B.to_4x4()


def eul(rx=0.0, ry=0.0, rz=0.0):
    """Rotation de three.js (Euler XYZ : Rx·Ry·Rz), dans le repère three."""
    return Matrix.Rotation(rx, 3, 'X') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rz, 3, 'Z')


def along(d, up=(0, 0, 1)):
    """Rotation qui couche l'axe y le long de `d` (l'axe z reste du côté de `up`)."""
    y = Vector(d).normalized()
    u = Vector(up)
    if abs(y.dot(u.normalized())) > 0.98:
        u = Vector((1, 0, 0))
    x = y.cross(u).normalized()
    z = x.cross(y)
    return Matrix(((x.x, y.x, z.x), (x.y, y.y, z.y), (x.z, y.z, z.z)))


def turn(o, R3):
    """Oriente un objet déjà posé (matrice 3x3 du repère three)."""
    o.rotation_euler = (T2B @ R3 @ T2B.inverted()).to_euler('XYZ')
    return o


@contextmanager
def at(pos=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """Tout ce qui est créé dans le bloc est posé dans ce repère (comme un <group position rotation scale>)."""
    n = len(gummy._objs)
    yield
    R = rot if isinstance(rot, Matrix) else eul(*rot)
    F = _T4 @ (Matrix.Translation(Vector(pos)) @ R.to_4x4() @ Matrix.Scale(s, 4)) @ _T4.inverted()
    for o in gummy._objs[n:]:
        o.matrix_basis = F @ o.matrix_basis
        if s != 1.0:
            for m in o.modifiers:  # le congé suit l'échelle à l'application : rien à faire, il est en unités locales
                pass


def link(name, a, b, r, color, r1=None, seg=8, kind=None, ends=True):
    """Un bâton arrondi de `a` à `b`."""
    a, b = Vector(a), Vector(b)
    r1 = r if r1 is None else r1
    h = (b - a).length
    prof = [(0.0001, 0), (r * 0.7, 0), (r, r * 0.35), (r1, h - r1 * 0.35), (r1 * 0.7, h), (0.0001, h)] if ends else [(0.0001, 0), (r, 0), (r1, h), (0.0001, h)]
    o = lathe(name, prof, a, color, seg=seg, kind=kind)
    return turn(o, along(b - a))


def sprig(p, d, L, color, w=0.3, n=5, up=(0, 1, 0), seg=6, fan=0.62):
    """Un rameau de sapin : des aiguilles épaisses en éventail au bout d'un point, le long de `d`."""
    D = along(d, up)
    for i in range(n):
        t = (i - (n - 1) / 2) / max(1, (n - 1) / 2)
        l = L * (1 - 0.28 * abs(t))
        v = D @ Vector((math.sin(t * fan), math.cos(t * fan), 0.12 * (1 - abs(t))))
        o = ell('aiguille', (L * w * 0.36, l / 2, L * w * 0.26), Vector(p) + v * l * 0.5, color, seg=seg)
        turn(o, along(v, up))


def grid(name, f, nu, nv, color, close_u=False, th=0.0, kind=None):
    """Une surface f(u, v) -> (x, y, z), couleur unie ou fonction color(u, v). `th` : épaisseur (modificateur Solidify)."""
    bm = bmesh.new()
    V = [[bm.verts.new(T2B @ Vector(f(i / nu, j / nv))) for j in range(nv + 1)] for i in range(nu if close_u else nu + 1)]
    cols = []
    for i in range(nu):
        for j in range(nv):
            i2 = (i + 1) % nu if close_u else i + 1
            q = [V[i][j], V[i2][j], V[i2][j + 1], V[i][j + 1]]
            bm.faces.new(q)
            cols.append((i, j))
    o = _mesh_obj(name, bm)
    _keep(o, 0xffffff if callable(color) else color, 0, 1, kind)
    if callable(color):
        at_ = o.data.color_attributes['Col']
        for pi, (i, j) in enumerate(cols):
            pl = o.data.polygons[pi]
            corner = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
            for li, (a, b) in zip(pl.loop_indices, corner):
                at_.data[li].color = gummy._rgb(color(a / nu, b / nv))
    if th:
        m = o.modifiers.new('sol', 'SOLIDIFY')
        m.thickness = th
        m.offset = 0
    return o


def mixc(a, b, t):
    t = max(0.0, min(1.0, t))
    return sum(int(((a >> s) & 255) * (1 - t) + ((b >> s) & 255) * t) << s for s in (16, 8, 0))


def bow(p, s, color, dark=None, tails=True, rz=0.0):
    """Un gros nœud de ruban face à +z : deux boucles gonflées, un cœur, deux queues."""
    dark = dark or color
    with at(p, (0, 0, rz), s):
        for sg in (-1, 1):
            turn(ell('boucle', (0.5, 0.3, 0.17), (sg * 0.46, 0.1, 0), color, seg=12), eul(0, 0, sg * 0.35))
            turn(ell('creux', (0.26, 0.13, 0.12), (sg * 0.52, 0.12, 0.1), dark, seg=10), eul(0, 0, sg * 0.35))
            if tails:
                turn(rbox('queue', (0.27, 0.8, 0.09), (sg * 0.3, -0.45, -0.03), color, r=0.04, seg=2), eul(0, 0, sg * 0.42))
        ell('coeur', (0.18, 0.2, 0.19), (0, 0.05, 0.06), dark, seg=10)


def pinecone(p, s, rot=(0, 0, 0)):
    with at(p, rot, s):
        ell('cone', (0.36, 0.55, 0.36), (0, 0, 0), 0x7a4a2c, seg=10)
        for k in range(4):
            y = -0.34 + k * 0.23
            r = 0.36 * math.sqrt(max(0.05, 1 - (y / 0.6) ** 2)) + 0.05
            for j in range(6):
                a = (j + (k % 2) * 0.5) / 6 * TAU
                ell('ecaille', (0.13, 0.08, 0.13), (math.cos(a) * r, y, math.sin(a) * r), 0xa8703f if k % 2 else 0x96603a, seg=6)


# finition des modèles à couleurs de sommets : occlusion et arêtes claires, sans maillage en plus
VC = dict(polish=True, maxlen=0, ao=0.45, ao_rays=16, ao_dist=0.2, edge=0.25, vary=0.05)


def skirt_at(y, R, h, lobes, ph, a, t, out=0.0):
    """Un point du flanc d'une jupe (mêmes formules que `skirt`), `out` au-dessus de la surface."""
    l = abs(math.sin(a * lobes / 2)) ** 0.55
    r = R * (0.04 + 0.96 * t ** 0.95) * (1 - 0.2 * (1 - l) * t ** 1.5) + out
    return Vector((math.cos(a + ph) * r, y + h * (1 - t) ** 1.45 - h * 0.2 * l * t ** 3 + out * 0.5, math.sin(a + ph) * r))


def skirt(y, R, h, lobes, ph, lo, hi, seg, rows, sn_lo=0, sn_hi=0, sn=0, edge=0.24):
    """Une jupe : `lobes` festons ronds. L'angle `a` compte depuis le creux d'un feston, `ph` tourne la jupe entière."""
    def lob(a):
        return abs(math.sin(a * lobes / 2)) ** 0.55          # 0 au creux, 1 au milieu du feston

    def f(a, t):
        l = lob(a)
        r = R * (0.04 + 0.96 * t ** 0.95) * (1 - 0.2 * (1 - l) * t ** 1.5)
        yy = y + h * (1 - t) ** 1.45 - h * 0.2 * l * t ** 3
        return Vector((math.cos(a + ph) * r, yy, math.sin(a + ph) * r))

    def body(u, v):
        a = u * TAU
        if v <= 0.75:
            return f(a, v / 0.75)
        k = (v - 0.75) / 0.25                                # le bord épais, qui rentre dessous
        p = f(a, 1)
        s = 1 + 0.02 * math.sin(k * PI) - 0.4 * k * k
        return Vector((p.x * s, p.y - h * edge * math.sin(k * PI2) + h * 0.12 * k * k, p.z * s))

    def cap(u, v):
        a = u * TAU
        end = sn + 0.17 * lob(a) + 0.03 * math.sin(a * 3 + ph * 5)
        th = h * 0.13
        c, s_ = math.cos(a + ph), math.sin(a + ph)
        if v <= 0.75:
            p, g = f(a, v / 0.75 * end), th * (0.6 + 0.5 * v)
        else:
            k = (v - 0.75) / 0.25
            p, g = f(a, end + 0.03 * math.sin(k * PI)), th * math.cos(k * 1.9) * 0.97
        return p + Vector((c * g * 0.6, g, s_ * g * 0.6))
    grid('jupe', body, seg, rows + 3, lambda u, v: mixc(hi, lo, abs(v - 0.62) * 3.2 if v < 0.62 else (v - 0.62) * 2.8), close_u=True)
    if sn:
        grid('neige', cap, seg, rows + 2, lambda u, v: mixc(sn_hi, sn_lo, max(0, v - 0.7) * 3.4), close_u=True)


def curve(pts, steps=4):
    """Une ligne brisée arrondie (Catmull-Rom), à passer à `tube`."""
    P = [Vector(p) for p in pts]
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for s in range(steps):
            t = s / steps
            out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    return out + [P[-1]]


def ell(name, radii, pos, color, rot=(0, 0, 0), seg=24, kind=None):
    """Comme `gummy.ell`, avec moins de rangs pour les petites formes (4 au lieu de 8 : une baie, une aiguille n'en montrent pas plus)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(4, round(seg * 0.55)), radius=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * radii[0], v.co.y * radii[2], v.co.z * radii[1]))
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, 0, 1, kind)


def tube(name, pts, rad, color, seg=8, kind=None, cap=True):
    """Tube rond le long d'une ligne ; son repère est transporté de proche en proche (il ne se vrille ni ne se pince quand la ligne est verticale)."""
    P = [Vector(p) for p in pts]
    bm = bmesh.new()
    rings, a = [], None
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()
        if a is None:
            a = t.cross(Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((1, 0, 0)))
        a = (a - t * a.dot(t)).normalized()
        b = t.cross(a)
        rr = rad[i] if isinstance(rad, (list, tuple)) else rad
        rings.append([bm.verts.new(T2B @ (p + (a * math.cos(TAU * k / seg) + b * math.sin(TAU * k / seg)) * rr)) for k in range(seg)])
    for r0, r1 in zip(rings, rings[1:]):
        for k in range(seg):
            bm.faces.new((r0[k], r0[(k + 1) % seg], r1[(k + 1) % seg], r1[k]))
    if cap:
        for ring, q, s in ((rings[0], P[0], -1), (rings[-1], P[-1], 1)):
            c = bm.verts.new(T2B @ q)
            for k in range(seg):
                bm.faces.new((c, ring[(k + 1) % seg], ring[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _keep(_mesh_obj(name, bm), color, 0, 1, kind)


@contextmanager
def fused(size=0.018, smooth=3):
    """Tout ce qui est créé dans le bloc est fondu en une seule peau lisse (corps d'animal, tissu épais) ; ce qui suit reste net (yeux, truffe)."""
    n = len(gummy._objs)
    yield
    objs = gummy._objs[n:]
    for o in objs:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    o = bpy.context.active_object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    kind = o.get('gummy_kind', 0)
    gummy._blend(o, size, smooth)
    # les couleurs se fondent d'une zone à l'autre au lieu de changer d'une facette à la suivante
    del gummy._objs[n:]
    o['gummy_kind'] = kind
    gummy._objs.append(o)


def soften(o, passes=2):
    """Adoucit les frontières de couleur d'une peau fondue (moyenne des voisins)."""
    me = o.data
    bm = bmesh.new()
    bm.from_mesh(me)
    cl = bm.loops.layers.float_color['Col']
    col = {}
    for v in bm.verts:
        cs = [Vector(l[cl]) for l in v.link_loops]
        col[v.index] = sum(cs, Vector((0, 0, 0, 0))) / max(1, len(cs))
    for _ in range(passes):
        col = {v.index: (col[v.index] + sum((col[e.other_vert(v).index] for e in v.link_edges), Vector((0, 0, 0, 0)))) / (1 + len(v.link_edges)) for v in bm.verts}
    for f in bm.faces:
        for l in f.loops:
            l[cl] = col[l.vert.index]
    bm.to_mesh(me)
    bm.free()

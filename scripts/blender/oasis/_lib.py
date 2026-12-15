"""Briques en plus pour les modèles de l'oasis (copie de cafe/deco.py : tube, flaque, kinds, save). Repère de three.js."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bpy
import bmesh
from mathutils import Vector
from gummy import *
import gummy as _g
from gummy import _mesh_obj, _place, _keep, T2B
from mathutils import noise as _noise

# Le moteur du site n'a pas de gestion des couleurs (ColorManagement désactivé, sortie linéaire : les hex sont pris tels quels, voir
# scene/materials.ts). Les couleurs de sommets doivent donc être les valeurs sRGB brutes, sans la conversion en linéaire de gummy.py.
_g._rgb = lambda h: (((h >> 16) & 255) / 255, ((h >> 8) & 255) / 255, (h & 255) / 255, 1.0)

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/oasis')


def tube(name, pts, r, color, seg=8, closed=False, r_end=None, caps=True, steps=6, kind=None):
    """Tube de rayon `r` (puis `r_end` au bout) le long de points (x, y, z) en repère three, passant en douceur par chaque point."""
    P = [Vector(p) for p in pts]
    # Catmull-Rom : on densifie
    dense = []
    n = len(P)
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[0]
        p1 = P[i]
        p2 = P[(i + 1) % n]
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
    prev_n = None
    for i, c in enumerate(dense):
        if closed:
            tg = dense[(i + 1) % m] - dense[(i - 1) % m]
        else:
            tg = dense[min(i + 1, m - 1)] - dense[max(i - 1, 0)]
        tg.normalize()
        ref = up if abs(tg.dot(up)) < 0.95 else Vector((1, 0, 0))
        nx = tg.cross(ref).normalized()
        ny = tg.cross(nx).normalized()
        k = i / max(1, m - 1)
        rr = r if r_end is None else r + (r_end - r) * k
        ring = []
        for j in range(seg):
            a = math.tau * j / seg
            v = c + (nx * math.cos(a) + ny * math.sin(a)) * rr
            ring.append(bm.verts.new(T2B @ v))
        rings.append(ring)
    last = m if closed else m - 1
    for i in range(last):
        a, b = rings[i], rings[(i + 1) % m]
        for j in range(seg):
            bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if not closed and caps:
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


def arc(c, R, a0, a1, plane='xy', n=10, off=(0, 0, 0)):
    """Points d'un arc de cercle de rayon R autour de c, dans le plan 'xy', 'xz' ou 'yz' (repère three)."""
    out = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        u, v = R * math.cos(a), R * math.sin(a)
        if plane == 'xy':
            out.append((c[0] + u, c[1] + v, c[2]))
        elif plane == 'xz':
            out.append((c[0] + u, c[1], c[2] + v))
        else:
            out.append((c[0], c[1] + u, c[2] + v))
    return out


def rot_y(p, a):
    """Tourne un point (x, y, z) de `a` autour de y, comme rotation-y de three."""
    c, s = math.cos(a), math.sin(a)
    return (p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c)


def puddle(name, rx, rz, pos, color, seed=0.0, thick=0.006, rot=(0, 0, 0)):
    """Flaque au contour irrégulier, plate (dessus à pos.y + thick)."""
    obj = lathe(name, [(0.0001, 0), (1.0, 0), (1.0, thick), (0.0001, thick)], pos, color, rot=rot, seg=40)
    for v in obj.data.vertices:
        # v.co : repère Blender (x, y = -z three, z = y three)
        a = math.atan2(v.co.y, v.co.x)
        k = 1 + 0.15 * math.sin(2 * a + seed) + 0.10 * math.sin(3 * a + 1.7 * seed + 1) + 0.05 * math.sin(5 * a + 0.5 * seed)
        v.co.x *= rx * k
        v.co.y *= rz * k
    return obj


def save(name, **kw):
    if os.environ.get('NOBAKE'):
        kw.pop('bake', None)
    n = export(os.path.join(OUT, name + '.glb'), **kw)
    print(name, n, 'faces')
    return n


def recolor(obj, fn):
    """Recolore des faces d'une pièce tournée. fn(r, y, nr, ny) -> hex ou None ; r, y = position du centre de la face dans le profil,
    nr = composante radiale de la normale (positive vers l'extérieur), ny = composante verticale."""
    me = obj.data
    attr = me.color_attributes['Col']
    for p in me.polygons:
        c, n = p.center, p.normal
        r = math.hypot(c.x, c.y) or 1e-6
        nr = (n.x * c.x + n.y * c.y) / r
        col = fn(r, c.z, nr, n.z)
        if col is None:
            continue
        rgba = _g._rgb(col)
        for li in p.loop_indices:
            attr.data[li].color = rgba


def kinds(**rules):
    """Marque la matière des pièces par préfixe de nom : kinds(plateau='wood', lisse='metal')."""
    for o in _g._objs:
        for pre, k in rules.items():
            if o.name.startswith(pre):
                _g.set_kind(o, k)
                break


def softbox(name, size, pos, color, r, n=36, paint=None, rot=(0, 0, 0)):
    """Boîte à congés exacts, maillage régulier : `paint(x, y, z)` (centre de la face, repère local three) donne la couleur de la face."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True)
    hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
    for v in bm.verts:
        p = Vector((v.co.x * hx, v.co.y * hy, v.co.z * hz))  # ici v.co est déjà en repère three
        inner = Vector((max(-(hx - r), min(hx - r, p.x)), max(-(hy - r), min(hy - r, p.y)), max(-(hz - r), min(hz - r, p.z))))
        d = p - inner
        o = inner + (d.normalized() * r if d.length > 1e-9 else Vector((0, 0, 0)))
        v.co = Vector((o.x, -o.z, o.y))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    _keep(obj, color, 0, 1, None)
    if paint:
        attr = obj.data.color_attributes['Col']
        for p in obj.data.polygons:
            c = p.center  # repère Blender : (x, -z, y)
            rgba = _g._rgb(paint(c.x, c.z, -c.y))
            for li in p.loop_indices:
                attr.data[li].color = rgba
    return obj




def paint_obj(obj, fn):
    """Recolore chaque face d'après `fn(x, y, z)` (centre de la face dans le repère local three) ; None garde la couleur."""
    attr = obj.data.color_attributes['Col']
    for p in obj.data.polygons:
        c = p.center
        col = fn(c.x, c.z, -c.y)
        if col is None:
            continue
        rgba = _g._rgb(col)
        for li in p.loop_indices:
            attr.data[li].color = rgba
    return obj


def squash(obj, sx, sz, sy):
    """Étire les sommets d'un objet dans son repère local three (x, z, y) : fait des disques et des demi-coques ovales."""
    for v in obj.data.vertices:
        v.co.x *= sx
        v.co.y *= sz
        v.co.z *= sy
    return obj


def rock(name, c, radii, color, seed=1, bump=0.18, floor=None, seg=22, kind='stone', moss=None, mosscol=0x6a8a46, rot=(0, 0, 0)):
    """Un rocher bosselé : ellipsoïde déformé par du bruit, à fond aplati (`floor` : y mini, repère three). `moss` : hauteur relative sous laquelle la mousse colore."""
    obj = ell(name, radii, c, color, seg=seg, kind=kind, rot=rot)
    for v in obj.data.vertices:
        n = _noise.noise(Vector((v.co.x * 3.1 + seed * 7.3, v.co.y * 3.1 + seed, v.co.z * 3.1)))
        n2 = _noise.noise(Vector((v.co.x * 9 + seed, v.co.y * 9, v.co.z * 9 - seed))) * 0.4
        k = 1 + bump * (n + n2)
        v.co.x *= k
        v.co.y *= k
        v.co.z *= k
    if floor is not None:
        for v in obj.data.vertices:
            if v.co.z + c[1] < floor:
                v.co.z = floor - c[1]
    if moss is not None:
        top = max(v.co.z for v in obj.data.vertices)
        bot = min(v.co.z for v in obj.data.vertices)
        h = bot + (top - bot) * moss
        attr = obj.data.color_attributes['Col']
        for p in obj.data.polygons:
            if p.center.z < h + _noise.noise(Vector((p.center.x * 8, p.center.y * 8, seed))) * 0.04:
                for li in p.loop_indices:
                    attr.data[li].color = _g._rgb(mosscol)
    return obj


def BK(n):
    return n if os.environ.get('BAKE') else 0


def raw(name, verts, faces, color, pos=(0, 0, 0), rot=(0, 0, 0), r=0.0, seg=3, kind=None):
    """Maillage libre : sommets en repère three, faces = listes d'indices."""
    bm = bmesh.new()
    vs = [bm.verts.new(Vector((v[0], -v[2], v[1]))) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)

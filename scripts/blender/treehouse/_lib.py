"""Briques communes aux modèles de la cabane perchée : le repère, la palette de la pièce (scene/treehouse/materials.ts) et quelques aides
(tube, raw, flat_shape de la bibliothèque du café ; `ribbon` pour les toiles ; `fern` pour les frondes)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'cafe'))
from corner_lib import *  # noqa: F401,F403  (gummy.*, tube, raw, assign_kinds, BK, rng, arc)
import bmesh
import gummy
from gummy import *  # noqa: F401,F403
from mathutils import Euler, Matrix, Vector

OUT = os.environ.get('TREEHOUSE_OUT') or os.path.join(HERE, '../../../public/models/treehouse/')
PI = math.pi
PI2 = math.pi / 2

# la palette de la cabane
PLANK, PLANK_D, BEAM = 0xe2bf8a, 0xb98d5a, 0xa87c4e
CHEST, CHEST_L, LEATHER, IRON = 0x7e5a3a, 0x9c7048, 0x8a4a2a, 0x4a4440
MAPLE, WALNUT, CHROME, BRASS = 0xd8a050, 0x5a3622, 0xd6d8d4, 0xd9a84a
ROPE, TWINE = 0xd8c08e, 0xb89a68
TERRA, TERRA_D, GREEN, GREEN_D, MUSTARD, MUSTARD_D = 0xd8794e, 0xa84f2e, 0x8fae5e, 0x6f8c45, 0xeec36a, 0xc99a3e
BLANKET, LINEN, PAPER = 0xc9643f, 0xf4ead4, 0xfbf3df
COVER, MOSS, FERN, FERN_L = 0x4f6e3a, 0x7f9e4e, 0x5f8f48, 0x9cbf5a
POT, SOIL = 0xd0714e, 0x5a4030
CREAM_CANVAS = 0xf4e9d2


def drop(obj):
    gummy._objs.remove(obj)
    return obj


def finish(name, bake=256, **kw):
    """Écrit public/models/treehouse/<name>.glb (avec textures seulement si BAKE=1)."""
    kw.setdefault('pattern', 0.15)
    kw.setdefault('normal', 0.3)
    kw.setdefault('bake_ao', 0.3)
    n = gummy.export(OUT + name + '.glb', bake=BK(bake), **kw)
    print(name, n, 'faces')
    return n


def basis_euler(forward, up=(0, 1, 0)):
    """Rotation (Euler three) qui envoie +y sur `forward` et +z le plus près possible de `up`."""
    f = Vector(forward).normalized()
    n = Vector(up) - f * Vector(up).dot(f)
    if n.length < 1e-3:
        n = Vector((0, 0, 1)) - f * f.z
    n.normalize()
    x = f.cross(n).normalized()
    M = Matrix(((x.x, f.x, n.x), (x.y, f.y, n.y), (x.z, f.z, n.z)))
    e = M.to_euler('XYZ')
    return (e.x, e.y, e.z)


def flat_shape(name, outline, holes, thick, color, pos=(0, 0, 0), rot=(0, 0, 0), bevel=0.006, kind=None, cuts=2, bend=None, paint=None):
    """Une forme plate et épaisse (feuille) : contour (x, y), courbée par `bend(x, y) -> dz`, colorée par `paint(x, y, z) -> hex`.
    Face avant vers +z, pointe vers +y."""
    bm = bmesh.new()
    def ring(pts):
        vs = [bm.verts.new(Vector((x, 0.0, y))) for x, y in pts]
        return [bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
    es = ring(outline)
    for h in holes:
        es += ring(h)
    res = bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=es)
    if cuts:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.faces.ensure_lookup_table()
    bm.normal_update()
    bad = [f for f in bm.faces if f.normal.y > 0]
    if bad:
        bmesh.ops.reverse_faces(bm, faces=bad)
    if bend:
        for v in bm.verts:
            v.co.y = -bend(v.co.x, v.co.z)
    bm.normal_update()
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    for v in bm.verts:
        v.co.y -= thick / 2
    me = gummy._mesh_obj(name, bm)
    gummy._place(me, pos, rot)
    o = gummy._keep(me, color, bevel, 2, kind)
    if paint:
        attr = o.data.color_attributes['Col']
        for li, loop in enumerate(o.data.loops):
            v = o.data.vertices[loop.vertex_index].co
            attr.data[li].color = gummy._rgb(paint(v.x, v.z, -v.y))
    return o


def ribbon(name, fn, nu, nv, thick, color, kind=None, bevel=0.0):
    """Une toile épaisse : `fn(u, v) -> (x, y, z)` (u, v de 0 à 1, repère three) donne le dessus ; l'épaisseur est ajoutée vers le bas."""
    bm = bmesh.new()
    grid = [[bm.verts.new(gummy.Vector(( lambda p: (p[0], -p[2], p[1]) )(fn(i / nu, j / nv)))) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv):
            bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    # dessus tourné vers +y three (= +z Blender) : sinon on inverse
    if sum(f.normal.z for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    me = gummy._mesh_obj(name, bm)
    return gummy._keep(me, color, bevel, 2, kind)


def at(pos, ry=0.0):
    """Place un point local (x, y, z) d'un sous-ensemble tourné de `ry` autour de y et posé en `pos` (repère three)."""
    c, s = math.cos(ry), math.sin(ry)
    return lambda v: (pos[0] + v[0] * c + v[2] * s, pos[1] + v[1], pos[2] - v[0] * s + v[2] * c)


class Grp:
    """Un sous-ensemble placé dans le monde (position + rotation) : g.p(local) -> position, g.r(rot local) -> rotation (Euler XYZ)."""
    def __init__(self, pos, ry=0.0, rx=0.0, rz=0.0):
        self.pos, self.M = Vector(pos), Euler((rx, ry, rz), 'XYZ').to_matrix()

    def p(self, v):
        return tuple(self.pos + self.M @ Vector(v))

    def r(self, rot=(0, 0, 0)):
        e = (self.M @ Euler(rot, 'XYZ').to_matrix()).to_euler('XYZ')
        return (e.x, e.y, e.z)


def e3(x=0.0, y=0.0, z=0.0):
    """Une rotation de three (ordre XYZ intrinsèque : Rx·Ry·Rz) en Euler pour `rot=` de gummy (ordre de Blender)."""
    M = Euler((x, 0, 0), 'XYZ').to_matrix() @ Euler((0, y, 0), 'XYZ').to_matrix() @ Euler((0, 0, z), 'XYZ').to_matrix()
    e = M.to_euler('XYZ')
    return (e.x, e.y, e.z)


def orient(d):
    """Rotation qui couche l'axe y d'une pièce le long du vecteur d (comme `orient` de parts.tsx)."""
    return basis_euler(d)


def rod(name, a, b, r, color, seg=8, kind=None, r2=None):
    """Un cylindre plein de a à b (repère three), bouts arrondis par un léger biseau."""
    a, b = Vector(a), Vector(b)
    d = b - a
    return cyl(name, r, d.length, tuple((a + b) / 2), color, rot=basis_euler(tuple(d)), seg=seg, r_top=r2, kind=kind)


def sag(a, b, s, n=14):
    """Points d'une corde qui pend de a à b avec la flèche s."""
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n - s * 4 * (i / n) * (1 - i / n), a[2] + (b[2] - a[2]) * i / n) for i in range(n + 1)]


def leaf(name, p, rot, w, l, color, thick=0.006, vein=None, lobes=0, n=7):
    """Une feuille épaisse : contour ovale (ou lobé comme le chêne si `lobes`), pied en p, pointe vers +y local avant rotation `rot` (Euler de gummy).
    `vein` : couleur de la nervure, peinte au milieu."""
    pts = []
    for i in range(n * 2):
        t = i / (n * 2) * 2 * math.pi
        y = (1 - math.cos(t)) / 2 * l
        x = math.sin(t) * w / 2 * (max(0.0, math.sin(math.pi * y / l)) ** 0.7 if l else 1)
        if lobes:
            x *= 0.78 + 0.22 * abs(math.cos(y / l * math.pi * lobes))
        pts.append((x, y))
    paint = None
    if vein is not None:
        paint = lambda x, y, z: vein if abs(x) < w * 0.05 else color
    return flat_shape(name, pts, [], thick, color, pos=p, rot=rot, bevel=0, cuts=1, bend=lambda x, y: 0.12 * (x * x) / max(w, 1e-3) * 4 - 0.02 * y, paint=paint)

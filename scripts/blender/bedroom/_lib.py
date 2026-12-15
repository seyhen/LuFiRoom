"""Briques communes aux modèles de la chambre : le repère, les couleurs de la pièce et quelques aides (la bibliothèque du café fournit
tube, raw, prism, assign_kinds, BK)."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'cafe'))
from corner_lib import *  # noqa: F401,F403  (gummy.*, tube, raw, prism, assign_kinds, BK, rng, arc)
import gummy
from gummy import *  # noqa: F401,F403

# BEDROOM_OUT : dossier de sortie des .glb bruts (par défaut public/models/bedroom/ ; la cuisson les écrit à part, puis on compresse)
OUT = os.environ.get('BEDROOM_OUT') or os.path.join(HERE, '../../../public/models/bedroom/')
PI = math.pi
PI2 = math.pi / 2

# la palette de la chambre (materials.ts de la scène et ../materials)
WOOD_L, WOOD_LEG = 0xecc9a0, 0xd8ad85
CREAM, CLOUD = 0xfff7ef, 0xfffaf6
BLUSH, BLUSH_D, BLUSH_L = 0xf6c3d3, 0xee9db6, 0xfbdce6
LILAC, LILAC_D = 0xcdbcf0, 0xa592e0
MINT, MINT_D, MINT_L = 0xa9e1d1, 0x7fc4b2, 0x8fd8c6
PINK, PINK_D = 0xf3afc6, 0xe58aa8
BUTTER, BUTTER_D = 0xf6d071, 0xe2b34a
PLUM = 0x4a3a5a
LEAF, LEAF_D, LEAF_L = 0x3f9f78, 0x2f8a68, 0x58b58c


def drop(obj):
    """Retire un volume de l'export (il ne sert que d'outil, p. ex. d'opérande booléen)."""
    gummy._objs.remove(obj)
    return obj


def carve(obj, tool):
    """Creuse `obj` avec `tool` (un volume déjà créé) : un croissant, une ouverture."""
    if tool in gummy._objs:
        drop(tool)
    tool.hide_render = True
    m = obj.modifiers.new('carve', 'BOOLEAN')
    m.operation = 'DIFFERENCE'
    m.object = tool
    m.solver = 'EXACT'
    return obj


def finish(name, bake=256, **kw):
    """Écrit public/models/bedroom/<name>.glb (avec textures seulement si BAKE=1)."""
    kw.setdefault('pattern', 0.15)
    kw.setdefault('normal', 0.3)
    kw.setdefault('bake_ao', 0.3)
    n = gummy.export(OUT + name + '.glb', bake=BK(bake), **kw)
    print(name, n, 'faces')
    return n


def limb(name, p0, p1, r, color, r1=None, seg=16, kind=None):
    """Un membre mou entre deux points (ellipsoïde allongé orienté de p0 à p1), repère three."""
    from mathutils import Vector
    a, b = Vector(p0), Vector(p1)
    d = b - a
    h = d.length
    q = Vector((0, 1, 0)).rotation_difference(d.normalized()).to_euler('XYZ')
    return ell(name, (r, h / 2 + r * 0.75, r1 or r), tuple((a + b) / 2), color, rot=(q.x, q.y, q.z), seg=seg, kind=kind)


class Grp:
    """Un sous-ensemble placé dans le monde (position + rotation autour de y) : g.p(local) -> position du monde, g.r(rot local) -> rotation."""
    def __init__(self, pos, ry=0.0, rx=0.0, rz=0.0):
        from mathutils import Euler, Vector
        self.pos, self.M = Vector(pos), Euler((rx, ry, rz), 'XYZ').to_matrix()

    def p(self, v):
        from mathutils import Vector
        return tuple(self.pos + self.M @ Vector(v))

    def r(self, rot=(0, 0, 0)):
        from mathutils import Euler
        e = (self.M @ Euler(rot, 'XYZ').to_matrix()).to_euler('XYZ')
        return (e.x, e.y, e.z)


def basis_euler(forward, up=(0, 1, 0)):
    """Rotation (Euler three) qui envoie +y sur `forward` et +z le plus près possible de `up` (une feuille dont la face regarde le ciel)."""
    from mathutils import Matrix, Vector
    f = Vector(forward).normalized()
    n = Vector(up) - f * Vector(up).dot(f)
    if n.length < 1e-3:
        n = Vector((0, 0, 1)) - f * f.z
    n.normalize()
    x = f.cross(n).normalized()
    # colonnes : x, f (=y), n (=z) ; x = f × n donne un repère direct (x, y, z)
    M = Matrix(((x.x, f.x, n.x), (x.y, f.y, n.y), (x.z, f.z, n.z)))
    e = M.to_euler('XYZ')
    return (e.x, e.y, e.z)


def flat_shape(name, outline, holes, thick, color, fn=None, pos=(0, 0, 0), rot=(0, 0, 0), bevel=0.006, kind=None, cuts=2, bend=None, paint=None):
    """Une forme plate et épaisse (feuille, lame) : contour (x, y) et trous remplis par scanfill, subdivisée, courbée, épaissie, arrondie.
    `bend(x, y) -> dz` courbe la forme ; `paint(x, y, z) -> hex` colore par sommet (sinon `color`). Face avant vers +z, pointe vers +y."""
    import bmesh, bpy
    from mathutils import Vector
    bm = bmesh.new()
    def ring(pts):
        vs = [bm.verts.new(Vector((x, -0.0, y))) for x, y in pts]   # plan Blender XZ (y three -> z Blender)
        return [bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
    es = ring(outline)
    for h in holes:
        es += ring(h)
    res = bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=es)
    faces = [e for e in res['geom'] if isinstance(e, bmesh.types.BMFace)]
    if cuts:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
    # toutes les faces vers +z three (= -y Blender) tant que la forme est encore plate, puis on la courbe
    bm.faces.ensure_lookup_table()
    bm.normal_update()
    bad = [f for f in bm.faces if f.normal.y > 0]
    if bad:
        bmesh.ops.reverse_faces(bm, faces=bad)
    if bend:
        for v in bm.verts:
            x, y = v.co.x, v.co.z
            v.co.y = -bend(x, y)    # +z three = -y Blender
    bm.normal_update()
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    for v in bm.verts:
        v.co.y -= thick / 2   # centre l'épaisseur sur le plan
    me = gummy._mesh_obj(name, bm)
    gummy._place(me, pos, rot)
    o = gummy._keep(me, color, bevel, 2, kind)
    if paint:
        attr = o.data.color_attributes['Col']
        for li, loop in enumerate(o.data.loops):
            v = o.data.vertices[loop.vertex_index].co
            c = paint(v.x, v.z, -v.y)
            attr.data[li].color = gummy._rgb(c)
    return o

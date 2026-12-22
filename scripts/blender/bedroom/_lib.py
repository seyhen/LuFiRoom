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


# ---------------------------------------------------------------------------------------------------------------------------------
# Seconde passe (2026-12-22) : volumes fondus, tissus drapés, oreillers, étoiles et cœurs bombés, modèles en couleurs de sommets.
# ---------------------------------------------------------------------------------------------------------------------------------

def mix(a, b, t):
    """Mélange de deux couleurs hex."""
    t = max(0.0, min(1.0, t))
    return sum(int(((a >> s) & 255) * (1 - t) + ((b >> s) & 255) * t + 0.5) << s for s in (16, 8, 0))


def finish_v(name, **kw):
    """Écrit un modèle en couleurs de sommets (sans texture) : l'ombre entre les volumes est cuite dans les sommets. Côté moteur, ils
    partagent B.plush ou B.vinyl et se fondent en un seul tracé dans <Static>."""
    o = dict(polish=True, ao=0.32, ao_rays=20, ao_dist=0.12, edge=0.12, vary=0.03, maxlen=0, foot=0.0, smooth_angle=50)
    o.update(kw)
    n = gummy.export(OUT + name + '.glb', bake=0, **o)
    import bpy
    print(name, sum(len(p.vertices) - 2 for p in bpy.context.view_layer.objects.active.data.polygons), 'triangles')
    return n


def paint(obj, fn):
    """Recolore un volume par sommet : fn(x, y, z) -> hex, dans le repère du monde (three)."""
    import bpy
    bpy.context.view_layer.update()
    me, M = obj.data, obj.matrix_world
    for m in list(obj.modifiers):
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=m.name)
    cs = [gummy._rgb(fn(w.x, w.z, -w.y)) for w in (M @ v.co for v in me.vertices)]
    at = me.color_attributes['Col']
    for li, lp in enumerate(me.loops):
        at.data[li].color = cs[lp.vertex_index]
    return obj


def meld(objs, size, smooth=2, decimate=None, kind=None):
    """Fond plusieurs volumes en une seule peau lisse (remaillage voxel de pas `size`) et rend le volume fondu ; `decimate` allège ensuite."""
    import bpy
    bpy.context.view_layer.update()
    for o in objs:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
        gummy._objs.remove(o)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    o = bpy.context.active_object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    gummy._blend(o, size, smooth)
    if decimate:
        m = o.modifiers.new('dec', 'DECIMATE')
        m.ratio = decimate
        bpy.ops.object.modifier_apply(modifier=m.name)
    o['gummy_kind'] = gummy.KINDS[kind]
    gummy._objs.append(o)
    return o


def sheet(name, fn, nu, nv, color=None, colorfn=None, kind=None, close_u=False):
    """Une nappe : fn(u, v) -> point (repère three) pour u, v dans [0, 1] ; `colorfn(u, v) -> hex`. Face visible : du + dv direct."""
    import bmesh
    from mathutils import Vector
    bm = bmesh.new()
    cols = nu if close_u else nu + 1
    G = [[bm.verts.new(T2B @ Vector(fn(i / nu, j / nv))) for j in range(nv + 1)] for i in range(cols)]
    uv = [(i / nu, j / nv) for i in range(cols) for j in range(nv + 1)]
    for i in range(nu):
        for j in range(nv):
            a, b = G[i], G[(i + 1) % cols]
            bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    bm.verts.index_update()
    o = gummy._mesh_obj(name, bm)
    gummy._keep(o, color if color is not None else 0xffffff, 0, 1, kind)
    if colorfn:
        cs = [gummy._rgb(colorfn(u, v)) for u, v in uv]
        at = o.data.color_attributes['Col']
        for li, lp in enumerate(o.data.loops):
            at.data[li].color = cs[lp.vertex_index]
    return o


def pillow(name, w, h, t, g, color, piping=None, puff=0.42, n=18, kind='fabric', colorfn=None):
    """Un oreiller gonflé dans le repère de `g` (un Grp) : large (x) × haut (y), épais (z) de `t` ; coins pincés, plis qui rayonnent
    vers eux, passepoil au bord."""
    def edge(a, b):
        # les côtés se creusent un peu entre les coins
        return a * w / 2 * (1 - 0.07 * (1 - b * b)), b * h / 2 * (1 - 0.07 * (1 - a * a))

    def side(s):
        def f(u, v):
            a, b = math.sin((u - 0.5) * PI), math.sin((v - 0.5) * PI) * s
            x, y = edge(a, b)
            k = (max(0.0, 1 - a ** 4) * max(0.0, 1 - b ** 4)) ** puff
            cr = 0.05 * t * math.sin(9 * math.atan2(b, a)) * (abs(a * b)) ** 0.7 * k
            return g.p((x, y, s * (t / 2 * k + cr)))
        return f
    for s in (1, -1):
        sheet(name, side(s), n, n, color, colorfn=colorfn, kind=kind)
    if piping is not None:
        pts = []
        for i in range(48):
            q, r = divmod(i, 12)
            c = -1 + 2 * r / 12
            a, b = ((c, -1), (1, c), (-c, 1), (-1, -c))[q]
            x, y = edge(a, b)
            pts.append(g.p((x, y, 0)))
        tube(name + '_passepoil', pts + pts[:2], 0.014 if w > 0.3 else 0.008, piping, seg=6, cap=False, kind=kind)


def star_pts(R, r, n=5, a0=PI2, round_=3):
    """Contour d'une étoile à bouts ronds (lissé par des coupes de coin)."""
    P = [((R if k % 2 == 0 else r) * math.cos(a0 + k * PI / n), (R if k % 2 == 0 else r) * math.sin(a0 + k * PI / n)) for k in range(2 * n)]
    for _ in range(round_):
        Q = []
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]
            Q += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]
        P = Q
    return P


def heart_pts(R, n=28):
    return [(R * 16 * math.sin(t) ** 3 / 17, R * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t) + 2.5) / 17) for t in (-i / n * math.tau for i in range(n))]


def dome(name, outline, h, g, color, kind=None, back=True, rings=4):
    """Un contour bombé comme un coussin (étoile, cœur) dans le plan xy de `g`, bombé vers +z (et -z si `back`)."""
    n = len(outline)
    for s in ((1, -1) if back else (1,)):
        verts, faces = [], []
        for k in range(rings):
            f = math.cos(k / rings * PI2)          # rayon relatif
            z = math.sin(k / rings * PI2) * h * s
            verts += [g.p((x * f, y * f, z)) for x, y in outline]
        verts.append(g.p((0, 0, h * s)))
        for k in range(rings - 1):
            for i in range(n):
                j = (i + 1) % n
                q = [k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i]
                faces.append(q if s > 0 else q[::-1])
        for i in range(n):
            t = [(rings - 1) * n + i, (rings - 1) * n + (i + 1) % n, rings * n]
            faces.append(t if s > 0 else t[::-1])
        fixed(name, verts, faces, color, kind)


def fixed(name, verts, faces, color, kind=None):
    """Maillage libre dont l'orientation des faces est déjà bonne (pas de recalcul)."""
    import bmesh
    from mathutils import Vector
    bm = bmesh.new()
    vs = [bm.verts.new(T2B @ Vector(v)) for v in verts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    return gummy._keep(gummy._mesh_obj(name, bm), color, 0, 1, kind)


def crescent(name, g, R, color, a0=0.40 * PI, a1=1.60 * PI, fat=0.36, flat=0.92, seg=14, n=28, open_=0.68, colorfn=None, kind='fabric'):
    """Un croissant dodu aux cornes rondes, dans le plan xy de `g` (creux vers +x) : un boudin qui enfle au milieu, lisse d'un bout à l'autre."""
    c = R * open_

    def f(u, v):
        s = math.sin((v - 0.5) * PI) * 0.5 + 0.5
        a = a0 + (a1 - a0) * s
        k = max(0.0, 1 - (2 * s - 1) ** 2) ** 0.5
        r = R * fat * (0.10 * k + 0.90 * k ** 2.1) + 0.0008
        t = u * math.tau
        q = c + r * math.cos(t)
        return g.p((q * math.cos(a), q * math.sin(a), -r * flat * math.sin(t)))
    return sheet(name, f, seg, n, color, colorfn=colorfn, kind=kind, close_u=True)


def cord(name, pts, rad, color, normal=(0, 0, 1), seg=6, kind=None):
    """Un boudin fermé le long d'un contour à peu près plat, de normale `normal` (le `tube` du café vrille quand le contour monte)."""
    from mathutils import Vector
    P, nz, m = [Vector(p) for p in pts], Vector(normal).normalized(), len(pts)

    def f(u, v):
        i = round(v * m) % m
        t = (P[(i + 1) % m] - P[i - 1]).normalized()
        s = t.cross(nz).normalized()
        a = -u * math.tau
        return P[i] + s * (rad * math.cos(a)) + nz * (rad * math.sin(a))
    return sheet(name, f, seg, m, color, kind=kind, close_u=True)


def plush_moon(g, R=0.29, face=True, color=BUTTER):
    """Le croissant de lune en peluche (repère de `g`, il regarde +z, le creux vers +x) : une seule peau, joues, paupières closes."""
    crescent('lune', g, R, color)
    if face:
        cx = -R * 0.68
        for s in (1, -1):
            y = s * R * 0.17 + R * 0.03
            pts = [g.p((cx + R * 0.10 + R * 0.085 * math.cos(t), y + R * 0.065 * math.sin(t), R * 0.345)) for t in [PI + PI * i / 8 for i in range(9)]]
            tube('lune_oeil', pts, R * 0.02, PLUM, seg=6)
        ell('lune_joue', (R * 0.075, R * 0.055, R * 0.03), g.p((cx - R * 0.02, -R * 0.2, R * 0.315)), 0xf3a6bd, rot=g.r(), seg=12)
        ell('lune_joue', (R * 0.06, R * 0.05, R * 0.03), g.p((cx + R * 0.28, -R * 0.12, R * 0.27)), 0xf3a6bd, rot=g.r((0, 0.6, 0)), seg=12)

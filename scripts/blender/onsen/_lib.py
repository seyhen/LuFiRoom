"""Briques communes aux modèles de l'onsen : le repère, les couleurs de la pièce (materials.ts) et quelques aides. Le .glb brut va dans
public/models/onsen/ (ou dans le dossier de ONSEN_OUT pour les essais) ; build.py le compresse ensuite. BAKE=1 : avec textures cuites."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import gummy
from gummy import *  # noqa: F401,F403

OUT = os.environ.get('ONSEN_OUT') or os.path.join(HERE, '../../../public/models/onsen/')
PI, PI2, TAU = math.pi, math.pi / 2, math.tau

CEDAR, CEDAR_L = 0x4a3428, 0x5d4334
HINOKI, HINOKI_D = 0xd9b88a, 0xc09a6c
DECK = 0x8a5e3e
PAPER, CERAMIC, CELADON = 0xf7f0df, 0xeae4d8, 0xa8c8b0
RED, VERMILION, INK, IRON = 0xc23a3a, 0xd8402e, 0x2a2420, 0x2a2826
INDIGO, TOWEL = 0x2f3f6e, 0xfbf8f2
STONE_A, STONE_B, STONE_C = 0x9c968c, 0x868b92, 0x9a8676
MOSS, MOSS_D = 0x7d9a4e, 0x5e7e3e
BAMBOO = 0xb8a45c


def BK(n):
    return n if os.environ.get('BAKE') else 0


def save(name, bake=256, **kw):
    os.makedirs(OUT, exist_ok=True)
    kw.setdefault('pattern', 0.15)
    kw.setdefault('normal', 0.3)
    kw.setdefault('bake_ao', 0.3)
    n = gummy.export(os.path.join(OUT, name + '.glb'), bake=BK(bake), **kw)
    print(name, n, 'faces')
    return n


class Grp:
    """Un sous-ensemble placé (position + rotations) : g.p(local) -> position, g.r(rot local) -> rotation (Euler three)."""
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


# ---------------------------------------------------------------------------------------------------------------------------------
# Seconde passe (2026-12-16) : pierres, tirage à graine identique à celui du moteur, tubes, aides de placement.
# ---------------------------------------------------------------------------------------------------------------------------------
import bmesh, bpy
from mathutils import Vector, Matrix, Euler, noise as _nz


def seeded(seed):
    """Le même tirage que `seeded` de src/scene/paint.ts (mulberry32) : les décors portés du TSX gardent leur disposition."""
    st = [seed & 0xffffffff]

    def imul(a, b):
        return (a * b) & 0xffffffff

    def r():
        st[0] = (st[0] + 0x6d2b79f5) & 0xffffffff
        t = st[0]
        t = imul(t ^ (t >> 15), t | 1)
        t ^= (t + imul(t ^ (t >> 7), t | 61)) & 0xffffffff
        t &= 0xffffffff
        return ((t ^ (t >> 14)) & 0xffffffff) / 4294967296
    return r


def _smin(a, b, k):
    h = max(k - abs(a - b), 0) / k
    return min(a, b) - h * h * k * 0.25


def _smax(a, b, k):
    return -_smin(-a, -b, k)


def _obj_from_three(name, verts3, faces, color, kind, mat=None):
    """Un maillage donné en coordonnées three (x, y haut, z vers la caméra) → objet Blender peint."""
    bm = bmesh.new()
    vs = [bm.verts.new(Vector((x, -z, y))) for x, y, z in verts3]
    for f in faces:
        try:
            bm.faces.new([vs[i] for i in f])
        except ValueError:
            pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    return gummy._keep(obj, color, 0, 1, kind)


def _ico(sub):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    verts = [Vector((v.co.x, v.co.z, -v.co.y)) for v in bm.verts]  # → three
    idx = {v: i for i, v in enumerate(bm.verts)}
    faces = [[idx[v] for v in f.verts] for f in bm.faces]
    bm.free()
    return verts, faces


def rock(name, pos, s, color, ry=0.0, seed=1, flat=False, moss=None, sub=2, moss_k=1.05, kind='stone', rx=0.0):
    """Une pierre de rivière comme `rockGeo` du moteur (bosses, faces taillées aux arêtes très arrondies, dessous plat) : `pos` = le
    pied, `s` = demi-largeur, hauteur, demi-profondeur. `moss` : une couleur de mousse posée sur le dessus, au bord irrégulier."""
    r = seeded(211 + seed * 37)

    def d(flatY=1.0):
        v = Vector((r() * 2 - 1, (r() * 2 - 1) * flatY, r() * 2 - 1))
        return v.normalized() if v.length > 0.01 else Vector((1, 0, 0))
    lobes = [(d(0.7), 0.1 + r() * 0.2) for _ in range(4)]
    cuts = [(d(0.5), 0.66 + r() * 0.22) for _ in range(3 + int(r() * 3))]
    if flat:
        cuts.append((Vector((0, 1, 0)), 0.32))
    elif r() < 0.6:
        cuts.append((Vector((r() - 0.5, 2.2, r() - 0.5)).normalized(), 0.6 + r() * 0.2))
    ph = [r() * 6, r() * 6, r() * 6]
    verts, faces = _ico(sub)
    out = []
    for p in verts:
        f = 1.0
        for ld, w in lobes:
            f += w * max(0.0, p.dot(ld)) ** 2
        f += 0.03 * math.sin(p.x * 5 + ph[0]) * math.sin(p.y * 4 + ph[1]) * math.sin(p.z * 6 + ph[2])
        for cd, o in cuts:
            k = p.dot(cd)
            if k > 0.05:
                f = _smin(f, o / k, 0.12 if flat else 0.22)
        q = p * f
        q.y = _smax(q.y, -0.42, 0.2)
        out.append(q)
    mn = Vector((min(v.x for v in out), min(v.y for v in out), min(v.z for v in out)))
    mx = Vector((max(v.x for v in out), max(v.y for v in out), max(v.z for v in out)))
    M = Euler((rx, ry, 0), 'XYZ').to_matrix()
    P = Vector(pos)
    fin = []
    for v in out:
        loc = Vector(((v.x - (mn.x + mx.x) / 2) * 2 / (mx.x - mn.x) * s[0], (v.y - mn.y) / (mx.y - mn.y) * s[1], (v.z - (mn.z + mx.z) / 2) * 2 / (mx.z - mn.z) * s[2]))
        fin.append(P + M @ loc)
    obj = _obj_from_three(name, [tuple(v) for v in fin], faces, color, kind)
    if moss is not None:
        # la mousse : deux ou trois coussins aplatis posés sur le dessus (rayon lancé vers le bas sur la pierre), à demi enfoncés
        from mathutils.bvhtree import BVHTree
        bvh = BVHTree.FromPolygons([tuple(v) for v in fin], faces)
        rr = seeded(900 + seed * 13 + int(abs(pos[0]) * 100) + int(abs(pos[2]) * 37))
        n = 2 + int(rr() * 2) if s[0] > 0.18 else 1
        for k in range(n):
            ang = rr() * TAU
            off = (0.0 if k == 0 else 0.25 + rr() * 0.25)
            lx, lz = math.cos(ang) * off * s[0], math.sin(ang) * off * s[2]
            o = P + M @ Vector((lx, 0, lz))
            hit = bvh.ray_cast(Vector((o.x, P.y + s[1] * 2 + 0.2, o.z)), Vector((0, -1, 0)))
            if hit[0] is None:
                continue
            top = hit[0]
            nrm = hit[1]
            if nrm.y < 0.35:
                continue
            w = s[0] * (0.8 - 0.2 * k) * (0.85 + rr() * 0.3)
            d = s[2] * (0.72 - 0.18 * k) * (0.85 + rr() * 0.3)
            th = max(0.022, min(0.06, s[1] * 0.18))
            ell(name + '_mousse', (w, th, d), (top.x, top.y - th * 0.35, top.z), moss if k % 2 == 0 else (MOSS_D if moss == MOSS else MOSS), rot=(0, ry + rr() * 2, 0), seg=16, kind='fabric')
    return obj


def tube(name, pts, r0, r1, color, seg=8, steps=None, kind=None, caps=True):
    """Un tube qui suit des points (three) et s'affine de r0 à r1, bouts fermés et arrondis."""
    import mathutils.geometry as mg
    P = [Vector(p) for p in pts]
    n = steps or max(6, len(P) * 4)
    # Catmull-Rom
    def cr(t):
        L = len(P) - 1
        x = t * L
        i = min(int(x), L - 1)
        u = x - i
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, L)]
        return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)
    C = [cr(i / n) for i in range(n + 1)]
    verts, faces = [], []
    prev = None
    up = Vector((0, 1, 0))
    for i, c in enumerate(C):
        t = (C[min(i + 1, n)] - C[max(i - 1, 0)]).normalized()
        ref = up if abs(t.dot(up)) < 0.9 else Vector((1, 0, 0))
        a = t.cross(ref).normalized()
        b = t.cross(a).normalized()
        if prev is not None:
            # garde le repère continu
            if a.dot(prev) < 0:
                a, b = -a, -b
        prev = a
        rr = r0 + (r1 - r0) * i / n
        for k in range(seg):
            ang = k / seg * TAU
            verts.append(tuple(c + (a * math.cos(ang) + b * math.sin(ang)) * rr))
    for i in range(n):
        for k in range(seg):
            a0, a1 = i * seg + k, i * seg + (k + 1) % seg
            faces.append([a0, a1, a1 + seg, a0 + seg])
    if caps:
        for end, sgn, rr in ((0, -1, r0), (n, 1, r1)):
            t = (C[min(end + 1, n)] - C[max(end - 1, 0)]).normalized() * sgn
            tip = len(verts)
            verts.append(tuple(C[end] + t * rr * 0.6))
            base = end * seg
            for k in range(seg):
                faces.append([base + k, base + (k + 1) % seg, tip])
    return _obj_from_three(name, verts, faces, color, kind)


def bamboo(name, a, b, r, color, node_color, seg=10, every=0.32, kind='wood_v'):
    """Un chaume de bambou de a à b (three) : le tube et ses nœuds en bourrelets."""
    A, B = Vector(a), Vector(b)
    d = B - A
    L = d.length
    q = Vector((0, 1, 0)).rotation_difference(d.normalized())
    e = q.to_euler('XYZ')
    mid = (A + B) / 2
    # rotation three → l'Euler XYZ de gummy (_place) est dans le repère three
    cyl(name, r, L, tuple(mid), color, rot=(e.x, e.y, e.z), seg=seg, bevel=min(r * 0.5, 0.01), kind=kind)
    k = every * 0.6
    while k < L - 0.05:
        p = A + d.normalized() * k
        torus(name + '_noeud', r * 1.02, r * 0.16, tuple(p), node_color, rot=(e.x, e.y, e.z), seg=seg + 2, minor=5)
        k += every


def blade(name, pts, w0, w1, color, up=(0, 1, 0), t=0.006, steps=8, kind=None):
    """Une lame (feuille, brin d'herbe, foliole) : un ruban épais qui suit des points (three), de largeur w0 à w1 (0 : pointe arrondie).
    `up` oriente la largeur (perpendiculaire à la courbe et à `up`)."""
    P = [Vector(p) for p in pts]
    L = len(P) - 1

    def cr(tt):
        x = tt * L
        i = min(int(x), L - 1)
        u = x - i
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, L)]
        return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)
    C = [cr(i / steps) for i in range(steps + 1)]
    U = Vector(up).normalized()
    verts, faces = [], []
    for i, c in enumerate(C):
        tg = (C[min(i + 1, steps)] - C[max(i - 1, 0)]).normalized()
        side = tg.cross(U)
        if side.length < 1e-4:
            side = tg.cross(Vector((1, 0, 0)))
        side.normalize()
        nrm = side.cross(tg).normalized()
        f = i / steps
        w = (w0 + (w1 - w0) * f) * (math.sin(min(1.0, f * 4 + 0.15) * PI2) if w1 == 0 else 1.0)
        w = max(w, 0.002)
        th = t * (1 - 0.6 * f)
        for sx, sy in ((-1, 0), (0, 1), (1, 0), (0, -1)):
            verts.append(tuple(c + side * (w / 2) * sx + nrm * (th / 2) * sy))
    for i in range(steps):
        for k in range(4):
            a, b = i * 4 + k, i * 4 + (k + 1) % 4
            faces.append([a, b, b + 4, a + 4])
    faces.append([3, 2, 1, 0])
    n = steps * 4
    faces.append([n, n + 1, n + 2, n + 3])
    return _obj_from_three(name, verts, faces, color, kind)

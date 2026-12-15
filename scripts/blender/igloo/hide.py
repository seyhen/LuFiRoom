"""Les peaux : la grande peau de renne du sol (où dort le husky) et la peau de mouton de la banquette. Même découpe en cuir que
`hide()` de Props.tsx (corps, cou, quatre pattes), mais épaisse : un bord roulé, un dos bombé, des touffes de poil qui varient de teinte.
Écrit reindeer.glb et sheepskin.glb. À plat sur le sol : le dessus est en y ≈ 0,04. Le corps va de x = -0,78 à 0,92 (l'arrière à gauche)."""
import os, math, random
from _lib import *
import bmesh
from gummy import _mesh_obj, _keep
from mathutils import noise as mnoise
from mathutils import geometry as mgeo
BAKE = int(os.environ.get('BAKE', '256'))
# la découpe : corps, cou et quatre pattes aux bouts ronds (deux points par patte : le bout n'est pas une pointe) ; la moitié y > 0, l'autre en miroir
HALF = [(-0.56, 0.2), (-0.66, 0.3), (-0.8, 0.34), (-0.86, 0.43), (-0.74, 0.47), (-0.6, 0.42), (-0.42, 0.4), (-0.3, 0.42), (0.25, 0.42),
        (0.45, 0.38), (0.6, 0.4), (0.72, 0.5), (0.84, 0.5), (0.86, 0.4), (0.76, 0.3), (0.64, 0.2), (0.7, 0.1), (0.86, 0.1), (0.96, 0.06)]
PTS = [(-0.62, 0)] + HALF + [(1.0, 0.0)] + [(x, -y) for x, y in reversed(HALF)]


def outline():
    # le chemin de `hide()` : courbes quadratiques entre les milieux des segments, le point de la liste étant le point de contrôle
    out = []
    n = len(PTS)
    for i in range(n):
        p0, p1 = Vector(PTS[i]), Vector(PTS[(i + 1) % n])
        pp = Vector(PTS[i - 1])
        a = (pp + p0) / 2
        b = (p0 + p1) / 2
        for k in range(8):
            t = k / 8
            out.append((1 - t) ** 2 * a + 2 * (1 - t) * t * p0 + t * t * b)
    return out


def dist_edge(p, poly):
    best = 9.0
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ab = b - a
        t = max(0.0, min(1.0, (p - a).dot(ab) / max(1e-9, ab.dot(ab))))
        best = min(best, (p - (a + ab * t)).length)
    return best


def inside(p, poly):
    c = False
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a.y > p.y) != (b.y > p.y) and p.x < (b.x - a.x) * (p.y - a.y) / (b.y - a.y) + a.x:
            c = not c
    return c


def skin(name, sx, sy, base, light, dark, thick, lump, seed, fringe):
    poly = [Vector((p.x * sx, p.y * sy)) for p in outline()]
    sp = 0.05
    pts = [tuple(p) for p in poly]
    # points intérieurs : une grille, à bonne distance du bord
    xs = [p.x for p in poly]; ys = [p.y for p in poly]
    x = min(xs)
    while x < max(xs):
        y = min(ys)
        while y < max(ys):
            q = Vector((x + (0.02 if int(y / sp) % 2 else 0), y))
            if inside(q, poly) and dist_edge(q, poly) > 0.03:
                pts.append((q.x, q.y))
            y += sp
        x += sp
    nb = len(poly)
    edges = [(i, (i + 1) % nb) for i in range(nb)]
    vs, es, fs, *_ = mgeo.delaunay_2d_cdt(pts, edges, [], 1, 1e-6)
    top = []
    bm = bmesh.new()
    tv = []
    for v in vs:
        q = Vector((v.x, v.y))
        d = dist_edge(q, poly)
        e = min(1.0, d / 0.11)
        e = e * e * (3 - 2 * e)
        h = thick * (0.3 + 0.7 * e) + lump * (mnoise.noise(Vector((v.x * 9 + seed, v.y * 9, 0))) * 0.5 + 0.5) * e
        tv.append(bm.verts.new((v.x, v.y, h)))
    bv = [bm.verts.new((v.x, v.y, 0.0)) for v in vs]
    for f in fs:
        bm.faces.new([tv[i] for i in f])
        bm.faces.new([bv[i] for i in reversed(f)])
    # les flancs : les arêtes du contour
    bm.verts.ensure_lookup_table()
    cnt = {}
    for f in fs:
        for i in range(len(f)):
            a, b = f[i], f[(i + 1) % len(f)]
            k = (min(a, b), max(a, b))
            cnt.setdefault(k, []).append((a, b))
    for k, l in cnt.items():
        if len(l) == 1:
            a, b = l[0]
            bm.faces.new((tv[a], bv[a], bv[b], tv[b]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _keep(obj, base, 0.012, 3, None)
    me = obj.data
    col = me.color_attributes['Col']
    cb, cl, cd = [Vector(((c >> 16) & 255, (c >> 8) & 255, c & 255)) / 255 for c in (base, light, dark)]
    for poly_ in me.polygons:
        for li in poly_.loop_indices:
            p = me.vertices[me.loops[li].vertex_index].co
            q = Vector((p.x, p.y))
            d = dist_edge(q, poly)
            n1 = mnoise.noise(Vector((p.x * 7 + seed, p.y * 7, 3))) * 0.5 + 0.5
            n2 = mnoise.noise(Vector((p.x * 23, p.y * 23 + seed, 1))) * 0.5 + 0.5
            c = cb.lerp(cl, min(1, n1 * 0.55))
            c = c.lerp(cd, max(0.0, n2 - 0.5) * 1.1)
            # le dos plus sombre au milieu (reindeer) ; le bord clair en frange
            if fringe:
                c = c.lerp(cd, max(0.0, 1 - abs(p.y) / 0.16) * 0.6)
                c = c.lerp(cl, max(0.0, 1 - d / 0.1) * 0.95)
            if poly_.normal.z < -0.5:
                c = cd.copy()
            col.data[li].color = (c.x, c.y, c.z, 1.0)
    if fringe:
        set_kind(obj, 'fabric')
        # des touffes de poil couchées vers l'arrière, en trois tons : sans elles la peau, lisse et brune, se lisait comme une flaque
        # de café renversé sous le husky (revue du 2026-12-15)
        rnd = random.Random(seed)
        # la raie du dos : une bande sombre continue du cou à la croupe
        x = -0.66
        while x < 0.74:
            ell('raie', (0.1, 0.016, 0.075), (x * sx, thick + 0.004, 0.0), dark, seg=10, kind='fabric')
            x += 0.09
        # les mèches : serrées, couchées dans le sens du poil (vers l'arrière), dans les tons du pelage (peu de contraste)
        tones = (base, 0x94694a, 0x7a573c)
        placed = 0
        while placed < 150:
            q = Vector((rnd.uniform(-0.8, 0.95) * sx, rnd.uniform(-0.45, 0.45) * sy))
            if not inside(q, poly) or dist_edge(q, poly) < 0.08 or abs(q.y) < 0.09:
                continue
            ell('poil', (rnd.uniform(0.06, 0.09), 0.013, rnd.uniform(0.018, 0.028)), (q.x, thick + 0.004, -q.y), rnd.choice(tones),
                rot=(0, rnd.uniform(-0.25, 0.25), 0), seg=10, kind='fabric')
            placed += 1
    return obj


reset()
skin('renne', 1.0, 1.0, 0x8a6448, 0xd8bc98, 0x4e3424, 0.045, 0.014, 3.0, True)
n = export(os.path.join(OUT, 'reindeer.glb'), bake=BAKE, bake_ao=0.2, normal=0.3, pattern=0.15)
print('reindeer', n)
reset()
skin('mouton', 1.05, 0.92, 0xe8dccb, 0xfbf4e8, 0xbfae98, 0.03, 0.018, 7.0, False)
n = export(os.path.join(OUT, 'sheepskin.glb'), bake=BAKE, bake_ao=0.2, normal=0.3, pattern=0.15)
print('sheepskin', n)

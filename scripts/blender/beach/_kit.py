"""Les briques des objets de la seconde passe de la plage : transformations d'un groupe à la manière de three (Rx·Ry·Rz), feuilles et
palmes épaisses, vannerie en vraies torsades, coquillages, étoiles de mer, volumes fondus, cailloux bosselés, et deux façons d'écrire le
modèle : `save` (texture cuite, _lib.py) ou `vc` (couleurs de sommets avec ombre et arêtes cuites, un seul tracé pour toute la pièce)."""
import random
from _lib import *
import _lib as _l
import gummy as _g
from gummy import _mesh_obj, _place, _keep, T2B
from mathutils import Matrix, noise as _noise

if os.environ.get('RAW'):
    _l.OUT = os.environ['RAW']
OUT = _l.OUT

T4 = T2B.to_4x4()
T4I = T4.inverted()


def rnd(seed):
    return random.Random(seed)


def mat(pos=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    """Matrice d'un groupe three : position, rotation Euler XYZ de three, échelle (nombre ou triplet)."""
    s = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    return (Matrix.Translation(Vector(pos)) @ Matrix.Rotation(rot[0], 4, 'X') @ Matrix.Rotation(rot[1], 4, 'Y')
            @ Matrix.Rotation(rot[2], 4, 'Z') @ Matrix.Diagonal((*s, 1.0)))


def xf(start, pos=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    """Pose tous les objets créés depuis `start` comme les enfants d'un `<group>` three. Les sommets sont déplacés (pas d'échelle de travers)."""
    G = T4 @ mat(pos, rot, scale) @ T4I
    bpy.context.view_layer.update()
    for o in _g._objs[start:]:
        apply_mods(o)
        o.data.transform(G @ o.matrix_basis)
        o.matrix_basis = Matrix.Identity(4)


def apply_mods(o):
    if o.modifiers:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=m.name)


def vc(name, ao=0.35, edge=0.16, vary=0.05, ao_dist=0.18, maxlen=None, cap=16000, **kw):
    """Écrit le modèle en couleurs de sommets : occlusion, arêtes et légère variation cuites dans les couleurs."""
    check_normals()
    n = export(os.path.join(OUT, name + '.glb'), polish=True, ao=ao, edge=edge, vary=vary, ao_dist=ao_dist, maxlen=maxlen, cap=cap, **kw)
    tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == 'MESH' for p in o.data.polygons)
    print(name, n, 'faces', tris, 'triangles')


def grid(name, rows, color, closed_u=True, cap0=True, cap1=True, kind=None, paint=None):
    """Une peau tendue sur des rangées de points (repère three) de même longueur. `paint(i, j)` -> hex par face."""
    bm = bmesh.new()
    V = [[bm.verts.new(T2B @ Vector(p)) for p in r] for r in rows]
    m = len(rows[0])
    faces = []
    for i in range(len(V) - 1):
        for j in range(m if closed_u else m - 1):
            f = bm.faces.new((V[i][j], V[i][(j + 1) % m], V[i + 1][(j + 1) % m], V[i + 1][j]))
            faces.append((f, i, j))
    if closed_u and cap0:
        faces.append((bm.faces.new(V[0][::-1]), 0, 0))
    if closed_u and cap1:
        faces.append((bm.faces.new(V[-1]), len(V) - 2, 0))
    bm.faces.index_update()
    order = [(i, j) for _, i, j in faces]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _mesh_obj(name, bm)
    _keep(o, color, 0, 1, kind)
    if paint:
        at = o.data.color_attributes['Col']
        for f in o.data.polygons:
            c = _g._rgb(paint(*order[f.index]))
            for li in f.loop_indices:
                at.data[li].color = c
    return o


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    ch = lambda h, s: (h >> s) & 255
    return sum(int(round(ch(a, s) + (ch(b, s) - ch(a, s)) * t)) << s for s in (16, 8, 0))


def shade(o, fn):
    """Recolore chaque coin selon sa position locale (three) et sa couleur : fn((x, y, z), hex_de_base) -> hex."""
    base = o['gummy_color']
    return recolor(o, lambda q: fn(q, base))


def jitter(o, amp, freq=6.0, seed=0.0):
    """Bosselle un objet le long de ses normales (bois flotté, galet, sable)."""
    apply_mods(o)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.normal_update()
    off = [v.normal * amp * (_noise.noise(v.co * freq + Vector((seed, seed * 2, 5))) + 0.4 * _noise.noise(v.co * freq * 2.4 + Vector((3, seed, 1)))) for v in bm.verts]
    for v, d in zip(bm.verts, off):
        v.co += d
    bm.to_mesh(o.data)
    bm.free()
    return o


def fuse(start, size=0.03, smooth=2, color=0xffffff):
    """Fond en une seule peau (union lisse) les volumes créés depuis `start` ; ils sont remplacés par un seul objet, couleurs gardées."""
    objs = _g._objs[start:]
    del _g._objs[start:]
    xf_id = Matrix.Identity(4)
    for o in objs:
        apply_mods(o)
        o.data.transform(o.matrix_basis)
        o.matrix_basis = xf_id
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    o = objs[0]
    _g._blend(o, size, smooth)
    # les couleurs par face, adoucies aux sommets (sinon des marches de pixels entre deux teintes)
    me = o.data
    at = me.color_attributes['Col']
    acc = [[0, 0, 0, 0] for _ in me.vertices]
    for lp in me.loops:
        c = at.data[lp.index].color
        a = acc[lp.vertex_index]
        for k in range(3):
            a[k] += c[k]
        a[3] += 1
    for lp in me.loops:
        a = acc[lp.vertex_index]
        at.data[lp.index].color = (a[0] / a[3], a[1] / a[3], a[2] / a[3], 1)
    o['gummy_color'] = color
    o['gummy_kind'] = 0
    _g._objs.append(o)
    return o


def paint_by(o, fn):
    """Recolore d'après la position et la normale du sommet : fn((x, y, z), (nx, ny, nz), (r, g, b)) -> (r, g, b) de 0 à 1 (repère three)."""
    me = o.data
    at = me.color_attributes['Col']
    vn = [v.normal.copy() for v in me.vertices]
    for lp in me.loops:
        c, n = me.vertices[lp.vertex_index].co, vn[lp.vertex_index]
        r = fn((c.x, c.z, -c.y), (n.x, n.z, -n.y), tuple(at.data[lp.index].color)[:3])
        at.data[lp.index].color = (*r, 1)
    return o


def rgb(h):
    return ((h >> 16 & 255) / 255, (h >> 8 & 255) / 255, (h & 255) / 255)


def lerp3(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(a[k] + (b[k] - a[k]) * t for k in range(3))


# --- feuillage ----------------------------------------------------------------------------------------------------------------------

def blade(verts, faces, cols, base, d, side, up, L, W, T, c0, c1, droop=0.25, n=4, fold=0.0):
    """Ajoute une foliole épaisse (section en losange) à un maillage en cours : du point `base`, vers `d`, large de `W` le long de `side`."""
    start = len(verts)
    st = [0.0, 0.22, 0.52, 0.8, 1.0][:n + 1] if n == 4 else [i / n for i in range(n + 1)]
    for t in st:
        w = W * (0.38 + 0.62 * math.sin(math.pi * min(1, t * 1.05 + 0.08)) ** 0.8) if t < 1 else W * 0.16
        if t == 0:
            w = W * 0.42
        c = base + d * (L * t) - Vector((0, 1, 0)) * (droop * L * t * t)
        th = T * (1 - 0.55 * t)
        for p in (c + side * w + up * fold * w, c + up * th, c - side * w + up * fold * w, c - up * th * 0.6):
            verts.append(p)
            cols.append(mix(c0, c1, t))
    for i in range(len(st) - 1):
        for j in range(4):
            a, b = start + i * 4 + j, start + i * 4 + (j + 1) % 4
            faces.append((a, b, b + 4, a + 4))
    faces.append(tuple(start + j for j in (3, 2, 1, 0)))
    e = start + (len(st) - 1) * 4
    faces.append(tuple(e + j for j in range(4)))


def raw(name, verts, faces, cols, kind=None):
    """Un objet depuis des listes (repère three), une couleur hex par sommet."""
    bm = bmesh.new()
    V = [bm.verts.new(T2B @ Vector(p)) for p in verts]
    for f in faces:
        bm.faces.new([V[i] for i in f])
    bm.verts.index_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _mesh_obj(name, bm)
    _keep(o, 0xffffff, 0, 1, kind)
    at = o.data.color_attributes['Col']
    for lp in o.data.loops:
        at.data[lp.index].color = _g._rgb(cols[lp.vertex_index])
    return o


def frond(name, base, yaw, pitch, L, c0, c1, rib, n=11, W=0.05, leaf=0.32, arch=0.9, thick=0.012, start=0.14, droop=0.35, vee=0.35, rib_r=0.014, seed=0, twist=0.0):
    """Une palme : une nervure arquée (de `pitch` rad au-dessus de l'horizontale, qui retombe de `arch` rad) et ses folioles épaisses."""
    R = rnd(seed)
    N = 14
    pts, tans = [], []
    p = Vector(base)
    h = Vector((math.cos(yaw), 0, math.sin(yaw)))
    for i in range(N + 1):
        a = pitch - arch * (i / N) ** 1.25 * 1.25
        t = h * math.cos(a) + Vector((0, 1, 0)) * math.sin(a)
        pts.append(p.copy())
        tans.append(t)
        p = p + t * (L / N)
    tube(name + '_n', [tuple(q) for q in pts], rib_r, rib, seg=6, r_end=rib_r * 0.35, steps=1)
    side0 = Vector((-h.z, 0, h.x))
    V, F, C = [], [], []
    for k in range(n):
        u = start + (0.985 - start) * k / (n - 1)
        f = u * N
        i = min(N - 1, int(f))
        q = pts[i].lerp(pts[i + 1], f - i)
        t = tans[i].lerp(tans[min(N, i + 1)], f - i).normalized()
        up = side0.cross(t).normalized()
        if up.y < 0:
            up = -up
        ll = L * leaf * (math.sin(math.pi * min(1.0, 0.16 + u * 0.86)) ** 0.75) * (1 - 0.2 * u) * (0.93 + 0.14 * R.random())
        for s in (-1, 1):
            d = (side0 * s * (0.9 - 0.45 * u) + t * (0.42 + 0.75 * u) - up * (vee - 0.5 * vee * u) + up * twist * s).normalized()
            sd = t - d * t.dot(d)
            sd.normalize()
            nn = d.cross(sd).normalized()
            if nn.y < 0:
                nn = -nn
            blade(V, F, C, q - d * 0.004, d, sd, nn, ll, W * L / 1.2 * (1 - 0.3 * u), thick, c0, c1 if R.random() < 0.8 else mix(c1, 0xf0e29a, 0.35), droop=droop)
    return raw(name, V, F, C)


# --- vannerie -----------------------------------------------------------------------------------------------------------------------

def weave(name, prof, color, dark, stakes=22, r=0.017, wav=0.008, sx=1.0, sz=1.0, seg=5, per=3):
    """Une paroi tressée : des torsades empilées dont l'onde passe devant puis derrière les montants. `prof(t)` -> (rayon, hauteur), t de 0 à 1."""
    length = 0.0
    P = [prof(i / 40) for i in range(41)]
    cum = [0.0]
    for a, b in zip(P, P[1:]):
        length += math.hypot(b[0] - a[0], b[1] - a[1])
        cum.append(length)
    rows = max(3, int(length / (r * 1.72)))
    n = stakes * per
    for k in range(rows):
        want = (k + 0.5) / rows * length
        i = max(0, min(39, next((j for j in range(40) if cum[j + 1] >= want), 39)))
        f = (want - cum[i]) / max(1e-6, cum[i + 1] - cum[i])
        R0, y = P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f
        pts = []
        for j in range(n):
            a = math.tau * j / n
            rr = R0 + wav * math.cos(a * stakes / 2 * 1.0 + (math.pi if k % 2 else 0))
            pts.append((math.cos(a) * rr * sx, y, math.sin(a) * rr * sz))
        tube(name, pts, r, mix(color, dark, 0.32 if k % 5 == 3 else (0.1 if k % 2 else 0.0)), seg=seg, closed=True, steps=1, kind='fabric')
    # le fond et une paroi intérieure sombre (sans elle on voit à travers les brins)
    lathe(name + '_in', [(0.001, P[0][1] + 0.004)] + [(max(0.002, q[0] - r * 0.6), q[1]) for q in P[::4]] + [(P[-1][0] - r * 2.2, P[-1][1] - 0.004), (P[-1][0] - r * 2.4, P[0][1] + 0.05), (0.001, P[0][1] + 0.045)], (0, 0, 0), mix(color, dark, 0.75), seg=26, kind='fabric')
    if sx != 1 or sz != 1:
        o = _g._objs[-1]
        o.data.transform(Matrix.Diagonal((sx, sz, 1, 1)))


def braid(name, R, y, r, c1, c2, turns=26, sx=1.0, sz=1.0, c=(0, 0, 0)):
    """Un bord en cordon torsadé : deux brins qui s'enroulent."""
    n = turns * 4
    for s, col in ((0, c1), (math.pi, c2)):
        pts = []
        for j in range(n):
            a = math.tau * j / n
            ph = a * turns + s
            rr = R + math.cos(ph) * r * 0.55
            pts.append((c[0] + math.cos(a) * rr * sx, c[1] + y + math.sin(ph) * r * 0.55, c[2] + math.sin(a) * rr * sz))
        tube(name, pts, r * 0.72, col, seg=5, closed=True, steps=1, kind='fabric')


def rope(name, pts, r, c1, c2, pitch=0.05, seg=4):
    """Une corde à deux brins le long d'un chemin lissé."""
    P = [Vector(p) for p in pts]
    dense = []
    n = len(P)
    for i in range(n - 1):
        p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(n - 1, i + 2)]
        steps = max(2, int((p2 - p1).length / (pitch / 2.5)))
        for s in range(steps):
            t = s / steps
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    dense.append(P[-1])
    # un repère transporté le long du chemin : sans lui les brins font un saut là où la corde passe à la verticale
    m = len(dense)
    tgs = [(dense[min(i + 1, m - 1)] - dense[max(i - 1, 0)]).normalized() for i in range(m)]
    nx = tgs[0].cross(Vector((0, 1, 0)) if abs(tgs[0].y) < 0.9 else Vector((1, 0, 0))).normalized()
    frames = []
    for tg in tgs:
        nx = (nx - tg * nx.dot(tg)).normalized()
        frames.append((nx.copy(), tg.cross(nx)))
    for s, col in ((0, c1), (math.pi, c2)):
        out, L = [], 0.0
        for i, q in enumerate(dense):
            if i:
                L += (q - dense[i - 1]).length
            ph = math.tau * L / pitch + s
            out.append(tuple(q + (frames[i][0] * math.cos(ph) + frames[i][1] * math.sin(ph)) * r * 0.5))
        tube(name, out, r * 0.72, col, seg=seg, steps=1, kind='fabric')


def tassel(name, top, L, r, color, tie, d=(0, -1, 0)):
    """Un gland épais : une tête ronde, un lien, une jupe de fils en cloche."""
    st = mark()
    ell(name, (r * 0.75, r * 0.8, r * 0.75), (0, -r * 0.7, 0), color, seg=12, kind='knit')
    torus(name, r * 0.62, r * 0.2, (0, -r * 1.35, 0), tie, seg=14, minor=6)
    lathe(name, [(0.001, -L), (r * 0.95, -L + r * 0.12), (r * 1.0, -L + r * 0.4), (r * 0.8, -L * 0.6), (r * 0.6, -r * 1.35), (0.001, -r * 1.2)], (0, 0, 0), color, seg=14, kind='knit')
    q = Vector((0, -1, 0)).rotation_difference(Vector(d).normalized()).to_matrix().to_4x4()
    G = T4 @ Matrix.Translation(Vector(top)) @ q @ T4I
    for o in _g._objs[st:]:
        o.data.transform(G @ o.matrix_basis)
        o.matrix_basis = Matrix.Identity(4)


# --- trésors de plage ---------------------------------------------------------------------------------------------------------------

def scallop(pos, s=0.06, color=0xfde7da, tip=0xf7a993, rot=(0, 0, 0), ribs=7):
    """Une coquille Saint-Jacques côtelée, bombée, posée à plat ; la charnière vers -z. `s` : sa demi-largeur."""
    st = mark()
    na, nr = ribs * 4, 6
    rows = []
    for i in range(nr + 1):
        q = i / nr
        row = []
        for j in range(na + 1):
            a = -1.2 + 2.4 * j / na
            rib = 0.5 + 0.5 * math.cos(j / 4 * math.tau)
            rr = 1.55 * q * (1 + 0.05 * rib * q) * (0.86 + 0.14 * math.cos(a))
            y = 0.62 * math.sin(math.pi * min(1, 0.06 + q * 0.94) * 0.98) ** 0.8 * math.cos(a * 0.95) ** 0.6 + 0.09 * rib * q * (1.05 - q) * 2
            row.append((math.sin(a) * rr, max(0.0, y), -0.78 + math.cos(a) * rr))
        rows.append(row)
    top = rows
    bot = [[(p[0], 0.0, p[2]) for p in r] for r in rows]
    V, F, C = [], [], []
    m = na + 1
    for g_ in (top, bot):
        for i, r in enumerate(g_):
            for j, p in enumerate(r):
                V.append(tuple(k * s for k in p))
                band = 0.5 + 0.5 * math.sin(i * 2.2)
                C.append(mix(color, tip, 0.18 + 0.5 * band * (i / nr)))
    off = (nr + 1) * m
    for i in range(nr):
        for j in range(na):
            a = i * m + j
            F.append((a, a + 1, a + m + 1, a + m))
            F.append((off + a, off + a + m, off + a + m + 1, off + a + 1))
        for j in (0, na):
            a = i * m + j
            F.append((a, a + m, off + a + m, off + a) if j == 0 else (a, off + a, off + a + m, a + m))
    for j in range(na):
        a = nr * m + j
        F.append((a, a + 1, off + a + 1, off + a))
        F.append((j, off + j, off + j + 1, j + 1))
    raw('coquille', V, F, C)
    rbox('oreilles', (s * 1.15, s * 0.24, s * 0.4), (0, s * 0.13, -s * 0.74), mix(color, tip, 0.35), r=s * 0.09, seg=2)
    xf(st, pos, rot)


def whelk(pos, s=0.06, color=0xfbe6d2, tip=0xe89a80, rot=(0, 0, 0)):
    """Un buccin : des tours ronds qui rétrécissent le long d'une spirale, l'ouverture nacrée. Couché, la pointe vers +x."""
    st = mark()
    for i in range(9):
        k = 0.74 ** i
        a = i * 0.9
        x = 0.9 * (1 - k) * 2.1 - 0.35
        ell('tour', (s * 0.62 * k, s * 0.78 * k, s * 0.78 * k), (s * x, s * 0.72 + math.cos(a) * s * 0.1 * k, math.sin(a) * s * 0.1 * k), mix(color, tip, i / 8), seg=16)
    ell('bouche', (s * 0.42, s * 0.34, s * 0.3), (-s * 0.52, s * 0.42, s * 0.42), 0xf6b9a2, seg=14)
    ell('creux', (s * 0.26, s * 0.2, s * 0.14), (-s * 0.56, s * 0.42, s * 0.62), 0xb8695a, seg=12)
    xf(st, pos, rot)


def star(pos, s=0.1, color=0xf08a76, dot=0xfbd9c4, rot=(0, 0, 0), dots=True, nseg=50, nr=6):
    """Une étoile de mer dodue, cinq bras ronds, un rang de grains clairs sur chaque bras. Posée à plat ; `s` : longueur d'un bras."""
    st = mark()
    rad = lambda a: 0.38 + 0.62 * (0.5 + 0.5 * math.cos(a * 5)) ** 1.7
    rows = []
    for i in range(1, nr + 1):
        q = i / nr
        rows.append([(math.sin(math.tau * j / nseg) * rad(math.tau * j / nseg) * q * s, s * 0.34 * math.sqrt(max(0, 1 - q ** 2.6)) * (0.55 + 0.45 * (1 - q)), math.cos(math.tau * j / nseg) * rad(math.tau * j / nseg) * q * s) for j in range(nseg)])
    rows.append([(p[0] * 0.94, -s * 0.03, p[2] * 0.94) for p in rows[-1]])
    grid('etoile', rows, color, paint=lambda i, j: mix(color, 0xffffff, 0.12) if i < 2 else (color if i < nr - 1 else mix(color, 0x8a3a30, 0.18)))
    if dots:
        for k in range(5):
            a = math.tau * k / 5
            for q in (0.2, 0.4, 0.58, 0.74):
                ell('grain', (s * 0.05, s * 0.035, s * 0.05), (math.sin(a) * q * s, s * 0.35 * math.sqrt(1 - q ** 2.6) * (0.55 + 0.45 * (1 - q)), math.cos(a) * q * s), dot, seg=8)
    xf(st, pos, rot)


def cull(ymin, down=-2.0):
    """Retire ce qu'on ne voit jamais : les faces sous `ymin` (sous l'eau, sous le sable) et celles tournées vers le bas (normale y < `down`)."""
    bpy.context.view_layer.update()
    for o in _g._objs:
        apply_mods(o)
        o.data.transform(o.matrix_basis)
        o.matrix_basis = Matrix.Identity(4)
    check_normals()
    for o in _g._objs:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.normal_update()
        kill = [f for f in bm.faces if f.normal.z < down or all(v.co.z < ymin for v in f.verts)]
        bmesh.ops.delete(bm, geom=kill, context='FACES')
        if len(bm.faces) == 0:
            bmesh.ops.create_vert(bm, co=(0, 0, 0))
        bm.to_mesh(o.data)
        bm.free()
        o['open'] = 1
    _g._objs[:] = [o for o in _g._objs if len(o.data.polygons)]


def thin(ratio, keep=()):
    """Allège chaque objet de son côté, sauf ceux de `keep` : ceux dont les bandes de couleur sont peintes sur le maillage (la planche de surf, le
    ballon), que l'allègement déchirerait."""
    for o in _g._objs:
        if o.name.split('.')[0] in keep:
            continue
        apply_mods(o)
        if len(o.data.polygons) > 60:
            m = o.modifiers.new('dec', 'DECIMATE')
            m.ratio = ratio
            apply_mods(o)

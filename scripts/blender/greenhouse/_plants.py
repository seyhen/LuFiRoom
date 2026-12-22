"""Les plantes de la serre en Blender : feuilles épaisses à nervure pliée, frondes pennées, feuilles fendues du monstera, lierre, rosettes.
Tout se construit dans un « sac » de maillages par couleur (une couleur = un objet), dans le repère de three.js (y haut, mètres) ; le
modèle est exporté en couleurs de sommets, avec l'ombre ambiante cuite dans les sommets (`export(..., polish=True)`, voir PLANT_EXPORT).
Côté moteur, toutes les plantes de la pièce partagent un seul matériau (`G.plant`) : un seul tracé pour toute la verdure."""
import math
import random
from _lib import *
import bmesh
from mathutils import Vector
from gummy import _mesh_obj, _keep, T2B

UP = Vector((0, 1, 0))
# la verdure de la serre (materials.ts) : palme, fougère, monstera, citronnier, et leurs reflets
G_LEAF, G_DARK, G_LIGHT, G_PALM, G_MONST, G_FERN = 0x4f9a5e, 0x2f6e48, 0x8dc26e, 0x3f8f55, 0x2f7a4e, 0x5faa5c
G_STEM = 0x3e7a48
# l'export d'une plante : couleurs de sommets, ombre ambiante entre les feuilles, pas de densification (les feuilles sont déjà fines)
PLANT_EXPORT = dict(bake=0, polish=True, ao=0.5, ao_rays=16, ao_dist=0.14, edge=0.08, vary=0.07, maxlen=0, foot=0.0)


class Bag:
    """Un bmesh par couleur ; `flush()` les change en objets gummy."""

    def __init__(self):
        self.bms = {}

    def __call__(self, color):
        if color not in self.bms:
            self.bms[color] = bmesh.new()
        return self.bms[color]

    def flush(self, name='plante', kind=None):
        for color, bm in self.bms.items():
            if not bm.verts:
                bm.free()
                continue
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            _keep(_mesh_obj(name, bm), color, 0, 1, kind)
        self.bms = {}


def V(p):
    return T2B @ Vector(p)


def frame(d, up=UP):
    t = Vector(d).normalized()
    u = Vector(up).normalized()
    if abs(t.dot(u)) > 0.97:
        u = Vector((1, 0, 0)) if abs(t.x) < 0.9 else Vector((0, 0, 1))
    s = t.cross(u).normalized()
    n = s.cross(t).normalized()
    return t, s, n


SHAPES = {
    'ovate': lambda u: math.sin(math.pi * min(1, max(0, u))) ** 0.75 * (1 - 0.25 * u),
    'lance': lambda u: math.sin(math.pi * min(1, max(0, u))) ** 1.1,
    'heart': lambda u: math.sin(math.pi * (0.16 + 0.84 * u)) ** 0.6 * (1 - 0.45 * u * u),
    'strap': lambda u: min(1.0, 5 * u + 0.15) * (1 - u ** 4) ** 0.5,
    'lobe': lambda u: min(1.0, 4 * u + 0.3) * math.sqrt(max(0.0, 1 - u ** 2.2)),
    'round': lambda u: math.sin(math.pi * min(1, max(0, u))) ** 0.5,
}


def leaf(bm, b, d, L, W, shape='ovate', up=UP, arch=0.15, fold=0.3, n=6, th=0.004, curl=0.0):
    """Une feuille épaisse : un dessus et un dessous qui se rejoignent sur les bords, la nervure pliée (`fold`), le limbe qui s'arque
    vers le bas (`arch`) ; `curl` relève les bords. `b` la base, `d` la direction, `L` la longueur, `W` la demi-largeur."""
    t, s, nn = frame(d, up)
    b = Vector(b)
    wf = SHAPES[shape]
    rows = []
    for i in range(n):
        u = i / (n - 1)
        c = b + t * (L * u) - nn * (arch * L * u * u)
        # la tangente se courbe avec l'arc : la normale suit
        tg = (t * L - nn * (2 * arch * L * u)).normalized()
        ni = s.cross(tg).normalized()
        ww = W * max(0.05, wf(u))
        lift = (curl - fold) * ww
        rows.append((
            bm.verts.new(V(c - s * ww + ni * lift)),
            bm.verts.new(V(c + ni * th)),
            bm.verts.new(V(c + s * ww + ni * lift)),
            bm.verts.new(V(c - ni * th)),
        ))
    for i in range(n - 1):
        l0, t0, r0, b0 = rows[i]
        l1, t1, r1, b1 = rows[i + 1]
        bm.faces.new((l0, t0, t1, l1))
        bm.faces.new((t0, r0, r1, t1))
        bm.faces.new((l1, b1, b0, l0))
        bm.faces.new((b1, r1, r0, b0))
    for (l, tp, r, bt) in (rows[0], rows[-1]):
        bm.faces.new((l, bt, r, tp))
    return t, s, nn


def tube_bm(bm, pts, r0, r1=None, seg=6, caps=True):
    """Un tube le long de points (repère three), du rayon `r0` au rayon `r1`."""
    P = [Vector(p) for p in pts]
    r1 = r0 if r1 is None else r1
    m = len(P)
    rings = []
    for i, c in enumerate(P):
        tg = (P[min(i + 1, m - 1)] - P[max(i - 1, 0)]).normalized()
        ref = UP if abs(tg.dot(UP)) < 0.95 else Vector((1, 0, 0))
        nx = tg.cross(ref).normalized()
        ny = tg.cross(nx).normalized()
        rr = r0 + (r1 - r0) * i / max(1, m - 1)
        rings.append([bm.verts.new(V(c + (nx * math.cos(math.tau * j / seg) + ny * math.sin(math.tau * j / seg)) * rr)) for j in range(seg)])
    for i in range(m - 1):
        a, b = rings[i], rings[i + 1]
        for j in range(seg):
            bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if caps:
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])


def ellipsoid_bm(bm, c, radii, d=(0, 1, 0), up=(0, 0, 1), seg=8):
    """Un ellipsoïde dans le sac : rayons (le long de d, de côté, d'épaisseur)."""
    t, s, nn = frame(d, up)
    c = Vector(c)
    rings = max(4, seg // 2)
    top = bm.verts.new(V(c + t * radii[0]))
    bot = bm.verts.new(V(c - t * radii[0]))
    R = []
    for i in range(1, rings):
        th = math.pi * i / rings
        R.append([bm.verts.new(V(c + t * (radii[0] * math.cos(th)) + (s * (radii[1] * math.cos(math.tau * j / seg)) + nn * (radii[2] * math.sin(math.tau * j / seg))) * math.sin(th))) for j in range(seg)])
    for j in range(seg):
        bm.faces.new((top, R[0][j], R[0][(j + 1) % seg]))
        bm.faces.new((bot, R[-1][(j + 1) % seg], R[-1][j]))
    for i in range(len(R) - 1):
        for j in range(seg):
            bm.faces.new((R[i][j], R[i + 1][j], R[i + 1][(j + 1) % seg], R[i][(j + 1) % seg]))


def curve(b, d0, L, droop, u):
    """Le point d'une tige arquée : part de `b` dans la direction `d0`, retombe de `droop` × L au bout."""
    return Vector(b) + Vector(d0).normalized() * (L * u) - UP * (droop * L * u * u)


def curve_tan(d0, L, droop, u):
    return (Vector(d0).normalized() * L - UP * (2 * droop * L * u)).normalized()


def frond(bag, b, d0, L, colors, stem=G_STEM, droop=0.5, pairs=16, pinna=0.2, width=0.22, stem_r=0.008, seed=0, bare=0.12, forward=0.6, pn=3, hang=0.25):
    """Une fronde pennée (palme, fougère) : un rachis qui s'arque et retombe, des folioles par paires, plus courtes aux deux bouts.
    `pinna` : longueur des folioles au milieu (en part de L) ; `bare` : la part nue du pétiole."""
    rnd = random.Random(seed)
    pts = [curve(b, d0, L, droop, i / 10) for i in range(11)]
    tube_bm(bag(stem), pts, stem_r, stem_r * 0.35, seg=5)
    for k in range(pairs):
        u = bare + (1 - bare) * (k + 0.5) / pairs
        c = curve(b, d0, L, droop, u)
        tg = curve_tan(d0, L, droop, u)
        side_v = tg.cross(UP)
        if side_v.length < 1e-3:
            side_v = Vector((1, 0, 0))
        side_v.normalize()
        nrm = side_v.cross(tg).normalized()
        taper = math.sin(math.pi * (0.12 + 0.86 * (k + 0.5) / pairs)) ** 0.8
        for side in (-1, 1):
            dd = (side_v * side * 1.0 + tg * forward - nrm * hang).normalized()
            col = colors[(k + (side > 0) + rnd.randrange(3)) % len(colors)]
            leaf(bag(col), c, dd, L * pinna * taper * rnd.uniform(0.9, 1.08), L * pinna * width * taper * 0.5, 'lance', up=nrm, arch=0.25, fold=0.25, n=pn, th=0.0025)


def split_leaf(bag, b, d, L, W, colors, up=UP, arch=0.18, seed=0):
    """Une feuille de monstera : un cœur plein au milieu, et des lobes séparés par des fentes qui partent de la nervure vers le bord."""
    rnd = random.Random(seed)
    t, s, nn = frame(d, up)
    col = colors[0]
    leaf(bag(col), b, d, L, W * 0.5, 'heart', up=up, arch=arch, fold=0.18, n=7, th=0.005)
    lobes = 5
    for side in (-1, 1):
        for k in range(lobes):
            u = 0.1 + 0.78 * k / (lobes - 1)
            c = Vector(b) + t * (L * u) - nn * (arch * L * u * u)
            tg = (t * L - nn * (2 * arch * L * u)).normalized()
            ni = s.cross(tg).normalized()
            beta = 1.5 - 1.0 * k / (lobes - 1)
            dd = (tg * math.cos(beta) + s * side * math.sin(beta) - ni * 0.12).normalized()
            reach = W * SHAPES['heart'](u) * 0.95
            leaf(bag(colors[(k + (side > 0)) % len(colors)]), c, dd, reach * 0.9, L * 0.1, 'lobe', up=ni, arch=0.12, fold=0.08, n=7, th=0.0045)


def rosette(bag, c, R, n, colors, h=0.5, seed=0, open_=0.9):
    """Une rosette charnue (succulente, echeveria) : des feuilles épaisses en spirale qui s'ouvrent du cœur vers l'extérieur."""
    rnd = random.Random(seed)
    for i in range(n):
        f = (i + 1) / n
        a = i * 2.39996
        el = (1 - f) * 1.2 + 0.15 * open_
        d = Vector((math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)))
        L = R * (0.45 + 0.55 * f)
        mid = Vector(c) + d * (L * 0.5)
        ellipsoid_bm(bag(colors[i % len(colors)]), mid, (L * 0.5, L * 0.22, L * 0.12 * (1 + h)), d=d, up=(0, 1, 0), seg=7)


def ivy_strand(bag, top, length, colors, stem=G_STEM, size=0.07, seed=0, dx=0.0, dz=0.0, wave=0.05, stem_r=0.004):
    """Une tige de lierre qui pend de `top` : elle ondule en tombant, ses feuilles en cœur alternent, plus petites vers le bout."""
    rnd = random.Random(seed)
    top = Vector(top)

    def at(f):
        return top + Vector((dx * (1 + f * 0.9) * 0 + dx * f + math.sin(f * 3.4 + seed) * wave * f, -f * length, dz * f + math.cos(f * 2.7 + seed) * wave * 0.6 * f))

    segs = max(4, int(length / 0.1))
    tube_bm(bag(stem), [at(i / segs) for i in range(segs + 1)], stem_r, stem_r * 0.7, seg=4)
    n = max(3, int(length / (size * 0.42)))
    for i in range(n):
        f = (i + 0.5) / n
        p = at(f)
        side = 1 if i % 2 else -1
        a = rnd.uniform(0, math.tau)
        out = Vector((math.cos(a), 0, math.sin(a)))
        d = (out * 0.85 + Vector((0, -0.45, 0))).normalized()
        s = size * (1 - f * 0.35) * rnd.uniform(0.85, 1.1)
        leaf(bag(colors[(i + seed) % len(colors)]), p, d, s, s * 0.5, 'heart', up=(out * -0.3 + UP).normalized(), arch=0.2, fold=0.25, n=4, th=0.003)


def bloom(bag, c, r, petal, heart, n=5, up=UP, cup=0.5, seed=0):
    """Une fleur simple : des pétales ronds en coupe autour d'un cœur."""
    up = Vector(up).normalized()
    _, s, nn = frame(up, (1, 0, 0.3))
    for i in range(n):
        a = math.tau * i / n + seed
        out = (s * math.cos(a) + nn * math.sin(a))
        d = (out + up * cup).normalized()
        leaf(bag(petal), Vector(c) + out * r * 0.15, d, r, r * 0.42, 'round', up=(up - out * cup).normalized(), arch=-0.1, fold=-0.15, n=4, th=0.003)
    ellipsoid_bm(bag(heart), Vector(c) + up * r * 0.12, (r * 0.22, r * 0.22, r * 0.22), d=up, seg=6)


def orchid(bag, x, y, z, pink=True, pot_=True, seed=0):
    """Une orchidée phalaenopsis : un petit pot, trois feuilles larges et charnues, une hampe arquée tenue par un tuteur, des fleurs plates
    à cinq pétales et un labelle, deux boutons au bout."""
    rnd = random.Random(seed)
    if pot_:
        pot(x, y, z, 0.075, 0.11)
    b = Vector((x, y + 0.1, z))
    for k in range(3):
        a = k * 2.2 + seed
        d = Vector((math.cos(a), 0.35, math.sin(a))).normalized()
        leaf(bag(G_LEAF if k % 2 else 0x3f8a52), b, d, 0.15, 0.04, 'strap', arch=0.35, fold=0.25, n=5, th=0.006)
    # le tuteur, la hampe qui monte puis s'arque vers l'avant
    tube_bm(bag(0x8a6240), [(x - 0.01, y + 0.08, z), (x - 0.01, y + 0.36, z)], 0.004, seg=4)
    pts = [Vector((x, y + 0.1, z)), Vector((x + 0.005, y + 0.22, z)), Vector((x + 0.02, y + 0.33, z)), Vector((x + 0.07, y + 0.37, z + 0.01)), Vector((x + 0.12, y + 0.34, z + 0.02))]
    tube_bm(bag(0x4c7a44), pts, 0.004, 0.003, seg=4)
    petal, lip = (0xf2cfe0, 0xd85a8a) if pink else (0xc785b8, 0xf2d24a)
    for k, f in enumerate((0.5, 0.68, 0.85)):
        i = int(f * (len(pts) - 1))
        p = pts[i].lerp(pts[min(i + 1, len(pts) - 1)], f * (len(pts) - 1) - i)
        face = Vector((0.6, -0.2, 0.8)).normalized()
        bloom(bag, p + face * 0.01, 0.034, petal, lip, n=5, up=face, cup=0.15, seed=k)
    for k in range(2):
        ellipsoid_bm(bag(0xe0b8cc if pink else 0xb47aa8), pts[-1] + Vector((0.012 * k, -0.012 * k, 0.005)), (0.012, 0.01, 0.01), d=(1, 0, 0), seg=6)


def succulents(bag, x, y, z, seed=0):
    """Deux petits pots de succulentes : une echeveria bleutée et une plus petite, vert tendre."""
    pot(x, y, z, 0.09, 0.1)
    rosette(bag, (x, y + 0.095, z), 0.075, 12, [0x9cb89a, 0xa9c4a4, 0x8aa88a], seed=seed)
    pot(x + 0.2, y, z + 0.05, 0.07, 0.08, color=TERRA_D)
    rosette(bag, (x + 0.2, y + 0.075, z + 0.05), 0.055, 10, [G_LIGHT, 0x9ccf8a, 0x7ab868], seed=seed + 1)

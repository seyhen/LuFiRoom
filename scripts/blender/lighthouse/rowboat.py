"""La barque du pêcheur : une coque en U à étrave pointue (proue vers +x), bordée à clin (trois lisses sur chaque flanc, la plus haute
crème), un plat-bord de chêne, un tableau arrière, deux bancs sur leurs équerres, deux tolets de fer, le fond clair ; à la proue une
lanterne de laiton sur son socle (la flamme est dans le TSX) et un cordage lové ; à la poupe une caisse de poissons dont deux dépassent,
une écope de fer-blanc. Le pêcheur, ses avirons et ses jambes sont dans le TSX. Origine : le centre de la coque, la quille à y = 0."""
from _lib import *
from gummy import _mesh_obj, _keep
HULL, HULL_IN, STRAKE, WALE = 0x2b6f8a, 0xe8dcc6, 0x235b74, 0xc9a35a
reset()
X0, X1 = -0.95, 0.95
NS, NP = 28, 18

def width(x):
    if x >= -0.1:
        u = (x + 0.1) / 1.05
        return max(0.012, 0.42 * (1 - u ** 2.2))
    return 0.42 - 0.12 * ((-0.1 - x) / 0.85) ** 2

def sheer(x):
    return 0.27 + 0.1 * (x / 0.95) ** 2 if x > 0 else 0.27 + 0.03 * (x / 0.95) ** 2

def keel(x):
    return 0.14 * (x / 0.95) ** 3 if x > 0 else 0.04 * (-x / 0.95) ** 2

def pt(x, phi, inset=0.0, lift=0.0):
    w = max(0.006, width(x) - inset)
    yk, h = keel(x) + lift, sheer(x)
    return (x, yk + (h - yk) * (1 - math.cos(phi)) * 1.0, w * math.sin(phi))

def surface(name, verts, faces, color, ref, kind=None):
    bm = bmesh.new()
    vs = [bm.verts.new(Vector((v[0], -v[2], v[1]))) for v in verts]
    for f in faces:
        P = [Vector(verts[i]) for i in f]
        c = sum(P, Vector()) / len(P)
        n = (P[1] - P[0]).cross(P[2] - P[0])
        if len(P) > 3:
            n += (P[2] - P[0]).cross(P[3] - P[0])
        if n.length < 1e-12:
            continue
        idx = list(f) if n.dot(ref(c)) >= 0 else list(f)[::-1]
        try:
            bm.faces.new([vs[i] for i in idx])
        except ValueError:
            pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)

phis = [-PI2 + PI * j / (NP - 1) for j in range(NP)]
xs = [X0 + (X1 - X0) * i / (NS - 1) for i in range(NS)]
def grid(inset, lift):
    V = [pt(x, p, inset, lift) for x in xs for p in phis]
    F = [(i * NP + j, (i + 1) * NP + j, (i + 1) * NP + j + 1, i * NP + j + 1) for i in range(NS - 1) for j in range(NP - 1)]
    return V, F
V, F = grid(0.0, 0.0)
surface('coque', V, F, HULL, lambda c: Vector((c[0] * 0.2, c[1] - 0.2, c[2])), kind='wood')
V, F = grid(0.04, 0.035)
surface('doublure', V, F, HULL_IN, lambda c: Vector((0, 0.2 - c[1], -c[2])), kind='wood')
# le plat-bord : une bande entre le haut de la coque et celui de la doublure, de chaque côté
for s in (-1, 1):
    ph = s * PI2
    V = [pt(x, ph, 0.0, 0.0) for x in xs] + [pt(x, ph, 0.04, 0.035) for x in xs]
    V = [(a, b + 0.012, c) for a, b, c in V]
    F = [(i, i + 1, NS + i + 1, NS + i) for i in range(NS - 1)]
    surface('platbord', V, F, WALE, lambda c: Vector((0, 1, 0)), kind='wood')
    rim = [pt(x, ph, 0.02, 0.0) for x in xs]
    tube('liston', [(a, b + 0.012, c) for a, b, c in rim], 0.017, WALE, seg=8, kind='wood')
# le bordé à clin : trois lisses, la haute en crème
for s in (-1, 1):
    for k, (f, col, r) in enumerate(((0.33, STRAKE, 0.011), (0.62, STRAKE, 0.011), (0.88, CREAM, 0.013))):
        pts = []
        for x in xs[2:-3]:
            p = pt(x, s * PI2 * f, -0.007, 0)
            pts.append(p)
        tube('lisse', pts, r, col, seg=6, kind='wood')
# le tableau arrière
rbox('tableau', (0.045, 0.24, 0.6), (-0.955, 0.21, 0), HULL, r=0.018, seg=3, kind='wood')
rbox('tableau_c', (0.05, 0.03, 0.6), (-0.957, 0.3, 0), WALE, r=0.012, seg=3, kind='wood')
# les bancs, sur leurs équerres
for x, y, wd in ((0.0, 0.17, 0.7), (-0.55, 0.19, 0.64)):
    rbox('banc', (0.14, 0.03, wd), (x, y, 0), OAK_P, r=0.012, seg=3, kind='wood')
    for s in (-1, 1):
        rbox('equerre', (0.05, 0.1, 0.04), (x, y - 0.06, s * (wd / 2 - 0.045)), OAK_D, r=0.012, seg=2, kind='wood')
# les tolets : un socle et un fer en U
for s in (-1, 1):
    rbox('socle_t', (0.09, 0.05, 0.05), (0, 0.285, s * 0.42), OAK_D, r=0.015, seg=3, kind='wood')
    cyl('tolet', 0.02, 0.1, (0, 0.33, s * 0.42), IRON, seg=8, kind='metal')
    torus('anneau', 0.03, 0.008, (0, 0.375, s * 0.42), IRON, rot=(PI2, 0, 0), seg=12, minor=5, kind='metal')
# la lanterne de proue : socle, quatre montants, toit, anse (la flamme est dans le TSX, y = 0,21)
LX = 0.7
cyl('lant_socle', 0.052, 0.06, (LX, 0.12, 0), IRON, seg=12, bevel=0.01, kind='metal')
for i in range(4):
    a = i * PI2 + PI / 4
    cyl('montant', 0.006, 0.1, (LX + math.cos(a) * 0.04, 0.21, math.sin(a) * 0.04), BRASS, seg=5, kind='metal')
cyl('lant_toit', 0.05, 0.035, (LX, 0.285, 0), BRASS, r_top=0.022, seg=12, bevel=0.006, kind='metal')
torus('lant_anse', 0.03, 0.006, (LX, 0.32, 0), BRASS, rot=(0, 0, 0), seg=12, minor=5, kind='metal')
# le cordage lové à la proue
for i in range(3):
    torus('tour', 0.075 - i * 0.006, 0.02, (0.5, 0.085 + i * 0.03, 0.12), ROPE if i % 2 == 0 else ROPE_D, seg=16, minor=6, kind='knit')
# la caisse de poissons à la poupe
rbox('caisse', (0.3, 0.12, 0.2), (-0.74, 0.14, 0.02), OAK_D, r=0.03, seg=3, kind='wood')
rbox('caisse_c', (0.24, 0.02, 0.15), (-0.74, 0.205, 0.02), 0xd9cdb4, r=0.01, seg=2, kind='wood')
ell('poisson', (0.075, 0.025, 0.03), (-0.76, 0.225, 0.0), 0xb8c4d2, rot=(0, 0.2, 0), seg=12)
ell('poisson2', (0.07, 0.022, 0.028), (-0.7, 0.228, 0.05), 0xa4b4c6, rot=(0, -0.3, 0), seg=12)
ell('queue', (0.025, 0.02, 0.006), (-0.67, 0.22, 0.07), 0x8da0b6, rot=(0, -0.3, 0), seg=6)
# une écope de fer-blanc dans le fond
cyl('ecope', 0.05, 0.08, (-0.38, 0.1, -0.2), 0xc8ccd2, r_top=0.062, seg=14, bevel=0.006, kind='metal')
rbox('ecope_m', (0.1, 0.018, 0.025), (-0.3, 0.13, -0.2), 0xb4b8be, r=0.008, seg=2, kind='metal')
save('rowboat', bake=256, normal=0.4, pattern=0.25, bake_ao=0.4)

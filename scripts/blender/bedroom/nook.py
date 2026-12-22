"""Le coin lecture (repère du monde, comme ReadingNook.tsx) : un gros pouf-poire en velours menthe d'une seule peau, ses coutures et sa
poignée, un plaid crème à carreaux jeté dessus, un coussin étoile et un coussin rose ; le tabouret trépied en bois tourné, la soucoupe de
la bougie ; par terre le goûter de l'ours (théière, deux tasses, assiette de biscuits). La bougie et le diffuseur (posés sur le tabouret, dessus à
y = 0,525) restent dans le TSX."""
from _lib import *
import math
from mathutils import Matrix, Vector

reset()
V, VD, VS = 0x9fd9c6, 0x6fbca6, 0x5aa892
G = Grp((1.92, 0, 1.02), -0.5)
# --- le pouf : un corps en poire, affaissé, le creux de l'assise (un volume retiré après la fusion), le dossier qui remonte
body = meld([
    ell('p', (0.60, 0.27, 0.56), G.p((0.02, 0.25, 0)), V, rot=G.r(), seg=28),
    ell('p', (0.36, 0.40, 0.48), G.p((-0.24, 0.46, 0)), V, rot=G.r((0, 0, 0.2)), seg=28),
    ell('p', (0.17, 0.16, 0.20), G.p((-0.33, 0.83, 0)), V, rot=G.r((0, 0, 0.3)), seg=20),
    ell('p', (0.30, 0.17, 0.17), G.p((0.12, 0.40, 0.33)), V, rot=G.r((0, 0.25, 0)), seg=20),
    ell('p', (0.30, 0.17, 0.17), G.p((0.12, 0.40, -0.33)), V, rot=G.r((0, -0.25, 0)), seg=20),
], 0.035, 9, None, 'fabric')
# on écrase l'assise : les sommets au-dessus d'un bol descendent
inv = G.M.transposed()
import bmesh
for v in body.data.vertices:
    w = Vector((v.co.x, v.co.z, -v.co.y))
    l = inv @ (w - G.pos)
    k = math.exp(-(((l.x - 0.16) / 0.26) ** 2 + (l.z / 0.27) ** 2))
    if l.y > 0.2:
        v.co.z -= 0.13 * k * min(1.0, (l.y - 0.2) / 0.12)
    if v.co.z < 0.012:
        v.co.z = 0.012


def velvet(x, y, z):
    l = inv @ (Vector((x, y, z)) - G.pos)
    return mix(mix(VD, V, y / 0.30), 0xb9e8da, (y - 0.45) / 0.5)


paint(body, velvet)

# --- le plaid à carreaux jeté sur l'épaule arrière-gauche : il suit la peau (rayon lancé vers elle)
from mathutils.bvhtree import BVHTree
import bpy
bm = bmesh.new(); bm.from_mesh(body.data); bvh = BVHTree.FromBMesh(bm)


def on_skin(l, off):
    """Le point de la peau du pouf sous (l.x, l.z), vu du dessus et du dehors, décalé de `off`."""
    o = Vector((-0.10, 0.12, 0.0))
    d = (Vector(l) - o).normalized()
    a, b = Vector(G.p(tuple(o + d * 1.6))), Vector(G.p(tuple(o)))
    hit = bvh.ray_cast(T2B @ a, (T2B @ (b - a)).normalized())
    p, n = hit[0], hit[1]
    if p is None:
        return Vector(G.p(l))
    q = p + n * off
    return Vector((q.x, q.z, -q.y))


# le passepoil du bas, les huit coutures des quartiers, l'anse au sommet : ils courent sur la peau
pts = [tuple(on_skin((0.62 * math.cos(t), 0.13, 0.62 * math.sin(t)), 0.004)) for t in [math.tau * i / 40 for i in range(40)]]
tube('passepoil', pts + pts[:2], 0.02, VS, seg=7, cap=False, kind='fabric')
for q in range(8):
    a = q * math.tau / 8 + 0.2
    pts = []
    for i in range(15):
        e = 0.05 + 1.25 * i / 14
        pts.append(tuple(on_skin((-0.10 + math.cos(a) * math.cos(e), 0.12 + math.sin(e), math.sin(a) * math.cos(e)), 0.0)))
    tube('couture', pts, 0.011, VS, seg=5, cap=False, kind='fabric')
top = on_skin((-0.36, 1.2, 0), 0.0)
tube('anse', [(top.x + 0.10 * math.cos(PI * k / 8) * G.M[0][2], top.y - 0.015 + 0.10 * math.sin(PI * k / 8), top.z + 0.10 * math.cos(PI * k / 8) * G.M[2][2]) for k in range(9)], 0.024, VS, seg=8, kind='fabric')


def throw(u, v):
    # une bande qui part de derrière le dossier, passe dessus et tombe sur le côté visible (+z local)
    t = -0.55 + 1.95 * v
    x = -0.36 + 0.36 * (u - 0.5) + 0.20 * v
    l = (x * 1.0, 0.12 + 0.9 * math.cos(t), 0.9 * math.sin(t))
    p = on_skin(l, 0.026 + 0.012 * math.sin(u * 17 + v * 3))
    p.y = max(p.y, 0.03)
    return p


def tartan(u, v):
    a, b = abs((u * 4) % 1 - 0.5) * 2, abs((v * 11) % 1 - 0.5) * 2
    c = 0xfff4e4
    if a < 0.34:
        c = mix(c, 0xf3afc6, 0.55)
    if b < 0.34:
        c = mix(c, 0xcdbcf0, 0.6)
    return c


sheet('jete', lambda u, v: throw(1 - u, v), 22, 44, colorfn=tartan, kind='knit')
for u in (0, 1):
    tube('jete_bord', [tuple(throw(u, k / 30)) for k in range(31)], 0.014, 0xf0dccb, seg=6, kind='knit')
for i in range(5):
    p = throw(0.04 + 0.92 * i / 4, 1)
    ell('gland', (0.026, 0.034, 0.026), (p.x, max(0.036, p.y - 0.02), p.z), 0xf3afc6, seg=10, kind='knit')

# --- le coussin rose dans le creux, le coussin étoile contre le dossier
g = Grp(G.p((-0.07, 0.64, -0.10)))
g.M = G.M @ Matrix.Rotation(PI2 - 0.2, 3, 'Y') @ Matrix.Rotation(-0.55, 3, 'X') @ Matrix.Rotation(0.15, 3, 'Z')
pillow('coussin', 0.40, 0.40, 0.17, g, 0xf7c0d2, BLUSH_D, n=14)
k = Grp(g.p((0, 0, 0.083))); k.M = g.M
dome('coussin_coeur', heart_pts(0.07), 0.02, k, 0xfff4ee, 'fabric', back=False, rings=3)
g = Grp(G.p((0.24, 0.47, 0.18)))
g.M = G.M @ Matrix.Rotation(PI2 - 0.9, 3, 'Y') @ Matrix.Rotation(-0.95, 3, 'X')
dome('etoile', star_pts(0.19, 0.115, round_=3), 0.062, g, BUTTER, 'fabric', rings=5)

# --- le tabouret : une assise tournée au chant roulé, un creux, trois pieds galbés, une entretoise à perles
SX, SZ = 2.82, 0.5
lathe('assise', [(0.001, 0.455), (0.20, 0.455), (0.262, 0.47), (0.282, 0.492), (0.272, 0.516), (0.245, 0.525), (0.001, 0.525)], (SX, 0, SZ), 0xf0cfa6, seg=40, kind='wood')
torus('assise_jonc', 0.262, 0.012, (SX, 0.472, SZ), WOOD_LEG, seg=40, minor=6)
for i in range(3):
    a = i * math.tau / 3 + 0.6
    c, s = math.cos(a), math.sin(a)
    tube('pied', [(SX + r * c, y, SZ + r * s) for r, y in ((0.13, 0.47), (0.17, 0.33), (0.20, 0.18), (0.235, 0.03))], 0.032, WOOD_LEG, seg=10, kind='wood_v')
    ell('patin', (0.04, 0.026, 0.04), (SX + 0.237 * c, 0.026, SZ + 0.237 * s), PLUM, seg=12)
    ell('perle', (0.043, 0.036, 0.043), (SX + 0.195 * c, 0.21, SZ + 0.195 * s), BUTTER, seg=12)
torus('entretoise', 0.195, 0.015, (SX, 0.21, SZ), WOOD_LEG, seg=32, minor=8, kind='wood')
# un petit napperon crocheté sous le diffuseur, la soucoupe de la bougie
for i in range(12):
    a = i * math.tau / 12
    ell('napperon', (0.04, 0.004, 0.04), (2.72 + 0.135 * math.cos(a), 0.527, 0.42 + 0.135 * math.sin(a)), 0xfff4ee, seg=10)
ell('napperon_c', (0.145, 0.006, 0.145), (2.72, 0.527, 0.42), 0xfff4ee, seg=24)
lathe('soucoupe', [(0.001, 0.0), (0.06, 0.0), (0.085, 0.012), (0.082, 0.016), (0.06, 0.006), (0.001, 0.005)], (2.95, 0.526, 0.64), LILAC, seg=24)

# --- par terre, le goûter de l'ours : une assiette de biscuits, une petite théière et deux tasses
P = (1.66, 0.0, 2.74)
lathe('assiette', [(0.001, 0.012), (0.09, 0.012), (0.12, 0.02), (0.165, 0.036), (0.168, 0.042), (0.16, 0.042), (0.12, 0.028), (0.001, 0.024)], P, 0xfff4ee, seg=32)
torus('assiette_filet', 0.163, 0.006, (P[0], 0.041, P[2]), 0xf08fae, seg=32, minor=5)
for x, z, y, r in ((-0.045, 0.03, 0.038, 0.2), (0.05, 0.045, 0.038, 1.1), (0.01, -0.045, 0.038, 2.0), (0.01, 0.015, 0.066, 0.7)):
    cyl('biscuit', 0.052, 0.024, (P[0] + x, y, P[2] + z), 0xe2ae78, rot=(0.06, r, 0), seg=18, bevel=0.009)
    for j in range(4):
        a = r + j * 1.7
        ell('pepite', (0.009, 0.006, 0.009), (P[0] + x + 0.028 * math.cos(a), y + 0.013, P[2] + z + 0.028 * math.sin(a)), 0x7a5a52, seg=6)
T = (1.32, 0.0, 2.62)
lathe('theiere', [(0.001, 0), (0.06, 0), (0.07, 0.012), (0.108, 0.06), (0.11, 0.095), (0.085, 0.14), (0.055, 0.158), (0.001, 0.16)], T, LILAC, seg=28)
lathe('theiere_c', [(0.062, 0.152), (0.066, 0.162), (0.045, 0.182), (0.001, 0.19)], T, 0xfff4ee, seg=22)
ell('theiere_b', (0.018, 0.018, 0.018), (T[0], 0.205, T[2]), 0xf08fae, seg=10)
g = Grp(T, -0.5)
tube('theiere_bec', [g.p(v) for v in ((0.09, 0.065, 0), (0.135, 0.085, 0), (0.158, 0.135, 0))], 0.017, LILAC, seg=8)
tube('theiere_anse', [g.p((-0.095 - 0.062 * math.sin(PI * i / 10), 0.04 + 0.085 * i / 10, 0)) for i in range(11)], 0.012, LILAC_D, seg=7)
dome('theiere_coeur', heart_pts(0.036), 0.012, Grp((T[0] + 0.108 * 0.7071, 0.078, T[2] + 0.108 * 0.7071), PI / 4), 0xf08fae, back=False, rings=2)
for x, z, c in ((1.95, 2.90, 0xf7c0d2), (1.44, 2.95, MINT_L)):
    lathe('tasse', [(0.001, 0), (0.036, 0), (0.04, 0.008), (0.06, 0.05), (0.064, 0.072), (0.058, 0.074), (0.05, 0.056), (0.001, 0.056)], (x, 0.008, z), c, seg=22)
    cyl('the', 0.05, 0.006, (x, 0.068, z), 0xc98a62, seg=16)
    lathe('soucoupe', [(0.001, 0), (0.06, 0), (0.09, 0.014), (0.086, 0.018), (0.001, 0.010)], (x, 0.0, z), 0xfff4ee, seg=22)
    torus('tasse_anse', 0.022, 0.007, (x + 0.05, 0.048, z - 0.05), c, rot=(0, PI / 4, 0), seg=12, minor=6)
finish('nook', 256)

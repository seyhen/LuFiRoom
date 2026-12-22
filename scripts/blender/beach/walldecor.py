"""Les murs du bungalow, en repère monde : le filet de pêcheur et ses flotteurs, la tenture de macramé, les deux chapeaux de paille, le cadre
de bois flotté du miroir (mur de gauche, face à +x) et la bouée de sauvetage (mur du fond, face à +z). Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

ROPE, ROPE_D, DRIFT, DRIFT_D, WOOD, STRAW, STRAW_D = 0xe6d5b0, 0xc4a878, 0xcfbb9f, 0xa8927a, 0xb98a5e, 0xecca92, 0xcfa468
CORAL, TURQ, SEAG, NAVY, LINEN, PINK, BUTTER = 0xf08a76, 0x3fb8b0, 0xa8dccb, 0x2f4a6b, 0xf7f1e6, 0xf7c3b4, 0xf6d071
LEFT = (0, PI2, 0)
reset()

# --- le filet : des losanges qui pendent d'une branche, une corde de lest, trois boules de verre dans leur résille, une étoile, un coquillage
st = mark()
o = tube('branche', [(-0.62, 0.0, 0.03), (-0.25, 0.022, 0.035), (0.2, -0.008, 0.03), (0.62, 0.02, 0.035)], 0.026, DRIFT, seg=10, r_end=0.019, steps=6)
jitter(o, 0.006, 14)
for x in (-0.36, 0.33):
    bar('rameau', (x, 0.01, 0.035), (x + 0.07, 0.06, 0.05), 0.012, DRIFT_D, seg=8, r_end=0.006)
for x in (-0.45, 0.45):
    rope('attache', [(x, 0.03, 0.03), (x * 0.5, 0.13, 0.012), (0, 0.2, 0.012)], 0.008, ROPE, ROPE_D, pitch=0.03)
ell('clou', (0.02, 0.02, 0.016), (0, 0.205, 0.016), WOOD, seg=12)
NX, NY = 7, 6
sag = lambda x, v: -0.03 - v * (0.5 + 0.2 * math.cos(x / 0.54 * PI2)) 
pt = lambda i, j: ((-0.54 + 1.08 * i / NX) * (1 - 0.1 * j / NY), sag(-0.54 + 1.08 * i / NX, j / NY), 0.03 + 0.018 * math.sin(i * 1.3 + j))
for j in range(NY):
    for i in range(NX + 1):
        x0 = i - (0.5 if j % 2 else 0)
        for dx in (-0.5, 0.5):
            a, b = x0, x0 + dx
            if min(a, b) < 0 or max(a, b) > NX:
                continue
            p, q = pt(a, j), pt(b, j + 1)
            tube('fil', [p, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 0.008, p[2] + 0.004), q], 0.0085, ROPE, seg=4, steps=1)
            ell('noeud', (0.0155, 0.0155, 0.0155), q, ROPE_D, seg=6)
rope('lest', [pt(i, NY) for i in range(NX + 1)], 0.014, ROPE, ROPE_D, pitch=0.045)
for i in range(1, NX):
    p = pt(i, NY)
    cyl('liege', 0.026, 0.045, (p[0], p[1] - 0.002, p[2]), 0xd9a878, rot=(0, 0, PI2), seg=12, bevel=0.008)
for (x, y, r, c) in ((-0.36, -0.36, 0.085, SEAG), (0.08, -0.52, 0.1, TURQ), (0.4, -0.3, 0.075, 0xf3b49a)):
    ell('verre', (r, r, r), (x, y, 0.045 + r * 0.7), c, seg=22)
    ell('eclat', (r * 0.2, r * 0.26, r * 0.08), (x + r * 0.36, y + r * 0.45, 0.045 + r * 1.42), mix(c, 0xffffff, 0.75), seg=10, rot=(0, 0, 0.5))
    for ry in (0, PI2):
        torus('resille', r * 1.02, 0.0075, (x, y, 0.045 + r * 0.7), ROPE, rot=(0, ry, 0) if ry else (PI2, 0, 0), seg=18, minor=4)
    torus('resille', r * 1.02, 0.0075, (x, y, 0.045 + r * 0.7), ROPE, seg=18, minor=4)
    ell('noeud', (0.02, 0.018, 0.02), (x, y + r + 0.006, 0.045 + r * 0.7), ROPE_D, seg=8)
star((-0.1, -0.3, 0.05), 0.105, CORAL, rot=(PI2, 0.3, 0))
scallop((0.27, -0.62, 0.05), 0.05, rot=(PI2, 0.2, 0))
xf(st, (-2.985, 3.28, 1.55), LEFT)

# --- le macramé : une baguette à boules, des cordons noués en pointe, des perles, trois gros glands
st = mark()
bar('baguette', (-0.5, 0, 0.035), (0.5, 0, 0.035), 0.02, DRIFT, seg=10)
for s in (-1, 1):
    ell('boule', (0.034, 0.034, 0.034), (s * 0.51, 0, 0.035), WOOD, seg=14)
    rope('suspente', [(s * 0.46, 0.02, 0.035), (s * 0.24, 0.13, 0.02), (0, 0.22, 0.016)], 0.009, ROPE, ROPE_D, pitch=0.03)
ell('clou', (0.02, 0.02, 0.016), (0, 0.225, 0.016), WOOD, seg=12)
N = 13
xs = [-0.42 + 0.84 * i / (N - 1) for i in range(N)]
end = lambda x: -0.44 + abs(x) * 0.62
for i, x in enumerate(xs):
    tube('cordon', [(x, 0.0, 0.05), (x + 0.004, end(x) * 0.5, 0.045), (x, end(x), 0.045)], 0.0125, ROPE if i % 2 else 0xeee0c0, seg=6, steps=3)
    torus('boucle', 0.026, 0.011, (x, 0, 0.035), ROPE, rot=(0, 0, PI2), seg=12, minor=6)
    # la frange : le fil s'épaissit, puis finit rond
    L = 0.2 + 0.12 * (1 - abs(x) / 0.42)
    lathe('frange', [(0.001, -L), (0.019, -L + 0.012), (0.021, -L + 0.06), (0.012, -0.012), (0.001, 0)], (x, end(x), 0.045), ROPE if i % 2 else 0xeee0c0, seg=8)
    ell('nouet', (0.022, 0.017, 0.02), (x, end(x), 0.047), ROPE_D, seg=8)
for k in range(1, 5):  # le losange noué au milieu : des noeuds en V, deux rangs
    for s in (-1, 1):
        ell('noeud', (0.023, 0.016, 0.017), (s * 0.07 * (k - 0.5), -0.09 - 0.0 - 0.035 * (4 - k) , 0.056), ROPE_D, seg=8)
        ell('noeud', (0.023, 0.016, 0.017), (s * 0.07 * (k - 0.5), -0.24 + 0.035 * (k - 4) * -1 - 0.1 , 0.056), ROPE_D, seg=8)
ell('grosse_perle', (0.042, 0.042, 0.036), (0, -0.2, 0.066), CORAL, seg=18)
for s in (-1, 1):
    ell('perle', (0.027, 0.027, 0.024), (s * 0.14, -0.2, 0.06), TURQ, seg=14)
    ell('perle', (0.022, 0.022, 0.02), (s * 0.28, -0.13, 0.06), BUTTER, seg=14)
    tassel('gland', (s * 0.51, -0.03, 0.035), 0.19, 0.03, CORAL, BUTTER)
xf(st, (-2.985, 3.0, -0.3), LEFT)

# --- les chapeaux de paille : des anneaux tressés empilés, la calotte ronde, un ruban et son noeud à pans
def hat(z, y, band, tilt, flower):
    st = mark()
    prof = [(0.292, 0.032), (0.27, 0.018), (0.246, 0.008), (0.222, 0.002), (0.198, 0.0), (0.174, 0.003), (0.156, 0.014), (0.15, 0.036), (0.147, 0.06), (0.143, 0.084), (0.134, 0.108), (0.118, 0.129), (0.096, 0.144), (0.07, 0.153), (0.044, 0.157), (0.018, 0.158)]
    for i, (R, h) in enumerate(prof):
        pts = []
        n = 32
        for j in range(n):
            a = math.tau * j / n
            w = 0.018 * math.sin(a * 3 + 0.6) * max(0, (R - 0.17) / 0.12) ** 1.5
            pts.append((math.cos(a) * R, h + w, math.sin(a) * R))
        tube('natte', pts, 0.0145, STRAW if i % 2 else mix(STRAW, STRAW_D, 0.5), seg=4, closed=True, steps=1)
    torus('ruban', 0.153, 0.02, (0, 0.036, 0), band, seg=28, minor=6)
    torus('ruban', 0.151, 0.018, (0, 0.058, 0), mix(band, 0xffffff, 0.12), seg=28, minor=6)
    # le noeud, vers la caméra (côté +x une fois au mur)
    for s in (-1, 1):
        ell('coque', (0.05, 0.03, 0.017), (s * 0.052, 0.062, 0.172), band, rot=(0, 0, s * 0.35), seg=14)
        rbox('pan', (0.034, 0.012, 0.13), (s * 0.03, 0.028, 0.225), band, r=0.005, rot=(0.12, s * 0.35, 0), seg=2)
    ell('coeur', (0.023, 0.023, 0.018), (0, 0.055, 0.18), mix(band, 0x000000, 0.12), seg=12)
    if flower:
        for k in range(6):
            a = math.tau * k / 6
            ell('petale', (0.03, 0.012, 0.03), (0.115 + math.cos(a) * 0.034, 0.085 + 0.0 * k, 0.115 + math.sin(a) * 0.034), 0xfff4e6, seg=10)
        ell('pistil', (0.019, 0.018, 0.019), (0.115, 0.094, 0.115), BUTTER, seg=10)
    # au mur : le dessus de la calotte vers +x, le bas vers le sol
    xf(st, (-2.955, y, z), (0, 0, -PI2 + tilt))
    bar('patere', (-2.99, y + 0.17, z), (-2.93, y + 0.19, z), 0.016, WOOD, seg=10)
hat(-1.98, 2.5, CORAL, 0.16, False)
hat(-1.36, 2.3, TURQ, 0.2, True)

# --- le miroir : un soleil de bois flotté autour d'une couronne de corde, trois coquillages (le verre est dans le TSX)
st = mark()
R_ = rnd(4)
for k in range(26):
    a = math.tau * k / 26
    L = 0.12 + 0.05 * R_.random() + (0.03 if k % 2 else 0)
    r0 = 0.2
    c = mix(DRIFT, [0xe9dcc4, DRIFT_D, WOOD][k % 3], 0.45)
    z = 0.02 + 0.012 * (k % 2)
    o = bar('bois', (math.cos(a) * r0, math.sin(a) * r0, z), (math.cos(a + 0.05 * (R_.random() - 0.5)) * (r0 + L), math.sin(a) * (r0 + L), z), 0.022, c, seg=7, r_end=0.013)
    ell('bout', (0.0145, 0.0145, 0.0145), (math.cos(a) * (r0 + L), math.sin(a) * (r0 + L), z), c, seg=8)
cyl('fond', 0.22, 0.02, (0, 0, 0.012), DRIFT_D, rot=(PI2, 0, 0), seg=32)
rope('couronne', [(math.cos(math.tau * k / 24) * 0.214, math.sin(math.tau * k / 24) * 0.214, 0.046) for k in range(25)], 0.022, ROPE, ROPE_D, pitch=0.075, seg=6)
scallop((-0.15, -0.19, 0.06), 0.052, PINK, 0xf08a76, rot=(PI2, -0.6, 0))
star((0.0, -0.245, 0.066), 0.06, BUTTER, 0xfff4e6, rot=(PI2, 0.2, 0), nseg=40)
scallop((0.15, -0.19, 0.06), 0.052, 0xfde7da, 0xf7a993, rot=(PI2, 0.6, 0))
xf(st, (-2.985, 2.02, 1.32), LEFT)

# --- la bouée, mur du fond : un boudin crème, quatre manchons corail à ourlets, la corde en quatre festons, le crochet
st = mark()
torus('boudin', 0.25, 0.082, (0, 0, 0.085), LINEN, rot=(PI2, 0, 0), seg=36, minor=14)
def band(a0, a1, r, c):
    rows = []
    for i in range(9):
        a = a0 + (a1 - a0) * i / 8
        rows.append([((0.25 + math.cos(b) * r) * math.cos(a), (0.25 + math.cos(b) * r) * math.sin(a), 0.085 + math.sin(b) * r) for b in (math.tau * j / 16 for j in range(16))])
    grid('manchon', rows, c, cap0=True, cap1=True)
for k in range(4):
    a = k * PI2 + 0.35
    band(a, a + 0.62, 0.0885, CORAL)
    for e in (a, a + 0.62):
        band(e - 0.028, e + 0.028, 0.0935, 0xd9705e)
    m = a + 0.31 + PI2 / 2
    P = []
    for j in range(9):
        q = -1 + 2 * j / 8
        ang = m + q * PI2 / 2
        P.append((math.cos(ang) * (0.345 + 0.035 * (1 - q * q)), math.sin(ang) * (0.345 + 0.035 * (1 - q * q)) - 0.012 * (1 - q * q), 0.105))
    rope('corde', P, 0.013, ROPE, ROPE_D, pitch=0.05)
    b = a + 0.31
    ell('oeillet', (0.026, 0.026, 0.022), (math.cos(b) * 0.345, math.sin(b) * 0.345, 0.105), ROPE_D, seg=12)
bar('crochet', (0, 0.17, 0.0), (0, 0.17, 0.2), 0.016, WOOD, seg=10)
ell('crochet_b', (0.024, 0.024, 0.02), (0, 0.17, 0.2), WOOD, seg=12)
xf(st, (-2.5, 3.0, -2.99))
vc('walldecor', ao=0.4, decimate=0.6)

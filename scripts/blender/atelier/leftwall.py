"""Tout ce qui est accroché au mur de gauche, en un modèle : la pendule de laiton, le panneau d'outils, le tableau de liège (son cadre, ses
punaises), l'étagère de pots et de plantes du bureau, les cadres de la galerie, l'étagère de tasses de la cuisine. Les images (liège,
illustrations) restent des plans peints en TSX. Repère : celui de la pièce ; le mur est à x = -2,995, tout regarde +x."""
from _lib import *

reset()
rnd = random.Random(11)
W = -2.995
FX = (0, 0, -PI / 2)  # l'axe y vers +x : un disque face à la pièce

# ---- la pendule : lunette de laiton bombée, cadran crème, chiffres d'encre, aiguilles, clé de remontage
cy, cz = 3.34, -2.42
lathe('boitier', [(0.001, 0), (0.3, 0), (0.335, 0.015), (0.345, 0.04), (0.325, 0.07), (0.295, 0.075), (0.285, 0.05), (0.001, 0.045)], (W, cy, cz), BRASS, rot=FX, seg=40, kind='metal')
cyl('cadran', 0.283, 0.012, (W + 0.05, cy, cz), CREAM, rot=FX, seg=36)
for i in range(12):
    a, big = i / 12 * math.tau, i % 3 == 0
    rbox('heure', (0.012, 0.07 if big else 0.042, 0.032 if big else 0.018), (W + 0.06, cy + math.cos(a) * 0.226, cz - math.sin(a) * 0.226), INK if big else 0x6a5a50, r=0.005, seg=1, rot=(-a, 0, 0))
for a, L, w in ((-0.95, 0.13, 0.026), (0.95, 0.2, 0.018)):
    rbox('aiguille', (0.01, L, w), (W + 0.07 + (0.006 if L > 0.15 else 0), cy + math.cos(a) * L * 0.42, cz - math.sin(a) * L * 0.42), INK, r=0.004, seg=1, rot=(-a, 0, 0))
ell('axe', (0.016, 0.024, 0.024), (W + 0.078, cy, cz), BRASS, seg=12, kind='metal')
torus('beliere', 0.05, 0.012, (W + 0.03, cy + 0.38, cz), BRASS, rot=(0, 0, PI / 2), seg=18, minor=8, kind='metal')

# ---- le panneau d'outils : planche, cadre, crochets ; ciseaux, équerre, ruban, ficelle, règle ; tablette et ses pots
ty, tz = 2.22, -2.2
rbox('panneau', (0.035, 0.62, 0.62), (W + 0.018, ty, tz), OAK_L, r=0.014, seg=3, kind='wood')
for s in (-1, 1):
    rbox('cadre_v', (0.055, 0.66, 0.04), (W + 0.027, ty, tz + s * 0.31), OAK_D, r=0.014, seg=3, kind='wood')
    rbox('cadre_h', (0.055, 0.04, 0.66), (W + 0.0285, ty + s * 0.31, tz), OAK_D, r=0.014, seg=3, kind='wood')
for z in (-0.2, 0.0, 0.2):
    link('crochet', (W + 0.02, ty + 0.2, tz + z), (W + 0.085, ty + 0.215, tz + z), 0.01, BRASS, seg=8)
# les ciseaux de tailleur (deux lames, deux anneaux de terre cuite)
zz = tz + 0.2
for s in (-1, 1):
    link('lame', (W + 0.055, ty + 0.05, zz - s * 0.004), (W + 0.055, ty - 0.12, zz - s * 0.03), 0.014, 0xaab0ba, r1=0.004, seg=6)
    torus('anneau', 0.034, 0.011, (W + 0.055, ty + 0.135, zz + s * 0.036), TERRA, rot=(0, 0, PI / 2), seg=18, minor=7)
    link('branche', (W + 0.055, ty + 0.105, zz + s * 0.028), (W + 0.055, ty + 0.05, zz), 0.011, TERRA, seg=6)
ell('vis', (0.012, 0.012, 0.012), (W + 0.07, ty + 0.05, zz), BRASS, seg=8, kind='metal')
# le rouleau de ruban et la pelote de ficelle
torus('ruban', 0.05, 0.024, (W + 0.062, ty + 0.13, tz), SAGE, rot=(0, 0, PI / 2), seg=22, minor=10)
ell('pelote', (0.05, 0.062, 0.062), (W + 0.075, ty + 0.1, tz - 0.2), 0xd9b27a, seg=16, kind='knit')
for k in (-0.5, 0.2, 0.9):
    torus('fil', 0.059, 0.0045, (W + 0.075, ty + 0.1, tz - 0.2), 0xb98a5a, rot=(k, 0, PI / 2 - 0.3), seg=20, minor=5)
rbox('regle', (0.01, 0.045, 0.4), (W + 0.045, ty - 0.07, tz - 0.09), OCHRE, r=0.004, seg=2, kind='wood')
for i in range(9):
    rbox('trait', (0.012, 0.018 if i % 2 else 0.028, 0.004), (W + 0.046, ty - 0.06, tz - 0.27 + i * 0.045), INK, r=0.001, seg=1)
rbox('tablette', (0.13, 0.03, 0.58), (W + 0.09, ty - 0.24, tz), OAK_D, r=0.012, seg=3, kind='wood')
cup_open(W + 0.095, ty - 0.225, tz - 0.17, 0.042, 0.085, PRUSS)
pencils(W + 0.095, ty - 0.225, tz - 0.17, 0.036, 0.085, rnd, n=5, L=0.14, brush=True)
cup_open(W + 0.095, ty - 0.225, tz, 0.036, 0.06, TERRA)
pencils(W + 0.095, ty - 0.225, tz, 0.03, 0.06, rnd, n=4, L=0.12)
for i, c in enumerate((OCHRE, TERRA, PRUSS)):
    link('tube', (W + 0.09, ty - 0.21, tz + 0.12 + i * 0.045), (W + 0.12, ty - 0.21, tz + 0.12 + i * 0.045), 0.014, c, seg=8)
    ell('tube_b', (0.026, 0.014, 0.014), (W + 0.085, ty - 0.21, tz + 0.12 + i * 0.045), CREAM, seg=8)

# ---- le tableau de liège : cadre de chêne à coins ronds, punaises en relief sur les cartes peintes, deux polaroids
by, bz, bw, bh = 1.95, -1.1, 1.5, 1.0
for s in (-1, 1):
    rbox('liege_h', (0.06, 0.062, bw + 0.03), (W + 0.03, by + s * (bh / 2 - 0.02), bz), OAK, r=0.022, seg=4, kind='wood_v')
    rbox('liege_v', (0.058, bh - 0.03, 0.062), (W + 0.03, by, bz + s * (bw / 2 - 0.02)), OAK, r=0.022, seg=4, kind='wood_v')
def cork(u, v):
    return by + (0.5 - v / 256) * 0.92, bz - (u / 384 - 0.5) * 1.42
for u, v, c in ((65, 26, 0xe0586e), (180, 34, 0x37a3b5), (300, 24, OCHRE), (170, 126, 0x37a3b5), (290, 166, 0xe0586e), (65, 166, OCHRE)):
    y, z = cork(u, v)
    ell('punaise', (0.018, 0.02, 0.02), (W + 0.056, y, z), c, seg=10)
for u, v, a, c in ((355, 205, 0.12, 0x8fb0d8), (208, 60, -0.1, BLUSH)):
    y, z = cork(u, v)
    rbox('polaroid', (0.008, 0.16, 0.135), (W + 0.05, y, z), WHITE, r=0.003, seg=1, rot=(a, 0, 0))
    rbox('photo', (0.008, 0.1, 0.108), (W + 0.053, y + 0.016, z), c, r=0.002, seg=1, rot=(a, 0, 0))
    ell('colline', (0.004, 0.028, 0.045), (W + 0.057, y - 0.012, z), SAGE, seg=10)
    ell('punaise', (0.018, 0.017, 0.017), (W + 0.066, y + 0.062, z), TERRA, seg=10)

# ---- l'étagère du bureau : planche épaisse sur trois équerres de laiton, pots de pinceaux, bocal, deux plantes grasses, livres debout
sy, sz = 2.75, -1.1
rbox('etagere', (0.32, 0.05, 1.44), (W + 0.165, sy, sz), OAK, r=0.02, seg=4, kind='wood_v')
for z in (-0.52, 0.0, 0.52):
    sweep('equerre', [(W + 0.02, sy - 0.24, sz + z), (W + 0.05, sy - 0.12, sz + z), (W + 0.24, sy - 0.03, sz + z)], 0.013, BRASS, seg=8, kind='metal')
    link('equerre_v', (W + 0.016, sy - 0.26, sz + z), (W + 0.016, sy - 0.02, sz + z), 0.013, BRASS, seg=8)
t = sy + 0.025
x = W + 0.17
cup_open(x, t, sz - 0.58, 0.058, 0.14, TERRA)
pencils(x, t, sz - 0.58, 0.05, 0.14, rnd, n=7, L=0.24, brush=True)
for i, (h, c) in enumerate(((0.2, PRUSS), (0.23, OCHRE), (0.18, BLUSH), (0.21, SAGE))):
    rbox('livre', (0.16, h, 0.04), (x, t + h / 2, sz - 0.42 + i * 0.045), c, r=0.008, seg=2, kind='leather')
    rbox('titre', (0.006, 0.03, 0.026), (x + 0.081, t + h * 0.72, sz - 0.42 + i * 0.045), CREAM, r=0.002, seg=1)
# une plante grasse en rosette dans son pot sauge
def rosette(px, py, pz, r, c1, c2):
    for ring, (n, rr, up, L) in enumerate(((9, 0.55, 0.25, 1.0), (7, 0.35, 0.7, 0.8), (4, 0.15, 1.4, 0.6))):
        for i in range(n):
            a = i / n * math.tau + ring * 0.4
            leaf((px + math.cos(a) * r * 0.1, py + ring * r * 0.16, pz + math.sin(a) * r * 0.1), (math.cos(a), up, math.sin(a)), (0, 1, 0), r * L * 1.1, r * 0.62, c1 if (i + ring) % 2 else c2, bend=-0.15, heart=False, n=8)
potv(x, t, sz - 0.12, 0.07, 0.1, SAGE)
rosette(x, t + 0.09, sz - 0.12, 0.1, 0x9ac0a0, 0x86b08e)
# le bocal de pigment ocre et son couvercle de liège
cyl('bocal', 0.058, 0.12, (x, t + 0.06, sz + 0.1), 0xe0b45e, seg=20, bevel=0.012)
cyl('bocal_l', 0.0595, 0.05, (x, t + 0.055, sz + 0.1), CREAM, seg=20)
cyl('bouchon', 0.045, 0.035, (x, t + 0.136, sz + 0.1), 0xc99a64, seg=16, bevel=0.008)
cup_open(x, t, sz + 0.28, 0.055, 0.12, CREAM)
pencils(x, t, sz + 0.28, 0.048, 0.12, rnd, n=6, L=0.2)
potv(x, t, sz + 0.52, 0.075, 0.11, TERRA)
for i in range(14):
    a = i * 2.4
    leaf((x, t + 0.09, sz + 0.52), (math.cos(a) * (0.4 + 0.05 * i), 1.0 - i * 0.05, math.sin(a) * (0.4 + 0.05 * i)), (0, 1, 0), 0.13, 0.055, (LEAF, LEAF_L, LEAF_D)[i % 3], heart=False, bend=0.3)
for i, L in enumerate((0.34, 0.24)):
    vine([(x + 0.05, t + 0.11, sz + 0.5 + i * 0.05), (x + 0.15, t + 0.08, sz + 0.52 + i * 0.06), (x + 0.175, t - 0.1, sz + 0.53 + i * 0.07), (x + 0.17, t - L, sz + 0.54 + i * 0.05)], 0.06, rnd, step=0.05)

# ---- les cadres de la galerie : moulure ronde à deux gorges, passe-partout ; l'image est un plan en TSX (x = W + 0,036)
FRAMES = [(0.3, 2.95, 0.42, 0.52), (0.82, 3.05, 0.34, 0.34), (0.78, 2.6, 0.34, 0.26), (1.25, 2.85, 0.42, 0.62), (1.68, 3.1, 0.28, 0.36), (1.7, 2.65, 0.28, 0.28)]
for i, (z, y, w, h) in enumerate(FRAMES):
    c, k = ((OAK_D, 'wood_v'), (OAK, 'wood_v'), (PRUSS, None))[i % 3]
    rbox('fond', (0.025, h - 0.02, w - 0.02), (W + 0.015, y, z), CREAM, r=0.004, seg=1)
    for s in (-1, 1):
        rbox('moulure_h', (0.05, 0.034, w + 0.012), (W + 0.026, y + s * (h / 2 - 0.012), z), c, r=0.013, seg=3, kind=k)
        rbox('moulure_v', (0.048, h - 0.02, 0.034), (W + 0.026, y, z + s * (w / 2 - 0.012)), c, r=0.013, seg=3, kind=k)
    if i % 2 == 0:
        ell('clou', (0.012, 0.012, 0.012), (W + 0.015, y + h / 2 + 0.05, z), BRASS, seg=8)
        for s in (-1, 1):
            link('ficelle', (W + 0.014, y + h / 2 + 0.045, z), (W + 0.014, y + h / 2 - 0.005, z + s * 0.08), 0.004, 0xa07a50, seg=5)

# ---- l'étagère de la cuisine : tasses posées et pendues à des crochets, bocal d'épices, deux assiettes debout
ky, kz = 1.79, 1.25
rbox('etag_c', (0.29, 0.045, 1.24), (W + 0.15, ky, kz), OAK, r=0.018, seg=4, kind='wood_v')
rbox('etag_dos', (0.025, 0.12, 1.16), (W + 0.013, ky - 0.075, kz), OAK_D, r=0.01, seg=2, kind='wood')
for z in (-0.5, 0.5):
    rbox('gousset', (0.2, 0.05, 0.04), (W + 0.11, ky - 0.05, kz + z), OAK_D, r=0.016, seg=3, kind='wood', rot=(0, 0, 0.45))
t = ky + 0.0225
for z, c, a in ((-0.5, TERRA, 0.5), (-0.36, CREAM, 0.2), (-0.21, SAGE, 0.6)):
    mug(W + 0.16, t, kz + z, c, a, r=0.05, h=0.09)
for k, (z, c) in enumerate(((0.0, CREAM), (0.045, BLUSH), (0.09, WHITE))):
    put(lathe('assiette', [(0.001, 0), (0.06, 0), (0.105, 0.014), (0.11, 0.02), (0.1, 0.02), (0.055, 0.008), (0.001, 0.008)], (0, 0, 0), c, seg=26), (W + 0.16, t + 0.108, kz + z), PI / 2 - 0.12, 0, 0)
    if k == 2:
        put(torus('filet', 0.088, 0.004, (0, 0, 0), PRUSS, seg=26, minor=5), (W + 0.16, t + 0.11, kz + z + 0.018), PI / 2 - 0.12, 0, 0)
for z, c, h in ((0.26, 0xd9a441, 0.13), (0.39, 0xb8563a, 0.11), (0.51, 0x8a9a5a, 0.14)):
    cyl('epice', 0.05, h, (W + 0.16, t + h / 2, kz + z), c, seg=18, bevel=0.01)
    cyl('epice_h', 0.0505, h * 0.28, (W + 0.16, t + h * 0.86, kz + z), 0xf0ead8, seg=18, bevel=0.006)
    cyl('epice_c', 0.047, 0.024, (W + 0.16, t + h + 0.014, kz + z), 0xc99a64, seg=16, bevel=0.007)
    rbox('epice_e', (0.004, 0.04, 0.05), (W + 0.21, t + h * 0.42, kz + z), CREAM, r=0.002, seg=1)
for z, c in ((-0.3, PRUSS), (0.0, OCHRE), (0.3, BLUSH)):
    sweep('crochet_c', [(W + 0.17, ky - 0.02, kz + z), (W + 0.17, ky - 0.06, kz + z), (W + 0.19, ky - 0.075, kz + z), (W + 0.2, ky - 0.055, kz + z)], 0.006, BRASS, seg=6)
    put(hollow('tasse_p', [(0.032, 0), (0.042, 0.01), (0.044, 0.06), (0.043, 0.075), (0.037, 0.072), (0.036, 0.02), (0.0001, 0.012)], (0, 0, 0), c, seg=16), (W + 0.175, ky - 0.165, kz + z - 0.035), 0.5, 0, 0)
    torus('tasse_a', 0.024, 0.008, (W + 0.185, ky - 0.097, kz + z), c, rot=(0, 0, PI / 2), seg=14, minor=6)
savev('leftwall', decimate=0.62)

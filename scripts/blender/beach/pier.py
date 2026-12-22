"""Le ponton, en repère monde : le débarcadère contre le bungalow et le ponton qui file en mer (planches une à une, longerons, poteaux cerclés de
corde aux pieds verdis, rambarde de grosse corde côté caméra), et ce qui y vit : la caisse de pêche et ses poissons, le seau, la canne, l'échelle
de bain, le cordage lové, la bouée de liège, la potence de la lanterne (son verre, qui s'allume, reste dans Pier.tsx). Texture cuite."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

PL = [0xc2a88a, 0xb39a7d, 0xcdb597, 0xa99176, 0xbda182]
BEAM, POST, POST_T, WET, ALG = 0x967b5f, 0xa58a6b, 0xc0a585, 0x74624f, 0x7fa36c
ROPE, ROPE_D, CORAL, TURQ, NAVY, BUTTER, CREAM, IRON = 0xecdcb6, 0xc4a878, 0xf08a76, 0x3fb8b0, 0x2f4a6b, 0xf6d071, 0xfbf4e6, 0x5a5660
X, Z0, W, TOP, WATER = 5.1, 0.05, 1.3, -0.106, -0.62
ZEND = -9.2
reset()
R = rnd(21)
# les planches du ponton (en travers, x) puis celles du débarcadère (en travers, z)
z, k = Z0 - 0.1, 0
while z > ZEND + 0.02:
    w = 0.2 + 0.03 * (R.random() - 0.5)
    dx = 0.05 * (R.random() - 0.5)
    rbox('planche', (W + 0.06 + 0.08 * R.random(), 0.062, w - 0.022), (X + dx, TOP - 0.031 + 0.008 * (R.random() - 0.5), z), PL[int(R.random() * 5)], r=0.02, rot=(0, 0.02 * (R.random() - 0.5), 0), seg=2, kind='wood')
    if k % 2 == 0:
        for s in (-1, 1):
            ell('clou', (0.016, 0.008, 0.016), (X + s * 0.52, TOP + 0.002, z), 0x7a6a5c, seg=6)
    z -= w
    k += 1
x = 3.45 + 0.1
while x < 4.42:
    rbox('planche', (0.178, 0.062, W + 0.04 + 0.06 * R.random()), (x, TOP - 0.031 + 0.008 * (R.random() - 0.5), -0.6), PL[int(R.random() * 5)], r=0.02, rot=(0, 0.02 * (R.random() - 0.5), 0), seg=2, kind='wood_v')
    x += 0.2
for s in (-0.5, 0, 0.5):
    rbox('longeron', (0.12, 0.13, Z0 - ZEND - 0.1), (X + s, TOP - 0.13, (Z0 + ZEND) / 2), BEAM, r=0.03, seg=2, kind='wood_v')
for s in (-0.5, 0.5):
    rbox('longeron', (0.98, 0.13, 0.12), (3.94, TOP - 0.13, -0.6 + s), BEAM, r=0.03, seg=2, kind='wood')

def post(px, pz, up, bottom=-0.98, r=0.085):
    y0, y1 = bottom, TOP + up
    prof = [(0.001, y0), (r * 1.12, y0), (r * 1.1, WATER - 0.02), (r * 1.02, WATER + 0.16), (r, TOP), (r * 0.94, y1 - 0.05), (r * 1.06, y1 - 0.035), (r * 1.06, y1 - 0.012), (r * 0.8, y1 + 0.012), (0.001, y1 + 0.02)]
    o = lathe('poteau', prof, (px, 0, pz), POST, seg=14, kind='wood_v')
    recolor(o, lambda q: ALG if q[1] < WATER + 0.08 else (WET if q[1] < WATER + 0.2 else (POST_T if q[1] > y1 - 0.045 else POST)))
    if up > 0.35:
        for t in range(4):
            torus('collier', r * 1.03, 0.0165, (px, y1 - 0.13 - t * 0.03, pz), ROPE if t % 2 else ROPE_D, seg=16, minor=6, kind='fabric')
    if pz < -3.2:
        for t in range(4):
            a = R.random() * math.tau
            ell('bernacle', (0.02, 0.018, 0.02), (px + math.cos(a) * r * 1.1, WATER + 0.02 + 0.1 * R.random(), pz + math.sin(a) * r * 1.1), CREAM, seg=6)

cam = [-0.9, -2.7, -4.5, -6.3, -8.15]
CX = X + 0.62
for pz in cam:
    post(CX, pz, 0.55)
for i, pz in enumerate((-2.7, -4.5, -6.3)):
    post(X - 0.62, pz, 0.2 if i % 2 else 0.27)
post(X - 0.62, -9.0, 0.27)
post(CX, -9.0, 0.7)  # le dernier poteau, où la mouette se pose
post(3.65, 0.02, 0.55)
post(4.4, 0.02, 0.55)
post(3.65, -1.22, 0.24)
# la rambarde de corde : elle pend de poteau en poteau
seq = [(3.65, 0.02), (4.4, 0.02)]
def swag(a, b, ya, yb, sag):
    P = [(a[0] + (b[0] - a[0]) * t, ya + (yb - ya) * t - sag * (1 - (2 * t - 1) ** 2), a[1] + (b[1] - a[1]) * t) for t in (0, 0.17, 0.33, 0.5, 0.67, 0.83, 1)]
    rope('garde', P, 0.03, ROPE, ROPE_D, pitch=0.13, seg=5)
Y = TOP + 0.4
swag(seq[0], seq[1], Y, Y, 0.09)
for a, b in zip(cam, cam[1:] + [-9.0]):
    swag((CX, a), (CX, b), Y, Y, 0.15 if b != -9.0 else 0.06)
# la potence de la lanterne : un mât, un bras galbé, un crochet (la lanterne pend en x = 4,72, y = 0,62, z = -9)
px, pz = X - 0.62, -9.0
bar('mat', (px, TOP + 0.2, pz), (px, 1.18, pz), 0.042, POST, seg=10, kind='wood_v')
ell('pomme', (0.06, 0.06, 0.06), (px, 1.2, pz), CORAL, seg=14)
tube('bras', [(px, 1.02, pz), (px + 0.12, 1.1, pz), (px + 0.26, 1.06, pz), (px + 0.27, 0.95, pz)], 0.024, IRON, seg=8, steps=5, kind='metal')
torus('spire', 0.05, 0.012, (px + 0.075, 0.99, pz), IRON, rot=(PI2, 0, 0), seg=18, minor=6, kind='metal')
torus('anneau', 0.03, 0.009, (px + 0.27, 0.925, pz), IRON, rot=(PI2, 0, 0), seg=14, minor=6, kind='metal')
LX, LY = px + 0.27, 0.62
lathe('l_socle', [(0.001, 0), (0.105, 0), (0.115, 0.012), (0.105, 0.034), (0.001, 0.034)], (LX, LY - 0.03, pz), IRON, seg=20, kind='metal')
lathe('l_chapeau', [(0.001, 0), (0.125, 0), (0.13, 0.014), (0.085, 0.055), (0.045, 0.075), (0.04, 0.1), (0.001, 0.106)], (LX, LY + 0.2, pz), IRON, seg=20, kind='metal')
for i in range(4):
    a = math.tau * i / 4 + 0.785
    bar('l_montant', (LX + math.cos(a) * 0.098, LY, pz + math.sin(a) * 0.098), (LX + math.cos(a) * 0.098, LY + 0.205, pz + math.sin(a) * 0.098), 0.009, IRON, seg=6)
torus('l_cercle', 0.098, 0.008, (LX, LY + 0.1, pz), IRON, seg=22, minor=6)
# la caisse de pêche : lattes, glace, trois poissons, un citron
st = mark()
rbox('fond', (0.5, 0.05, 0.36), (0, 0.03, 0), 0x8f7458, r=0.014, seg=2)
for y in (0.085, 0.185):
    for s in (-1, 1):
        rbox('latte', (0.54, 0.075, 0.03), (0, y, s * 0.185), PL[2], r=0.012, seg=2, kind='wood')
        rbox('latte', (0.03, 0.075, 0.36), (s * 0.255, y, 0), PL[0], r=0.012, seg=2, kind='wood_v')
for sx in (-1, 1):
    for sz in (-1, 1):
        rbox('coin', (0.05, 0.23, 0.05), (sx * 0.24, 0.125, sz * 0.17), 0x9a7c5c, r=0.014, seg=2)
rbox('glace', (0.46, 0.13, 0.32), (0, 0.11, 0), 0xd8eef2, r=0.03, seg=3)
for i, (c, c2) in enumerate(((0x7fb4cf, 0xe9f3f4), (CORAL, 0xfde3d6), (0x6fc6bc, 0xeaf7ee))):
    s2 = mark()
    o = ell('poisson', (0.15, 0.036, 0.055), (0, 0, 0), c, seg=16)
    recolor(o, lambda q: c2 if q[2] > 0.018 else c)
    extrude('queue', smooth_closed([(-0.13, 0), (-0.21, 0.055), (-0.19, 0), (-0.21, -0.055)], 3), 0.018, (0, 0, 0), c, r=0.006, seg=2, rot=(-PI2, 0, 0))
    ell('oeil', (0.012, 0.007, 0.012), (0.1, 0.029, 0.006), 0x2e2438, seg=8)
    xf(s2, (0.0 + 0.03 * i, 0.195, -0.095 + 0.095 * i), (0.25, 0.12 * (i - 1), 0))
xf(st, (X - 0.18, TOP, -8.55), (0, 0.22, 0))
# le seau, la canne à pêche contre la rambarde, le cordage lové, le tapis de bain sur le bord
st = mark()
lathe('seau', [(0.001, 0), (0.105, 0), (0.112, 0.012), (0.14, 0.21), (0.15, 0.216), (0.15, 0.234), (0.135, 0.236), (0.125, 0.19), (0.1, 0.17), (0.001, 0.17)], (0, 0, 0), CORAL, seg=22)
torus('lisere', 0.128, 0.01, (0, 0.1, 0), CREAM, seg=22, minor=6)
lathe('eau', [(0.001, 0.172), (0.122, 0.172), (0.122, 0.184), (0.001, 0.186)], (0, 0, 0), TURQ, seg=22)
tube('anse', [(-0.145, 0.22, 0), (-0.13, 0.32, 0.05), (0, 0.37, 0.07), (0.13, 0.32, 0.05), (0.145, 0.22, 0)], 0.0105, IRON, seg=6, steps=4)
cyl('poignee', 0.02, 0.09, (0, 0.37, 0.07), POST_T, rot=(0, 0, PI2), seg=10, bevel=0.005)
star((0.03, 0.188, 0.02), 0.06, BUTTER, CREAM, dots=False, nseg=30, nr=4)
xf(st, (X - 0.34, TOP, -7.55))
bar('canne', (X + 0.32, TOP, -7.15), (CX + 0.02, 1.5, -7.75), 0.02, 0xd9b27c, seg=8, r_end=0.006)
cyl('manche', 0.03, 0.26, (X + 0.35, TOP + 0.16, -7.21), NAVY, rot=(-0.0, 0, -0.19), seg=10, bevel=0.006)
torus('moulinet', 0.045, 0.018, (X + 0.33, TOP + 0.36, -7.27), IRON, rot=(0, 0, PI2), seg=16, minor=6)
for k in range(5):
    torus('love', 0.2 - 0.036 * k, 0.026, (X - 0.3, TOP + 0.026 + 0.012 * (k % 2), -5.4), ROPE if k % 2 else ROPE_D, seg=26, minor=7, kind='fabric')
torus('love2', 0.18, 0.026, (X - 0.29, TOP + 0.07, -5.39), ROPE, seg=26, minor=7, kind='fabric')
# l'échelle de bain, au bout, et la bouée jaune accrochée au poteau d'amarrage
for s in (-1, 1):
    tube('montant', [(X + s * 0.17, -0.95, ZEND - 0.1), (X + s * 0.17, TOP + 0.05, ZEND - 0.1), (X + s * 0.17, TOP + 0.32, ZEND - 0.06), (X + s * 0.17, TOP + 0.36, ZEND + 0.08), (X + s * 0.17, TOP, ZEND + 0.16)], 0.024, CREAM, seg=8, steps=5)
for y in (-0.7, -0.5, -0.3):
    rbox('barreau', (0.34, 0.035, 0.08), (X, y, ZEND - 0.1), PL[2], r=0.014, seg=2)
for y, c in ((-0.36, BUTTER), (-0.53, CORAL)):
    ell('flotteur', (0.075, 0.09, 0.075), (CX + 0.13, y, -4.5), c, seg=14)
    torus('flotteur_c', 0.074, 0.014, (CX + 0.13, y, -4.5), CREAM, seg=18, minor=6)
rope('flotteur_l', [(CX + 0.08, TOP - 0.02, -4.5), (CX + 0.125, -0.2, -4.5), (CX + 0.13, -0.28, -4.5)], 0.012, ROPE, ROPE_D, pitch=0.05)
save('pier', bake=512, normal=0.45, pattern=0.35, bake_ao=0.45, decimate=0.65)

"""Ce qui est posé au sol, en repère monde : le tabouret de bois flotté de la lampe, le cabas tressé à pompons et les tongs près de la porte, le
paillasson, la lanterne de rotin (verre et bougie dans Hearthside.tsx), le panier aux plaids roulés, le ballon de plage. Texture cuite."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

DRIFT, DRIFT_D, WOOD, CANE, CANE_D = 0xd2bfa2, 0xb59d80, 0xb98a5e, 0xe2b981, 0xab7f4c
ROPE, ROPE_D, CORAL, TURQ, SEAG, NAVY, BUTTER, PINK, CREAM = 0xe6d5b0, 0xc4a878, 0xf08a76, 0x3fb8b0, 0xa8dccb, 0x2f4a6b, 0xf6d071, 0xf7c3b4, 0xfbf4e6
reset()

# --- le tabouret : une tranche de tronc à l'écorce claire, trois pieds tournés, un anneau de corde (dessus à y = 0,56)
st = mark()
o = lathe('assise', [(0.001, 0.482), (0.2, 0.482), (0.25, 0.492), (0.272, 0.52), (0.262, 0.548), (0.235, 0.56), (0.001, 0.56)], (0, 0, 0), DRIFT, seg=40, kind='wood')
jitter(o, 0.01, 7)
for r in (0.08, 0.14, 0.2):
    torus('cerne', r, 0.004, (0, 0.5605, 0), DRIFT_D, seg=30, minor=5)
for i in range(3):
    a = math.tau * i / 3 + 0.35
    s2 = mark()
    lathe('pied', [(0.001, 0), (0.036, 0), (0.044, 0.02), (0.036, 0.05), (0.03, 0.1), (0.036, 0.18), (0.046, 0.22), (0.036, 0.26), (0.034, 0.36), (0.044, 0.46), (0.044, 0.5), (0.001, 0.5)], (0, 0, 0), DRIFT_D, seg=16, kind='wood_v')
    xf(s2, (math.cos(a) * 0.235, 0, math.sin(a) * 0.235), (-math.sin(a) * 0.16, 0, math.cos(a) * 0.16))
braid('anneau', 0.2, 0.2, 0.024, ROPE, ROPE_D, turns=18)
xf(st, (-1.25, 0, -2.55))

# --- le cabas tressé, ovale et évasé, deux bandes de couleur, des pompons au bord, la serviette, le livre, la crème solaire
st = mark()
P = lambda t: (0.2 + 0.07 * t, 0.02 + 0.38 * t)
weave('cabas', P, CANE, CANE_D, stakes=18, r=0.0165, wav=0.007, sx=1.0, sz=0.56, seg=4)
for t, c in ((0.3, CORAL), (0.42, CREAM), (0.54, TURQ)):
    pts = [(math.cos(math.tau * k / 40) * (P(t)[0] + 0.012), P(t)[1], math.sin(math.tau * k / 40) * (P(t)[0] + 0.012) * 0.57) for k in range(40)]
    tube('bande', pts, 0.02, c, seg=6, closed=True, steps=1, kind='fabric')
braid('bord', P(1)[0], 0.405, 0.024, CANE, CANE_D, turns=22, sz=0.57)
for k in range(9):
    a = math.pi * (0.06 + 0.88 * k / 8)
    ell('pompon', (0.03, 0.03, 0.03), (math.cos(a) * 0.286, 0.365, math.sin(a) * 0.286 * 0.6), [CORAL, BUTTER, TURQ][k % 3], seg=12, kind='knit')
for sd in (-1, 1):
    rope('anse', [(-0.12, 0.38, sd * 0.145), (-0.115, 0.52, sd * 0.13), (-0.05, 0.62, sd * 0.11), (0.05, 0.62, sd * 0.11), (0.115, 0.52, sd * 0.13), (0.12, 0.38, sd * 0.145)], 0.02, ROPE, ROPE_D, pitch=0.065, seg=5)
s2 = mark()
o = grid('serviette', [[(math.cos(math.tau * j / 20) * 0.075, y, math.sin(math.tau * j / 20) * 0.075) for j in range(20)] for y in [-0.19 + 0.38 * i / 12 for i in range(13)]], TURQ, kind='fabric', paint=lambda i, j: BUTTER if i % 3 == 1 else TURQ)
for r in (0.022, 0.044, 0.064):
    torus('spire', r, 0.0085, (0, 0.19, 0), BUTTER if r != 0.044 else TURQ, seg=18, minor=5, kind='fabric')
xf(s2, (0.12, 0.44, -0.01), (0, 0, -0.5))
rbox('livre', (0.035, 0.24, 0.16), (-0.11, 0.44, 0.0), CORAL, r=0.008, rot=(0, 0, 0.16), seg=3)
rbox('pages', (0.024, 0.235, 0.15), (-0.108, 0.447, 0.006), CREAM, r=0.004, rot=(0, 0, 0.16), seg=2)
lathe('creme', [(0.001, 0), (0.034, 0), (0.036, 0.1), (0.028, 0.13), (0.018, 0.135), (0.018, 0.17), (0.001, 0.17)], (-0.02, 0.36, 0.05), BUTTER, seg=16, bevel=0.004)
torus('bouchon', 0.018, 0.005, (-0.02, 0.51, 0.05), CORAL, seg=14, minor=6)
xf(st, (2.45, 0, -2.3), (0, 0.75, 0))

# --- les tongs : une semelle en haricot, un filet clair, la bride en Y
for x, z, a, m in ((1.6, -2.5, 0.2, 1), (1.86, -2.38, -0.3, -1)):
    st = mark()
    sole = smooth_closed([(0.0, -0.16), (0.055, -0.13), (0.055, -0.05), (0.05, 0.03), (0.075, 0.1), (0.045, 0.16), (-0.02, 0.165), (-0.065, 0.11), (-0.052, 0.02), (-0.055, -0.08), (-0.045, -0.14)], 4)
    s2 = mark()
    extrude('semelle', [(px * m, py) for px, py in (sole if m > 0 else sole[::-1])], 0.028, (0, 0, 0), CORAL, r=0.01, seg=3)
    extrude('dessus', [(px * m * 0.86, py * 0.9) for px, py in (sole if m > 0 else sole[::-1])], 0.008, (0, 0, 0.0155), PINK, r=0.003, seg=2)
    xf(s2, (0, 0.016, 0), (-PI2, 0, 0))
    for s in (-1, 1):
        tube('bride', [(0, 0.03, -0.085), (s * 0.025, 0.055, -0.055), (s * 0.055, 0.05, 0.0), (s * 0.062, 0.024, 0.045)], 0.0125, BUTTER, seg=8, steps=4)
    star((0, 0.055, -0.07), 0.026, 0xfff4e6, CORAL, dots=False, nseg=30, nr=4)
    xf(st, (x, 0.002, z), (0, a, 0))

# --- le paillasson de coco : un bloc épais, deux bandes marine, un cordon, des glands ronds aux deux bouts
st = mark()
rbox('coco', (0.94, 0.026, 0.54), (0, 0.016, 0), 0xe0bd84, r=0.012, seg=3, kind='knit')
for z in (-0.17, 0.17):
    rbox('raie', (0.86, 0.008, 0.045), (0, 0.0285, z), NAVY, r=0.004, seg=2, kind='knit')
for z in (-0.1, 0.1):
    rbox('raie', (0.86, 0.007, 0.018), (0, 0.0285, z), CORAL, r=0.003, seg=1, kind='knit')
star((0, 0.027, 0), 0.075, TURQ, CREAM, dots=False)
tube('ganse', [(math.copysign(abs(math.cos(a)) ** 0.22, math.cos(a)) * 0.478, 0.018, math.copysign(abs(math.sin(a)) ** 0.22, math.sin(a)) * 0.276) for a in (math.tau * (k + 0.5) / 48 for k in range(48))], 0.015, ROPE, seg=6, closed=True, steps=1)
for s in (-1, 1):
    for k in range(6):
        ell('gland', (0.032, 0.013, 0.016), (s * 0.515, 0.014, -0.23 + 0.092 * k), [CORAL, ROPE][k % 2], seg=10, kind='knit')
xf(st, (0.55, 0, -2.3), (0, 0.08, 0))

# --- la lanterne de rotin : socle tressé, quatre montants, chapeau en cloche tressée, l'anse de corde
st = mark()
weave('socle', lambda t: (0.165 - 0.035 * t, 0.012 + 0.045 * t), CANE, CANE_D, stakes=14, r=0.015, wav=0.005, seg=5)
lathe('plateau', [(0.001, 0.04), (0.128, 0.04), (0.135, 0.05), (0.128, 0.062), (0.001, 0.062)], (0, 0, 0), CANE_D, seg=26, kind='wood')
for i in range(6):
    a = math.tau * i / 6 + 0.26
    tube('montant', [(math.cos(a) * 0.128, 0.05, math.sin(a) * 0.128), (math.cos(a) * 0.14, 0.2, math.sin(a) * 0.14), (math.cos(a) * 0.126, 0.37, math.sin(a) * 0.126)], 0.0105, CANE, seg=8, steps=4)
for y in (0.15, 0.27):
    torus('cercle', 0.139, 0.0075, (0, y, 0), CANE_D, seg=30, minor=6)
weave('chapeau', lambda t: (0.165 * math.cos(t * 1.25), 0.372 + 0.11 * math.sin(t * 1.25)), CANE, CANE_D, stakes=14, r=0.0145, wav=0.005, seg=5)
torus('levre', 0.166, 0.015, (0, 0.366, 0), CANE_D, seg=30, minor=8)
lathe('bouton', [(0.001, 0.47), (0.05, 0.47), (0.056, 0.482), (0.045, 0.496), (0.001, 0.5)], (0, 0, 0), WOOD, seg=18, kind='wood')
rope('anse', [(-0.06, 0.475, 0), (-0.075, 0.54, 0), (-0.03, 0.6, 0), (0.03, 0.6, 0), (0.075, 0.54, 0), (0.06, 0.475, 0)], 0.014, ROPE, ROPE_D, pitch=0.05, seg=5)
xf(st, (-1.35, 0, 2.6))

# --- le panier : deux rouleaux de plaid, une serviette, des glands qui dépassent
st = mark()
P = lambda t: (0.185 + 0.085 * math.sin(math.pi * (0.14 + 0.66 * t)) ** 1.1, 0.018 + 0.31 * t)
weave('panier', P, CANE, CANE_D, stakes=18, r=0.0165, wav=0.008, seg=4)
braid('bord', P(1)[0], 0.34, 0.026, CANE, CANE_D, turns=22)
torus('bande', P(0.55)[0] + 0.012, 0.02, (0, P(0.55)[1], 0), SEAG, seg=34, minor=7, kind='fabric')
for s in (-1, 1):
    rope('anse', [(s * 0.262, 0.29, -0.07), (s * 0.325, 0.33, -0.045), (s * 0.34, 0.335, 0.0), (s * 0.325, 0.33, 0.045), (s * 0.262, 0.29, 0.07)], 0.017, ROPE, ROPE_D, pitch=0.055, seg=5)
def roll(L, r, c, c2, pos, rot, n=14):
    s2 = mark()
    rows = [[(x, math.cos(math.tau * j / 22) * r * (1 - 0.1 * (abs(x) > L * 0.47)), math.sin(math.tau * j / 22) * r * (1 - 0.1 * (abs(x) > L * 0.47))) for j in range(22)] for x in [-L / 2 + L * i / n for i in range(n + 1)]]
    grid('rouleau', rows, c, kind='knit', paint=lambda i, j: c2 if i in (2, 3, n - 4, n - 3) else c)
    for s in (-1, 1):
        for q in (0.25, 0.5, 0.75):
            torus('spire', r * q, r * 0.1, (s * L * 0.5, 0, 0), c2 if q == 0.5 else c, rot=(0, 0, PI2), seg=18, minor=5, kind='knit')
    xf(s2, pos, rot)
roll(0.44, 0.088, 0xf2b8a0, CREAM, (-0.05, 0.375, -0.075), (0, 0.15, 0.2))
roll(0.42, 0.08, SEAG, CREAM, (0.03, 0.4, 0.085), (0, -0.2, -0.16))
roll(0.36, 0.066, BUTTER, CORAL, (0.02, 0.5, 0.0), (0, 0.35, 0.06))
xf(st, (0.25, 0, 2.85), (0, 0.4, 0))

# --- le ballon : six fuseaux, deux capsules, la valve
st = mark()
seg = 36
rows = [[(math.sin(b) * math.cos(math.tau * j / seg) * 0.21, math.cos(b) * 0.21, math.sin(b) * math.sin(math.tau * j / seg) * 0.21) for j in range(seg)] for b in [0.05 + (math.pi - 0.1) * i / 18 for i in range(19)]]
grid('ballon', rows, CREAM, paint=lambda i, j: [CORAL, CREAM, BUTTER, CREAM, TURQ, CREAM][j // 6])
for s in (-1, 1):
    ell('capsule', (0.036, 0.008, 0.036), (0, s * 0.2085, 0), NAVY, seg=16)
xf(st, (1.0, 0.21, 2.65), (0.5, 0.6, -0.45))
thin(0.58, ('ballon', 'planche_surf'))
save('floorset', bake=512, normal=0.35, pattern=0.22, bake_ao=0.4)

"""La verrière : la grille d'acier noir aux fers arrondis (dormant épais, croisillons, un châssis qui s'ouvre et son levier de laiton), le
tableau de chêne et ce qui y vit : le géranium, le pot de pinceaux, le mannequin de bois articulé, les petits pots ; les deux suspensions
en macramé et leurs lianes ; la plante du haut de la bibliothèque ; la plante grasse et la pochette du buffet. Repère : la pièce."""
from _lib import *

reset()
rnd = random.Random(21)
X0, X1, Y0, Y1, Z = -1.3, 2.9, 0.55, 4.0, -3.07
w, h, COLS, ROWS = X1 - X0, Y1 - Y0, 8, 6
for i in range(COLS + 1):
    big = i % COLS == 0
    rbox('montant', (0.1 if big else (0.056 if i == 4 else 0.036), h + (0.06 if big else 0), 0.09 if big else 0.06), (X0 + i * w / COLS, Y0 + h / 2, Z), STEEL, r=0.016, seg=3)
for j in range(ROWS + 1):
    big = j % ROWS == 0
    rbox('traverse', (w + (0.06 if big else 0), 0.1 if big else (0.056 if j == 3 else 0.036), 0.084 if big else 0.054), (X0 + w / 2, Y0 + j * h / ROWS, Z), STEEL, r=0.016, seg=3)
for i in (0, 4, 8):
    for j in (0, 3, 6):
        ell('rivet', (0.017, 0.017, 0.012), (X0 + i * w / COLS, Y0 + j * h / ROWS, Z + 0.045 if i % 8 == 0 or j % 6 == 0 else Z + 0.03), 0x4a4b54, seg=10)
# le châssis ouvrant : un cadre en saillie autour de quatre carreaux, charnières, levier
cw, rh = w / COLS, h / ROWS
fx, fy = X0 + 3 * cw, Y0 + 4 * rh
for s in (-1, 1):
    rbox('ch_v', (0.05, 2 * rh - 0.04, 0.04), (fx + s * (cw - 0.03), fy, Z + 0.045), 0x34353e, r=0.014, seg=3)
    rbox('ch_h', (2 * cw - 0.06, 0.05, 0.038), (fx, fy + s * (rh - 0.045), Z + 0.045), 0x34353e, r=0.014, seg=3)
    cyl('gond', 0.018, 0.09, (fx + cw + 0.005, fy + s * rh * 0.6, Z + 0.05), BRASS, seg=10, bevel=0.004)
ell('platine', (0.022, 0.05, 0.012), (fx - cw + 0.03, fy, Z + 0.068), BRASS, seg=12)
sweep('levier', [(fx - cw + 0.03, fy, Z + 0.075), (fx - cw + 0.03, fy, Z + 0.1), (fx - cw + 0.06, fy - 0.03, Z + 0.105), (fx - cw + 0.12, fy - 0.05, Z + 0.1)], 0.01, BRASS, seg=8)
# le tableau de chêne : planche épaisse, nez rond, deux consoles
rbox('tableau', (w + 0.24, 0.075, 0.4), ((X0 + X1) / 2, Y0 - 0.02, -2.88), OAK, r=0.03, seg=4)
rbox('tableau_n', (w + 0.16, 0.035, 0.36), ((X0 + X1) / 2, Y0 - 0.07, -2.9), OAK_D, r=0.014, seg=3)
for x in (-1.0, 0.8):
    rbox('console', (0.07, 0.2, 0.2), (x, Y0 - 0.17, -2.92), OAK_D, r=0.03, seg=3)
T = Y0 + 0.0175
Zs = -2.84
# le géranium rouge
gx = -1.12
potv(gx, T, Zs, 0.085, 0.135, TERRA)
lathe('soucoupe', [(0.001, 0), (0.09, 0), (0.105, 0.018), (0.095, 0.018), (0.001, 0.01)], (gx, T, Zs), 0xb0602f, seg=20)
for i in range(16):
    a, r = i * 2.4, 0.03 + 0.1 * math.sqrt(i / 16)
    leaf((gx + math.cos(a) * r * 0.6, T + 0.15 + 0.02 * (i % 4), Zs + math.sin(a) * r * 0.6), (math.cos(a), 0.5, math.sin(a)), (0, 1, 0), 0.075, 0.085, (LEAF, LEAF_D, LEAF_L)[i % 3])
for x, y, z in ((0.02, 0.33, 0.03), (-0.06, 0.29, 0.05), (0.075, 0.27, 0.0)):
    link('hampe', (gx, T + 0.14, Zs), (gx + x, T + y, Zs + z), 0.005, LEAF_D, seg=5)
    for i in range(9):
        a = i * 2.4
        ell('fleur', (0.019, 0.016, 0.019), (gx + x + math.cos(a) * 0.027 * math.sqrt(i / 5), T + y + 0.012 * math.cos(i), Zs + z + math.sin(a) * 0.027 * math.sqrt(i / 5)), 0xe0586e if i % 3 else 0xf08a98, seg=8)
# le pot de pinceaux, deux godets
cup_open(-0.82, T, Zs, 0.06, 0.13, SAGE)
pencils(-0.82, T, Zs, 0.052, 0.13, rnd, n=8, L=0.26, brush=True)
for i, c in enumerate((PRUSS, OCHRE, TERRA)):
    cup_open(-0.62 + i * 0.095, T, Zs + 0.05 * (i % 2), 0.036, 0.045, CREAM, seg=14, inner=c)
# le mannequin de bois articulé, un bras levé
mx, mz = 1.17, Zs
cyl('m_socle', 0.075, 0.03, (mx, T + 0.015, mz), OAK_D, seg=22, bevel=0.008)
link('m_tige', (mx, T + 0.02, mz - 0.03), (mx, T + 0.2, mz - 0.02), 0.006, BRASS, seg=6)
B = 0xe0b98a
def limb(a, b, r0, r1):
    link('m_os', a, b, r0, B, r1=r1, seg=10)
    ell('m_joint', (r0 * 1.15, r0 * 1.15, r0 * 1.15), a, OAK_D, seg=10)
hipy = T + 0.2
for s in (-1, 1):
    limb((mx + s * 0.024, hipy, mz), (mx + s * 0.034, hipy - 0.085, mz + 0.012), 0.017, 0.013)
    limb((mx + s * 0.034, hipy - 0.085, mz + 0.012), (mx + s * 0.036, T + 0.045, mz), 0.013, 0.01)
    ell('m_pied', (0.014, 0.01, 0.026), (mx + s * 0.036, T + 0.04, mz + 0.012), B, seg=10)
ell('m_bassin', (0.036, 0.028, 0.026), (mx, hipy + 0.012, mz), B, seg=14)
ell('m_taille', (0.02, 0.018, 0.018), (mx, hipy + 0.045, mz), OAK_D, seg=10)
ell('m_torse', (0.044, 0.056, 0.032), (mx, hipy + 0.098, mz), B, seg=16)
link('m_cou', (mx, hipy + 0.14, mz), (mx, hipy + 0.175, mz), 0.009, OAK_D, seg=8)
ell('m_tete', (0.026, 0.035, 0.028), (mx + 0.003, hipy + 0.2, mz + 0.004), B, seg=16)
limb((mx + 0.055, hipy + 0.13, mz), (mx + 0.11, hipy + 0.17, mz + 0.01), 0.012, 0.01)
limb((mx + 0.11, hipy + 0.17, mz + 0.01), (mx + 0.125, hipy + 0.25, mz + 0.015), 0.01, 0.008)
ell('m_main', (0.011, 0.018, 0.009), (mx + 0.127, hipy + 0.265, mz + 0.015), B, seg=8)
limb((mx - 0.055, hipy + 0.13, mz), (mx - 0.085, hipy + 0.06, mz + 0.01), 0.012, 0.01)
limb((mx - 0.085, hipy + 0.06, mz + 0.01), (mx - 0.06, hipy + 0.0, mz + 0.04), 0.01, 0.008)
ell('m_main', (0.011, 0.016, 0.009), (mx - 0.056, hipy - 0.014, mz + 0.045), B, seg=8)
book(1.36, T, Zs, 0.17, 0.03, 0.13, OCHRE, 0.15)
# ---- les suspensions : cordes de macramé à nœuds, pot, plante qui retombe
def hanger(x, drop, c, n, big, seed):
    r = random.Random(seed)
    y, z = 3.98, -2.76
    py = y - drop
    torus('anneau', 0.026, 0.006, (x, y - 0.03, z), BRASS, rot=(PI / 2, 0, 0), seg=16, minor=6)
    link('piton', (x, y - 0.005, z), (x, y + 0.12, z), 0.008, BRASS, seg=6)
    for k in range(4):
        a = k * PI / 2 + PI / 4
        q = (math.cos(a), math.sin(a))
        sweep('corde', [(x, y - 0.05, z), (x + q[0] * 0.05, py + 0.2, z + q[1] * 0.05), (x + q[0] * 0.128, py + 0.01, z + q[1] * 0.128), (x + q[0] * 0.095, py - 0.11, z + q[1] * 0.095), (x, py - 0.17, z)], 0.0075, 0xe9dcc0, seg=5, sub=4)
        ell('noeud', (0.014, 0.017, 0.014), (x + q[0] * 0.05, py + 0.2, z + q[1] * 0.05), 0xe9dcc0, seg=8)
        ell('noeud', (0.014, 0.017, 0.014), (x + q[0] * 0.128, py + 0.01, z + q[1] * 0.128), 0xe9dcc0, seg=8)
    ell('noeud_b', (0.024, 0.024, 0.024), (x, py - 0.17, z), 0xe9dcc0, seg=10)
    lathe('gland', [(0.001, 0), (0.026, 0.0), (0.02, 0.08), (0.001, 0.1)], (x, py - 0.28, z), 0xe9dcc0, seg=10)
    lathe('pot_s', [(0.001, -0.14), (0.06, -0.14), (0.1, -0.1), (0.122, -0.03), (0.118, 0.02), (0.126, 0.03), (0.118, 0.042), (0.105, 0.03), (0.001, 0.02)], (x, py, z), c, seg=26)
    torus('pot_b', 0.119, 0.007, (x, py - 0.045, z), CREAM if c != CREAM else TERRA, seg=26, minor=6)
    for i in range(big):
        a = i * 2.4
        leaf((x + math.cos(a) * 0.03, py + 0.03, z + math.sin(a) * 0.03), (math.cos(a), 0.9 - 0.04 * i, math.sin(a)), (0, 1, 0), 0.12, 0.1, (LEAF, LEAF_L, LEAF_D)[i % 3], bend=0.5)
    for i in range(n):
        a = i / n * math.tau + r.uniform(-0.3, 0.3)
        q = (math.cos(a), math.sin(a) if math.sin(a) > -0.3 else -0.3)
        L = r.uniform(0.32, 0.72)
        vine([(x + q[0] * 0.05, py + 0.04, z + q[1] * 0.05), (x + q[0] * 0.14, py + 0.05, z + q[1] * 0.14), (x + q[0] * 0.17, py - 0.1, z + q[1] * 0.17), (x + q[0] * 0.16 + r.uniform(-0.04, 0.04), py - L * 0.6, z + q[1] * 0.17), (x + q[0] * 0.15, py - L, z + q[1] * 0.15)], 0.085, r, step=0.055)
hanger(-0.75, 0.72, CREAM, 6, 14, 5)
hanger(2.45, 0.6, TERRA, 6, 14, 9)
# ---- la plante qui coule du haut de la bibliothèque (le pot est dans `bookcase`)
r = random.Random(3)
for dx, dz, L in ((0.0, 0.17, 0.85), (-0.12, 0.17, 0.5), (0.13, 0.12, 1.05), (0.06, 0.2, 0.62)):
    x, y, z = -1.85, 2.58, -2.73
    vine([(x, y, z), (x + dx * 0.6, y + 0.06, z + dz * 0.7), (x + dx, y - 0.02, z + dz + 0.1), (x + dx + 0.02, y - L * 0.55, z + dz + 0.115), (x + dx - 0.02, y - L, z + dz + 0.11)], 0.09, r, step=0.06)
for i in range(10):
    a = i * 2.4
    leaf((-1.85, 2.57, -2.73), (math.cos(a), 0.8 - 0.05 * i, math.sin(a)), (0, 1, 0), 0.14, 0.11, (LEAF, LEAF_L, LEAF_D)[i % 3], bend=0.5)
# ---- au bout du buffet du tourne-disque : la plante grasse, la pochette posée contre la vitre
px, py, pz = 2.7, 0.5, -2.45
potv(px, py, pz, 0.07, 0.105, TERRA)
for ring, (n, rr, up, L) in enumerate(((10, 1, 0.2, 1.0), (8, 1, 0.65, 0.85), (5, 1, 1.5, 0.65))):
    for i in range(n):
        a = i / n * math.tau + ring * 0.35
        leaf((px + math.cos(a) * 0.012, py + 0.1 + ring * 0.016, pz + math.sin(a) * 0.012), (math.cos(a), up, math.sin(a)), (0, 1, 0), 0.115 * L, 0.065, (0x9ac0a0, 0xc8a4a8)[(i + ring) % 2], bend=-0.15, heart=False, n=8)
o = rbox('pochette', (0.31, 0.31, 0.02), (0, 0, 0), PRUSS, r=0.006, seg=2)
put(o, (2.63, 0.665, -2.665), -0.1, 0, 0.05)
o = cyl('pochette_r', 0.085, 0.012, (0, 0, 0), OCHRE, seg=22)
put(o, (2.63, 0.67, -2.657), PI / 2 - 0.1)
savev('bay', decimate=0.65)

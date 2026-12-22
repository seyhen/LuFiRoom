"""Le mur du fond, en un seul modèle (repère de la pièce) : le cadre du hublot (anneau de laiton boulonné, contre-anneau, charnière à
deux nœuds), la bouée de sauvetage à quartiers rouges et sa ligne de vie en festons, la barre à roue d'un vieux voilier, le cadre de
chêne du plan du phare (le plan peint reste dans le TSX), l'étagère aux mugs, à la longue-vue et aux livres, le bar d'argent naturalisé
sur sa planche, la corniche, les corbeaux, le montant de chêne et la traverse du lambris. Ce qui bouge (le battant du hublot, la cloche,
le baromètre) a ses propres modèles."""
from _lib import *
reset()
PX, PY, PR = 1.35, 2.55, 0.85
# ——— le cadre du hublot
torus('hublot', PR + 0.03, 0.075, (PX, PY, -3.0), BRASS, rot=(PI2, 0, 0), seg=56, minor=14, kind='metal')
torus('contre', PR - 0.05, 0.04, (PX, PY, -3.04), BRASS_D, rot=(PI2, 0, 0), seg=56, minor=8, kind='metal')
for i in range(14):
    a = i / 14 * TAU
    lathe('boulon', [(0.0001, 0), (0.042, 0), (0.042, 0.014), (0.03, 0.03), (0.0001, 0.034)], (PX + math.cos(a) * (PR + 0.03), PY + math.sin(a) * (PR + 0.03), -2.94), BRASS_D, rot=(PI2, 0, 0), seg=6, kind='metal')
for dy in (-0.34, 0.34):
    rbox('charniere', (0.12, 0.2, 0.1), (PX - PR - 0.06, PY + dy, -2.97), BRASS, r=0.03, seg=3, kind='metal')
cyl('axe', 0.022, 0.9, (PX - PR - 0.11, PY, -2.96), BRASS_D, seg=10, kind='metal')
for dy in (-0.46, 0.46):
    ell('noeud', (0.03, 0.03, 0.03), (PX - PR - 0.11, PY + dy, -2.96), BRASS, seg=10, kind='metal')
# ——— la bouée de sauvetage : huit quartiers rouge et blanc, une ligne de vie en festons, un clou
BX, BY, BZ = 2.7, 3.05, -2.9
for k in range(8):
    a0, a1 = k / 8 * TAU, (k + 1) / 8 * TAU
    pts = [(BX + math.cos(a0 + (a1 - a0) * t / 6) * 0.3, BY + math.sin(a0 + (a1 - a0) * t / 6) * 0.3, BZ) for t in range(7)]
    tube('bouee', pts, 0.097, RED if k % 2 else CREAM, seg=14, kind='fabric')
for k in range(4):
    a0 = k / 4 * TAU + PI / 4
    a1 = a0 + TAU / 4
    am = (a0 + a1) / 2
    pts = [(BX + math.cos(a0) * 0.36, BY + math.sin(a0) * 0.36, BZ + 0.06),
           (BX + math.cos(am) * 0.44, BY + math.sin(am) * 0.44 - 0.03, BZ + 0.07),
           (BX + math.cos(a1) * 0.36, BY + math.sin(a1) * 0.36, BZ + 0.06)]
    tube('ligne', pts, 0.013, ROPE, seg=6, kind='knit')
    torus('bride', 0.1, 0.016, (BX + math.cos(a0) * 0.3, BY + math.sin(a0) * 0.3, BZ), ROPE_D, rot=eul(0, 0, a0), seg=14, minor=5, kind='knit')
cyl('clou', 0.02, 0.1, (BX, BY + 0.42, -2.95), IRON, rot=(PI2, 0, 0), seg=8, kind='metal')
rbox('plaque_b', (0.2, 0.05, 0.012), (BX, BY - 0.3, BZ + 0.1), CREAM, r=0.005, seg=1)
# ——— la barre à roue
with grp((-0.35, 3.82, -2.95), s=0.75):
    torus('jante', 0.3, 0.034, (0, 0, 0), OAK, rot=(PI2, 0, 0), seg=40, minor=8, kind='wood')
    torus('jante_l', 0.3, 0.012, (0, 0, 0.032), BRASS_D, rot=(PI2, 0, 0), seg=40, minor=5, kind='metal')
    cyl('moyeu', 0.08, 0.08, (0, 0, 0), BRASS, rot=(PI2, 0, 0), seg=18, bevel=0.015, kind='metal')
    ell('cache', (0.04, 0.04, 0.02), (0, 0, 0.045), BRASS_D, seg=12, kind='metal')
    for i in range(8):
        a = i / 8 * TAU
        c, s_ = math.cos(a), math.sin(a)
        tube('rayon', [(c * 0.07, s_ * 0.07, 0), (c * 0.3, s_ * 0.3, 0)], 0.016, OAK_D, seg=6, kind='wood')
        lathe('maneton', [(0.0001, 0), (0.02, 0), (0.03, 0.06), (0.022, 0.12), (0.032, 0.17), (0.0001, 0.2)], (c * 0.33, s_ * 0.33, 0), OAK, rot=(0, 0, a - PI2), seg=10, kind='wood')
# ——— le cadre du plan (le plan est peint dans le TSX, devant, à z = -2,935)
with grp((-1.5, 2.85, -2.96)):
    rbox('fond_p', (0.56, 0.82, 0.02), (0, 0, -0.018), OAK_P, r=0.006, seg=2, kind='wood')
    for x, y, w, h in ((0, 0.405, 0.62, 0.06), (0, -0.405, 0.62, 0.06), (0.285, 0, 0.06, 0.87), (-0.285, 0, 0.06, 0.87)):
        rbox('cadre', (w, h, 0.06), (x, y, 0), OAK_D, r=0.02, seg=3, kind='wood')
    rbox('cartel', (0.16, 0.04, 0.012), (0, -0.405, 0.034), BRASS, r=0.005, seg=1, kind='metal')
# ——— l'étagère
with grp((-0.55, 2.05, -2.85)):
    rbox('planche', (1.5, 0.05, 0.3), (0, 0, 0), OAK, r=0.02, seg=3, kind='wood')
    rbox('rebord', (1.48, 0.04, 0.02), (0, 0.035, 0.14), OAK_D, r=0.008, seg=2, kind='wood')
    for x in (-0.6, 0.6):
        prism('console', [(-0.11, 0.0), (0.11, 0.0), (0.11, -0.04), (-0.08, -0.22), (-0.11, -0.22)], 0.05, (x, -0.025, -0.02), OAK_D, r=0.012, rot=(0, -PI2, 0), kind='wood')
    for i, (x, c) in enumerate(((-0.55, 0x3a6a9c), (-0.42, 0xe9e2d2), (-0.29, 0x3a6a9c))):
        lathe('mug', [(0.0001, 0.025), (0.036, 0.025), (0.04, 0.03), (0.042, 0.11), (0.037, 0.115), (0.034, 0.035), (0.0001, 0.035)], (x, 0, 0.02), c, seg=18)
        torus('anse', 0.026, 0.008, (x + 0.055 * (1 if i != 1 else -1), 0.07, 0.02), c, rot=(PI2, 0, 0), seg=12, minor=5)
        torus('bord', 0.039, 0.004, (x, 0.113, 0.02), NAVY_D if i != 1 else NAVY, seg=18, minor=4)
    # la longue-vue couchée : trois tirages, un manchon de cuir
    cyl('lv1', 0.034, 0.24, (0.05, 0.06, 0.03), BRASS, rot=(0, 0, PI2), seg=14, bevel=0.006, kind='metal')
    cyl('lv2', 0.028, 0.2, (0.25, 0.055, 0.03), BRASS_D, rot=(0, 0, PI2), seg=14, bevel=0.006, kind='metal')
    cyl('lv3', 0.04, 0.12, (0.06, 0.065, 0.03), LEATHER, rot=(0, 0, PI2), seg=14, bevel=0.01, kind='leather')
    cyl('lv4', 0.044, 0.05, (-0.1, 0.069, 0.03), BRASS, rot=(0, 0, PI2), seg=14, bevel=0.01, kind='metal')
    # deux livres debout, un penché, et une boîte à tabac de fer-blanc
    for k, (x, c, h, rz) in enumerate(((0.47, NAVY, 0.22, 0), (0.53, RED, 0.2, 0), (0.62, LEATHER, 0.19, -0.28))):
        rbox('livre', (0.055, h, 0.2), (x + (0.03 if rz else 0), 0.025 + h / 2 - (0.012 if rz else 0), 0), c, r=0.012, seg=3, rot=(0, 0, rz), kind='leather')
        rbox('dos_l', (0.058, 0.02, 0.18), (x + (0.03 if rz else 0), 0.025 + h * 0.75, 0.012), BRASS_D, r=0.006, seg=1, rot=(0, 0, rz), kind='metal')
    cyl('boite', 0.045, 0.07, (-0.12, 0.06, 0.05), 0x5c8a6e, seg=16, bevel=0.01)
    cyl('boite_c', 0.047, 0.015, (-0.12, 0.1, 0.05), BRASS_D, seg=16, bevel=0.005, kind='metal')
# ——— le trophée : un bar d'argent sur une planche de chêne, plaque de laiton
with grp((1.35, 3.92, -2.95)):
    rbox('planche_t', (1.1, 0.4, 0.045), (0, 0, 0), OAK_D, r=0.02, seg=3, kind='wood')
    rbox('fond_t', (1.0, 0.3, 0.02), (0, 0, 0.03), OAK_P, r=0.012, seg=2, kind='wood')
    with grp((0.05, 0, 0.09)):
        ell('corps', (0.34, 0.085, 0.05), (0, 0, 0), 0x8fb0c8, seg=24)
        ell('ventre', (0.26, 0.05, 0.045), (0.03, -0.045, 0.006), 0xf0e8d0, seg=20)
        ell('dos_f', (0.3, 0.03, 0.04), (-0.02, 0.06, 0.004), 0x4f7a98, seg=16)
        ell('tete', (0.08, 0.07, 0.048), (0.29, 0.0, 0), 0x8fb0c8, seg=16)
        ell('bouche', (0.03, 0.014, 0.03), (0.37, -0.02, 0), 0x6e90a8, seg=10)
        ell('oeil', (0.02, 0.02, 0.01), (0.3, 0.025, 0.045), 0xf4efe3, seg=10)
        ell('pupille', (0.011, 0.011, 0.006), (0.302, 0.025, 0.053), 0x1c2430, seg=8)
        ell('ouie', (0.012, 0.055, 0.02), (0.22, 0.0, 0.037), 0x6e90a8, seg=10)
        for k in range(3):
            ell('ligne_l', (0.08, 0.006, 0.01), (-0.15 + k * 0.12, 0.012, 0.045), 0x6e90a8, seg=8)
        prism('dorsale', [(-0.14, 0.06), (0.08, 0.06), (-0.02, 0.15), (-0.12, 0.13)], 0.012, (0, 0, 0), 0x4f7a98, r=0.004)
        prism('anale', [(-0.14, -0.05), (-0.02, -0.06), (-0.08, -0.12)], 0.012, (0, 0, 0), 0x4f7a98, r=0.004)
        prism('caudale', [(-0.3, 0.0), (-0.46, 0.13), (-0.42, 0.0), (-0.46, -0.13)], 0.016, (0, 0, 0), 0x4f7a98, r=0.006)
        prism('pectorale', [(0.18, -0.02), (0.1, -0.06), (0.12, 0.0)], 0.008, (0, 0, 0.045), 0x6e90a8, r=0.003)
    rbox('plaque_t', (0.2, 0.06, 0.012), (0.33, -0.2, 0.03), BRASS, r=0.004, seg=1, kind='metal')
# ——— la corniche, les corbeaux, le montant, la traverse du lambris (mur du fond)
rbox('cavet', (6.4, 0.13, 0.12), (-0.11, 4.17, -2.94), CREAM, r=0.04, seg=3)
rbox('filet_c', (6.4, 0.05, 0.19), (-0.11, 4.26, -2.9), CREAM, r=0.02, seg=2)
rbox('bandeau', (6.3, 0.04, 0.16), (-0.11, 4.11, -2.93), OAK_P, r=0.015, seg=2, kind='wood')
rbox('traverse', (6.4, 0.05, 0.04), (-0.07, 0.72, -2.935), NAVY_D, r=0.015, seg=2)
for x in (-2.55, -1.15, 0.5, 2.0, 3.05):
    prism('corbeau', [(-0.05, 0.0), (0.06, 0.0), (0.06, -0.06), (0.0, -0.24), (-0.05, -0.24)], 0.1, (x, 4.06, -2.93), OAK_D, r=0.02, rot=(0, -PI2, 0), kind='wood')
    ell('goutte', (0.035, 0.035, 0.035), (x, 3.83, -2.88), OAK, seg=10, kind='wood')
rbox('montant', (0.13, 2.3, 0.06), (0.2, 3.0, -2.92), OAK_D, r=0.02, seg=3, kind='wood')
rbox('chapiteau', (0.17, 0.08, 0.08), (0.2, 4.05, -2.92), OAK, r=0.02, seg=2, kind='wood')
for y in (2.3, 3.2):
    rbox('bague_m', (0.17, 0.035, 0.075), (0.2, y, -2.92), BRASS_D, r=0.01, seg=2, kind='metal')
save('backwall', bake=512, normal=0.4, pattern=0.25, bake_ao=0.45)

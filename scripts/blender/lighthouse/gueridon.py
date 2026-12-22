"""Le guéridon du coin lecture : trois pieds galbés de chêne sombre à sabots de laiton, une colonne tournée à bagues, un plateau de
laiton à galerie relevée. Dessus : le livre du soir (toile marine, tranche crème, signet rouge) et les lunettes rondes posées sur lui,
le mug d'émail ouvert et son café (la vapeur est dans le TSX), la pipe du gardien couchée près d'un petit cendrier de coquillage.
Origine : le pied de la colonne au sol."""
from _lib import *
reset()
FLOOR = 0.478  # le fond du plateau
for i in range(3):
    a = i / 3 * TAU + 0.5
    c, s = math.cos(a), math.sin(a)
    P = [(c * rr, y, s * rr) for rr, y in ((0.05, 0.2), (0.14, 0.16), (0.22, 0.08), (0.26, 0.035))]
    tube('pied', P, [0.034, 0.03, 0.026, 0.024], OAK_D, seg=10, kind='wood')
    ell('sabot', (0.034, 0.028, 0.034), (c * 0.265, 0.028, s * 0.265), BRASS_D, seg=10, kind='metal')
lathe('colonne', [(0.0001, 0.12), (0.07, 0.12), (0.075, 0.15), (0.05, 0.2), (0.034, 0.25), (0.04, 0.28), (0.056, 0.31), (0.034, 0.35), (0.03, 0.4), (0.05, 0.43), (0.07, 0.455), (0.0001, 0.462)],
      (0, 0, 0), OAK_D, seg=20, kind='wood')
torus('bague', 0.043, 0.01, (0, 0.28, 0), BRASS, seg=16, minor=6, kind='metal')
lathe('plateau', [(0.0001, 0.455), (0.24, 0.455), (0.272, 0.462), (0.285, 0.48), (0.29, 0.515), (0.275, 0.518), (0.268, 0.49), (0.24, FLOOR), (0.0001, FLOOR)],
      (0, 0, 0), BRASS_D, seg=48, kind='metal')
torus('galerie', 0.283, 0.009, (0, 0.517, 0), BRASS, seg=48, minor=6, kind='metal')
# le livre fermé, toile marine
with grp((-0.07, FLOOR, -0.03), ry=0.3):
    rbox('couv', (0.27, 0.05, 0.2), (0, 0.025, 0), NAVY, r=0.012, seg=3, kind='fabric')
    rbox('pages', (0.255, 0.036, 0.19), (0.012, 0.025, 0), CREAM, r=0.008, seg=2, kind='fabric')
    rbox('dos', (0.025, 0.054, 0.205), (-0.127, 0.025, 0), NAVY_D, r=0.012, seg=3, kind='fabric')
    rbox('signet', (0.016, 0.004, 0.06), (0.05, 0.002, 0.12), RED, r=0.002, seg=1, kind='fabric')
    rbox('titre', (0.012, 0.03, 0.14), (-0.14, 0.025, 0), BRASS, r=0.004, seg=1, kind='metal')
    # les lunettes, pliées sur le livre
    for sx in (-1, 1):
        torus('verre', 0.028, 0.0045, (sx * 0.035, 0.056, 0.03), BRASS_D, rot=(PI2, 0, 0), seg=16, minor=5, kind='metal')
        rbox('branche', (0.006, 0.005, 0.085), (sx * 0.052, 0.056, -0.02), BRASS_D, r=0.002, seg=1, kind='metal')
    torus('pont', 0.008, 0.004, (0, 0.058, 0.03), BRASS_D, rot=(0, 0, 0), seg=10, minor=4, kind='metal')
# le mug d'émail ouvert, liseré marine, son café, son anse ; une coulure sur le flanc
MX, MZ = 0.12, 0.07
lathe('mug', [(0.0001, 0), (0.034, 0), (0.037, 0.006), (0.04, 0.088), (0.042, 0.092), (0.037, 0.094), (0.034, 0.088), (0.031, 0.01), (0.0001, 0.01)],
      (MX, FLOOR, MZ), 0xe9e2d2, seg=24, kind=None)
torus('liseré', 0.0405, 0.004, (MX, FLOOR + 0.09, MZ), NAVY, seg=24, minor=5)
cyl('cafe', 0.0335, 0.006, (MX, FLOOR + 0.072, MZ), 0x5a3420, seg=20)
torus('anse', 0.026, 0.008, (MX + 0.058, FLOOR + 0.048, MZ), 0xe9e2d2, rot=(PI2, 0, 0), seg=14, minor=6)
ell('coulure', (0.006, 0.02, 0.004), (MX - 0.01, FLOOR + 0.07, MZ + 0.038), 0x7a5232, seg=6)
# la pipe et son cendrier de coquillage
with grp((0.08, FLOOR, -0.17), ry=-0.6):
    lathe('cendrier', [(0.0001, 0), (0.05, 0), (0.06, 0.012), (0.062, 0.022), (0.055, 0.024), (0.046, 0.01), (0.0001, 0.009)], (0, 0, 0), 0xf2d6c4, seg=10)
    ell('cendre', (0.03, 0.004, 0.025), (0, 0.011, 0), 0x8a8a8a, seg=8)
with grp((-0.05, FLOOR + 0.014, 0.16), ry=0.4):
    lathe('fourneau', [(0.0001, -0.014), (0.016, -0.012), (0.022, 0.01), (0.022, 0.04), (0.017, 0.042), (0.015, 0.0), (0.0001, 0.0)], (0, 0, 0), OAK_D, seg=12, kind='wood')
    tube('tuyau', [(0.015, 0.0, 0), (0.06, 0.004, 0), (0.12, 0.012, 0)], [0.008, 0.007, 0.006], 0x2a2420, seg=8)
save('gueridon', bake=256, normal=0.4, pattern=0.25, bake_ao=0.45)

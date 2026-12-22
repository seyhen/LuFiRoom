"""Le coin du naturaliste, sur le tapis (repère de Props.tsx `NaturalistKit`, avant l'échelle 1,55 et la rotation 0,3).
Le carnet ouvert (couverture verte usée, deux cahiers de pages bombées, élastique et ruban), le crayon taillé et ses copeaux, la loupe
de laiton à manche tourné, les jumelles (corps gainés, pont, molette, oculaires, objectifs) sur leur courroie, la boîte d'aquarelle
ouverte et ses godets entamés, un pinceau, un gland et sa cupule, une plume de geai rayée. Les pages peintes restent un plan dans le TSX."""
from _lib import *
reset()
BINO, LENS = 0x3d4a3a, 0x8fb6c8
# le carnet : la couverture, deux cahiers bombés, le dos
rbox('couverture', (0.5, 0.016, 0.32), (0, 0.008, 0), COVER, r=0.008, kind='leather')
rbox('coin_use', (0.04, 0.017, 0.04), (0.235, 0.0085, 0.145), 0x6f8c5a, r=0.012, seg=2)
for k in (-1, 1):
    rbox('cahier', (0.225, 0.02, 0.29), (k * 0.115, 0.024, 0), PAPER, r=0.008)
    # les tranches feuilletées sur le devant
    for j in range(3):
        rbox('tranche', (0.22, 0.003, 0.004), (k * 0.115, 0.018 + j * 0.005, 0.146), 0xe8dcc0, r=0.001, seg=1)
rbox('pli', (0.012, 0.01, 0.29), (0, 0.031, 0), 0xe0d4b4, r=0.004)
rbox('elastique', (0.008, 0.006, 0.33), (0.205, 0.02, 0), 0x2e3a28, r=0.003, seg=1)
ribbon('ruban', lambda u, v: (-0.006 + 0.012 * u, 0.035 - 0.03 * v * v, 0.15 + 0.08 * v), 2, 6, 0.003, BLANKET, kind='fabric')
# le crayon jaune taillé, ses copeaux
g = Grp((0.16, 0.047, 0.06), ry=0.7)
cyl('crayon', 0.009, 0.18, g.p((0, 0, 0)), 0xe2b34a, rot=g.r((0, 0, PI2)), seg=6)
cyl('mine_bois', 0.009, 0.03, g.p((0.105, 0, 0)), PLANK, rot=g.r((0, 0, -PI2)), r_top=0.002, seg=6)
cyl('mine', 0.0025, 0.008, g.p((0.121, 0, 0)), 0x2a2420, rot=g.r((0, 0, -PI2)), r_top=0.0008, seg=6)
cyl('virole', 0.0095, 0.012, g.p((-0.095, 0, 0)), BRASS, rot=g.r((0, 0, PI2)), seg=8, kind='metal')
cyl('gomme', 0.009, 0.014, g.p((-0.108, 0, 0)), 0xe89a90, rot=g.r((0, 0, PI2)), seg=8, bevel=0.003)
for i, (x, z) in enumerate(((0.06, 0.13), (0.09, 0.15))):
    torus('copeau', 0.01, 0.003, (x, 0.042, z), PLANK, rot=(0.3, i, 0.2), seg=10, minor=4)
# la loupe
g = Grp((-0.34, 0.012, 0.12), ry=-0.5)
torus('loupe_cercle', 0.055, 0.009, g.p((0, 0.01, 0)), BRASS, rot=(0, 0, 0), seg=28, minor=8)
cyl('loupe_verre', 0.052, 0.005, g.p((0, 0.01, 0)), 0xbcd6e0, seg=28)
lathe('loupe_manche', [(0.0001, 0.0), (0.012, 0.004), (0.014, 0.03), (0.011, 0.05), (0.014, 0.08), (0.011, 0.11), (0.0001, 0.115)], g.p((0.065, 0.012, 0)), WALNUT, rot=g.r((0, 0, -PI2)), seg=12, kind='wood')
# les jumelles
g = Grp((0.42, 0, -0.18), ry=-0.4)
for k in (-1, 1):
    lathe('corps', [(0.0001, -0.08), (0.042, -0.08), (0.045, 0.0), (0.045, 0.08), (0.0001, 0.08)], g.p((0, 0.05, k * 0.05)), BINO, rot=g.r((0, 0, PI2)), seg=20, kind='leather')
    cyl('objectif_bague', 0.048, 0.03, g.p((0.08, 0.05, k * 0.05)), IRON, rot=g.r((0, 0, PI2)), seg=20, bevel=0.005, kind='metal')
    cyl('objectif', 0.039, 0.004, g.p((0.096, 0.05, k * 0.05)), LENS, rot=g.r((0, 0, PI2)), seg=20)
    cyl('oculaire', 0.027, 0.04, g.p((-0.1, 0.05, k * 0.05)), IRON, rot=g.r((0, 0, PI2)), r_top=0.031, seg=16, kind='metal')
    cyl('oeilleton', 0.03, 0.012, g.p((-0.125, 0.05, k * 0.05)), 0x2a2622, rot=g.r((0, 0, PI2)), seg=16, bevel=0.004)
rbox('pont', (0.07, 0.03, 0.06), g.p((-0.02, 0.075, 0)), IRON, r=0.01, rot=g.r(), kind='metal')
cyl('molette', 0.016, 0.03, g.p((-0.04, 0.09, 0)), 0x2a2622, rot=g.r((PI2, 0, 0)), seg=14, bevel=0.004)
tube('courroie', [g.p((-0.05, 0.05, -0.095)), g.p((-0.12, 0.012, -0.16)), g.p((-0.22, 0.008, -0.05)), g.p((-0.2, 0.008, 0.1)), g.p((-0.06, 0.05, 0.095))], 0.009, LEATHER, seg=6, kind='leather')
# la boîte d'aquarelle ouverte
g = Grp((-0.15, 0, -0.27), ry=0.2)
rbox('boite', (0.2, 0.02, 0.1), g.p((0, 0.01, 0)), IRON, r=0.006, rot=g.r(), kind='metal')
for i, c in enumerate((0x6f8f4a, 0xc9643f, 0xe2a93e, 0x3d6fb0, 0x8a5a3a)):
    rbox('godet', (0.032, 0.008, 0.036), g.p((-0.076 + i * 0.038, 0.022, 0.012)), LINEN, r=0.004, rot=g.r(), seg=2)
    ell('couleur', (0.013, 0.003, 0.015), g.p((-0.076 + i * 0.038 + (0.003 if i % 2 else -0.002), 0.0255, 0.012)), c, rot=g.r(), seg=10)
rbox('couvercle', (0.2, 0.1, 0.01), g.p((0, 0.06, -0.055)), IRON, r=0.005, rot=g.r((-0.25, 0, 0)), kind='metal')
rbox('palette', (0.18, 0.08, 0.004), g.p((0, 0.06, -0.048)), LINEN, r=0.003, rot=g.r((-0.25, 0, 0)), seg=1)
for i, c in enumerate((0x6f8f4a, 0x3d6fb0, 0xc9643f)):
    ell('melange', (0.02, 0.014, 0.002), g.p((-0.05 + i * 0.05, 0.065, -0.044 + 0.004 * i)), c, rot=g.r((-0.25 + PI2, 0, 0)), seg=10)
g = Grp((-0.02, 0.008, -0.2), ry=-0.3)
cyl('pinceau', 0.005, 0.16, g.p((0, 0, 0)), BLANKET, rot=g.r((0, 0, PI2)), seg=6)
cyl('pinceau_virole', 0.006, 0.02, g.p((0.09, 0, 0)), CHROME, rot=g.r((0, 0, PI2)), seg=8)
cyl('pinceau_poils', 0.007, 0.03, g.p((0.115, 0, 0)), 0x4a3a2a, rot=g.r((0, 0, -PI2)), r_top=0.001, seg=8)
# le gland et sa cupule écaillée
ell('gland', (0.024, 0.024, 0.032), (0.3, 0.024, 0.2), 0xc99a52, seg=14)
ell('gland_bout', (0.005, 0.005, 0.006), (0.3, 0.024, 0.233), 0x7a5a3a, seg=6)
ell('cupule', (0.027, 0.017, 0.021), (0.3, 0.03, 0.172), 0x7a5a3a, rot=(0.3, 0, 0), seg=14, kind='knit')
cyl('queue', 0.004, 0.02, (0.3, 0.036, 0.152), 0x7a5a3a, rot=(PI2, 0, 0), seg=5)
# la plume de geai : le rachis, deux vexilles rayées bleu, noir, blanc
g = Grp((-0.32, 0.006, -0.1), ry=0.9)
rod('rachis', g.p((-0.09, 0, 0)), g.p((0.09, 0.004, 0)), 0.0025, PAPER, seg=5)
for k in range(9):
    x = -0.06 + k * 0.016
    c = (0x5a8ac8, 0x2a2a3a, 0xf4f4ff)[k % 3]
    for s in (-1, 1):
        rbox('barbe', (0.014, 0.003, 0.014 - abs(k - 4) * 0.001), g.p((x, 0.002, s * 0.008)), c, r=0.0012, rot=g.r((0, s * 0.3, 0)), seg=1)
finish('kit', 256)

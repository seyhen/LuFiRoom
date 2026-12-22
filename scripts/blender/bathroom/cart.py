"""Le chariot de bain à trois plateaux, au devant de la pièce : quatre montants de laiton à pommeaux, quatre roulettes (chape, roue de
caoutchouc), trois plateaux de chêne à rebord, la poignée ; en haut trois bombes de bain mouchetées, une brosse à manche de bois, un flacon
d'huile ; au milieu deux serviettes roulées et un panier d'osier de savons ; en bas trois flacons à bandeau et une loofah.
Repère : le pied du chariot au centre (le composant le tourne de `ry`)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
BRASS, BRASS_D, OAK, OAK_D, INK = 0xd9b25a, 0xb98c3c, 0xdcb98c, 0xc29866, 0x4a3c44
YS = (0.14, 0.47, 0.8)
reset()
for sx in (-1, 1):
    for sz in (-1, 1):
        x, z = sx * 0.25, sz * 0.15
        cyl('montant', 0.014, 0.86, (x, 0.52, z), BRASS, seg=12, kind='metal')
        ball('pommeau', 0.022, (x, 0.965, z), BRASS, seg=12)
        cyl('chape', 0.02, 0.04, (x, 0.075, z), BRASS_D, seg=10, kind='metal')
        cyl('roue', 0.034, 0.024, (x, 0.034, z), INK, rot=(math.pi / 2, 0, 0), seg=18, bevel=0.008)
        cyl('moyeu', 0.012, 0.03, (x, 0.034, z), BRASS, rot=(math.pi / 2, 0, 0), seg=10)
for y in YS:
    rbox('plateau', (0.56, 0.026, 0.36), (0, y, 0), OAK, r=0.012, seg=3, kind='wood')
    for z in (-0.17, 0.17):
        rbox('rebord', (0.5, 0.03, 0.014), (0, y + 0.024, z), OAK_D, r=0.006, seg=2, kind='wood')
link('poignee', (0.25, 0.9, -0.15), (0.25, 0.9, 0.15), 0.011, BRASS, seg=8)
for z in (-0.15, 0.15):
    ball('noeud', 0.016, (0.25, 0.9, z), BRASS_D, seg=10)
# en haut : trois bombes de bain mouchetées
for i, (x, z, c, d) in enumerate(((-0.14, -0.08, 0xf2bcc6, 0xe48aa0), (-0.06, 0.07, 0xbfe3d2, 0x8fc6aa), (0.03, -0.09, 0xf6c6cf, 0xfff4e8))):
    ball('bombe', 0.042, (x, YS[2] + 0.054, z), c, seg=16, sy=0.92)
    for k in range(6):
        a, e = k * 1.1 + i, 0.5 + (k % 3) * 0.35
        ball('grain', 0.006, (x + math.cos(a) * math.cos(e) * 0.041, YS[2] + 0.054 + math.sin(e) * 0.037, z + math.sin(a) * math.cos(e) * 0.041), d, seg=6)
# la brosse de bain : manche de bois, tête ovale, fibres
link('manche', (0.0, YS[2] + 0.025, 0.1), (0.18, YS[2] + 0.03, 0.02), 0.011, OAK, seg=8, kind='wood')
ell('tete', (0.06, 0.022, 0.04), (0.2, YS[2] + 0.035, 0.01), OAK_D, rot=(0, 0.42, 0), seg=14, kind='wood')
ell('fibres', (0.055, 0.016, 0.036), (0.2, YS[2] + 0.018, 0.01), 0xe6c98f, rot=(0, 0.42, 0), seg=14, kind='knit')
# le flacon d'huile sauge
lathe_p('flacon', [(0.001, 0), (0.028, 0), (0.03, 0.08), (0.02, 0.105), (0.012, 0.12), (0.001, 0.12)], (0.2, YS[2] + 0.013, -0.1), 0x8dbd9d, seg=16)
cyl('bouchon', 0.012, 0.03, (0.2, YS[2] + 0.148, -0.1), 0xf4e5c8, seg=10, bevel=0.004)
# au milieu : deux serviettes roulées, un panier d'osier de savons
roll((-0.12, YS[1] + 0.07, 0.0), 0.055, 0.3, 0xeeb0bc, 0xfbe6e6, ry=0.1, band=0xfbe6e6)
roll((-0.12, YS[1] + 0.07 + 0.104, 0.0), 0.05, 0.28, 0xf4ead8, 0xe6a9b6, ry=-0.08, band=0xe6a9b6)
lathe_p('panier', [(0.001, 0), (0.075, 0), (0.088, 0.065), (0.094, 0.075), (0.085, 0.075), (0.072, 0.012), (0.001, 0.012)], (0.12, YS[1] + 0.013, 0), 0xd8b47a, seg=24, kind='knit')
for i, (x, z, c) in enumerate(((-0.03, 0.02, 0xf6c6cf), (0.035, -0.02, 0xcfe6c4), (0.0, 0.045, 0xe8c36a))):
    rbox('savon', (0.06, 0.035, 0.04), (0.12 + x, YS[1] + 0.07, z), c, r=0.013, seg=4, rot=(0, i, 0))
# en bas : trois flacons à bandeau d'étiquette, une loofah couchée
for i, (x, c, h) in enumerate(((-0.18, 0xee9fb0, 0.09), (-0.09, 0x8fc1de, 0.12), (0.0, 0x8dbd9d, 0.1))):
    z = -0.05 + (i % 2) * 0.05
    y = YS[0] + 0.013
    lathe_p('bouteille', [(0.001, y), (0.03, y), (0.031, y + h * 0.8), (0.016, y + h), (0.001, y + h)], (x, 0, z), c, seg=16)
    lathe_p('bandeau', [(0.0315, y + h * 0.25), (0.0325, y + h * 0.27), (0.0325, y + h * 0.58), (0.0315, y + h * 0.6)], (x, 0, z), 0xfdf1e2, seg=16)
    cyl('capuchon', 0.013, 0.03, (x, y + h + 0.012, z), 0xf4e5c8, seg=10, bevel=0.004)
link('loofah', (0.1, YS[0] + 0.052, -0.06), (0.22, YS[0] + 0.052, 0.07), 0.04, 0xe8c36a, seg=16, kind='knit')
for t in (0.25, 0.5, 0.75):
    place(torus('cote', 0.041, 0.006, (0, 0, 0), 0xd4ad55, seg=16, minor=5), (0.1 + 0.12 * t, YS[0] + 0.052, -0.06 + 0.13 * t), rot_to((0.12, 0, 0.13)))
n = export(os.path.join(OUT, 'cart.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.25)
print('cart', n, 'faces')

"""Deux bouteilles d'air sur leur râtelier de bois (repère de SubDress.tsx, Tanks : centre du râtelier au sol, tournées vers +z) :
fûts galbés (vert-de-gris et acier), bagues de laiton, robinets à volant rouge, sangles de cuir bouclées, tuyau enroulé et embout."""
from _lib import *

reset()
rbox('ratelier', (0.62, 0.05, 0.34), (0, 0.025, 0), WOOD_D, r=0.015, seg=4, kind='wood')
for s in (-1, 1):
    rbox('pied', (0.06, 0.04, 0.36), (s * 0.27, 0.02, 0), WOOD, r=0.015, seg=4, kind='wood')
TANK = [(0.0001, 0), (0.1, 0), (0.12, 0.02), (0.125, 0.1), (0.125, 0.52), (0.115, 0.6), (0.085, 0.665), (0.045, 0.7), (0.04, 0.74), (0.0001, 0.74)]
for i, x in enumerate((-0.15, 0.15)):
    col = STEEL if i else VERD
    lathe('bouteille', TANK, (x, 0.05, 0), col, seg=28, kind='metal')
    for y in (0.2, 0.42):
        cyl('bague', 0.13, 0.05, (x, 0.05 + y, 0), BAND, seg=26, bevel=0.008, kind='metal')
    lathe('robinet', [(0.03, 0), (0.05, 0.01), (0.055, 0.05), (0.04, 0.08), (0.02, 0.1), (0.0001, 0.1)], (x, 0.79, 0), BRASS, seg=14, kind='metal')
    cyl('tige', 0.01, 0.06, (x, 0.9, 0), BRASS_D, seg=8, kind='metal')
    torus('volant', 0.04, 0.008, (x, 0.91, 0), RED, seg=16, minor=6, kind='metal')
    cyl('sortie', 0.012, 0.07, (x + 0.05, 0.85, 0), BRASS_D, rot=(0, 0, PI2), seg=8, kind='metal')
    # une étiquette de fabricant : plaque crème sur l'épaule
    rbox('plaque', (0.08, 0.05, 0.01), (x, 0.4, 0.126), CREAM, r=0.004, seg=2, kind='fabric')
    # trace d'usage : un éclat sombre au pied
    ell('eclat', (0.03, 0.012, 0.02), (x + 0.08, 0.1, 0.1), IRON, seg=8, kind='metal')
# les sangles de cuir autour des deux fûts, et la boucle de laiton
for x in (-0.15, 0.15):
    cyl('sangle', 0.131, 0.05, (x, 0.55, 0), WINE_D, seg=26, kind='leather')
rbox('sangle_pont', (0.14, 0.045, 0.1), (0, 0.55, 0.0), WINE_D, r=0.012, seg=3, kind='leather')
rbox('boucle', (0.05, 0.055, 0.02), (0, 0.55, 0.14), BRASS, r=0.008, seg=3, kind='metal')
# le tuyau d'air enroulé, devant à droite, et son embout
pts = []
for k in range(41):
    a = k / 40 * PI * 2 * 3
    r = 0.17 - k / 40 * 0.03
    pts.append((0.42 + math.cos(a) * r, 0.02 + k / 40 * 0.055, 0.2 + math.sin(a) * r))
tube('tuyau', pts, 0.02, IRON, seg=10, kind='metal')
cyl('embout', 0.03, 0.07, (0.56, 0.07, 0.2), BRASS, rot=(0, 0, PI2), seg=12, kind='metal')
finish('tanks', 256)

"""Le scaphandre de cuivre sur son piédestal (repère de Decor.tsx, Helmet : pied du piédestal à l'origine, hublot de face vers +z) :
piédestal tourné d'acajou à corniche, plaque de laiton, collerette, casque de cuivre à bague et boulons, trois bagues de hublot,
bouton de tête, taches de vert-de-gris. Les verres, l'intérieur sombre des hublots et la grille restent dans le TSX."""
from _lib import *

reset()
PED = [(0.0, 0), (0.34, 0), (0.35, 0.025), (0.33, 0.05), (0.3, 0.07), (0.26, 0.1), (0.215, 0.15), (0.2, 0.25), (0.205, 0.4), (0.225, 0.5), (0.26, 0.56), (0.3, 0.6), (0.31, 0.64), (0.29, 0.66), (0.0, 0.66)]
lathe('piedestal', PED, (0, 0, 0), WOOD, seg=36, kind='wood')
# les cannelures du fût : huit baguettes d'acajou clair
for i in range(10):
    a = i / 10 * PI * 2
    ell('canelure', (0.022, 0.15, 0.022), (math.cos(a) * 0.215, 0.32, math.sin(a) * 0.215), WOOD_L, seg=10, kind='wood')
cyl('plateau', 0.27, 0.05, (0, 0.685, 0), BRASS, seg=36, kind='metal')
torus('anneau_h', 0.226, 0.014, (0, 0.5, 0), BRASS_D, seg=36, minor=8, kind='metal')
torus('anneau_b', 0.25, 0.012, (0, 0.115, 0), BRASS_D, seg=36, minor=8, kind='metal')
rbox('plaque', (0.14, 0.07, 0.015), (0, 0.32, 0.205), BRASS, r=0.006, seg=3, kind='metal')
for dx in (-0.055, 0.055):
    ell('vis', (0.008, 0.008, 0.006), (dx, 0.32, 0.215), BRASS_D, seg=8, kind='metal')
# le casque
Y = 0.98
cyl('collerette', 0.27, 0.1, (0, Y - 0.22, 0), BRASS, seg=36, r_top=0.3, kind='metal')   # fût plus large en haut
torus('collier', 0.27, 0.018, (0, Y - 0.14, 0), BRASS_D, seg=36, minor=8, kind='metal')
ell('dome', (0.3, 0.3, 0.3), (0, Y, 0), COPPER, seg=36, kind='metal')
torus('equateur', 0.298, 0.012, (0, Y + 0.02, 0), COPPER_D, seg=40, minor=8, kind='metal')
cyl('bouton', 0.03, 0.06, (0, Y + 0.3, 0), BRASS, seg=14, kind='metal')
ell('bouton_t', (0.04, 0.025, 0.04), (0, Y + 0.34, 0), BRASS_D, seg=14, kind='metal')
for i in range(14):
    a = i / 14 * PI * 2
    ell('boulon', (0.016, 0.016, 0.016), (math.cos(a) * 0.29, Y - 0.2, math.sin(a) * 0.29), BRASS_D, seg=8, kind='metal')
# les bagues de hublot : devant (grosse) et de chaque côté (0,7)
for a, sc in ((0, 1.0), (0.9, 0.7), (-0.9, 0.7)):
    d = (math.sin(a), 0, math.cos(a))
    c = (d[0] * 0.29, Y + 0.02, d[2] * 0.29)
    torus('bague', 0.09 * sc, 0.022 * sc, c, BRASS, rot=aim(d), seg=26, minor=8, kind='metal')
    for k in range(8):
        b = k / 8 * PI * 2
        # des boulons répartis sur la bague
        ox, oy = math.cos(b) * 0.115 * sc, math.sin(b) * 0.115 * sc
        e = (math.cos(a), 0, -math.sin(a))
        ell('b', (0.012, 0.012, 0.012), (c[0] + e[0] * ox, c[1] + oy, c[2] + e[2] * ox), BRASS_D, seg=6, kind='metal')
# vert-de-gris au creux de la collerette et sur le haut du casque
for x, y, z, r_ in ((-0.2, Y + 0.12, -0.19, 0.04), (0.0, Y - 0.12, -0.3, 0.06)):
    ell('vdg', (r_, r_ * 0.6, r_), (x, y, z), VERD, seg=10, kind='metal')
finish('helmet', 256)

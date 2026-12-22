"""La banquette sous le hublot (repère de Banquette.tsx : le groupe est à (PORT.x, 0, -2,58), la face avant vers +z) : trois coussins
d'assise capitonnés et trois dossiers boutonnés en cuir lie-de-vin avec leur rouleau et leur passepoil, deux coussins sarcelle à
bouts noués ; le coffre d'acajou à panneaux et sa plinthe, ses clous et les boutons de laiton, un rouleau de cartes marines."""
from _lib import *

reset()
XS = (-0.77, 0, 0.77)
for x in XS:
    # l'assise : un coussin bombé, sa face dessus plus claire, un passepoil, un creux autour du bouton
    rbox('assise', (0.72, 0.13, 0.62), (x, 0.55, 0.03), WINE_D, r=0.06, seg=6, kind='leather')
    ell('assise_haut', (0.325, 0.05, 0.28), (x, 0.557, 0.03), WINE_L, seg=26, kind='leather')
    cyl('pp_av', 0.014, 0.6, (x, 0.495, 0.345), WINE, rot=(0, 0, PI2), seg=10, kind='leather')
    # des plis de capitonnage en croix autour du bouton
    for dx, dz in ((-0.17, 0), (0.17, 0), (0, -0.15), (0, 0.15)):
        ell('pli', (0.04 if dz else 0.02, 0.012, 0.02 if dz else 0.04), (x + dx, 0.597, 0.03 + dz), WINE_D, seg=10, kind='leather')
    # le dossier : un bloc penché, sa face boutonnée, son rouleau en haut
    rbox('dossier', (0.72, 0.30, 0.15), (x, 0.79, -0.25), WINE_D, r=0.06, seg=6, rot=(-0.12, 0, 0), kind='leather')
    ell('dossier_face', (0.325, 0.13, 0.06), (x, 0.785, -0.185), WINE_L, seg=26, rot=(-0.12, 0, 0), kind='leather')
    cyl('rouleau', 0.05, 0.62, (x, 0.945, -0.265), WINE, rot=(0, 0, PI2), seg=14, kind='leather')
    ell('bout_r', (0.05, 0.05, 0.03), (x - 0.31, 0.945, -0.265), WINE_L, seg=12, kind='leather')
    ell('bout_r2', (0.05, 0.05, 0.03), (x + 0.31, 0.945, -0.265), WINE_L, seg=12, kind='leather')
# deux coussins sarcelle, un peu avachis, avec un bouton et un noeud au coin
for x, ry, rz in ((-0.88, 0.15, -0.08), (0.45, -0.2, 0.06)):
    rbox('coussin', (0.34, 0.26, 0.10), (x, 0.82, -0.11), TEAL, r=0.045, seg=6, rot=(-0.2, ry, rz), kind='fabric')
    ell('coussin_h', (0.15, 0.115, 0.045), (x, 0.82, -0.075), TEAL_L, seg=20, rot=(-0.2, ry, rz), kind='fabric')
    ell('coussin_b', (0.025, 0.025, 0.02), (x, 0.82, -0.04), TEAL, seg=10, rot=(-0.2, ry, rz), kind='fabric')
    cyl('coussin_pp', 0.012, 0.3, (x, 0.69, -0.075), CREAM, rot=(0, 0, PI2 + rz), seg=8, kind='fabric')
# le coffre d'acajou : caisse, plinthe, trois panneaux en relief, une rangée de clous de laiton
rbox('coffre', (2.3, 0.44, 0.7), (0, 0.25, 0), WOOD, r=0.06, seg=4, kind='wood_v')
rbox('coffre_plinthe', (2.36, 0.07, 0.74), (0, 0.035, 0), WOOD_D, r=0.03, seg=3, kind='wood')
for x in XS:
    rbox('coffre_panneau', (0.6, 0.2, 0.03), (x, 0.24, 0.355), WOOD_L, r=0.02, seg=2, kind='wood_v')
    rbox('coffre_cadre', (0.66, 0.26, 0.02), (x, 0.24, 0.348), WOOD_D, r=0.012, seg=2, kind='wood')
for i in range(12):
    ell('clou', (0.018, 0.018, 0.012), (-1.05 + 2.1 * i / 11, 0.42, 0.355), BRASS, seg=8, kind='metal')
# les boutons de laiton au creux des dossiers et des assises
for x in XS:
    for dx, dy in ((-0.17, 0.05), (0.17, 0.05), (0, -0.06)):
        ell('bouton', (0.02, 0.02, 0.012), (x + dx, 0.8 + dy * 0.993, -0.168 - dy * 0.12), BRASS, rot=(-0.12, 0, 0), seg=8, kind='metal')
    ell('bouton', (0.022, 0.012, 0.022), (x, 0.607, 0.03), BRASS, seg=8, kind='metal')
# un rouleau de cartes marines posé sur l'assise du milieu, son ruban rouge et sa carte qui se déroule
cyl('carte', 0.035, 0.46, (0, 0.645, 0.14), PAPER, rot=(0, 0.4, PI2), seg=16, kind='fabric')
cyl('carte_ruban', 0.037, 0.024, (-0.09, 0.645, 0.177), RED, rot=(0, 0.4, PI2), seg=16)
rbox('carte_pan', (0.2, 0.006, 0.12), (0.12, 0.612, 0.23), 0xeadcb8, r=0.003, seg=1, rot=(0, 0.4, -0.05), kind='fabric')
finish('banquette', 256)

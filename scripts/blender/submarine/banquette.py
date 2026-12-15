"""La banquette sous le hublot (repère de Banquette.tsx : le groupe est à (PORT.x, 0, -2,58), la face avant vers +z) : trois coussins
d'assise capitonnés et trois dossiers boutonnés en cuir lie-de-vin avec leur rouleau et leur passepoil, deux coussins sarcelle à
bouts noués. Le coffre d'acajou, les clous et les boutons de laiton restent dans le TSX."""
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
finish('banquette', 256)

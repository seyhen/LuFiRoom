"""La coque sous le carré et sa rambarde (repère du monde de la pièce : elle se pose à l'origine) : le socle d'acier à congés, deux
bandeaux de laiton rivetés, les deux ballasts vert-de-gris couchés avec leurs cerclages, leurs calottes et leurs trappes boulonnées,
la quille, les bagues des petits hublots de service (leur lumière reste dans le TSX), le carénage de l'arbre d'hélice, le projecteur de
proue (sa lentille et son faisceau restent dans le TSX), des anodes, une échelle de coupée ; la rambarde basse (poteaux tournés et
cordes de chanvre)."""
from _lib import *

reset()
HULL = 0x37505a
rbox('coque', (6.86, 0.8, 6.86), (-0.07, -0.45, -0.07), HULL, r=0.3, seg=6, kind='metal')
for y in (-0.1, -0.78):
    rbox('bandeau', (6.92, 0.07, 6.92), (-0.07, y, -0.07), BAND, r=0.03, seg=3, kind='metal')
# des rivets sous le bandeau du haut, sur les deux faces que voit la caméra
for k in range(23):
    t = -3.2 + k * 0.29
    ell('rivet', (0.02, 0.02, 0.014), (t, -0.17, 3.37), BRASS_D, seg=8, kind='metal')
    ell('rivet', (0.014, 0.02, 0.02), (3.37, -0.17, t), BRASS_D, seg=8, kind='metal')
# les bagues des petits hublots de service (face avant +z, face de droite +x)
for t in (-2.4, -1.2, 0, 1.2, 2.4):
    torus('hublot', 0.15, 0.035, (t, -0.45, 3.37), BRASS, rot=(PI2, 0, 0), seg=28, minor=10, kind='metal')
    torus('hublot', 0.15, 0.035, (3.37, -0.45, t), BRASS, rot=(0, 0, PI2), seg=28, minor=10, kind='metal')
    for k in range(6):
        a = k / 6 * PI * 2
        ell('hublot_vis', (0.012, 0.012, 0.01), (t + math.cos(a) * 0.2, -0.45 + math.sin(a) * 0.2, 3.385), BRASS_D, seg=6, kind='metal')
        ell('hublot_vis', (0.01, 0.012, 0.012), (3.385, -0.45 + math.sin(a) * 0.2, t + math.cos(a) * 0.2), BRASS_D, seg=6, kind='metal')
# les ballasts
for z in (-1.7, 1.55):
    cyl('ballast', 0.62, 5.4, (-0.07, -1.2, z), VERD, rot=(0, 0, PI2), seg=40, kind='metal')
    for x in (-2.4, -0.9, 0.9, 2.4):
        cyl('cerclage', 0.645, 0.12, (x, -1.2, z), BAND, rot=(0, 0, PI2), seg=40, bevel=0.02, kind='metal')
    ell('calotte', (0.42, 0.62, 0.62), (2.62, -1.2, z), VERD, seg=36, kind='metal')
    ell('calotte_ar', (0.36, 0.62, 0.62), (-2.76, -1.2, z), VERD, seg=36, kind='metal')
    # la trappe boulonnée au nez du ballast
    cyl('trappe', 0.22, 0.04, (3.03, -1.2, z), BRASS_D, rot=(0, 0, PI2), seg=28, bevel=0.012, kind='metal')
    for k in range(8):
        a = k / 8 * PI * 2
        ell('trappe_vis', (0.012, 0.018, 0.018), (3.055, -1.2 + math.sin(a) * 0.17, z + math.cos(a) * 0.17), BRASS, seg=6, kind='metal')
    # une anode de zinc sous le ventre
    rbox('anode', (0.4, 0.08, 0.12), (1.6, -1.81, z + 0.1), STEEL, r=0.035, seg=3, kind='metal')
    # des traces de rouille vert-de-gris plus sombres
    ell('patine', (0.3, 0.2, 0.05), (1.4, -1.05, z + 0.6), 0x5a9a8a, rot=(0.3, 0, 0), seg=14, kind='metal')
rbox('quille', (5.0, 0.3, 0.7), (-0.07, -1.7, -0.07), HULL_D, r=0.1, seg=4, kind='metal')
# le carénage de l'arbre d'hélice
cyl('carenage', 0.22, 0.7, (-3.75, -1.2, 0), HULL, rot=(0, 0, PI2), seg=24, r_top=0.1, kind='metal')
torus('carenage_bague', 0.17, 0.02, (-3.6, -1.2, 0), BAND, rot=(0, 0, PI2), seg=24, minor=8, kind='metal')
# le projecteur de proue
cyl('projecteur', 0.26, 0.3, (3.6, -0.35, 0.9), BRASS, rot=(0, 0, PI2), seg=28, r_top=0.22, bevel=0.03, kind='metal')
torus('projecteur_lunette', 0.2, 0.03, (3.75, -0.35, 0.9), BRASS_D, rot=(0, 0, PI2), seg=28, minor=8, kind='metal')
rbox('projecteur_patte', (0.22, 0.12, 0.32), (3.47, -0.52, 0.9), BRASS_D, r=0.04, seg=3, kind='metal')
for s in (-1, 1):
    ell('projecteur_pivot', (0.04, 0.05, 0.05), (3.58, -0.35, 0.9 + s * 0.27), BRASS_D, seg=10, kind='metal')
# l'échelle de coupée, accrochée au flanc droit, entre deux hublots
for s in (-1, 1):
    cyl('echelle_montant', 0.022, 0.9, (3.42, -0.35, 1.8 + s * 0.18), BRASS, seg=10, kind='metal')
for k in range(4):
    cyl('echelle_barreau', 0.016, 0.36, (3.42, -0.7 + k * 0.2, 1.8), BRASS_D, rot=(PI2, 0, 0), seg=8, kind='metal')
# la rambarde basse : poteaux tournés et cordes de chanvre en creux
FRONT_X = (-1.5, -0.55, 0.4, 1.35, 2.3, 3.08)
SIDE_Z = (3.08, 2.1, 1.1, 0.1, -0.9, -1.9, -2.7)
STANCH = [(0.0, 0), (0.06, 0), (0.065, 0.015), (0.04, 0.04), (0.02, 0.08), (0.02, 0.28), (0.03, 0.32), (0.032, 0.38), (0.026, 0.41), (0.0, 0.42)]
posts = [(x, 3.08) for x in FRONT_X] + [(3.08, z) for z in SIDE_Z[1:]]
for x, z in posts:
    lathe('poteau', STANCH, (x, 0, z), BRASS, seg=14, kind='metal')


def rope(a, b):
    pts = []
    for k in range(9):
        t = k / 8
        pts.append((a[0] + (b[0] - a[0]) * t, 0.36 - math.sin(t * PI) * 0.07, a[1] + (b[1] - a[1]) * t))
    tube('corde', pts, 0.012, 0xe6d6b0, seg=6, kind='fabric')


for i in range(len(FRONT_X) - 1):
    rope((FRONT_X[i], 3.08), (FRONT_X[i + 1], 3.08))
for i in range(len(SIDE_Z) - 1):
    rope((3.08, SIDE_Z[i]), (3.08, SIDE_Z[i + 1]))
finish('hull', 512)

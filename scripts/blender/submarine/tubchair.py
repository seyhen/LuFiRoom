"""Le fauteuil crapaud lie-de-vin (repère de TubChair.tsx : pied à l'origine, face avant vers +z) : coque en demi-baquet (dossier et
accoudoirs d'un seul tenant), plinthe sombre, assise et son coussin, coussin crème à bouton sarcelle. Quatre pieds tournés de laiton à boule, une rangée de clous sur la plinthe."""
from _lib import *

reset()
# la plinthe sombre et le corps : un baquet, creusé devant
rbox('plinthe', (0.94, 0.26, 0.86), (0, 0.32, 0), WINE_D, r=0.1, seg=6, kind='leather')
# le dos et les côtés du baquet (un arc de trois blocs : dossier, deux accoudoirs)
rbox('dos', (0.98, 0.78, 0.30), (0, 0.67, -0.30), WINE, r=0.12, seg=6, kind='leather')
for s in (-1, 1):
    rbox('flanc', (0.24, 0.62, 0.86), (s * 0.36, 0.62, -0.02), WINE, r=0.1, seg=6, kind='leather')
    cyl('rouleau', 0.085, 0.82, (s * 0.36, 0.92, -0.04), WINE_L, rot=(PI2, 0, 0), seg=16, kind='leather')
    ell('rouleau_bout', (0.085, 0.085, 0.05), (s * 0.36, 0.92, 0.37), WINE_L, seg=14, kind='leather')
    ell('bouton_f', (0.03, 0.03, 0.02), (s * 0.36, 0.92, 0.415), WINE_D, seg=10, kind='leather')
cyl('rouleau_dos', 0.085, 0.82, (0, 1.06, -0.30), WINE_L, rot=(0, 0, PI2), seg=16, kind='leather')
for s in (-1, 1):
    ell('rouleau_coin', (0.085, 0.085, 0.085), (s * 0.41, 1.06, -0.30), WINE_L, seg=14, kind='leather')
# le fond capitonné du dossier : trois rangs de losanges creusés par leurs boutons
ell('dos_face', (0.36, 0.3, 0.07), (0, 0.78, -0.17), WINE_L, seg=24, kind='leather')
for x, y in ((-0.18, 0.88), (0.18, 0.88), (0, 0.74), (-0.18, 0.62), (0.18, 0.62), (0, 0.98)):
    ell('capiton', (0.026, 0.026, 0.016), (x, y, -0.108), WINE_D, seg=10, kind='leather')
# l'assise (coussin), son jonc, une trace d'usage (creux au milieu)
rbox('assise', (0.62, 0.12, 0.6), (0, 0.5, 0.1), WINE_D, r=0.055, seg=6, kind='leather')
ell('assise_haut', (0.29, 0.05, 0.27), (0, 0.55, 0.1), WINE_L, seg=24, kind='leather')
ell('assise_creux', (0.1, 0.012, 0.1), (0, 0.598, 0.1), WINE_D, seg=12, kind='leather')
cyl('jonc', 0.014, 0.58, (0, 0.44, 0.405), WINE, rot=(0, 0, PI2), seg=10, kind='leather')
# le coussin crème dans le dos
rbox('coussin', (0.34, 0.26, 0.10), (0.04, 0.86, -0.22), CREAM, r=0.05, seg=6, rot=(-0.3, 0.12, 0.08), kind='fabric')
ell('coussin_h', (0.15, 0.115, 0.045), (0.04, 0.855, -0.185), CREAM, seg=18, rot=(-0.3, 0.12, 0.08), kind='fabric')
ell('coussin_b', (0.024, 0.024, 0.02), (0.04, 0.86, -0.15), TEAL, seg=10, rot=(-0.3, 0.12, 0.08), kind='fabric')
FOOT = [(0.03, 0), (0.04, 0.02), (0.045, 0.045), (0.032, 0.09), (0.028, 0.14), (0.036, 0.18), (0.034, 0.21), (0.0, 0.21)]
for x, z in ((-0.36, -0.34), (0.36, -0.34), (-0.36, 0.34), (0.36, 0.34)):
    lathe('pied', [(0.0001, 0)] + FOOT, (x, 0, z), BRASS, seg=14, kind='metal')
for i in range(9):
    ell('clou', (0.02, 0.02, 0.012), (-0.36 + i * 0.09, 0.3, 0.436), BRASS, seg=8, kind='metal')
finish('tubchair', 256)

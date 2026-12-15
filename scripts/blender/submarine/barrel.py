"""Le tonneau de cartes (repère de SubDress.tsx, ChartBarrel : pied à l'origine) : ventre bombé de douelles d'acajou, trois cerclages
de laiton, cinq cartes roulées qui dépassent à des hauteurs différentes, nouées de rouge, un sceau de cire."""
from _lib import *

reset()
BARREL = [(0.0001, 0), (0.2, 0), (0.225, 0.03), (0.245, 0.22), (0.235, 0.4), (0.22, 0.46), (0.205, 0.46), (0.2, 0.44), (0.0001, 0.43)]
lathe('tonneau', BARREL, (0, 0, 0), WOOD, seg=32, kind='wood_v')
for i, y in enumerate((0.05, 0.22, 0.38)):
    r_ = 0.236 + (0.012 if i == 1 else 0)
    # le ventre bombe : le cerclage suit
    cyl('cercle', r_, 0.035, (0, y, 0), BAND, seg=32, bevel=0.008, kind='metal')
# les rivets sur le cerclage du milieu
for k in range(12):
    a = k / 12 * PI * 2
    ell('rivet', (0.012, 0.012, 0.012), (math.cos(a) * 0.252, 0.22, math.sin(a) * 0.252), BRASS_D, seg=6, kind='metal')
# les cartes roulées
for i, (x, z, top, lean) in enumerate(((-0.06, 0.07, 0.62, 0.12), (0.08, 0.04, 0.78, -0.15), (0.0, -0.1, 0.55, 0.06), (-0.1, -0.02, 0.7, -0.08), (0.1, 0.1, 0.58, 0.1))):
    g = Grp((x, 0.2, z), rz=lean)
    h = top - 0.2
    cyl('carte', 0.026, h, g.p((0, h / 2 + 0.1, 0)), PAPER if i % 2 else CREAM, rot=g.r(), seg=14, kind='fabric')
    ell('carte_bout', (0.026, 0.01, 0.026), g.p((0, h + 0.1, 0)), 0xc9b88a, rot=g.r(), seg=12, kind='fabric')
    cyl('noeud', 0.029, 0.022, g.p((0, h - 0.02, 0)), RED, rot=g.r(), seg=12, kind='fabric')
    ell('cire', (0.014, 0.014, 0.01), g.p((0.0, h - 0.02, 0.028)), RED, rot=g.r(), seg=8)
finish('barrel', 128)

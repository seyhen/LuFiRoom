"""Le torii vermillon de l'entrée du sentier (repère de Torii : pied au sol, la traverse le long de x, on le traverse selon z) : deux piliers
qui s'effilent et penchent l'un vers l'autre sur leurs pieds de laque noire, la traverse basse (nuki) qui dépasse, la cale et son
écusson, le second linteau (shimaki) et le grand linteau noir (kasagi) aux bouts relevés."""
from _lib import *

VERM, BLACK = 0xd8402e, 0x2a2420
reset()
for px in (-0.95, 0.95):
    g = Grp((px, 0, 0), rz=-math.copysign(0.03, px))
    cyl('pilier', 0.15, 2.6, g.p((0, 1.3, 0)), VERM, r_top=0.118, rot=g.r(), seg=22, bevel=0.01, kind='wood_v')
    cyl('pied', 0.205, 0.33, g.p((0, 0.165, 0)), BLACK, r_top=0.17, rot=g.r(), seg=22, bevel=0.012, kind='wood')
    torus('pied_cercle', 0.19, 0.016, g.p((0, 0.3, 0)), BLACK, rot=g.r(), seg=24, minor=6)
rbox('nuki', (3.0, 0.15, 0.15), (0, 1.95, 0), VERM, r=0.04, seg=4, kind='wood_v')
rbox('cale', (0.16, 0.36, 0.14), (0, 2.2, 0), VERM, r=0.03, seg=4, kind='wood_v')
rbox('ecusson', (0.15, 0.2, 0.02), (0, 2.2, 0.08), BLACK, r=0.01, seg=3)
rbox('shimaki', (2.76, 0.16, 0.22), (0, 2.45, 0), VERM, r=0.05, seg=4, kind='wood_v')
# le kasagi : une pièce centrale et, de chaque côté, deux tronçons qui se relèvent
rbox('kasagi_centre', (2.0, 0.26, 0.28), (0, 2.66, 0), BLACK, r=0.05, seg=4, kind='wood')
for s in (-1, 1):
    rbox('kasagi_a', (0.5, 0.26, 0.28), (s * 1.2, 2.68, 0), BLACK, r=0.05, seg=4, rot=(0, 0, s * 0.1), kind='wood')
    rbox('kasagi_b', (0.42, 0.26, 0.28), (s * 1.62, 2.74, 0), BLACK, r=0.05, seg=4, rot=(0, 0, s * 0.22), kind='wood')
    rbox('shimaki_bout', (0.1, 0.17, 0.23), (s * 1.38, 2.45, 0), VERM, r=0.04, seg=3)
save('torii', bake=128)

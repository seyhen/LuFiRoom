"""Le tonneau de récupération de la cage d'escalier : ventre galbé en douelles, quatre cerceaux de fer, couvercle à rebord avec
sa bonde, un robinet de laiton, une tache d'humidité à son pied. 0,46 de large au ventre, 0,73 de haut, pied au sol."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
W1, W2, W3, STEEL, BRASS = 0xb98a58, 0xa67a4c, 0xc89c68, 0x2e2c34, 0xd9b25a
reset()
H = 0.73
def rad(y):  # le galbe : plus large au milieu
    t = (y / H - 0.5) * 2
    return 0.185 + 0.055 * (1 - t * t)
N = 22
for k in range(N):
    a = k / N * math.tau
    for j, (y0, y1) in enumerate(((0.02, 0.2), (0.2, 0.38), (0.38, 0.55), (0.55, 0.72))):
        ym = (y0 + y1) / 2
        r = rad(ym) - 0.018
        tilt = (rad(y1) - rad(y0)) / (y1 - y0)
        rbox('douelle', (0.035, y1 - y0 + 0.004, 0.08), (math.cos(a) * r, ym, math.sin(a) * r), (W1, W2, W3, W2)[k % 4], r=0.016, seg=3, rot=(0, -a, 0), kind='wood_v')
cyl('fond', 0.17, 0.04, (0, 0.025, 0), W2, seg=24, bevel=0.01, kind='wood')
cyl('dessus', 0.2, 0.05, (0, 0.71, 0), W3, seg=28, bevel=0.015, kind='wood')
torus('rebord', 0.2, 0.016, (0, 0.735, 0), W1, seg=28, minor=8, kind='wood')
for y in (0.08, 0.2, 0.52, 0.67):
    torus('cerceau', rad(y) + 0.003, 0.016, (0, y, 0), STEEL, seg=40, minor=8, kind='metal')
ell('bonde', (0.04, 0.012, 0.04), (0.07, 0.742, 0.04), 0x5e3f2a, seg=12)
ell('planche_c', (0.1, 0.006, 0.01), (-0.05, 0.737, 0.0), W1, seg=8)
# le robinet de laiton sur le devant, un peu sous le ventre
link('robinet', (0, 0.14, rad(0.14)), (0, 0.14, rad(0.14) + 0.09), 0.022, BRASS, seg=10)
link('bec', (0, 0.14, rad(0.14) + 0.09), (0, 0.09, rad(0.14) + 0.1), 0.018, BRASS, seg=8)
ell('manette', (0.05, 0.012, 0.012), (0, 0.175, rad(0.14) + 0.04), BRASS, seg=8)
n = export(os.path.join(OUT, 'barrel.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4)
print('barrel', n, 'faces')

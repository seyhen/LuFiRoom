"""L'échelle de bois appuyée au mur du fond (origine : le milieu des pieds au sol ; elle penche de 0,2 rad vers -z) : deux montants
aux arêtes rondes, cinq barreaux tournés et leurs chevilles, des sabots de fer, un chiffon noué, un pot de peinture verte coincé sur un
barreau avec son anse et une coulure, une brosse posée en travers."""
import os
from _lib import *
reset()
th = -0.2
def L(x, y, z):
    return (x, y * math.cos(th) - z * math.sin(th), y * math.sin(th) + z * math.cos(th))
for x in (-0.2, 0.2):
    link('montant', L(x, 0.02, 0), L(x, 1.7, 0), 0.024, WOOD, seg=10, kind='wood_v')
    rbox('sabot', (0.055, 0.035, 0.045), L(x, 0.018, 0), IRON_D, r=0.012, seg=3, rot=(th, 0, 0), kind='metal')
    ell('bout', (0.026, 0.02, 0.026), L(x, 1.71, 0), WOOD_D, seg=10, kind='wood')
for y in (0.25, 0.55, 0.85, 1.15, 1.45):
    link('barreau', L(-0.215, y, 0), L(0.215, y, 0), 0.014, WOOD_D, seg=10, kind='wood')
    for x in (-0.222, 0.222):
        ell('cheville', (0.008, 0.016, 0.016), L(x, y, 0), 0x6e4c30, seg=8)
# le chiffon noué sur le montant gauche
ell('chiffon', (0.04, 0.06, 0.035), L(-0.2, 0.7, 0.02), CREAM, seg=12, kind='fabric')
link('pan', L(-0.2, 0.68, 0.04), L(-0.18, 0.55, 0.06), 0.02, CREAM, r1=0.012, seg=8, kind='fabric')
# le pot de peinture sur le barreau de 1,15
px, py, pz = 0.0, 1.15, 0.06
cyl('pot', 0.07, 0.11, L(px, py + 0.06, pz), STEEL, seg=22, kind='metal')
torus('bord', 0.07, 0.005, L(px, py + 0.115, pz), 0x9aa2ac, seg=22, minor=5, kind='metal')
cyl('peinture', 0.064, 0.006, L(px, py + 0.11, pz), 0x6fae4e, seg=22)
ell('coulure', (0.012, 0.035, 0.006), L(px + 0.05, py + 0.08, pz + 0.05), 0x6fae4e, seg=8)
tube('anse', [L(px - 0.07, py + 0.1, pz), L(px - 0.04, py + 0.17, pz + 0.02), L(px + 0.04, py + 0.17, pz + 0.02), L(px + 0.07, py + 0.1, pz)], 0.004, IRON_D, seg=5, steps=3)
link('brosse', L(-0.1, py + 0.13, pz + 0.02), L(0.12, py + 0.14, pz - 0.02), 0.008, WOOD_L, seg=6)
rbox('soies', (0.05, 0.03, 0.02), L(0.14, py + 0.13, pz - 0.02), 0x6fae4e, r=0.008, seg=2)
print('ladder', export(os.path.join(OUT, 'ladder.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

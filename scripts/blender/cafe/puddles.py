"""Les flaques du café : le contour irrégulier, quelques gouttes éclaboussées autour. Dessus à 8 mm au plus, matière transparente dans le TSX.
Repère : le centre de la flaque à l'origine, sur le sol (le TSX la pose)."""
from deco import *

WATER, PUDDLE = 0x8fc4f4, 0x3f5a85
# sous le duffle-coat : sur le paillasson, claire
reset()
puddle('p', 0.24, 0.19, (0, 0.001, 0), WATER, seed=0.4, thick=0.006)
for x, z, rx, rz in ((0.27, 0.1, 0.05, 0.036), (-0.3, -0.05, 0.04, 0.03), (0.1, -0.24, 0.035, 0.028)):
    ell('goutte', (rx, 0.0035, rz), (x, 0.0045, z), WATER, seg=8)
print(save('puddle_coat'))
# sous le porte-parapluies, et devant la porte : plus sombres
reset()
puddle('p', 0.44, 0.31, (0, 0.002, 0), PUDDLE, seed=1.3, thick=0.008)
for x, z, rx, rz in ((0.5, 0.12, 0.07, 0.05), (-0.52, -0.1, 0.05, 0.036), (0.05, 0.36, 0.05, 0.034)):
    ell('goutte', (rx, 0.0035, rz), (x, 0.0055, z), PUDDLE, seg=8)
print(save('puddle_stand'))
reset()
puddle('p', 0.42, 0.33, (0, 0.002, 0), PUDDLE, seed=2.9, thick=0.008)
for x, z, rx, rz in ((0.47, -0.05, 0.06, 0.04), (-0.2, 0.37, 0.045, 0.033)):
    ell('goutte', (rx, 0.0035, rz), (x, 0.0055, z), PUDDLE, seg=8)
print(save('puddle_door'))

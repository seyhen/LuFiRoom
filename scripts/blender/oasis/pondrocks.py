"""Les pierres de la mare (origine = centre de la mare, au sol) : le chaos de grès roux d'où tombe la source (trois blocs, bec de pierre, galets, mousse au pied)
et la couronne de galets plats autour de l'eau (demi-axes 0,95 × 0,75)."""
from _lib import *

STONE, STONE_D, ALGAE = 0xc2a37a, 0x9a7a56, 0x6a8a46
SPRING = (0.5, 0, -0.5)
LIP_Y = 0.56

reset()
rock('bloc', (SPRING[0], 0.27, SPRING[2] - 0.15), (0.38, 0.33, 0.33), STONE, seed=1, bump=0.16, floor=-0.02, moss=0.18, mosscol=ALGAE, rot=(0, 0.5, 0))
rock('bloc', (SPRING[0] - 0.42, 0.18, SPRING[2] - 0.1), (0.28, 0.22, 0.26), STONE_D, seed=4, bump=0.2, floor=-0.02, moss=0.2, mosscol=ALGAE, rot=(0, 1.9, 0))
rock('bloc', (SPRING[0] + 0.45, 0.14, SPRING[2] - 0.2), (0.26, 0.17, 0.27), STONE, seed=2, bump=0.2, floor=-0.02, moss=0.25, mosscol=ALGAE, rot=(0, 3.1, 0))
rock('galet', (SPRING[0] + 0.1, 0.03, SPRING[2] + 0.18), (0.18, 0.06, 0.13), STONE_D, seed=7, bump=0.12, floor=0.0, rot=(0, 0.8, 0))
rock('galet', (SPRING[0] - 0.2, 0.03, SPRING[2] + 0.12), (0.1, 0.045, 0.09), STONE, seed=3, bump=0.1, floor=0.0)
# le bec de pierre d'où part le filet
ell('bec', (0.11, 0.04, 0.085), (SPRING[0] + 0.06, LIP_Y + 0.0, SPRING[2] + 0.12), STONE_D, rot=(0.2, 0.7, -0.3), seg=14, kind='stone')
# les galets plats du bord, serrés devant, plus gros derrière
for i in range(13):
    a = i / 13 * math.tau + 0.2
    r = 1.02 + ((i * 3) % 4) * 0.015
    x, z = math.cos(a) * 0.95 * r, math.sin(a) * 0.75 * r
    if z < -0.35 and -0.2 < x < 0.9:
        continue
    rock('galet', (x, 0.03, z), (0.17 + (i % 3) * 0.04, 0.07 + (i % 2) * 0.025, 0.12 + (i % 4) * 0.02), STONE if i % 3 else STONE_D, seed=i + 11, bump=0.14, floor=0.0, rot=(0, a * 2, 0))
kinds(bloc='stone', galet='stone', bec='stone')
print(save('pondrocks', bake=BK(256)))

"""Le coin des bottes (origine : le centre du bac au sol, devant vers +z) : un bac de bois à lattes et rebords, deux bottes de caoutchouc
rouille à revers jaune côte à côte (tige, cou-de-pied, pied arrondi, talon, semelle crème crantée), de la terre séchée tombée des
semelles et une brosse à ongles de jardinier."""
import os
from _lib import *
reset()
rbox('fond', (0.74, 0.04, 0.34), (0, 0.02, 0), WOOD_D, r=0.012, seg=3, kind='wood')
for s in (-1, 1):
    rbox('rebord', (0.74, 0.05, 0.03), (0, 0.065, s * 0.155), WOOD, r=0.01, seg=3, kind='wood')
    rbox('rebord', (0.03, 0.05, 0.34), (s * 0.355, 0.065, 0), WOOD, r=0.01, seg=3, kind='wood')
for x in (-0.22, -0.07, 0.08, 0.23):
    rbox('latte', (0.05, 0.012, 0.28), (x, 0.046, 0), WOOD_L, r=0.004, seg=2, kind='wood')
BOOT, BOOT_D = RUST, 0xa84634
def boot(x, z, ry):
    c, s = math.cos(ry), math.sin(ry)
    P = lambda u, y, w: (x + u * c + w * s, y, z - u * s + w * c)
    # la semelle crantée, le talon
    rbox('semelle', (0.32, 0.03, 0.11), P(0.025, 0.067, 0), CREAM, r=0.012, seg=3, rot=(0, ry, 0), kind='leather')
    for k in range(5):
        rbox('cran', (0.012, 0.008, 0.09), P(-0.06 + k * 0.05, 0.05, 0), 0xd8ccb0, r=0.003, seg=1, rot=(0, ry, 0))
    # le pied : un volume arrondi qui monte vers la tige
    ell('pied', (0.14, 0.075, 0.058), P(0.04, 0.105, 0), BOOT, rot=(0, ry, 0), seg=18, kind='leather')
    ell('bout', (0.08, 0.056, 0.057), P(0.115, 0.098, 0), BOOT, rot=(0, ry, 0), seg=14, kind='leather')
    # la tige, le revers jaune
    rbox('tige', (0.13, 0.3, 0.11), P(-0.04, 0.26, 0), BOOT, r=0.05, seg=4, rot=(0, ry, 0), kind='leather')
    rbox('talon', (0.1, 0.06, 0.1), P(-0.05, 0.09, 0), BOOT_D, r=0.03, seg=3, rot=(0, ry, 0), kind='leather')
    lathe('revers', [(0.06, 0.0), (0.075, 0.0), (0.078, 0.025), (0.075, 0.05), (0.06, 0.05), (0.055, 0.025)], P(-0.04, 0.4, 0), LEMON, rot=(0, ry, 0), seg=20, kind='leather')
    cyl('ombre', 0.056, 0.01, P(-0.04, 0.445, 0), 0x3a2a24, seg=18)
    rbox('liseré', (0.004, 0.012, 0.11), P(0.1, 0.1, 0), CREAM, r=0.003, seg=1, rot=(0, ry, 0))
boot(-0.08, -0.075, 0.16)
boot(-0.04, 0.085, -0.12)
for (x, z, r) in ((0.2, 0.03, 0.05), (0.28, -0.06, 0.03), (0.15, 0.1, 0.025)):
    ell('terre', (r, 0.008, r * 0.7), (x, 0.052, z), SOIL, seg=10)
# la brosse à ongles : un dos de bois, des poils
rbox('brosse', (0.1, 0.025, 0.045), (0.25, 0.075, 0.07), WOOD_L, r=0.01, seg=3, rot=(0, 0.5, 0), kind='wood')
rbox('poils', (0.09, 0.02, 0.035), (0.25, 0.055, 0.07), 0xe2d2a8, r=0.006, seg=2, rot=(0, 0.5, 0), kind='fabric')
print('boots', export(os.path.join(OUT, 'boots.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

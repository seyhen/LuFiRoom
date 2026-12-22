"""Ce qui est posé au sol (dans le repère du monde) : le tapis ovale tressé devant le lavabo, le bord tressé du grand tapis rond sous le
baquet du capybara (le milieu est caché par le baquet : un disque plat), et le pèse-personne menthe à plateau de verre dépoli.
Les tapis sont des boudins de chiffon roulés en anneaux (rose, crème, sauge, pêche), un point de couture plus sombre de loin en loin."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
COLS = (0xeeb0bc, 0xf4ead8, 0xa9c9ac, 0xf2b99a)


def ring_pts(cx, cz, rx, rz, ry, n):
    c, s = math.cos(ry), math.sin(ry)
    out = []
    for k in range(n):
        a = -k / n * math.tau
        x, z = math.cos(a) * rx, math.sin(a) * rz
        out.append((cx + c * x + s * z, cz - s * x + c * z))
    return out


def braided(cx, cz, rx, rz, ry, r0, step, tube, ci=0):
    k = 0
    r = r0
    while r <= 1.0001:
        n = max(20, int(max(rx, rz) * r * 70))
        loop_tube('tresse', ring_pts(cx, cz, rx * r, rz * r, ry, n), tube * 0.75, tube, COLS[(k + ci) % 4], seg=6, kind='knit')
        k += 1
        r += step


reset()
# le tapis ovale tressé (0,33 x 0,49), son cœur plat
braided(-2.0, -0.85, 0.33, 0.49, 0.1, 0.12, 0.11, 0.024)
lathe_p('coeur', [(0.001, 0.004), (0.06, 0.004), (0.07, 0.012), (0.001, 0.016)], (-2.0, 0, -0.85), 0xa9c9ac, seg=16, kind='knit')
# le grand tapis rond sous le baquet : le disque caché, puis les anneaux du bord
cyl('fond', 0.6, 0.012, (-0.5, 0.008, 0.5), 0xf4ead8, seg=40, kind='knit')
braided(-0.5, 0.5, 0.86, 0.86, 0.0, 0.62, 0.065, 0.028, ci=1)
# le pèse-personne (tourné de 0,35) : caisse menthe, plateau de verre dépoli, deux plages, l'écran et ses chiffres, quatre plots
SX, SZ, RY = -0.35, 1.55, 0.35
c, s = math.cos(RY), math.sin(RY)
def P(x, y, z):
    return (SX + c * x + s * z, y, SZ - s * x + c * z)
rbox('caisse', (0.35, 0.046, 0.35), P(0, 0.027, 0), 0xbfe3d2, r=0.022, seg=5, rot=(0, RY, 0))
rbox('plateau', (0.31, 0.012, 0.31), P(0, 0.054, 0), 0xf4f8f6, r=0.012, seg=3, rot=(0, RY, 0))
for x in (-0.07, 0.07):
    rbox('plage', (0.095, 0.006, 0.18), P(x, 0.062, -0.02), 0xf4ead8, r=0.012, seg=3, rot=(0, RY, 0))
    for k in range(4):
        rbox('strie', (0.07, 0.004, 0.008), P(x, 0.066, -0.09 + k * 0.045), 0xe6d8c2, r=0.003, seg=2, rot=(0, RY, 0))
rbox('ecran', (0.12, 0.006, 0.042), P(0, 0.063, 0.125), 0x4a3c44, r=0.012, seg=3, rot=(0, RY, 0))
for k in range(3):
    rbox('chiffre', (0.016, 0.003, 0.024), P(-0.03 + k * 0.025, 0.067, 0.125), 0xf2bcc6, r=0.003, seg=2, rot=(0, RY, 0))
for sx in (-1, 1):
    for sz in (-1, 1):
        cyl('plot', 0.02, 0.012, P(sx * 0.13, 0.006, sz * 0.13), 0x4a3c44, seg=10)
n = export(os.path.join(OUT, 'floor.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.35)
print('floor', n, 'faces')

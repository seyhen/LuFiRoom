"""L'étagère sur équerres et les trois cadres du mur (repère du monde, comme Shelf.tsx : planche à y = 2,3, fond à z = -3).
Planche au chant rond avec son jonc, équerres en volute (tube + boule), six livres serrés (le dernier penche) avec filets et étiquettes
crème au dos, un serre-livres lilas, trois cadres. Cadre photo debout, pothos, bougie et les images peintes restent dans le TSX."""
from _lib import *
import math

reset()
rbox('planche', (1.7, 0.08, 0.34), (-1.35, 2.3, -2.83), WOOD_L, r=0.03, seg=5, kind='wood')
cyl('planche_jonc', 0.014, 1.66, (-1.35, 2.283, -2.652), WOOD_LEG, rot=(0, 0, PI2), seg=8, kind='wood')
for x in (-2.0, -0.7):
    # équerre en volute : un quart de cercle de tube du mur vers l'avant, et la boule au bas
    pts = [(x, 2.26 + 0.2 * math.sin(a), -2.97 + 0.2 * math.cos(a)) for a in [(-PI2) + PI2 * i / 12 for i in range(13)]]
    tube('equerre', pts, 0.022, CREAM, seg=8, kind='metal')
    ell('equerre_boule', (0.03, 0.03, 0.03), (x, 2.06, -2.97), CREAM, seg=12)
    rbox('equerre_plat', (0.05, 0.1, 0.02), (x, 2.2, -2.985), CREAM, r=0.008, seg=2)
# les livres
TILT = 0.3
COL = [0xf3afc6, 0x8fd8c6, 0xf6d071, 0xabb6ef, 0x37a3b5, 0xee9d86]
x = -2.1
for i, c in enumerate(COL):
    w, h, last = 0.09 + (i % 3) * 0.02, 0.36 + ((i * 7) % 5) * 0.03, i == len(COL) - 1
    ct, st = math.cos(TILT), math.sin(TILT)
    low, left = (w / 2) * st + (h / 2) * ct, (w / 2) * ct + (h / 2) * st
    bx, by, tilt = (x - 0.012 + 0.006 + left, 2.34 + low, TILT) if last else (x + w / 2, 2.34 + h / 2, 0.0)
    rbox('livre', (w, h, 0.26), (bx, by, -2.83), c, r=0.025, rot=(0, 0, tilt), seg=3, kind='leather')
    for dy, sh, sw in ((h / 2 - 0.05, 0.012, 0.9), (-h / 2 + 0.05, 0.012, 0.9), (0.02, 0.07, 0.6)):
        px, py = bx - math.sin(tilt) * dy, by + math.cos(tilt) * dy
        rbox('livre_filet', (w * sw, sh, 0.014), (px, py, -2.698), 0xfff5e6, r=0.004, rot=(0, 0, tilt), seg=2)
    x += w + 0.012
# le serre-livres lilas
rbox('serrelivres', (0.03, 0.22, 0.22), (-2.135, 2.45, -2.83), LILAC_D, r=0.012, seg=3, kind='stone')
rbox('serrelivres_pied', (0.14, 0.03, 0.22), (-2.2, 2.355, -2.83), LILAC_D, r=0.012, seg=3, kind='stone')
# les trois cadres au mur (les images peintes sont des plans du TSX, juste devant)
rbox('cadre', (0.9, 1.1, 0.06), (-1.3, 3.42, -2.97), PLUM, r=0.04, seg=4, kind='wood')
rbox('cadre', (0.5, 0.64, 0.05), (-2.4, 3.3, -2.975), CREAM, r=0.035, seg=4, kind='wood')
rbox('cadre', (0.44, 0.56, 0.05), (-2.62, 2.5, -2.975), CREAM, r=0.035, seg=4, kind='wood')
finish('shelf', 256)

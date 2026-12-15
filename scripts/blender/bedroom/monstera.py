"""La monstera (repère de Monstera.tsx : le pied du pot à l'origine, le groupe est posé en (-2,5, 0, 2,45)).
Pot crème galbé à bande rose sur sa soucoupe, terre et galets, sept tiges, sept feuilles en cœur percées de trous (faces vers le ciel),
une jeune feuille encore roulée."""
from _lib import *
import math

reset()
# la soucoupe, son jonc, le pot tourné (galbe, col qui s'évase en lèvre roulée), la bande rose
cyl('soucoupe', 0.25, 0.04, (0, 0.02, 0), BLUSH, r_top=0.27, seg=40, bevel=0.012)
torus('soucoupe_jonc', 0.26, 0.015, (0, 0.04, 0), BLUSH, seg=40, minor=8)
prof = [(0.17, 0), (0.2, 0.02), (0.27, 0.16), (0.29, 0.3), (0.28, 0.4), (0.3, 0.45), (0.32, 0.47), (0.31, 0.49), (0.29, 0.48), (0.27, 0.45), (0.26, 0.3), (0.2, 0.06), (0.001, 0.06)]
lathe('pot', [(0.001, 0.0)] + [(r, y) for r, y in prof], (0, 0.04, 0), CREAM, seg=48)
torus('pot_bande', 0.288, 0.018, (0, 0.30 + 0.0, 0), BLUSH, seg=44, minor=8)
torus('pot_bande2', 0.296, 0.012, (0, 0.34, 0), BLUSH_D, seg=44, minor=8)
cyl('terre', 0.26, 0.03, (0, 0.47, 0), 0x5a4046, r_top=0.26, seg=32, kind='stone')
for x, z, r in ((0.12, 0.08, 0), (-0.1, -0.12, 1.3), (0.02, 0.17, 0.7)):
    ell('galet', (0.035, 0.02, 0.028), (x, 0.49, z), CREAM, rot=(0, r, 0), seg=10)

# la feuille : un cœur long (pointe vers +y), six trous ovales
def heart():
    def bez(p0, p1, p2, p3, n=10):
        return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)) for t in [i / n for i in range(n)]]
    pts = []
    pts += bez((0, 0.02), (-0.06, 0), (-0.3, 0.02), (-0.3, 0.26))
    pts += bez((-0.3, 0.26), (-0.3, 0.46), (-0.12, 0.58), (0, 0.66))
    pts += bez((0, 0.66), (0.12, 0.58), (0.3, 0.46), (0.3, 0.26))
    pts += bez((0.3, 0.26), (0.3, 0.02), (0.06, 0), (0, 0.02))
    return pts


def hole(x, y, rx, ry, a):
    return [(x + rx * math.cos(t) * math.cos(a) - ry * math.sin(t) * math.sin(a), y + rx * math.cos(t) * math.sin(a) + ry * math.sin(t) * math.cos(a)) for t in [i * math.tau / 10 for i in range(10)]]


HOLES = [hole(-0.15, 0.25, 0.05, 0.022, 0.5), hole(0.15, 0.25, 0.05, 0.022, -0.5), hole(-0.14, 0.42, 0.045, 0.02, 0.7), hole(0.14, 0.42, 0.045, 0.02, -0.7), hole(-0.05, 0.52, 0.025, 0.014, 0.9), hole(0.05, 0.52, 0.025, 0.014, -0.9)]
OUTLINE = heart()
GREENS = [0x3f9f78, 0x2f8a68, 0x58b58c, 0x3f9f78, 0x4aa885, 0x2f8a68, 0x58b58c]
BASE = (0, 0.5, 0)
for k, c in enumerate(GREENS):
    phi, th, ln = (k / 7) * math.tau + 0.3, 0.28 + 0.2 * (k % 3), 0.46 + 0.14 * (k % 4)
    d = (math.sin(th) * math.cos(phi), math.cos(th), math.sin(th) * math.sin(phi))
    e = tuple(BASE[i] + d[i] * ln for i in range(3))
    tube('tige', [BASE, tuple((BASE[i] + e[i]) / 2 + (0.02 if i == 1 else 0) for i in range(3)), e], 0.019, 0x58a07a, seg=8)
    t2 = th + 0.55 + 0.1 * (k % 2)
    ld = (math.sin(t2) * math.cos(phi), math.cos(t2), math.sin(t2) * math.sin(phi))
    sc = 0.95 + 0.25 * ((k * 7) % 3) * 0.5
    pts = [(x * sc, y * sc) for x, y in OUTLINE]
    hs = [[(x * sc, y * sc) for x, y in h] for h in HOLES]
    # la feuille se creuse le long de la nervure (V) et retombe un peu vers la pointe
    bend = lambda x, y, sc=sc: -abs(x) * 0.16 + (y / sc) ** 2 * 0.12
    paint = lambda x, y, z, c=c, sc=sc: c if abs(x) > 0.012 * sc else 0x9fdcb0
    flat_shape('feuille', pts, hs, 0.014, c, pos=e, rot=basis_euler(ld), bevel=0.006, kind='leather', cuts=1, bend=bend, paint=paint)
# une jeune feuille roulée qui sort au milieu
lathe('jeune', [(0.001, -0.14), (0.035, -0.08), (0.04, 0.0), (0.03, 0.1), (0.001, 0.2)], (0.06, 0.74, -0.04), 0x9fdcb0, rot=(0.15, 0, -0.1), seg=14)
tube('jeune_tige', [(0.0, 0.5, 0.0), (0.04, 0.62, -0.02), (0.06, 0.68, -0.04)], 0.016, 0x78c08e, seg=8)
finish('monstera', 256)

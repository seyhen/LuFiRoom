"""La monstera (repère de Monstera.tsx : le pied du pot à l'origine, le groupe est posé en (-2,5, 0, 2,45)).
Pot crème galbé à bande rose sur sa soucoupe, terre et galets, sept tiges, sept feuilles dodues, fendues, à nervure claire (faces vers le ciel),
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

# la feuille : un cœur dodu fendu de trois entailles rondes de chaque côté, pliée le long de sa nervure claire, dessus et dessous cousus au bord
CUTS = (0.34, 0.56, 0.76)


def half_w(v):
    """La demi-largeur du limbe à la hauteur v (0 : le pétiole, 1 : la pointe), entailles comprises."""
    w = 0.43 * math.sin(PI * (0.13 + 0.87 * v)) ** 0.62 * (1 - 0.30 * v * v)
    if v < 0.14:
        w *= math.sqrt(max(0.0, 1 - (1 - v / 0.14) ** 2))      # la base ronde, en cœur
    for k, c in enumerate(CUTS):
        w *= 1 - (0.50 - 0.05 * k) * math.exp(-((v - c) / 0.027) ** 2)
    return w


def leaf(e, ld, sc, c, cl, seed):
    from mathutils import Euler, Vector
    M = Euler(basis_euler(ld), 'XYZ').to_matrix()
    # plus de rangs autour des entailles, qui sont étroites
    vs = sorted(set([i / 14 for i in range(15)] + [0.012, 0.04, 0.10] + [c + d for c in CUTS for d in (-0.05, -0.03, -0.015, 0, 0.015, 0.03, 0.05)]))

    def side(s):
        def f(u, v):
            t = (u - 0.5) * 2 * s
            vv = vs[round(v * (len(vs) - 1))]
            hw = half_w(vv)
            x = t * hw
            # le bord s'avance vers la pointe : les lobes ont l'air de doigts
            y = 0.72 * vv - 0.05 + 0.16 * abs(x)
            y -= 0.30 * abs(x) * max(0.0, 1 - vv / 0.3)     # les lobes reculent derrière le pétiole
            z = -abs(x) * 0.30 + 0.9 * abs(x) ** 2 - 0.26 * vv ** 2.2 + 0.018 * math.sin(vv * 16 + seed) * abs(t)
            z += s * 0.013 * (1 - t ** 6)
            return tuple(Vector(e) + M @ (Vector((x, y, z)) * sc))
        return f

    def col(u, v):
        t = abs(u - 0.5) * 2
        vv = vs[round(v * (len(vs) - 1))]
        if t < 0.06:
            return 0xb9e8b4
        return mix(c, cl, 0.15 + 0.55 * t + 0.12 * math.sin(vv * 40))
    n = len(vs) - 1
    sheet('feuille', side(1), 10, n, colorfn=col, kind='leather')
    sheet('feuille', side(-1), 6, n, color=mix(c, 0x9fdcb0, 0.35), kind='leather')


GREENS = [(0x3f9f78, 0x6cc49b), (0x2f8a68, 0x58b58c), (0x58b58c, 0x93dcae), (0x3f9f78, 0x7acb9f), (0x4aa885, 0x86d4a8), (0x2f8a68, 0x5fbb92), (0x58b58c, 0x9fe0b4)]
BASE = (0, 0.5, 0)
for k, (c, cl) in enumerate(GREENS):
    phi, th, ln = (k / 7) * math.tau + 0.3, 0.28 + 0.2 * (k % 3), 0.46 + 0.14 * (k % 4)
    d = (math.sin(th) * math.cos(phi), math.cos(th), math.sin(th) * math.sin(phi))
    e = tuple(BASE[i] + d[i] * ln for i in range(3))
    tube('tige', [BASE, tuple(BASE[i] + d[i] * ln * 0.5 + (0.03 if i == 1 else 0) for i in range(3)), tuple(BASE[i] + d[i] * ln * 0.8 + (0.02 if i == 1 else 0) for i in range(3)), e], 0.021, 0x6bb58a, seg=8)
    t2 = th + 0.62 + 0.1 * (k % 2)
    ld = (math.sin(t2) * math.cos(phi), math.cos(t2), math.sin(t2) * math.sin(phi))
    leaf(e, ld, 0.95 + 0.25 * ((k * 7) % 3) * 0.5, c, cl, k)
# une jeune feuille roulée qui sort au milieu
lathe('jeune', [(0.001, -0.14), (0.035, -0.08), (0.04, 0.0), (0.03, 0.1), (0.001, 0.2)], (0.06, 0.74, -0.04), 0x9fdcb0, rot=(0.15, 0, -0.1), seg=14)
tube('jeune_tige', [(0.0, 0.5, 0.0), (0.04, 0.62, -0.02), (0.06, 0.68, -0.04)], 0.016, 0x78c08e, seg=8)
finish('monstera', 256)

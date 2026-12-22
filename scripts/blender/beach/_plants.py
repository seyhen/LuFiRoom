"""Le panier tressé des grandes plantes, commun au kentia et au monstera : ventre rond en torsades, bord en cordon, deux anses, la terre et ses galets."""
from _kit import *

CANE, CANE_D, ROPE, ROPE_D, SOIL = 0xe0b67c, 0xa87c4a, 0xe6d5b0, 0xc4a878, 0x6b5240


def basket(k=1.0, seed=1, bands=(0xf08a76,)):
    P = lambda t: ((0.2 + 0.1 * math.sin(math.pi * (0.12 + 0.72 * t)) ** 1.2) * k, (0.018 + 0.4 * t) * k)
    weave('panier', P, CANE, CANE_D, stakes=18, r=0.0165 * k, wav=0.0085 * k, seg=4)
    braid('bord', P(1)[0], 0.43 * k, 0.026 * k, CANE, CANE_D, turns=24)
    torus('pied', 0.2 * k, 0.018 * k, (0, 0.016 * k, 0), CANE_D, seg=28, minor=6)
    for i, c in enumerate(bands):
        t = 0.52 + i * 0.1
        torus('lien', P(t)[0] + 0.012 * k, 0.019 * k, (0, P(t)[1], 0), c, seg=36, minor=7, kind='fabric')
    for s in (-1, 1):
        pts = [(s * (P(0.86)[0] + 0.012 * k), 0.37 * k, -0.075 * k), (s * (P(0.86)[0] + 0.085 * k), 0.405 * k, -0.045 * k), (s * (P(0.86)[0] + 0.1 * k), 0.4 * k, 0.0), (s * (P(0.86)[0] + 0.085 * k), 0.405 * k, 0.045 * k), (s * (P(0.86)[0] + 0.012 * k), 0.37 * k, 0.075 * k)]
        rope('anse', pts, 0.018 * k, ROPE, ROPE_D, pitch=0.06, seg=5)
    o = lathe('terre', [(0.001, 0.34 * k), (0.225 * k, 0.34 * k), (0.225 * k, 0.385 * k), (0.12 * k, 0.402 * k), (0.001, 0.408 * k)], (0, 0, 0), SOIL, seg=24)
    jitter(o, 0.006, 24, seed)
    R = rnd(seed)
    for i in range(7):
        a, d = i * 0.9 + seed, 0.15 + 0.05 * R.random()
        ell('galet', ((0.026 + 0.014 * R.random()) * k, 0.018 * k, 0.026 * k), (math.cos(a) * d * k, 0.403 * k, math.sin(a) * d * k), [0xf0dbb4, 0xf7f1e6, 0xd8b8a0][i % 3], rot=(0, a, 0), seg=10)

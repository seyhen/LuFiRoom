"""L'échelle de corde du bord de droite (repère du monde : x de 3,0 à 3,16, z de 0,75 à 1,35, pend de y 0,05 à -2,4).
Deux cordes torsadées (tubes à nœuds), sept barreaux de bois rond aux bouts noués d'une ligature de chanvre, un barreau plus foncé,
un nœud en bas ; le paillasson de l'échelle reste dans le TSX."""
from _lib import *
import math
reset()
X = 3.0 + 0.1
ZA, ZB = 0.55 + 0.2, 1.55 - 0.2


def sag(x):
    """La corde : de (x-0,12, 0,05) à (x+0,04, -2,4), un léger ventre vers l'extérieur."""
    return None


def pts(z, n=26):
    P = [(X - 0.12, 0.05), (X + 0.03, -0.12), (X + 0.06, -1.2), (X + 0.04, -2.4)]
    out = []
    for i in range(n + 1):
        f = i / n * (len(P) - 1)
        k = min(len(P) - 2, int(f))
        t = f - k
        p0, p1, p2, p3 = P[max(0, k - 1)], P[k], P[k + 1], P[min(len(P) - 1, k + 2)]
        cr = lambda a, b, c, d: 0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3)
        out.append((cr(p0[0], p1[0], p2[0], p3[0]), cr(p0[1], p1[1], p2[1], p3[1]), z))
    return out


for z in (ZA, ZB):
    P = pts(z)
    tube('corde', P, 0.017, ROPE, seg=8, kind='knit')
    # la torsade : un second brin enroulé autour (petits tores le long de la corde)
    for i in range(1, len(P) - 1, 2):
        torus('tors', 0.018, 0.006, P[i], TWINE, rot=(PI2, 0, 0.3 if i % 4 else -0.3), seg=10, minor=4, kind='knit')
    ell('noeud_haut', (0.04, 0.05, 0.04), (P[0][0], P[0][1], z), ROPE, seg=10, kind='knit')
    ell('noeud_bas', (0.035, 0.06, 0.035), (P[-1][0], P[-1][1] - 0.04, z), ROPE, seg=10, kind='knit')
    cyl('effiloche', 0.012, 0.07, (P[-1][0], P[-1][1] - 0.12, z), TWINE, r_top=0.003, seg=6, kind='knit')
# les barreaux
for i in range(7):
    y = -0.35 - i * 0.3
    x = X + 0.055 + (0.0 if i < 6 else 0.0)
    c = PLANK_D if i == 3 else PLANK
    cyl('barreau', 0.03, ZB - ZA + 0.1, (x, y, (ZA + ZB) / 2), c, rot=(PI2, 0, 0), seg=14, bevel=0.012, kind='wood')
    for z in (ZA, ZB):
        ell('ligature_noeud', (0.036, 0.036, 0.036), (x, y, z), ROPE, seg=10, kind='knit')
        for dz in (-0.03, 0.03):
            torus('ligature', 0.032, 0.008, (x, y, z + dz), TWINE, seg=12, minor=4, kind='knit')
    # une trace d'usage : le milieu du barreau est usé, plus clair
    cyl('usure', 0.0305, 0.14, (x, y, (ZA + ZB) / 2), 0xf0d8a8 if i % 2 else 0xeacb96, rot=(PI2, 0, 0), seg=14, kind='wood')
finish('ladder', 256)

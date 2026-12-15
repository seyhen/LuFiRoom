"""L'amphore de l'oasis (hauteur 1, pied à y = 0) : panse galbée de terre cuite, ceintures en relief, frise de points, deux anses, lèvre, bouche sombre."""
from _lib import *

CLAY, CLAY_D, CREAM, COAL = 0xb86a3c, 0x8a4a28, 0xe6cf9c, 0x2a2420
PROF = [(0.001, 0), (0.12, 0.0), (0.2, 0.05), (0.36, 0.28), (0.4, 0.45), (0.33, 0.68), (0.17, 0.83), (0.13, 0.92), (0.17, 0.965), (0.165, 0.985)]


def dense(pts, k=4):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for s in range(k):
            t = s / k
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def bandc(r, y, nr, ny):
    if 0.40 < y < 0.50:
        return CLAY_D
    if 0.60 < y < 0.64 or 0.20 < y < 0.23:
        return CREAM
    return None


reset()
body = lathe('corps', dense(PROF), (0, 0, 0), CLAY, seg=40)
recolor(body, bandc)
# ceintures en relief (anneaux collés à la panse)
for y, rr in ((0.33, 0.378), (0.57, 0.372), (0.77, 0.262)):
    torus('ceinture', rr, 0.016, (0, y, 0), CLAY_D, seg=44, minor=8)
# frise de points crème, sur la bande foncée
for k in range(24):
    a = math.tau * k / 24
    ell('point', (0.016, 0.016, 0.016), (0.4 * math.cos(a), 0.45, 0.4 * math.sin(a)), CREAM, seg=8)
# anses : deux boucles de col à épaule
for s in (-1, 1):
    torus('anse', 0.1, 0.025, (s * 0.14, 0.855, 0), CLAY_D, rot=(math.pi / 2, 0, 0), seg=24, minor=8)
lathe('bouche', [(0.0001, 0.95), (0.145, 0.95), (0.145, 0.952)], (0, 0, 0), COAL, seg=24)
torus('levre', 0.158, 0.02, (0, 0.975, 0), CLAY_D, seg=36, minor=8)
kinds(corps='stone', ceinture='stone', anse='stone', levre='stone')
print(save('amphora', bake=BK(256)))

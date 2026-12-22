"""Le sol sous l'auvent, au fond à gauche, en un seul modèle : deux grandes amphores de terre cuite (panse galbée, ceintures en relief, frise de
points crème, deux anses, lèvre, bouche sombre ; la petite bouchée d'un chiffon noué), la jarre à grain peinte (frise de chevrons), son tas de grain
et un couvercle de vannerie posé de travers, un bol renversé à côté. Remplace `amphora` (un tracé pour les trois). Origine : (-2,2 ; 0 ; -2,2)."""
from _lib import *

CLAY, CLAY_D, CLAY_L, CREAM, COAL, GRAIN, BASKET, BASKET_D, CLOTH, INDIGO, ROPE = 0xb86a3c, 0x8a4a28, 0xd08a58, 0xe6cf9c, 0x2a2420, 0xd8b868, 0xc8a060, 0x8a6a3a, 0xefe0bc, 0x2a417d, 0xd8c69a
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


def amphora(pos, h, ry, plug=False):
    i0 = begin()
    body = lathe('corps', dense(PROF), (0, 0, 0), CLAY, seg=40)
    recolor(body, lambda r, y, nr, ny: CLAY_D if 0.40 < y < 0.50 else (CREAM if (0.60 < y < 0.64 or 0.20 < y < 0.23) else None))
    for y, rr in ((0.33, 0.378), (0.57, 0.372), (0.77, 0.262)):
        torus('ceinture', rr, 0.016, (0, y, 0), CLAY_D, seg=44, minor=8)
    for k in range(24):
        a = math.tau * k / 24
        ell('point', (0.016, 0.016, 0.016), (0.4 * math.cos(a), 0.45, 0.4 * math.sin(a)), CREAM, seg=8)
    for s in (-1, 1):
        torus('anse', 0.1, 0.025, (s * 0.14, 0.855, 0), CLAY_D, rot=(math.pi / 2, 0, 0), seg=24, minor=8)
    lathe('bouche', [(0.0001, 0.95), (0.145, 0.95), (0.145, 0.952)], (0, 0, 0), COAL, seg=24)
    torus('levre', 0.158, 0.02, (0, 0.975, 0), CLAY_D, seg=36, minor=8)
    if plug:
        # le chiffon qui bouche le col : une boule de tissu, le nœud, la corde, un pan qui retombe
        rock('chiffon', (0, 1.0, 0), (0.15, 0.07, 0.15), CLOTH, seed=4, bump=0.12, kind='fabric')
        torus('chiffon_lien', 0.16, 0.012, (0, 0.965, 0), ROPE, seg=28, minor=5)
        o = rbox('chiffon_pan', (0.1, 0.16, 0.012), (0.12, 0.9, 0.12), INDIGO, r=0.005, seg=2, kind='fabric')
        turn(o, (0.2, -0.8, 0.25))
    end(i0, pos, (0, ry, 0), h)


reset()
amphora((-0.3, 0, -0.25), 1.05, 0.5)
amphora((0.7, 0, -0.4), 0.8, 2.0, plug=True)
# la jarre à grain
i0 = begin()
JAR = [(0.0001, 0), (0.16, 0), (0.3, 0.12), (0.34, 0.45), (0.26, 0.82), (0.2, 0.92), (0.23, 0.98), (0.22, 1.0), (0.19, 0.99)]
o = lathe('jarre', dense(JAR, 3), (0, 0, 0), CLAY, seg=40)
def chevron(x, y, z):
    a = math.atan2(z, x)
    if 0.55 < y < 0.7:
        return CREAM if abs(((a * 8 / math.pi) % 2) - 1) * 0.15 + 0.55 < y < abs(((a * 8 / math.pi) % 2) - 1) * 0.15 + 0.58 else CLAY_D
    return CLAY_L if 0.2 < y < 0.24 else None
paint_obj(o, chevron)
torus('jarre_levre', 0.225, 0.025, (0, 0.99, 0), CLAY_D, seg=40, minor=8)
rock('grain', (0, 0.95, 0), (0.19, 0.06, 0.19), GRAIN, seed=8, bump=0.08)
end(i0, (-0.55, 0, 0.65), (0, 0.3, 0), 0.62)
# le couvercle de vannerie posé de travers contre la jarre, et un bol renversé
o = cyl('couvercle', 0.17, 0.025, (-0.32, 0.17, 0.98), BASKET, seg=32, kind='fabric')
paint_obj(o, lambda x, y, z: BASKET_D if int(math.hypot(x, z) / 0.03) % 2 else None)
turn(o, (1.15, 0.0, 0.25))
torus('couvercle_bord', 0.17, 0.014, (-0.32, 0.17, 0.98), BASKET_D, seg=32, minor=5)
turn(last(), (1.15, 0.0, 0.25))
lathe('bol', [(0.0001, 0.0), (0.03, 0.0), (0.034, 0.01), (0.07, 0.03), (0.09, 0.075), (0.082, 0.077), (0.065, 0.035), (0.0001, 0.02)], (0.1, 0.08, 0.55), CLAY_L, seg=24, rot=(math.pi, 0, 0))
kinds(corps='stone', ceinture='stone', anse='stone', levre='stone', jarre='stone', bol='stone')
print(save('jarcorner', bake=BK(256)))

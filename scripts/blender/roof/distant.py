"""Ce qui sculpte les grandes tours du fond (coordonnées de la pièce ; les masses à fenêtres peintes restent dans out/Distant.tsx, mêmes nombres) :
piliers entre les travées, corniches à modillons, gradins, couronnes Art déco, citernes de bois, et les deux repères (flèche, couronne d'acier)."""
from _toy import *

TONES = (0xa65f4a, 0xcdb48c, 0xddd2bc, 0x76483c, 0x908c92)
TRIM, ST = 0xe6dccb, 0xcfd4dc
BOT = -7
TOWERS = [(-8.6, -8.6, 1.5, 1.2, 4.4, 0, 'tank'), (-6.7, -9.4, 1.2, 1.1, 5.8, 1, 'setback'), (-5.1, -8.4, 1.4, 1.2, 4.0, 3, 'tank'),
          (-0.4, -7.6, 1.5, 1.1, 3.6, 2, 'flat'), (1.6, -8.2, 1.2, 1.1, 4.8, 0, 'deco'),
          (-4.2, -11.4, 1.3, 1.1, 5.4, 0, 'tank'), (0.1, -11.6, 1.4, 1.2, 6.2, 2, 'deco'),
          (-10.4, -6.8, 1.3, 1.2, 5.2, 3, 'tank'), (-10.3, -3.6, 1.4, 1.2, 4.4, 0, 'tank'),
          (-10.4, -0.4, 1.4, 1.2, 6.2, 2, 'deco'), (-10.5, 2.8, 1.3, 1.1, 4.6, 3, 'setback'),
          (6.2, -9.8, 1.5, 1.2, 4.6, 1, 'tank')]
A, B, M = [], [], []


def tier(x, z, w, d, y0, y1, tone, fine=True):
    y0 = max(y0, BOT)
    c = mix(TONES[tone], TRIM, 0.22)
    H = y1 - y0
    # les piliers tombent entre les fenêtres de la texture : une travée tous les 0,55 depuis l'axe
    for k in range(-3, 4):
        q = k * 0.55
        if abs(q) < w / 2 - 0.05:
            A.append(((0.1, H, 0.06), (x + q, y0 + H / 2, z + d / 2 + 0.012), c))
        if abs(q) < d / 2 - 0.05:
            A.append(((0.06, H, 0.1), (x + w / 2 + 0.012, y0 + H / 2, z + q), c))
    for sx, sz in ((1, 1), (-1, 1), (1, -1)):
        A.append(((0.12, H, 0.12), (x + sx * (w / 2 - 0.045), y0 + H / 2, z + sz * (d / 2 - 0.045)), c))
    B.append(((w + 0.14, 0.08, d + 0.14), (x, y1, z), TRIM))
    B.append(((w + 0.07, 0.07, d + 0.07), (x, y1 - 0.07, z), mix(TRIM, 0x8a7a74, 0.25)))
    if fine:
        n = round(w / 0.183)
        for i in range(n):
            M.append(((0.07, 0.09, 0.05), (x - w / 2 + w * (i + 0.5) / n, y1 - 0.145, z + d / 2 + 0.04), TRIM))
        n = round(d / 0.183)
        for i in range(n):
            M.append(((0.05, 0.09, 0.07), (x + w / 2 + 0.04, y1 - 0.145, z - d / 2 + d * (i + 0.5) / n), TRIM))
    for sx in (-1, 1):  # un pinacle à chaque coin du retrait
        for sz in (-1, 1):
            M.append(((0.12, 0.16, 0.12), (x + sx * (w / 2 - 0.02), y1 + 0.1, z + sz * (d / 2 - 0.02)), TRIM))


def tk(x, y, z, s):
    m = mark()
    tank(12, False)
    move(m, (x, y, z), 0.4, s)


reset()
for i, (x, z, w, d, top, t, crown) in enumerate(TOWERS):
    y1, y2 = top - (2.8 if i % 3 == 0 else 2.3), top - (1.0 if i % 2 else 1.3)
    k1, k2 = 0.8 - (i % 3) * 0.03, 0.6 - (i % 2) * 0.04
    tier(x, z, w, d, BOT, y1, t)
    tier(x, z, w * k1, d * k1, y1, y2, t)
    tier(x, z, w * k2, d * k2, y2, top, t)
    W, D = w * k2, d * k2
    if crown == 'tank':
        tk(x + W * 0.05, top + 0.04, z, 0.4)
    elif crown == 'setback':
        tier(x, z, W * 0.68, D * 0.68, top, top + 0.7, t, False)
        tk(x, top + 0.74, z, 0.34)
    elif crown == 'deco':
        tier(x, z, W * 0.7, D * 0.7, top, top + 0.6, t, False)
        tier(x, z, W * 0.42, D * 0.42, top + 0.6, top + 1.05, t, False)
        lathe('dome', [(0.001, 0), (0.15, 0), (0.14, 0.1), (0.08, 0.26), (0.035, 0.4), (0.015, 0.75), (0.001, 0.76)], (x, top + 1.08, z), 0x86b8a6, seg=10)
    else:
        B.append(((W * 0.5, 0.3, D * 0.5), (x + w * 0.06, top + 0.2, z), TRIM))
        link('antenne', (x - w * 0.12, top, z), (x - w * 0.12, top + 0.7, z), 0.025, ST, seg=6)

# la flèche à gradins
SX, SZ = -2.6, -10.4
for w, d, y0, y1 in ((1.6, 1.2, BOT, 5.2), (1.2, 0.9, 5.2, 6.1), (0.88, 0.68, 6.1, 6.8), (0.6, 0.5, 6.8, 7.4), (0.36, 0.34, 7.4, 7.8)):
    tier(SX, SZ, w, d, y0, y1, 1, w > 0.8)
lathe('mat', [(0.13, 7.8), (0.13, 7.86), (0.09, 7.9), (0.08, 8.2), (0.1, 8.24), (0.05, 8.32), (0.03, 9.0), (0.014, 9.7), (0.001, 9.72)], (SX, 0, SZ), ST, seg=12)
# la couronne d'acier : arcs étagés qui se resserrent, lucarnes triangulaires, aiguille
CX, CZ = 3.9, -10.9
tier(CX, CZ, 1.5, 1.3, BOT, 4.8, 2)
tier(CX, CZ, 1.1, 1.0, 4.8, 5.7, 2)
for i in range(5):
    r = 0.56 - i * 0.095
    lathe('couronne', [(0.001, 0), (r, 0), (r + 0.02, 0.05), (r - 0.02, 0.2), (r - 0.085, 0.31), (0.001, 0.31)], (CX, 5.75 + i * 0.28, CZ), mix(ST, 0xffffff, 0.12 * (i % 2)), seg=20)
    n = 10 - i
    for k in range(n):
        a = (k + 0.5 * (i % 2)) / n * math.tau
        B.append(((0.05, 0.11, 0.02), (CX + math.sin(a) * (r - 0.0), 5.86 + i * 0.28, CZ + math.cos(a) * (r - 0.0)), 0x5a6278, a))
lathe('aiguille', [(0.09, 0), (0.06, 0.2), (0.03, 0.6), (0.01, 1.5), (0.001, 1.52)], (CX, 7.14, CZ), ST, seg=10)
boxes('piliers', A, r=0)
boxes('moulures', B, r=0.012)
boxes('modillons', M, r=0)
toy('distant', ao=0.35, ao_dist=0.25, edge=0.2, vary=0.03, rays=12)

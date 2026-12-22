"""Le voilier du large, commun aux deux couleurs : coque galbée à bordés, pont à lattes, roof à hublots, mât et bôme, grand-voile et foc gonflés, à
bandes, barre, pare-battages, fanion. Long de 1,6 le long de x (proue vers +x), la flottaison à y = 0,08."""
from _kit import *


def sailboat(name, hull, stripe, band, jib):
    WOOD, DECK, CREAM, NAVY = 0xa9784c, 0xecd3a6, 0xfdf6ea, 0x3d5a7c
    reset()
    NU, NV = 22, 12
    def sec(u):
        w = 0.235 * (max(0, 1 - max(0, (u - 0.1) / 0.9) ** 2.2)) ** 0.75 * (1 - 0.18 * max(0, -u) ** 2)
        g = 0.24 + 0.1 * max(0, u) ** 2 + 0.03 * max(0, -u) ** 2
        k = -0.06 + 0.16 * max(0, u) ** 4
        return max(w, 0.012), g, k
    rows = []
    us = [-1 + 2 * i / NU for i in range(NU + 1)]
    for u in us:
        w, g, k = sec(u)
        pts = []
        for j in range(NV + 1):
            a = math.pi * j / NV
            c, s = -math.cos(a), math.sin(a)
            pts.append((u * 0.8 + 0.05 * (1 - s) * max(0, u), g - (g - k) * s ** 0.85, math.copysign(abs(c) ** 0.7, c) * w))
        for j in range(5):
            t = (j + 1) / 6
            pts.append((u * 0.8 + 0.05 * max(0, u), g - 0.03, w * 0.9 * (1 - 2 * t)))
        rows.append(pts)
    def paint(i, j):
        if j > NV:
            return DECK if j % 2 else mix(DECK, WOOD, 0.16)
        s = math.sin(math.pi * (j + 0.5) / NV)
        return stripe if s < 0.36 else (hull if s < 0.82 else NAVY)
    grid('coque', rows, hull, paint=paint)
    for s in (-1, 1):
        tube('liston', [(u * 0.8 + 0.05 * max(0, u), sec(u)[1] + 0.006, s * (sec(u)[0] + 0.004)) for u in us[::2]], 0.017, WOOD, seg=6, steps=1)
        for x in (-0.35, 0.1):
            ell('pare', (0.032, 0.055, 0.032), (x, 0.15, s * 0.255), CREAM, seg=10)
    rbox('roof', (0.42, 0.13, 0.24), (0.12, 0.28, 0), CREAM, r=0.05, seg=3)
    rbox('toit', (0.46, 0.03, 0.27), (0.12, 0.35, 0), stripe, r=0.014, seg=2)
    for x in (0.03, 0.2):
        for s in (-1, 1):
            cyl('hublot', 0.032, 0.012, (x, 0.29, s * 0.122), 0x9fd8dc, rot=(PI2, 0, 0), seg=14)
            torus('cercle', 0.034, 0.008, (x, 0.29, s * 0.124), 0xe6b95a, rot=(PI2, 0, 0), seg=14, minor=5)
    bar('mat', (0.02, 0.2, 0), (0.02, 1.78, 0), 0.02, WOOD, seg=8, r_end=0.013)
    ell('pomme', (0.026, 0.026, 0.026), (0.02, 1.79, 0), 0xe6b95a, seg=10)
    bar('bome', (0.02, 0.5, 0), (-0.68, 0.47, 0.03), 0.016, WOOD, seg=8)
    def sail(P0, P1, P2, belly, thick, colf, nm):
        """Une voile gonflée : P0 le point d'amure, P1 l'écoute, P2 la drisse."""
        n, m = 14, 7
        A0, A1, A2 = Vector(P0), Vector(P1), Vector(P2)
        top, bot = [], []
        for i in range(n + 1):
            t = i / n
            a = A0.lerp(A2, t)
            b = A1.lerp(A2, t)
            b = b + (A1 - A0).normalized() * 0.07 * math.sin(math.pi * t)
            for L, o in ((top, thick / 2), (bot, -thick / 2)):
                L.append([a.lerp(b, j / m) + Vector((0, 0, belly * math.sin(math.pi * (j / m) ** 0.8) * (1 - t) ** 0.6 + o)) for j in range(m + 1)])
        rr = [[tuple(p) for p in top[i]] + [tuple(p) for p in reversed(bot[i])] for i in range(n + 1)]
        grid(nm, rr, CREAM, paint=lambda i, j: colf(i / n))
    sail((-0.005, 0.54, 0), (-0.66, 0.52, 0.03), (0.0, 1.72, 0), 0.14, 0.016, lambda t: band if 0.3 < t < 0.42 or 0.5 < t < 0.56 else CREAM, 'grand_voile')
    sail((0.8, 0.36, 0.0), (0.1, 0.46, 0.05), (0.035, 1.55, 0), 0.12, 0.014, lambda t: jib, 'foc')
    raw('fanion', [(0.03, 1.72, 0.008), (0.03, 1.62, 0.008), (0.24, 1.68, 0.03), (0.03, 1.72, -0.008), (0.03, 1.62, -0.008), (0.24, 1.665, 0.02)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], [0xe2564a] * 6)
    bar('barre', (-0.6, 0.3, 0), (-0.42, 0.34, 0.04), 0.012, WOOD, seg=6)
    rope('ecoute', [(-0.66, 0.47, 0.03), (-0.62, 0.36, 0.04), (-0.55, 0.26, 0.02)], 0.009, 0xe6d5b0, 0xc4a878, pitch=0.05)
    vc(name, ao=0.3, ao_dist=0.2, edge=0.15)

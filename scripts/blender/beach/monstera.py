"""Un monstera dans son panier tressé : neuf feuilles en coeur découpées, épaisses, nervure claire, sur des tiges arquées ; une jeune feuille
roulée et un tuteur de mousse. Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _plants import *

reset()
basket(1.07, 5, (0x3fb8b0,))
D, M_, L_, STEM = 0x2c7f5c, 0x3f9f70, 0x79c890, 0x6fae6c


def leaf(name, tip_from, yaw, tilt, s, c, seed):
    """Une feuille fendue : un contour en coeur à encoches, bombé, la nervure et ses branches en relief. L'attache à l'origine, la pointe vers +z."""
    st = mark()
    n = 9  # lobes par côté
    half = []
    def width(v):  # demi-largeur à la hauteur v (0 : attache, 1 : pointe)
        return 0.52 * (math.sin(math.pi * min(1, 0.2 + v * 0.8)) ** 0.75) * (1 - 0.15 * v)
    NV, NU = 35, 5
    rows_t = []
    for i in range(NV + 1):
        v = i / NV
        cut = 0.0
        if 0.16 < v < 0.93:
            ph = ((v - 0.16) / 0.77 * 5) % 1
            cut = 0.62 * max(0, 1 - abs(ph - 0.5) / 0.22)
        w = max(0.012, width(v) * (1 - cut))
        row = []
        for j in range(-NU, NU + 1):
            u = j / NU
            x = u * w
            back = -0.24 * (1 - v) ** 3 * abs(u) * 2  # les deux lobes du coeur, en arrière de l'attache
            z = v + back + 0.14 * abs(u) ** 1.5 * w * 1.1 * (1 - 2 * v * 0.2)
            y = 0.1 * math.sin(math.pi * v) - 0.34 * v * v - 0.26 * (x * x) + 0.025 * math.cos(v * 31) * abs(u)
            row.append((x * s, y * s, z * s))
        rows_t.append(row)
    T = 0.02 * s
    V, F, C = [], [], []
    m = 2 * NU + 1
    for g_, dy in ((0, 0), (1, -1)):
        for i, r in enumerate(rows_t):
            for j, p in enumerate(r):
                e = abs(j - NU) / NU
                V.append((p[0], p[1] + dy * T * (1 - e ** 3 * 0.85), p[2]))
                C.append(mix(mix(c, L_, 0.55 * (1 - e) ** 3), 0x1f6a4c, 0.0 if g_ == 0 else 0.35))
    off = (NV + 1) * m
    for i in range(NV):
        for j in range(m - 1):
            a = i * m + j
            F += [(a, a + m, a + m + 1, a + 1), (off + a, off + a + 1, off + a + m + 1, off + a + m)]
        a = i * m
        F += [(a, off + a, off + a + m, a + m), (a + m - 1, a + 2 * m - 1, off + a + 2 * m - 1, off + a + m - 1)]
    for j in range(m - 1):
        a = NV * m + j
        F += [(j, j + 1, off + j + 1, off + j), (a, off + a, off + a + 1, a + 1)]
    raw(name, V, F, C)
    mid = [rows_t[i][NU] for i in range(0, NV + 1, 7)]
    tube('nervure', [(p[0], p[1] + 0.004 * s, p[2]) for p in mid], 0.02 * s, 0xa9dc9c, seg=6, r_end=0.005 * s, steps=2)
    xf(st, (0, 0, 0), (tilt, 0, 0))
    xf(st, tip_from, (0, yaw, 0))


R = rnd(3)
for i in range(9):
    yaw = i * 2.4 + 0.5
    h = 0.32 + 0.075 * i
    r = 0.1 + 0.24 * (1 - i / 11) + 0.04 * (i % 2)
    d = (math.sin(yaw), math.cos(yaw))
    top = (d[0] * r, 0.42 + h, d[1] * r)
    tube('tige', [(d[0] * 0.03, 0.4, d[1] * 0.03), (d[0] * r * 0.45, 0.42 + h * 0.62, d[1] * r * 0.45), (d[0] * r * 0.8, 0.42 + h * 0.97, d[1] * r * 0.8), top], 0.014, STEM, seg=7, r_end=0.01, steps=4)
    leaf('feuille', top, yaw, 0.28 - 0.03 * i, 0.4 - 0.012 * i, [D, M_, mix(D, M_, 0.5)][i % 3], i)
bar('tuteur', (0, 0.4, 0), (0, 1.02, 0), 0.026, 0x8a6a48, seg=10)
bar('jeune', (0.02, 0.7, 0.03), (0.05, 1.22, 0.07), 0.012, 0xa8dc94, seg=8, r_end=0.02)
ell('jeune_b', (0.021, 0.05, 0.021), (0.05, 1.24, 0.072), 0xb8e6a0, seg=10)
vc('monstera', ao=0.3, ao_dist=0.14, edge=0.1, decimate=0.6)

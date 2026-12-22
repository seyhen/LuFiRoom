"""Toutes les plantes de la terrasse en un modèle (coordonnées de la pièce) : l'olivier dans son grand pot, la lavande et le plant de tomates de
la jardinière, les trois pots d'herbes du parapet (basilic, persil, ciboulette en fleurs), l'aloès sur les caisses et le pot de tomates cerises.
De vraies feuilles (8 triangles chacune) sur des cœurs sombres : jamais une boule lisse."""
from _toy import *
reset()
rng = random.Random(4)
LEAF = []

# --- l'olivier (2,25 ; -2,55)
OX, OZ = 2.25, -2.55
OL = [0x9db07e, 0xb4c296, 0x8aa278, 0xc6d0a8, 0x7f986c]
pot((OX, 0, OZ), 0.33, 0.55, seg=26)
for k in range(14):
    a = k * 2.4
    q = 0.12 + 0.12 * ((k * 7) % 5) / 5
    ell('gravier', (0.032, 0.018, 0.027), (OX + math.cos(a) * q, 0.52, OZ + math.sin(a) * q), (0xd8c8b0, 0xb8a894, 0xe6dccb)[k % 3], seg=6)
BK, BKL = 0x7a5a42, 0x8f6d52
sweep('tronc', [(OX + 0.02, 0.48, OZ), (OX + 0.06, 0.7, OZ + 0.02), (OX - 0.01, 0.92, OZ - 0.01), (OX + 0.04, 1.14, OZ)], 0.085, BK, r1=0.062, seg=9, sub=4)
sweep('veine', [(OX + 0.09, 0.5, OZ + 0.04), (OX + 0.1, 0.72, OZ + 0.07), (OX + 0.03, 0.94, OZ + 0.05), (OX + 0.06, 1.12, OZ + 0.03)], 0.03, BKL, r1=0.02, seg=6, sub=3)
for e in ([(-0.24, 1.42, 0.06), (-0.12, 1.24, 0.03)], [(0.24, 1.44, -0.06), (0.14, 1.25, -0.02)], [(0.0, 1.6, 0.02), (0.05, 1.34, 0.02)], [(0.12, 1.36, 0.22), (0.09, 1.22, 0.1)]):
    sweep('branche', [(OX + 0.04, 1.08, OZ), (OX + e[1][0], e[1][1], OZ + e[1][2]), (OX + e[0][0], e[0][1], OZ + e[0][2])], 0.045, BK, r1=0.024, seg=7, sub=3)
for (x, y, z, w, h) in ((-0.25, 1.52, 0.06, 0.25, 0.21), (0.25, 1.54, -0.06, 0.26, 0.23), (0.0, 1.8, 0.0, 0.28, 0.24), (-0.05, 1.48, -0.24, 0.2, 0.18), (0.13, 1.42, 0.24, 0.2, 0.17), (0.22, 1.78, -0.16, 0.18, 0.16)):
    ell('coeur', (w * 0.7, h * 0.68, w * 0.68), (OX + x, y, OZ + z), 0x86a072, seg=12)
    LEAF += shell_leaves(rng, (OX + x, y, OZ + z), (w, h, w), 135, 0.15, 0.06, OL, out=0.28)
for k in range(12):
    a = k * 2.4
    ell('olive', (0.02, 0.026, 0.02), (OX + math.cos(a) * 0.36, 1.42 + 0.06 * (k % 6), OZ + math.sin(a) * 0.32), (0x5e4a68, 0x7a8f4a)[k % 2], seg=6)

# --- la lavande de la jardinière (centre -0,5 ; -2,78, terre à 0,46)
PX, PZ, PY = -0.5, -2.78, 0.45
LV = [0xa48ce0, 0xb79ef0, 0x8a72cc, 0xc4aef2]
for g, gx in enumerate((-0.66, -0.2, 0.25)):
    cx = PX + gx
    ell('touffe', (0.17, 0.11, 0.14), (cx, PY + 0.05, PZ), 0x93ab88, seg=12)
    LEAF += shell_leaves(rng, (cx, PY + 0.06, PZ), (0.2, 0.15, 0.17), 80, 0.12, 0.022, [0x9cb48e, 0xaec4a0, 0x86a07a], out=0.25)
    for k in range(15):
        a, d, tl = k * 2.4 + g, 0.03 + (k % 4) * 0.035, 0.12 + (k % 3) * 0.14
        h = 0.3 + (k % 5) * 0.035
        b = Vector((cx + math.cos(a) * d, PY + 0.1, PZ + math.sin(a) * d * 0.7))
        dr = Vector((math.cos(a) * tl, 1, math.sin(a) * tl)).normalized()
        t = b + dr * h
        link('tige', b, t, 0.0065, 0x8fa37a, seg=4)
        c = LV[(k + g) % 4]
        for j, rr in enumerate((0.02, 0.026, 0.023, 0.014)):
            q = t + dr * (j * 0.034)
            place(ell('epi', (rr, 0.024, rr), (0, 0, 0), mix(c, 0xffffff, j * 0.06), seg=6), q, rot_to(dr))


def tomato(cx, y0, cz, H, R0, n, fruits):
    """Un plant tuteuré : tige, étages de feuilles composées, fruits en grappe avec leur calice."""
    link('tuteur', (cx, y0, cz), (cx, y0 + H + 0.08, cz), 0.013, TEAK_L, seg=6)
    sweep('tige', [(cx + 0.02, y0, cz + 0.01), (cx - 0.02, y0 + H * 0.35, cz + 0.02), (cx + 0.025, y0 + H * 0.7, cz), (cx, y0 + H, cz + 0.01)], 0.012, 0x6f9a50, r1=0.007, seg=5, sub=3)
    for k in range(n):
        t = (k + 0.4) / n
        a, L = k * 2.4 + 0.6, R0 * (1.15 - 0.65 * t)
        y = y0 + 0.05 + t * H * 0.95
        d = Vector((math.cos(a), 0.25, math.sin(a)))
        for q, s in ((0.35, 1), (0.35, -1), (0.65, 1), (0.65, -1), (0.9, 0)):
            side = Vector((-math.sin(a), 0.1, math.cos(a))) * s
            LEAF.append((Vector((cx, y, cz)) + d * L * q, d + side * 0.9 - Vector((0, 0.25, 0)), L * 0.62, L * 0.36, (0x6aa456, 0x7db866, 0x558f48)[(k + s) % 3]))
    for (x, y, z, r, c) in fruits:
        ell('tomate', (r, r * 0.88, r), (cx + x, y0 + y, cz + z), c, seg=12)
        LEAF.extend([((cx + x, y0 + y + r * 0.85, cz + z), (math.cos(j * 1.57), 0.05, math.sin(j * 1.57)), r * 0.8, r * 0.4, 0x5e8f42) for j in range(4)])


T, TO, TG = 0xe0503a, 0xea7a3e, 0x9dbb5a
tomato(PX + 0.7, PY, PZ, 0.92, 0.2, 17, [(0.13, 0.2, 0.09, 0.044, T), (0.06, 0.15, 0.14, 0.046, T), (-0.12, 0.36, 0.11, 0.043, T), (0.11, 0.52, 0.09, 0.04, TO), (0.0, 0.47, 0.13, 0.042, T), (-0.05, 0.7, 0.09, 0.034, TG), (0.15, 0.32, 0.0, 0.04, TO)])

# --- les herbes du parapet de gauche (x = -3,19, y = 1,02)
HX, HY = -3.19, 1.02
pot((HX, HY, 0.55), 0.105, 0.15)
ell('coeur', (0.09, 0.08, 0.09), (HX, HY + 0.2, 0.55), 0x4f8a42, seg=10)
LEAF += shell_leaves(rng, (HX, HY + 0.21, 0.55), (0.11, 0.12, 0.11), 46, 0.085, 0.062, [0x6cb452, 0x86c868, 0x5aa04a], out=0.3)
pot((HX, HY, 0.93), 0.105, 0.15, col=0x5b8fa0)
ell('coeur', (0.09, 0.07, 0.09), (HX, HY + 0.19, 0.93), 0x4f8f4a, seg=10)
LEAF += shell_leaves(rng, (HX, HY + 0.2, 0.93), (0.13, 0.14, 0.13), 70, 0.055, 0.042, [0x9cc46a, 0x7fb45a, 0xb2d480])
pot((HX, HY, 1.31), 0.105, 0.15, col=0xe0b060)
for k in range(30):
    a, d = k * 2.4, 0.015 + (k % 5) * 0.014
    LEAF.append(((HX + math.cos(a) * d, HY + 0.12, 1.31 + math.sin(a) * d), (math.cos(a) * 0.3, 1, math.sin(a) * 0.3), 0.2 + (k % 4) * 0.035, 0.016, (0x5e9a62, 0x7ab87a)[k % 2]))
for k in range(5):
    a = k * 1.3
    p = (HX + math.cos(a) * 0.06, HY + 0.36 + 0.02 * (k % 3), 1.31 + math.sin(a) * 0.06)
    link('hampe', (HX, HY + 0.12, 1.31), p, 0.005, 0x7ab87a, seg=4)
    ell('pompon', (0.03, 0.027, 0.03), p, 0xc79ae0, seg=8)

# --- devant : l'aloès sur les caisses (repère du groupe : -1,3 ; 2,6 tourné de 0,3) et le pot de tomates cerises
c, s = math.cos(0.3), math.sin(0.3)
G = lambda x, y, z: (-1.3 + x * c + z * s, y, 2.6 - x * s + z * c)
ax, ay, az = G(0.05, 0.62, 0)
pot((ax, ay, az), 0.125, 0.17, col=0x6f9aa8)
for ring, (n, L, tl, W) in enumerate(((5, 0.2, 0.35, 0.05), (7, 0.23, 0.9, 0.055), (8, 0.22, 1.7, 0.055))):
    for k in range(n):
        a = k / n * math.tau + ring * 0.5
        d0 = Vector((math.cos(a), 0, math.sin(a)))
        b = Vector((ax, ay + 0.14, az)) + d0 * 0.03
        m = b + (d0 * tl + Vector((0, 1.3, 0))).normalized() * L * 0.55
        e = m + (d0 * tl * 0.75 + Vector((0, 1.6, 0))).normalized() * L * 0.5
        sweep('aloe', [b, m, e], 0.024, (0x8fb584, 0xa3c694, 0x7ba274)[(k + ring) % 3], r1=0.004, seg=6, sub=3)
tx, ty, tz = G(-0.52, 0, 0.12)
pot((tx, 0, tz), 0.145, 0.24)
tomato(tx, 0.21, tz, 0.5, 0.18, 13, [(0.12, 0.12, 0.07, 0.034, T), (0.08, 0.08, 0.12, 0.034, T), (0.14, 0.2, 0.02, 0.032, TO), (-0.02, 0.2, 0.14, 0.033, T), (0.03, 0.33, 0.11, 0.03, T), (-0.1, 0.28, 0.1, 0.028, TG)])

leaves('feuilles', LEAF)
toy('plants', ao=0.45, ao_dist=0.12, edge=0.25)

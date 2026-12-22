"""Le palmier dattier de la pièce, sa partie immobile (la couronne de palmes vertes, qui se balance, reste dans le TSX) : le tronc élancé qui penche
vers la mare (écailles des bases de palmes coupées en losanges, évasé au pied en racines), la collerette des bases de palmes sous la couronne, trois
régimes de dattes sur leurs hampes arquées, quatre palmes mortes qui pendent ; au pied, un tertre de sable, des pierres, un rejet (bulbe et cinq
jeunes palmes) et deux palmes tombées. Origine : le pied du tronc (`PALM.at`). Couronne en (-0,15 ; 3,3 ; 0,55)."""
from _lib import *

BARK, BARK_D, BARK_L, BOOT, BOOT_D, SAND, STONE, STONE_D = 0x8a6a48, 0x5e4630, 0xa88660, 0x7a5a38, 0x5a4026, 0xe2c48e, 0xc2a37a, 0x9a7a56
FROND_DRY, FROND_DRY_D, FROND2, STALK = 0x9a8446, 0x7a6834, 0x86a246, 0xc89a52
DATES = (0xc0621e, 0x9a4416, 0xd07a28)
H, LEAN, R0, R1, BOW = 3.3, (-0.15, 0.55), 0.2, 0.12, 0.12
CROWN = (LEAN[0], H, LEAN[1])


def curve(u):
    P = [Vector((0, 0, 0)), Vector((LEAN[0] * 0.2 - BOW * 0.5, H * 0.35, LEAN[1] * 0.2 + BOW * 0.4)),
         Vector((LEAN[0] * 0.65 + BOW * 0.3, H * 0.7, LEAN[1] * 0.65 - BOW * 0.2)), Vector((LEAN[0], H, LEAN[1]))]
    # Catmull-Rom centripète simplifiée : on suit les segments, comme `CatmullRomCurve3`
    n = len(P) - 1
    t = min(u * n, n - 1e-6)
    i = int(t)
    f = t - i
    p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]
    return 0.5 * ((2 * p1) + (-p0 + p2) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (-p0 + 3 * p1 - 3 * p2 + p3) * f ** 3)


reset()
# ===== le tronc : des anneaux le long de la courbe, des écailles en losanges (chaque rang décalé d'une demi-écaille)
NR, NA = 46, 16
verts, faces, cols = [], [], []
for i in range(NR + 1):
    u = i / NR
    c = curve(u)
    tg = (curve(min(1, u + 0.01)) - curve(max(0, u - 0.01))).normalized()
    ax = tg.cross(Vector((0, 0, 1))).normalized()
    bx = tg.cross(ax).normalized()
    base = R1 + (R0 - R1) * (1 - u) ** 2.4 + 0.07 * max(0.0, 1 - u * 12)
    row = int(u * H / 0.17)
    f = (u * H / 0.17) % 1
    for j in range(NA):
        a = j / NA * math.tau
        k = 1 + 0.14 * (1 - f) ** 1.5 if u < 0.97 else 1.0  # l'écaille : épaisse en bas, mince en haut
        if u < 0.08:  # les racines qui s'évasent
            k *= 1 + 0.18 * max(0, math.cos(a * 5 + 0.4)) * (1 - u / 0.08)
        r = base * k
        verts.append(tuple(c + (ax * math.cos(a) + bx * math.sin(a)) * r))
for i in range(NR):
    for j in range(NA):
        a, b = i * NA + j, i * NA + (j + 1) % NA
        faces.append((a, b, b + NA, a + NA))
faces.append(tuple(range(NA))[::-1])
faces.append(tuple(range(NR * NA, NR * NA + NA)))
trunk = raw('tronc', verts, faces, BARK, kind='wood_v')
def bark(x, y, z):
    f = (y / 0.17) % 1
    a = math.atan2(z - 0.0, x - 0.0)
    if y < 0.25:
        return BARK_D
    if f < 0.18:
        return BARK_D
    return BARK_L if (int(a / (math.tau / 8) + (int(y / 0.17) % 2) * 0.5) % 2 and f > 0.6) else None
paint_obj(trunk, bark)
# ===== la collerette sous la couronne : les bases de palmes coupées, serrées, et le cœur
i0 = begin()
for k in range(12):
    a = k / 12 * math.tau
    o = cyl('base', 0.06, 0.36, (math.cos(a) * 0.15, -0.14, math.sin(a) * 0.15), BOOT if k % 2 else BOOT_D, seg=8, r_top=0.03, kind='wood_v')
    turn(o, (math.sin(a) * 0.5, 0, -math.cos(a) * 0.5))
ell('coeur', (0.17, 0.13, 0.17), (0, 0.02, 0), BOOT, seg=16, kind='wood')
# trois régimes de dattes sur leurs hampes arquées
import random
rnd = random.Random(17)
for b, az in enumerate((0.5, 2.5, 4.4)):
    d = Vector((math.cos(az), 0, math.sin(az)))
    pts = [(0, -0.05, 0), tuple(d * 0.2 + Vector((0, -0.02, 0))), tuple(d * 0.33 + Vector((0, -0.15, 0))), tuple(d * 0.38 + Vector((0, -0.35, 0)))]
    tube('hampe', pts, 0.018, STALK, seg=6, r_end=0.01, steps=4)
    tip = d * 0.38 + Vector((0, -0.35, 0))
    for i in range(18):
        k = i / 17
        ang = az + (rnd.random() - 0.5) * 2.4
        rad = 0.05 + math.sin(k * 3.1) * 0.06 + rnd.random() * 0.02
        p = tip + Vector((math.cos(ang) * rad, 0.15 - k * 0.42, math.sin(ang) * rad))
        o = ell('datte', (0.028, 0.044, 0.028), tuple(p), DATES[(i + b) % 3], seg=10)
        turn(o, ((rnd.random() - 0.5) * 0.5, 0, (rnd.random() - 0.5) * 0.5))
    for k in range(4):  # les brins du régime
        tube('brin', [tuple(tip + Vector((0, 0.15, 0))), tuple(tip + Vector((math.cos(az + k * 1.6) * 0.06, -0.05, math.sin(az + k * 1.6) * 0.06))), tuple(tip + Vector((math.cos(az + k * 1.6) * 0.08, -0.24, math.sin(az + k * 1.6) * 0.08)))], 0.006, STALK, seg=5, steps=3)
# quatre palmes mortes qui pendent sous la couronne
for yaw, p in ((0.4, 0.6), (2.2, 0.8), (3.6, 0.65), (5.2, 0.85)):
    i1 = begin()
    frond('morte', (0, 0, 0), 1.3, 0.2, FROND_DRY if yaw < 3 else FROND_DRY_D, rot=(p, 0, 0), droop=0.3, n_leaf=12)
    end(i1, (0, -0.08, 0), (0, yaw, 0))
end(i0, CROWN)
# ===== le pied : le tertre de sable, les pierres, le rejet, deux palmes tombées
o = ell('tertre', (0.55, 0.09, 0.5), (0, -0.01, 0), SAND, seg=28, kind='stone')
for i in range(6):
    a = i * 1.05 + 0.3
    rock(f'pierre{i}', (math.cos(a) * 0.44, 0.02, math.sin(a) * 0.42), (0.13, 0.06, 0.1), STONE if i % 2 else STONE_D, seed=i + 6, bump=0.16, floor=-0.01, rot=(0, a, 0))
ell('rejet', (0.07, 0.1, 0.07), (0.34, 0.06, 0.18), BOOT, seg=14, kind='wood_v')
for i in range(5):
    i1 = begin()
    frond('jeune', (0, 0, 0), 0.6, 0.11, FROND2, rot=(-0.6 - (i % 2) * 0.15, 0, 0), droop=0.25, n_leaf=7)
    end(i1, (0.34, 0.12, 0.18), (0, i * 1.26 + 0.3, 0))
for (x, z, yaw) in ((-0.7, 0.55, 0.7), (0.9, 0.75, 3.9 + math.pi / 2)):
    i1 = begin()
    frond('tombee', (0, 0, 0), 1.0, 0.17, FROND_DRY, rot=(-0.05, 0, 0), droop=0.02, n_leaf=12, lift=0.06)
    end(i1, (x, 0.03, z), (0, yaw, 0))
kinds(tronc='wood_v', base='wood_v', coeur='wood', tertre='stone', rejet='wood_v')
print(save('palm', bake=BK(256)))

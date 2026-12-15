"""Le fret du fond de la pièce : un tonneau de chêne à douelles et à quatre cercles de fer (la lanterne de tempête qu'on pose dessus
reste dans le TSX), un rouleau de cordage de manille lové, et sous le hublot deux caisses de pêche empilées (planches, cornières de fer,
poignées de corde, pochoir). Origine : (2,15 ; 0 ; -2,4) de la scène (le milieu du tonneau et du rouleau), tout est en repère de la pièce."""
from _lib import *
W1, W2, W3 = 0xb27c52, 0xa06c46, 0xc08a5c
reset()
OX, OZ = 2.15, -2.4
def rad(y):
    pts = [(0, 0.24), (0.1, 0.28), (0.3, 0.31), (0.45, 0.32), (0.6, 0.31), (0.8, 0.28), (0.9, 0.25)]
    for (y0, r0), (y1, r1) in zip(pts, pts[1:]):
        if y <= y1:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return pts[-1][1]
# le tonneau, centré en (2,55 ; -2,35)
BX, BZ = 2.55 - OX, -2.35 - OZ
N = 20
for k in range(N):
    a = k / N * TAU
    for y0, y1 in ((0.03, 0.31), (0.31, 0.6), (0.6, 0.88)):
        ym = (y0 + y1) / 2
        r = rad(ym) - 0.02
        rbox('douelle', (0.05, y1 - y0 + 0.006, 0.11), (BX + math.cos(a) * r, ym, BZ + math.sin(a) * r), (W1, W2, W3, W2)[k % 4], r=0.02, seg=3, rot=(0, -a, 0), kind='wood_v')
cyl('fond', 0.2, 0.05, (BX, 0.03, BZ), W2, seg=24, bevel=0.01, kind='wood')
cyl('dessus', 0.235, 0.04, (BX, 0.88, BZ), W3, seg=28, bevel=0.012, kind='wood')
torus('rebord', 0.235, 0.014, (BX, 0.9, BZ), W1, seg=28, minor=8, kind='wood')
for y in (0.1, 0.3, 0.6, 0.8):
    torus('cerceau', rad(y) + 0.004, 0.02, (BX, y, BZ), IRON, seg=36, minor=8, kind='metal')
    for a in (0.5, 2.6, 4.7):
        ell('rivet', (0.026, 0.026, 0.014), (BX + math.cos(a) * (rad(y) + 0.022), y, BZ + math.sin(a) * (rad(y) + 0.022)), BRASS_D, rot=(0, -a + PI2, 0), seg=8, kind='metal')
rbox('joint1', (0.5, 0.004, 0.012), (BX, 0.912, BZ), OAK_D, r=0.002, seg=1)
rbox('joint2', (0.012, 0.004, 0.5), (BX, 0.913, BZ), OAK_D, r=0.002, seg=1)
cyl('bonde', 0.035, 0.03, (BX + 0.13, 0.915, BZ + 0.13), ROPE, r_top=0.03, seg=10, kind='wood')
# une tache d'humidité au pied (un disque sombre posé à plat)
ell('flaque', (0.36, 0.003, 0.36), (BX, 0.002, BZ), 0x8a7a68, seg=24)
# le rouleau de cordage (1,75 ; -2,45)
CX, CZ = 1.75 - OX, -2.45 - OZ
for i in range(4):
    torus('tour', 0.2 - i * 0.012 - (0.015 if i == 3 else 0), 0.044, (CX, 0.045 + i * 0.07, CZ), ROPE if i % 2 == 0 else ROPE_D, seg=32, minor=10, kind='knit')
ell('coeur', (0.12, 0.14, 0.12), (CX, 0.14, CZ), ROPE_D, seg=14, kind='knit')
tube('queue', [(CX + 0.14, 0.2, CZ + 0.1), (CX + 0.2, 0.08, CZ + 0.26), (CX + 0.14, 0.03, CZ + 0.46), (CX - 0.04, 0.03, CZ + 0.58)], 0.021, ROPE, seg=8, kind='knit')
ell('bout', (0.026, 0.026, 0.026), (CX - 0.05, 0.03, CZ + 0.59), ROPE_D, seg=8, kind='knit')
# les caisses de pêche sous le hublot : deux caisses de planches empilées
def crate(cx, cz, ry, w, h, d, y0, c):
    # le fond, quatre faces de planches (deux par face) et des cornières de fer
    for i, (yy, hh) in enumerate(((0.0, 0.5), (0.5, 0.5))):
        for sx in (-1, 1):
            rbox('pl', (0.03, h * hh - 0.006, d), (cx + sx * (w / 2 - 0.015) * math.cos(ry), y0 + h * (yy + hh / 2), cz - sx * (w / 2 - 0.015) * math.sin(ry)), (c, c - 0x0a0a0a)[i], r=0.01, seg=2, rot=(0, ry, 0), kind='wood_v')
        for sz in (-1, 1):
            rbox('pl', (w - 0.06, h * hh - 0.006, 0.03), (cx + sz * (d / 2 - 0.015) * math.sin(ry), y0 + h * (yy + hh / 2), cz + sz * (d / 2 - 0.015) * math.cos(ry)), (c + 0x050505, c - 0x050505)[i], r=0.01, seg=2, rot=(0, ry, 0), kind='wood_v')
    rbox('fond', (w - 0.06, 0.03, d - 0.06), (cx, y0 + 0.02, cz), c - 0x101010, r=0.01, seg=2, rot=(0, ry, 0), kind='wood')
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('coin', (0.045, h + 0.02, 0.045), (cx + sx * (w / 2 - 0.02) * math.cos(ry) + sz * (d / 2 - 0.02) * math.sin(ry), y0 + h / 2, cz - sx * (w / 2 - 0.02) * math.sin(ry) + sz * (d / 2 - 0.02) * math.cos(ry)), IRON, r=0.014, seg=2, rot=(0, ry, 0), kind='metal')
    rbox('tasseau', (w - 0.06, 0.04, 0.04), (cx + (d / 2 - 0.02) * math.sin(ry), y0 + h - 0.02, cz + (d / 2 - 0.02) * math.cos(ry)), c - 0x080808, r=0.012, seg=2, rot=(0, ry, 0), kind='wood')
# caisse du bas
LX, LZ = -2.55 - OX, -1.1 - OZ
crate(LX, LZ, 1.45, 0.52, 0.32, 0.4, 0, 0xb88c5e)
rbox('pochoir', (0.2, 0.05, 0.012), (LX + 0.206, 0.17, LZ), CREAM, r=0.004, seg=1, rot=(0, 1.45, 0))
# caisse du haut, tournée
crate(LX + 0.02, LZ + 0.0, 0.35, 0.4, 0.26, 0.34, 0.32, 0xa77c52)
# une poignée de corde et un poisson qui dépasse (queue crème et rouge)
torus('anse', 0.055, 0.012, (LX + 0.27, 0.2, LZ + 0.0), ROPE, rot=(0, PI2, 0), seg=14, minor=5, kind='knit')
ell('poisson', (0.17, 0.045, 0.06), (LX + 0.05, 0.605, LZ - 0.02), 0xb8c4d2, rot=(0, 0.35, 0.1), seg=14)
ell('ventre', (0.1, 0.03, 0.05), (LX + 0.06, 0.598, LZ + 0.01), 0xf0ece0, rot=(0, 0.35, 0.1), seg=10)
ell('queue', (0.05, 0.05, 0.012), (LX + 0.2, 0.625, LZ - 0.07), 0x8da0b6, rot=(0, 0.35, 0), seg=8)
save('cargo', bake=256, normal=0.4, pattern=0.25, bake_ao=0.4)

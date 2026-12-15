"""Le coffre d'acacia de l'oasis : caisson aux lattes gravées, socle, couvercle en voûte, cerclages et équerres de laiton, serrure, clous, poignées
de cuir, un plaid plié et une petite lampe à huile de cuivre dessus. Pied à y = 0, long côté sur z (0,98), façade vers +x."""
from _lib import *

WOOD, WOOD_D, BRASS, LEATHER_D, CREAM, INDIGO, COPPER = 0x8a5a30, 0x4f2f1a, 0xd9a84a, 0x7a3e1c, 0xefe0bc, 0x2a417d, 0xc0663a
W, L, BH = 0.52, 0.98, 0.34
RX, RY = 0.272, 0.134  # demi-voûte du couvercle


def arch_pts(rx, ry, n=22, y0=0.0):
    return [(rx * math.cos(math.pi * i / n), y0 + ry * math.sin(math.pi * i / n)) for i in range(n + 1)]


def vault(name, rx, ry, z0, z1, color, y0, r=0.02):
    sec = arch_pts(rx, ry, 22)
    n = len(sec)
    verts = [(x, y0 + y, z0) for x, y in sec] + [(x, y0 + y, z1) for x, y in sec]
    faces = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n - 1, 0, n, 2 * n - 1)]
    faces += [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    return raw(name, verts, faces, color, r=r, seg=3)


reset()
rbox('caisson', (W, BH, L), (0, BH / 2, 0), WOOD, r=0.035, seg=5)
rbox('socle', (W + 0.03, 0.06, L + 0.03), (0, 0.03, 0), WOOD_D, r=0.025, seg=4)
vault('couvercle', RX, RY, -L / 2 - 0.005, L / 2 + 0.005, WOOD, BH, r=0.022)
# lattes gravées sur la façade, rainure fine
for y in (0.1, 0.17, 0.24):
    rbox('latte', (0.012, 0.01, L - 0.1), (W / 2 + 0.002, y, 0), WOOD_D, r=0.004, seg=2)
# cerclages de laiton : montent sur la façade, suivent la voûte, redescendent de l'autre côté
for z in (-0.36, 0.36):
    path = [(W / 2 + 0.012, 0.07, z), (W / 2 + 0.012, 0.25, z)] + [(RX * 1.03 * math.cos(a) , BH + RY * 1.07 * math.sin(a), z) for a in [math.pi * i / 20 for i in range(0, 21)]] + [(-W / 2 - 0.012, 0.25, z), (-W / 2 - 0.012, 0.07, z)]
    tube('cerclage', path, 0.016, BRASS, seg=8, steps=2)
for sx in (-1, 1):
    for sz in (-1, 1):
        rbox('equerre', (0.05, 0.12, 0.05), (sx * (W / 2 - 0.005), 0.15, sz * (L / 2 - 0.005)), BRASS, r=0.016, seg=3)
        ell('clou', (0.012, 0.012, 0.012), (sx * (W / 2 + 0.022), 0.2, sz * (L / 2 - 0.02)), 0xf0d080, seg=8)
# serrure et clous de la façade
rbox('serrure', (0.03, 0.1, 0.075), (W / 2 + 0.014, 0.3, 0), BRASS, r=0.012, seg=3)
ell('trou', (0.012, 0.018, 0.012), (W / 2 + 0.03, 0.29, 0), 0x2a1a10, seg=8)
for z in (-0.4, -0.31, 0.31, 0.4):
    ell('clou', (0.014, 0.014, 0.014), (W / 2 + 0.003, 0.11, z), 0xf0d080, seg=8)
# poignées de cuir aux bouts
for s in (-1, 1):
    torus('poignee', 0.07, 0.012, (0, 0.24, s * (L / 2 + 0.012)), LEATHER_D, rot=(math.pi / 2, 0, 0), seg=18, minor=6)
    rbox('ancrage', (0.05, 0.03, 0.016), (0, 0.31, s * (L / 2 + 0.006)), BRASS, r=0.008, seg=3)
# le plaid plié sur le couvercle : trois plis, liserés indigo
rbox('plaid', (0.3, 0.07, 0.5), (-0.02, 0.485, -0.18), CREAM, r=0.03, seg=4, rot=(0, 0.12, 0))
rbox('plaid', (0.27, 0.025, 0.46), (-0.02, 0.535, -0.18), 0xe6d4a8, r=0.012, seg=3, rot=(0, 0.1, 0))
for dz in (-0.1, -0.03, 0.04, 0.11):
    rbox('plaid_b', (0.308, 0.074, 0.03), (-0.02 + 0.012 * dz, 0.485, -0.18 + dz), INDIGO, r=0.012, seg=3, rot=(0, 0.12, 0))
# la petite lampe à huile de cuivre : réservoir, bec, anse, mèche
ell('lampe', (0.07, 0.032, 0.045), (0.0, 0.512, 0.33), COPPER, rot=(0, 0.4, 0), seg=16)
cone('lampe_bec', 0.016, 0.06, (-0.075, 0.525, 0.32), COPPER, rot=(0, 0.4, 1.4), seg=10)
torus('lampe_anse', 0.022, 0.006, (0.07, 0.525, 0.345), COPPER, rot=(math.pi / 2, 0.4, 0), seg=14, minor=5)
cyl('lampe_col', 0.02, 0.012, (0.0, 0.54, 0.33), COPPER, seg=10)
kinds(caisson='wood', socle='wood', couvercle='wood', latte='wood', cerclage='metal', equerre='metal', clou='metal', serrure='metal', trou='metal', ancrage='metal',
      poignee='leather', plaid='fabric', lampe='metal')
print(save('chest', bake=BK(256)))

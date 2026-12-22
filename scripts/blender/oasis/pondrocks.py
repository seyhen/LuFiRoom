"""Les pierres de la mare (origine = centre de la mare, au sol) : le chaos de grès roux d'où tombe la source (trois blocs, bec de pierre, galets, mousse au pied)
et la couronne de galets plats autour de l'eau (demi-axes 0,95 × 0,75)."""
from _lib import *

STONE, STONE_D, ALGAE = 0xc2a37a, 0x9a7a56, 0x6a8a46
SPRING = (0.5, 0, -0.5)
LIP_Y = 0.56

reset()
rock('bloc', (SPRING[0], 0.27, SPRING[2] - 0.15), (0.38, 0.33, 0.33), STONE, seed=1, bump=0.16, floor=-0.02, moss=0.18, mosscol=ALGAE, rot=(0, 0.5, 0))
rock('bloc', (SPRING[0] - 0.42, 0.18, SPRING[2] - 0.1), (0.28, 0.22, 0.26), STONE_D, seed=4, bump=0.2, floor=-0.02, moss=0.2, mosscol=ALGAE, rot=(0, 1.9, 0))
rock('bloc', (SPRING[0] + 0.45, 0.14, SPRING[2] - 0.2), (0.26, 0.17, 0.27), STONE, seed=2, bump=0.2, floor=-0.02, moss=0.25, mosscol=ALGAE, rot=(0, 3.1, 0))
rock('galet', (SPRING[0] + 0.1, 0.03, SPRING[2] + 0.18), (0.18, 0.06, 0.13), STONE_D, seed=7, bump=0.12, floor=0.0, rot=(0, 0.8, 0))
rock('galet', (SPRING[0] - 0.2, 0.03, SPRING[2] + 0.12), (0.1, 0.045, 0.09), STONE, seed=3, bump=0.1, floor=0.0)
# le bec de pierre d'où part le filet
ell('bec', (0.11, 0.04, 0.085), (SPRING[0] + 0.06, LIP_Y + 0.0, SPRING[2] + 0.12), STONE_D, rot=(0.2, 0.7, -0.3), seg=14, kind='stone')
# les galets plats du bord, serrés devant, plus gros derrière
for i in range(13):
    a = i / 13 * math.tau + 0.2
    r = 1.02 + ((i * 3) % 4) * 0.015
    x, z = math.cos(a) * 0.95 * r, math.sin(a) * 0.75 * r
    if z < -0.35 and -0.2 < x < 0.9:
        continue
    rock('galet', (x, 0.03, z), (0.17 + (i % 3) * 0.04, 0.07 + (i % 2) * 0.025, 0.12 + (i % 4) * 0.02), STONE if i % 3 else STONE_D, seed=i + 11, bump=0.14, floor=0.0, rot=(0, a * 2, 0))
# les roseaux (trois bouquets de lames qui s'ouvrent en éventail, certaines sèches) et leurs massettes
REED, REED2, REED_DRY, CATTAIL = 0x7a9a3c, 0x9ab048, 0xb8a458, 0x6a3e22
def reeds(p, n, s, seed, cattails):
    i0 = begin()
    cols = (REED, REED2, REED_DRY)
    for i in range(n):
        az = i / n * math.tau + seed + i * 0.3
        lean = 1.05 + ((i * 7 + seed * 3) % 5) * 0.08
        ln = 0.75 + ((i * 5 + seed) % 4) * 0.14
        i2 = begin()
        leaf('roseau', (0.0, 0.0, 0.03 + (i % 3) * 0.02), ln, 0.03, cols[(i + seed) % 3], rot=(-lean, 0, 0), thick=0.005, fold=0.35, seg=3)
        end(i2, (0, 0, 0), (0, az, 0))
    for i in range(cattails):
        az, h = i * 2.4 + seed * 2, 0.95 + i * 0.12
        i1 = begin()
        cyl('tige', 0.01, h, (0, h / 2, 0), REED_DRY, seg=6, r_top=0.007)
        lathe('massette', [(0.0001, 0.0), (0.022, 0.0), (0.028, 0.03), (0.028, 0.14), (0.022, 0.17), (0.0001, 0.17)], (0, h - 0.13, 0), CATTAIL, seg=12)
        cyl('pointe', 0.008, 0.08, (0, h + 0.08, 0), REED_DRY, seg=6, r_top=0.003)
        end(i1, (0.06 * math.cos(az), 0, 0.06 * math.sin(az)), (0, -az, -0.07 - i * 0.03))
    end(i0, p, (0, 0, 0), s)
reeds((-0.88, 0, -0.32), 10, 1.1, 1, 3)
reeds((0.98, 0, 0.18), 8, 0.9, 4, 2)
reeds((-0.15, 0, -0.78), 6, 0.85, 7, 0)
# les nénuphars sur l'eau (à 0,012 au-dessus de la nappe), une encoche et une nervure claire, une fleur
LILY, LILY_L = 0x4f8a3e, 0x7aa85a
for k, (x, z, w, ry) in enumerate([(-0.35, 0.18, 0.4, 0), (-0.08, 0.34, 0.3, 1.7), (0.28, 0.12, 0.32, 3.3), (-0.52, -0.1, 0.26, 2.2)]):
    r = w * 0.4
    o = cyl('nenuphar', r, 0.01, (x, 0.047, z), LILY, seg=28)
    paint_obj(o, lambda px, py, pz, r=r: LILY_L if math.hypot(px, pz) > r * 0.85 or abs(pz) < 0.004 else None)
    turn(o, (0, ry, 0))
    if k == 0:
        for j in range(6):
            t = j / 6 * math.tau
            ob = ell('fleur', (0.022, 0.012, 0.045), (x + math.cos(t) * 0.025, 0.07, z + math.sin(t) * 0.025), 0xf3d6dc, seg=10)
            turn(ob, (0.5, -t + math.pi / 2, 0))
        ell('coeur', (0.015, 0.012, 0.015), (x, 0.075, z), 0xe8b84a, seg=8)
# le seau de cuir au bord : paroi cousue, fond, bord roulé, anse de corde, deux cerclages (l'eau dedans reste dans le TSX, à 0,12)
i0 = begin()
lathe('seau', [(0.095, 0.0), (0.12, 0.2), (0.112, 0.2), (0.088, 0.012), (0.0001, 0.012), (0.0001, 0.0)], (0, 0, 0), 0xc4682c, seg=28, kind='leather')
recolor(last(), lambda r, y, nr, ny: 0x7a3e1c if nr < 0 else None)
torus('seau_bord', 0.118, 0.01, (0, 0.2, 0), 0x7a3e1c, seg=28, minor=6, kind='leather')
for y in (0.06, 0.13):
    torus('seau_cercle', 0.1 + y * 0.2 + 0.004, 0.008, (0, y + 0.01, 0), 0xd8c69a, seg=28, minor=5)
tube('seau_anse', [(-0.118, 0.19, 0), (-0.1, 0.29, 0), (0.0, 0.33, 0), (0.1, 0.29, 0), (0.118, 0.19, 0)], 0.008, 0xd8c69a, seg=6, steps=4)
for s in (-1, 1):
    ell('seau_couture', (0.008, 0.08, 0.008), (s * 0.108, 0.1, 0), 0x7a3e1c, seg=6)
end(i0, (-0.62, 0, 0.62), (0, 0.4, 0))
kinds(bloc='stone', galet='stone', bec='stone', roseau=None)
print(save('pondrocks', bake=BK(256)))

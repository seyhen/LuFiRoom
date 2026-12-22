"""Le coin avant droit de l'oasis, en un seul modèle : le sac de grain affaissé (toile de jute ouverte, bord roulé, plein de grain), son grain renversé
et une écope de bois dedans, le panier de dattes tressé (anse, cerclages, un tas de dattes luisantes), les deux sacoches rayées (khurjin) jetées à
plat avec leurs rabats de cuir, leur bande et leurs glands, le rouleau de corde. Origine : (2,4 ; 0 ; 2,15) de la pièce."""
from _lib import *

BURLAP, BURLAP_D, BURLAP_L, ROPE, GRAIN, WOOD = 0xcdb98e, 0xb8a276, 0xd8c69a, 0xd8c69a, 0xd8b868, 0x8a5a30
BASKET, BASKET_D, DATES = 0xc8a060, 0x8a6a3a, (0xc0621e, 0x8a3a14, 0xa84a1a)
STRIPES = (0xb5532c, 0xefe0bc, 0x2a417d, 0xefe0bc, 0xd79a2c, 0xefe0bc)
LEATHER, LEATHER_D, TASSEL = 0xc4682c, 0x7a3e1c, 0xd79a2c

reset()
# ===== le sac de grain : un corps bosselé qui s'affaisse, l'épaule, le col serré, la houppe ouverte
i0 = begin()
o = rock('sac', (0, 0.19, 0), (0.25, 0.2, 0.2), BURLAP, seed=3, bump=0.07, floor=0.0, seg=28, kind='fabric')
paint_obj(o, lambda x, y, z: BURLAP_D if (int((y + 1) / 0.06) % 2 and abs(x) > 0.15) else None)
# ouvert, le bord roulé, plein de grain (noué d'une houppe, il se lisait comme une tête d'ail)
torus('sac_ourlet', 0.165, 0.034, (0.0, 0.375, 0), BURLAP_L, seg=30, minor=10, kind='fabric')
torus('sac_ourlet_d', 0.185, 0.02, (0.0, 0.345, 0), BURLAP_D, seg=30, minor=8, kind='fabric')
rock('sac_grain', (0.0, 0.375, 0), (0.155, 0.06, 0.155), GRAIN, seed=9, bump=0.1, seg=22)
for k in range(16):
    t, q = k * 2.4, 0.03 + 0.11 * math.sqrt(k / 16)
    ell('sac_grains', (0.017, 0.01, 0.012), (math.cos(t) * q, 0.43 - q * q * 1.6, math.sin(t) * q), 0xe6cc84 if k % 2 else 0xc4a04e, rot=(0, t, 0), seg=8)
tube('sac_lien', [(0.17, 0.33, 0.06), (0.215, 0.27, 0.1), (0.225, 0.2, 0.13)], 0.009, ROPE, seg=6, steps=3)
# le grain renversé et l'écope plantée dedans
puddle('grain', 0.16, 0.1, (0.28, 0.0, 0.1), GRAIN, seed=2, thick=0.012)
for k in range(9):
    a = k * 2.4
    ell('grains', (0.012, 0.008, 0.012), (0.28 + math.cos(a) * 0.08 * (k % 3 + 1) / 3, 0.014, 0.1 + math.sin(a) * 0.05 * (k % 3 + 1) / 3), GRAIN, seg=6)
i1 = begin()
lathe('ecope', [(0.0001, 0.0), (0.04, 0.0), (0.05, 0.02), (0.052, 0.04), (0.046, 0.04), (0.042, 0.022), (0.0001, 0.008)], (0, 0, 0), WOOD, seg=18, kind='wood')
cyl('ecope_manche', 0.012, 0.13, (-0.09, 0.03, 0), WOOD, rot=(0, 0, math.pi / 2 - 0.25), seg=8, kind='wood')
end(i1, (0.33, 0.006, 0.12), (0.25, 0.6, 0.2))
end(i0, (0.15, 0, 0), (0, 0.5, 0))
# ===== le panier de dattes
i0 = begin()
o = lathe('panier', [(0.0001, 0.0), (0.12, 0.0), (0.19, 0.14), (0.25, 0.27), (0.25, 0.3), (0.225, 0.29), (0.18, 0.15), (0.11, 0.03), (0.0001, 0.03)], (0, 0, 0), BASKET, seg=40, kind='fabric')
paint_obj(o, lambda x, y, z: BASKET_D if (int((math.atan2(z, x) + 4) / 0.157) + int(y / 0.03)) % 2 else None)
torus('panier_bord', 0.248, 0.018, (0, 0.3, 0), BASKET_D, seg=40, minor=7, kind='fabric')
for y, r in ((0.1, 0.17), (0.21, 0.225)):
    torus('panier_cercle', r, 0.011, (0, y, 0), BASKET_D, seg=36, minor=5)
tube('panier_anse', [(-0.235, 0.3, 0), (-0.2, 0.46, 0), (0.0, 0.56, 0), (0.2, 0.46, 0), (0.235, 0.3, 0)], 0.015, BASKET_D, seg=7, steps=5)
for k in range(3):
    torus('anse_lien', 0.02, 0.006, (0.0 + (k - 1) * 0.15, 0.53 - abs(k - 1) * 0.05, 0), BASKET, rot=(0, math.pi / 2, 0), seg=10, minor=4)
# le tas de dattes, bombé
import random
rnd = random.Random(7)
ell('dattes_lit', (0.21, 0.04, 0.21), (0, 0.265, 0), DATES[1], seg=20)
for i in range(30):
    a, d = rnd.random() * math.tau, math.sqrt(rnd.random()) * 0.17
    o = ell('datte', (0.024, 0.024, 0.04), (math.cos(a) * d, 0.29 + (0.17 - d) * 0.45 + rnd.random() * 0.015, math.sin(a) * d), DATES[i % 3], seg=10)
    turn(o, (rnd.random() * 0.8, rnd.random() * 3, rnd.random() * 0.8))
for k in range(2):  # deux dattes tombées à côté
    o = ell('datte', (0.024, 0.024, 0.04), (0.3 + k * 0.06, 0.024, 0.08 - k * 0.1), DATES[k], seg=10)
    turn(o, (math.pi / 2, k, 0))
end(i0, (-0.25, 0, 0.55), (0, 0.3, 0))
# ===== les deux sacoches rayées, couchées à plat
i0 = begin()
def stripe(x, y, z):
    return STRIPES[int((x + 0.3) / 0.045) % 6]
for s in (-1, 1):
    i1 = begin()
    softbox('khurjin', (0.4, 0.14, 0.32), (0, 0.075, 0), STRIPES[1], 0.06, n=20, paint=stripe)
    o = rbox('rabat', (0.2, 0.02, 0.3), (0.1, 0.152, 0), LEATHER, r=0.009, seg=3, kind='leather')
    turn(o, (0, 0, -0.08))
    rbox('rabat_bord', (0.024, 0.024, 0.3), (0.2, 0.14, 0), LEATHER_D, r=0.01, seg=3, kind='leather')
    ell('boucle', (0.014, 0.022, 0.03), (0.21, 0.13, 0), 0xd9a84a, seg=10)
    ell('gland', (0.028, 0.026, 0.028), (0.24, 0.1, 0.12), TASSEL, seg=10)
    lathe('gland_jupe', [(0.0001, -0.06), (0.014, -0.058), (0.026, -0.03), (0.022, 0.0), (0.0001, 0.0)], (0.24, 0.085, 0.12), TASSEL, seg=10)
    end(i1, (0, 0, s * 0.21), (0, s * 0.06, 0))
rbox('bande', (0.16, 0.03, 0.14), (-0.02, 0.1, 0), LEATHER, r=0.012, seg=3, kind='leather')
end(i0, (0.5, 0, -0.7), (0, 0.9, 0))
# ===== le rouleau de corde au pied du sac
i0 = begin()
for k, y in enumerate((0.0, 0.034, 0.068)):
    torus('corde', 0.1 - k * 0.012, 0.018, (0, y + 0.018, 0), ROPE, seg=28, minor=7, kind='knit')
tube('corde_bout', [(0.09, 0.09, 0.0), (0.13, 0.05, 0.05), (0.2, 0.018, 0.1), (0.28, 0.018, 0.08)], 0.016, ROPE, seg=7, steps=4, kind='knit')
end(i0, (-0.55, 0, -0.15))
kinds(sac='fabric', ecope='wood', panier='fabric', khurjin='fabric', gland='fabric')
print(save('frontcorner', bake=BK(256)))

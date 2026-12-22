"""Les deux suspensions (origine : le centre du bord du panier ; les chaînes restent en TSX) : un panier de fil de fer en coupe,
garni de fibre de coco, plein de lierre qui retombe en longues tiges (basket.glb) ou d'une fougère qui déborde (basket_fern.glb).
Couleurs de sommets."""
import os
from _plants import *

def basket():
    prof = [(0.001, -0.15), (0.05, -0.15), (0.1, -0.13), (0.15, -0.075), (0.178, -0.012), (0.19, 0.0), (0.186, 0.012), (0.172, 0.006), (0.15, -0.012)]
    lathe('coco', prof, (0, 0, 0), 0x8a6a48, seg=28)
    torus('bord', 0.188, 0.012, (0, 0.004, 0), IRON_D, seg=32, minor=6)
    bag = Bag()
    for k in range(8):
        a = k * math.tau / 8
        pts = [(math.cos(a) * r * 1.04, y, math.sin(a) * r * 1.04) for r, y in ((0.05, -0.152), (0.1, -0.132), (0.152, -0.077), (0.18, -0.012))]
        tube_bm(bag(IRON_D), pts, 0.006, seg=5)
    torus('cercle', 0.158, 0.006, (0, -0.07, 0), IRON_D, seg=32, minor=5)
    ell('terre', (0.16, 0.03, 0.16), (0, -0.01, 0), SOIL, seg=16)
    for k in range(3):
        a = k * math.tau / 3
        torus('oeil', 0.014, 0.004, (math.cos(a) * 0.185, 0.02, math.sin(a) * 0.185), BRASS, rot=(0, -a, PI / 2), seg=10, minor=4)
    return bag

reset()
bag = basket()
for i, (a, L) in enumerate(((0.3, 0.7), (1.0, 0.4), (1.6, 0.55), (2.3, 0.85), (3.0, 0.5), (3.6, 0.42), (4.2, 0.65), (4.9, 0.35), (5.5, 0.6))):
    top = Vector((math.cos(a) * 0.15, 0.02, math.sin(a) * 0.15))
    ivy_strand(bag, top, L, [G_LEAF, 0x5aa266, G_DARK, G_LIGHT], size=0.075, seed=i, dx=math.cos(a) * 0.06, dz=math.sin(a) * 0.06, wave=0.04)
# la touffe du dessus
for k in range(18):
    a = k * 2.39996
    r = 0.04 + 0.1 * ((k * 7) % 5) / 4
    p = (math.cos(a) * r, 0.03 + 0.02 * (k % 3), math.sin(a) * r)
    d = (math.cos(a) * 0.8, 0.6, math.sin(a) * 0.8)
    leaf(bag([G_LEAF, G_LIGHT, G_DARK][k % 3]), p, d, 0.08, 0.04, 'heart', arch=0.3, fold=0.25, n=4, th=0.003)
bag.flush('lierre')
print('basket', export(os.path.join(OUT, 'basket.glb'), **PLANT_EXPORT), 'faces')

reset()
bag = basket()
N = 12
for i in range(N):
    a = (i / N) * math.tau + (i % 2) * 0.25
    lean = 0.7 + (i % 3) * 0.3
    L = 0.42 + ((i * 7) % 5) * 0.04
    d0 = (math.sin(lean) * math.cos(a), math.cos(lean), math.sin(lean) * math.sin(a))
    frond(bag, (math.cos(a) * 0.03, 0.02, math.sin(a) * 0.03), d0, L, [G_FERN, G_LIGHT, 0x6db060], stem=0x4f8a4a, droop=1.0, pairs=14, pinna=0.14, width=0.32, stem_r=0.005, seed=i, bare=0.08, forward=0.35, hang=0.15)
bag.flush('fougere')
print('basket_fern', export(os.path.join(OUT, 'basket_fern.glb'), **PLANT_EXPORT), 'faces')

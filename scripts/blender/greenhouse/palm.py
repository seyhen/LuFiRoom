"""Le palmier kentia (pied au sol, origine au centre du pot) : un grand pot de terre cuite tourné sur sa soucoupe, la terre et sa mousse,
une étiquette de jardinier plantée, une trace de calcaire sous le bord ; neuf stipes qui montent du cœur et se prolongent en longues palmes
pennées qui retombent en arc. Couleurs de sommets (toutes les plantes de la serre partagent un matériau, voir _plants.py)."""
import os
from _plants import *
reset()
rnd = random.Random(3)
R, H = 0.3, 0.42
pot(0, 0, 0, R, H)
saucer(0, 0, 0, R)
# le liseré de calcaire sous le bourrelet, la mousse sur la terre, l'étiquette
torus('calcaire', R * 0.965, 0.012, (0, H * 0.83, 0), 0xf4d6c6, seg=36, minor=6)
bag = Bag()
for k in range(9):
    a = k * 0.8
    rr = 0.1 + 0.1 * (k % 2)
    ellipsoid_bm(bag(0x5a8a50 if k % 2 else 0x4e7a46), (math.cos(a) * rr, H * 0.9, math.sin(a) * rr), (0.07, 0.09, 0.02), d=(math.cos(a + 1.2), 0, math.sin(a + 1.2)), up=(0, 1, 0), seg=7)
rbox('etiquette', (0.05, 0.11, 0.008), (0.17, H + 0.05, 0.12), 0xf3e6c8, r=0.003, seg=2, rot=(0, 0.8, -0.15))
# les palmes : chaque stipe sort de la terre, monte en s'inclinant, puis la palme s'arque et retombe
N = 9
for i in range(N):
    a = (i / N) * math.tau + 0.2
    lean = 0.42 + (i % 3) * 0.15 + rnd.uniform(-0.04, 0.04)
    L = 2.3 + (i % 4) * 0.16
    d0 = (math.sin(lean) * math.cos(a), math.cos(lean), math.sin(lean) * math.sin(a))
    b = (math.cos(a) * 0.05, H * 0.9, math.sin(a) * 0.05)
    frond(bag, b, d0, L, [G_PALM, G_LEAF, G_PALM, 0x5aa266], stem=0x4c7a44, droop=0.5 + 0.06 * (i % 2), pairs=24, pinna=0.17, width=0.13, stem_r=0.016, seed=i, bare=0.36, forward=0.42, hang=0.22)
bag.flush('palme')
print('palm', export(os.path.join(OUT, 'palm.glb'), **PLANT_EXPORT), 'faces')

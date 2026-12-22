"""Ce qui pousse sur la paillasse de rempotage (même origine que bench.py : le milieu du pied, plateau à y = 0,86) : la fougère qu'on
rempote, les pousses des alvéoles du plateau de semis, deux orchidées et des succulentes sur l'étagère haute, et le sac de terreau
éventré sur la tablette basse. Couleurs de sommets (un seul tracé avec les autres plantes)."""
import os
from _plants import *
reset()
top = 0.86
bag = Bag()
# la fougère du pot qu'on rempote (le pot est dans bench.glb)
N = 9
for i in range(N):
    a = (i / N) * math.tau + 0.2
    lean = 0.6 + (i % 3) * 0.25
    L = 0.3 + ((i * 7) % 5) * 0.025
    d0 = (math.sin(lean) * math.cos(a), math.cos(lean), math.sin(lean) * math.sin(a))
    frond(bag, (-0.55 + math.cos(a) * 0.02, top + 0.19, -0.05 + math.sin(a) * 0.02), d0, L, [G_FERN, G_LIGHT, 0x6db060], stem=0x4f8a4a, droop=0.75, pairs=12, pinna=0.15, width=0.32, stem_r=0.004, seed=i, bare=0.08, forward=0.35, hang=0.15)
# les pousses : deux cotylédons ronds sur une tige courte, dans chaque alvéole
for i in range(12):
    x = 0.15 + (i % 4) * 0.095 - 0.14 + 0.01
    z = -0.08 + (i // 4 - 1) * 0.08
    y = top + 0.068
    h = 0.03 + 0.012 * ((i * 5) % 3)
    tube_bm(bag(0x7ab868), [(x, y, z), (x, y + h, z)], 0.003, seg=4)
    for s in (-1, 1):
        a = i * 1.3
        d = Vector((math.cos(a) * s, 0.5, math.sin(a) * s)).normalized()
        leaf(bag(G_LIGHT if s > 0 else G_LEAF), (x, y + h, z), d, 0.035, 0.015, 'ovate', arch=0.2, fold=0.2, n=4, th=0.0025)
# l'étagère haute
orchid(bag, -0.5, 1.72, -0.2, pink=True, seed=1)
orchid(bag, 0.05, 1.72, -0.2, pink=False, seed=2)
succulents(bag, 0.45, 1.72, -0.2, seed=3)
# le sac de terreau éventré : une toile kraft affaissée, le haut roulé, la terre qui déborde, l'étiquette verte
sx, sy, sz = 0.5, 0.24, -0.04
rbox('sac', (0.34, 0.22, 0.19), (sx, sy + 0.11, sz), 0xb88e5c, r=0.07, seg=4, rot=(0, 0.2, 0))
ell('roule', (0.17, 0.045, 0.1), (sx, sy + 0.23, sz), 0xc59a66, rot=(0, 0.2, 0), seg=16)
ell('terre', (0.13, 0.03, 0.07), (sx, sy + 0.255, sz), SOIL, rot=(0, 0.2, 0), seg=14)
rbox('etiquette', (0.012, 0.1, 0.13), (sx + 0.165, sy + 0.12, sz + 0.035), PLAID, r=0.006, seg=2, rot=(0, 0.2, 0))
rbox('etiquette_l', (0.006, 0.025, 0.09), (sx + 0.172, sy + 0.13, sz + 0.036), CREAM, r=0.003, seg=2, rot=(0, 0.2, 0))
ell('tas', (0.12, 0.025, 0.08), (sx + 0.13, sy + 0.012, sz + 0.14), SOIL, seg=12)
bag.flush('paillasse')
print('bench_plants', export(os.path.join(OUT, 'bench_plants.glb'), **PLANT_EXPORT), 'faces')

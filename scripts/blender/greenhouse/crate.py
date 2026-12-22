"""La caisse de citrons cueillis (origine : le centre au sol ; l'étiquette peinte reste un plan en TSX sur la face +z) : un fond, trois
rangs de lattes aux coins cloués, de la paille, une vingtaine de citrons avec leur bout et quelques feuilles, un brin de ficelle."""
import os
from _plants import *
reset()
rbox('fond', (0.52, 0.03, 0.34), (0, 0.015, 0), WOOD_D, r=0.01, seg=3, kind='wood')
for i, y in enumerate((0.07, 0.15, 0.23)):
    c = WOOD if i % 2 else WOOD_L
    for s in (-1, 1):
        rbox('latte', (0.52, 0.065, 0.02), (0, y, s * 0.16), c, r=0.008, seg=3, kind='wood')
        rbox('latte', (0.02, 0.065, 0.34), (s * 0.25, y, 0), c, r=0.008, seg=3, kind='wood')
for sx in (-1, 1):
    for sz in (-1, 1):
        rbox('coin', (0.035, 0.26, 0.035), (sx * 0.24, 0.14, sz * 0.15), WOOD_D, r=0.01, seg=3, kind='wood')
        for y in (0.07, 0.15, 0.23):
            ell('clou', (0.005, 0.005, 0.005), (sx * 0.262, y, sz * 0.15), IRON_D, seg=6)
rbox('paille', (0.46, 0.02, 0.28), (0, 0.16, 0), 0xe2c47a, r=0.008, seg=2, kind='fabric')
bag = Bag()
rnd = random.Random(4)
for i in range(16):
    x = -0.18 + (i % 5) * 0.09 + rnd.uniform(-0.01, 0.01)
    z = -0.09 + (i // 5) * 0.09 + rnd.uniform(-0.01, 0.01)
    y = 0.2 + (i % 3) * 0.012
    a = rnd.uniform(0, math.tau)
    d = (math.cos(a), 0.1, math.sin(a))
    ellipsoid_bm(bag(LEMON if i % 3 else 0xeccb48), (x, y, z), (0.055, 0.042, 0.042), d=d, up=(0, 1, 0), seg=10)
    ellipsoid_bm(bag(0xe8c43c), (x + math.cos(a) * 0.05, y, z + math.sin(a) * 0.05), (0.014, 0.012, 0.012), d=d, up=(0, 1, 0), seg=6)
for (x, z) in ((0.0, 0.0), (0.07, 0.04)):
    ellipsoid_bm(bag(LEMON), (x, 0.255, z), (0.055, 0.042, 0.042), d=(1, 0.1, 0.4), up=(0, 1, 0), seg=10)
for k, (x, z, a) in enumerate(((-0.1, 0.05, 0.4), (0.12, -0.06, 2.0), (0.02, 0.09, 3.5))):
    leaf(bag(G_LEAF if k % 2 else 0x5a9e50), (x, 0.265, z), (math.cos(a), 0.15, math.sin(a)), 0.12, 0.03, 'ovate', arch=0.2, fold=0.3, n=5, th=0.004)
tube_bm(bag(0xd8c49a), [(0.2, 0.27, 0.12), (0.24, 0.26, 0.15), (0.28, 0.1, 0.18), (0.3, 0.01, 0.2)], 0.004, seg=4)
bag.flush('citrons')
print('crate', export(os.path.join(OUT, 'crate.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

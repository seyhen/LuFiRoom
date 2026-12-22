"""Les plantes du bassin (même origine que pond.py ; eau à y = 0,2) : six nénuphars échancrés et leurs nervures, deux fleurs de lotus
roses à cœur d'or, des massettes et des roseaux au bord gauche, et trois feuilles de palmier tombées sur le carrelage, côté palmier.
Couleurs de sommets."""
import os
from _plants import *
import bmesh
reset()
WATER = 0.2
bag = Bag()
PADS = [(-0.45, 0.25, 0.2, True), (0.2, 0.55, 0.16, False), (-0.15, -0.4, 0.18, False), (0.55, -0.15, 0.22, True), (-0.62, -0.35, 0.14, False), (0.1, 0.05, 0.13, False)]

def pad(bm, x, z, r, rot, y):
    """Une feuille de nénuphar : un disque épais échancré d'une fente jusqu'au cœur, le bord un peu relevé."""
    n = 20
    gap = 0.32
    top_c = bm.verts.new(V((x, y + 0.006, z)))
    bot_c = bm.verts.new(V((x, y - 0.002, z)))
    rim_t, rim_b = [], []
    for i in range(n + 1):
        a = rot + gap / 2 + (math.tau - gap) * i / n
        rim_t.append(bm.verts.new(V((x + math.cos(a) * r, y + 0.008, z + math.sin(a) * r))))
        rim_b.append(bm.verts.new(V((x + math.cos(a) * r * 0.98, y - 0.001, z + math.sin(a) * r * 0.98))))
    for i in range(n):
        bm.faces.new((top_c, rim_t[i], rim_t[i + 1]))
        bm.faces.new((bot_c, rim_b[i + 1], rim_b[i]))
        bm.faces.new((rim_t[i], rim_b[i], rim_b[i + 1], rim_t[i + 1]))
    bm.faces.new((top_c, bot_c, rim_b[0], rim_t[0]))
    bm.faces.new((top_c, rim_t[-1], rim_b[-1], bot_c))

for i, (x, z, r, flower) in enumerate(PADS):
    pad(bag(0x3f8f55 if i % 2 else 0x4a9a5a), x, z, r, i * 1.3, WATER + 0.012)
    for k in range(5):
        a = i * 1.3 + 0.6 + k * 1.1
        tube_bm(bag(0x6aae68), [(x, WATER + 0.022, z), (x + math.cos(a) * r * 0.8, WATER + 0.021, z + math.sin(a) * r * 0.8)], 0.003, seg=3, caps=False)
    if flower:
        c = (x, WATER + 0.03, z)
        bloom(bag, c, 0.07, 0xf4a8c0, 0xd8aa4a, n=7, cup=1.2, seed=i)
        bloom(bag, c, 0.05, 0xfbe6ee, 0xf2d24a, n=5, cup=1.8, seed=i + 0.3)
# les massettes et les roseaux au bord gauche, plantés dans la cuve
for i, (x, z) in enumerate(((-0.85, 0.6), (-0.95, 0.3), (-0.78, 0.8), (-0.9, -0.55), (-0.82, 0.45))):
    h = 0.95 + (i % 2) * 0.2
    lean = (0.03 * ((i % 3) - 1), 0, 0.02)
    tip = (x + lean[0] * h * 3, WATER + h, z + lean[2] * h * 3)
    tube_bm(bag(0x3f7a48), [(x, WATER - 0.05, z), tip], 0.008, 0.006, seg=5)
    if i != 4:
        ellipsoid_bm(bag(0x6e3a26), (tip[0], tip[1] - 0.1, tip[2]), (0.07, 0.022, 0.022), d=(0, 1, 0), up=(1, 0, 0), seg=8)
    for k in range(3):
        a = i * 2 + k * 2.1
        leaf(bag(G_LEAF if k % 2 else 0x5a9e50), (x, WATER, z), (math.cos(a) * 0.18, 1, math.sin(a) * 0.18), 0.55 + 0.1 * k, 0.018, 'lance', arch=0.25, fold=0.3, n=5, th=0.003)
# les feuilles de palmier tombées sur le carrelage (côté palmier)
for i, (x, z, a) in enumerate(((1.35, -0.6, 0.4), (1.47, -0.3, 2.1), (1.3, -0.92, 4.0))):
    d = (math.cos(a), -0.02, math.sin(a))
    leaf(bag(0x8aa858 if i % 2 else 0xa8a85a), (x, 0.012, z), d, 0.24, 0.035, 'lance', arch=-0.05, fold=0.15, n=5, th=0.004)
bag.flush('bassin')
print('pond_plants', export(os.path.join(OUT, 'pond_plants.glb'), **PLANT_EXPORT), 'faces')

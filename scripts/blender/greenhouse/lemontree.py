"""Le citronnier en pot (origine : le pied du pot) : le grand pot de cuivre martelé (pied, ventre, col, lèvre roulée, deux filets de
fer), la terre et deux citrons tombés, un tronc grêle qui se divise en branches, un houppier rond de feuilles ovales autour d'un cœur
sombre, des citrons jaunes avec leur bout pointu et quelques fleurs blanches. Couleurs de sommets."""
import os
from _plants import *
reset()
rnd = random.Random(11)
COPPER = [(0.001, 0), (0.21, 0), (0.245, 0.02), (0.285, 0.12), (0.3, 0.24), (0.285, 0.36), (0.292, 0.41), (0.31, 0.43), (0.305, 0.445), (0.285, 0.44), (0.27, 0.4), (0.268, 0.34)]
lathe('cuivre', COPPER, (0, 0, 0), 0xd8aa4a, seg=36)
for y, r in ((0.1, 0.27), (0.28, 0.295)):
    torus('filet', r, 0.009, (0, y, 0), IRON_D, seg=36, minor=6)
bag = Bag()
ell('terre', (0.27, 0.05, 0.27), (0, 0.36, 0), SOIL, seg=18)
# le tronc et les branches
trunk = [(0, 0.36, 0), (0.02, 0.6, 0.01), (-0.01, 0.85, 0.0), (0.01, 1.08, 0.02)]
tube_bm(bag(0x6e5a44), trunk, 0.04, 0.026, seg=8)
for a, el, L in ((0.3, 0.7, 0.42), (2.4, 0.6, 0.4), (4.3, 0.75, 0.38), (1.4, 1.1, 0.35)):
    b = Vector((0.01, 1.0, 0.02))
    d = Vector((math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)))
    tube_bm(bag(0x6e5a44), [b, b + d * L * 0.5 + UP * 0.03, b + d * L], 0.022, 0.012, seg=6)
# le houppier : un cœur sombre, des feuilles en spirale tournées vers l'extérieur
C = Vector((0, 1.32, 0))
ellipsoid_bm(bag(G_DARK), C, (0.3, 0.36, 0.36), d=(0, 1, 0), up=(1, 0, 0), seg=14)
NL = 230
for i in range(NL):
    t = (i + 0.5) / NL
    ph = i * 2.39996
    ct = 1 - 1.75 * t
    ct = max(-0.75, ct)
    st = math.sqrt(max(0.0, 1 - ct * ct))
    out = Vector((st * math.cos(ph), ct, st * math.sin(ph)))
    p = C + Vector((out.x * 0.42, out.y * 0.36, out.z * 0.42)) * rnd.uniform(0.82, 1.02)
    tg = out.cross(Vector((math.cos(ph * 3.7), 0.4, math.sin(ph * 2.3)))).normalized()
    d = (tg + out * 0.45 + UP * 0.15).normalized()
    col = [G_LEAF, 0x5a9e50, G_DARK, 0x6aae58][i % 4]
    leaf(bag(col), p - d * 0.05, d, rnd.uniform(0.15, 0.19), 0.042, 'ovate', up=out, arch=0.2, fold=0.3, n=5, th=0.004)
# les citrons : un ovale et son bout, un peu dans le feuillage
LEMONS = [(0.3, 1.15, 0.3), (-0.3, 1.33, 0.28), (0.12, 1.58, 0.33), (-0.4, 1.12, -0.1), (0.38, 1.42, -0.2), (0.05, 1.05, 0.4), (-0.15, 1.62, -0.25)]
for (x, y, z) in LEMONS:
    p = Vector((x, y, z))
    out = (p - C).normalized()
    d = (out * 0.5 + Vector((0, -1, 0))).normalized()
    ellipsoid_bm(bag(LEMON), p, (0.078, 0.062, 0.062), d=d, up=(1, 0, 0), seg=10)
    ellipsoid_bm(bag(0xe8c43c), p + d * 0.07, (0.02, 0.016, 0.016), d=d, up=(1, 0, 0), seg=6)
    tube_bm(bag(G_STEM), [p - d * 0.06, p - d * 0.1 + out * 0.01], 0.005, 0.004, seg=4)
# deux citrons tombés sur la terre, quelques fleurs blanches
for (x, z, a) in ((0.12, 0.1, 0.5), (-0.1, -0.08, 2.0)):
    ellipsoid_bm(bag(0xeccb48), (x, 0.42, z), (0.074, 0.058, 0.058), d=(math.cos(a), 0, math.sin(a)), up=(0, 1, 0), seg=10)
for k in range(6):
    ph = k * 1.9 + 0.4
    out = Vector((math.cos(ph) * 0.8, 0.45 - 0.15 * (k % 3), math.sin(ph) * 0.8)).normalized()
    p = C + Vector((out.x * 0.44, out.y * 0.39, out.z * 0.44))
    bloom(bag, p, 0.03, 0xfbf6ea, 0xf2d24a, n=5, up=out, cup=0.4, seed=k)
bag.flush('citronnier')
print('lemontree', export(os.path.join(OUT, 'lemontree.glb'), **PLANT_EXPORT), 'faces')

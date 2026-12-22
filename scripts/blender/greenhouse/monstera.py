"""Le monstera (origine : le pied du pot) : un pot de faïence crème à bandeau vert, la terre, un tuteur de mousse où s'agrippent des
racines aériennes, et sept grandes feuilles fendues sur de longues tiges qui s'arquent vers l'extérieur. Couleurs de sommets."""
import os
from _plants import *
reset()
rnd = random.Random(5)
R, H = 0.22, 0.3
pot(0, 0, 0, R, H, color=0xe9dfc6)
torus('bandeau', R * 0.93, 0.014, (0, H * 0.55, 0), PLAID, seg=32, minor=6)
torus('bandeau2', R * 0.95, 0.008, (0, H * 0.7, 0), BRASS, seg=32, minor=6)
saucer(0, 0, 0, R, color=0xd9cfb6)
bag = Bag()
# le tuteur de mousse : un poteau brun, des touffes, deux racines aériennes qui s'y enroulent
tube_bm(bag(0x6a5042), [(0.02, H * 0.8, -0.03), (0.03, 0.7, -0.04), (0.035, 1.05, -0.05)], 0.032, 0.026, seg=8)
for k in range(7):
    a = k * 2.1
    ellipsoid_bm(bag(0x5e7a48 if k % 2 else 0x7a6a4a), (0.03 + math.cos(a) * 0.028, 0.4 + k * 0.09, -0.045 + math.sin(a) * 0.028), (0.03, 0.02, 0.014), d=(0, 1, 0), up=(math.cos(a), 0, math.sin(a)), seg=6)
for k in range(2):
    pts = [(0.03 + math.cos(k * 3 + j * 1.1) * 0.04, 0.45 + j * 0.08, -0.045 + math.sin(k * 3 + j * 1.1) * 0.04) for j in range(6)]
    tube_bm(bag(0x8a6e4a), pts, 0.007, 0.005, seg=5)
# les feuilles : une tige qui sort de la terre et s'arque, la feuille au bout tournée vers l'extérieur
N = 7
for i in range(N):
    a = (i / N) * math.tau + 0.3
    lean = 0.35 + (i % 3) * 0.14
    h = 0.55 + (i % 4) * 0.11
    out = Vector((math.cos(a), 0, math.sin(a)))
    b = Vector((math.cos(a) * 0.04, H * 0.88, math.sin(a) * 0.04))
    d0 = out * math.sin(lean) + UP * math.cos(lean)
    pts = [curve(b, d0, h, 0.22, j / 6) for j in range(7)]
    tube_bm(bag(G_STEM), pts, 0.011, 0.008, seg=6)
    tip = pts[-1]
    el = 0.35 - (i % 3) * 0.15
    d = (out * math.cos(el) + UP * math.sin(el)).normalized()
    L = 0.46 + (i % 3) * 0.06
    split_leaf(bag, tip, d, L, L * 0.6, [G_MONST, 0x2a6a44, G_MONST], up=UP, arch=0.22, seed=i)
bag.flush('monstera')
print('monstera', export(os.path.join(OUT, 'monstera.glb'), **PLANT_EXPORT), 'faces')

"""La fougère de Boston sur son piédestal (origine : le pied du socle) : le socle de bois tourné (pied évasé, boule, fût, collerette,
plateau creusé), un pot de terre cuite, et une touffe de frondes pennées qui jaillissent et retombent de tous côtés jusque sous le
plateau. Couleurs de sommets."""
import os
from _plants import *
reset()
h = 0.8
P = [(0.001, 0), (0.15, 0), (0.16, 0.015), (0.13, 0.04), (0.06, 0.07), (0.075, 0.1), (0.085, 0.13), (0.06, 0.16), (0.032, 0.2), (0.03, h * 0.5), (0.04, h * 0.7), (0.07, h * 0.8), (0.04, h * 0.86), (0.04, h * 0.9), (0.09, h * 0.93), (0.2, h * 0.975), (0.215, h), (0.205, h + 0.015), (0.19, h + 0.018), (0.001, h + 0.012)]
lathe('pied', P, (0, 0, 0), WOOD_D, seg=28)
torus('bague', 0.072, 0.01, (0, h * 0.8, 0), BRASS, seg=24, minor=6)
torus('bague', 0.088, 0.008, (0, 0.13, 0), BRASS, seg=24, minor=6)
pot(0, h + 0.013, 0, 0.15, 0.2)
bag = Bag()
y0 = h + 0.013 + 0.2 * 0.9
N = 15
for i in range(N):
    a = (i / N) * math.tau + (i % 2) * 0.3
    lean = 0.55 + (i % 3) * 0.28
    L = 0.5 + ((i * 7) % 5) * 0.05
    d0 = (math.sin(lean) * math.cos(a), math.cos(lean), math.sin(lean) * math.sin(a))
    frond(bag, (math.cos(a) * 0.03, y0, math.sin(a) * 0.03), d0, L, [G_FERN, G_LIGHT, G_FERN, 0x6db060], stem=0x4f8a4a, droop=0.85 + 0.1 * (i % 2), pairs=16, pinna=0.13, width=0.32, stem_r=0.005, seed=i, bare=0.08, forward=0.35, hang=0.15)
# un cœur de jeunes crosses enroulées au milieu
for k in range(4):
    a = k * 1.7
    pts = [(math.cos(a) * 0.02 * j, y0 + 0.03 * j, math.sin(a) * 0.02 * j) for j in range(4)]
    tube_bm(bag(G_LIGHT), pts, 0.006, 0.005, seg=5)
    ellipsoid_bm(bag(G_LIGHT), pts[-1], (0.018, 0.018, 0.01), d=(0, 1, 0), up=(math.cos(a), 0, math.sin(a)), seg=6)
bag.flush('fougere')
print('fernstand', export(os.path.join(OUT, 'fernstand.glb'), **PLANT_EXPORT), 'faces')

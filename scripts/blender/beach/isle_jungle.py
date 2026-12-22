"""L'île de jungle : trois collines en boules, une falaise d'où tombe une cascade, une paillote, des palmiers sur la plage. Voir _isle.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _isle import *

reset()
sand([((0, -0.12, 0), (2.0, 0.34, 1.6)), ((1.0, -0.1, 0.7), (0.9, 0.3, 0.8))], seed=2)
cliff([((0.15, 0.3, 0.35), (0.62, 0.95, 0.5)), ((0.45, 0.2, 0.55), (0.45, 0.6, 0.35))], 4, cap=0x63b37c)
puffs([((-0.35, 0.2, -0.25), (0.95, 1.2, 0.75)), ((0.75, 0.05, -0.35), (0.65, 0.68, 0.55)), ((-1.05, 0.0, 0.3), (0.52, 0.5, 0.48))], 3, 24, 0.33)
for k, (x0, w) in enumerate(((0.5, 0.075), (0.62, 0.05), (0.41, 0.045))):
    tube('cascade', [(x0 - 0.04, 1.0, 0.62), (x0 + 0.02, 0.86, 0.86), (x0 + 0.05, 0.45, 0.98), (x0 + 0.05, 0.1, 1.02)], w, [0xd9f1f4, 0xffffff, 0xb6e2ea][k], seg=7, steps=4)
for a, r in ((0.0, 0.15), (1.6, 0.12), (3.0, 0.13), (4.3, 0.1)):
    ell('ecume', (r, 0.07, r), (0.55 + math.cos(a) * 0.16, 0.2, 1.08 + math.sin(a) * 0.1), 0xffffff, seg=10)
ell('mare', (0.4, 0.03, 0.3), (0.58, 0.205, 1.18), 0x7fd8d0, seg=20)
hut(1.35, 0.17, 0.55, 0.5, 0.8)
for i, (x, z, h) in enumerate(((-0.55, 1.12, 0.75), (-0.2, 1.22, 0.55), (1.5, 0.05, 0.7), (-1.5, 0.55, 0.7), (1.15, 1.1, 0.6))):
    ipalm(x, 0.14, z, h, 0.8 + i * 1.3, i)
cull(-0.12, -0.55)
vc('isle_jungle', ao=0.42, ao_dist=0.35, edge=0.12, vary=0.05, decimate=0.65)

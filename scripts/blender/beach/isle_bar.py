"""La barre de sable : basse et longue, quatre palmiers, un hamac entre deux troncs, un petit parasol et sa serviette. Voir _isle.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _isle import *

reset()
sand([((0, -0.13, 0), (2.1, 0.34, 0.95)), ((1.1, -0.12, 0.2), (0.9, 0.3, 0.75)), ((-0.9, -0.08, -0.1), (0.8, 0.32, 0.65))], seed=7)
puffs([((-1.0, 0.1, -0.2), (0.4, 0.28, 0.32)), ((0.35, 0.1, -0.4), (0.3, 0.2, 0.24))], 5, 10, 0.18)
for i, (x, z, h, a) in enumerate(((-0.85, 0.05, 1.25, 2.9), (0.05, 0.12, 1.1, 0.3), (0.4, -0.3, 1.35, 5.6), (-1.35, 0.1, 0.9, 3.6))):
    ipalm(x, 0.17, z, h, a, i + 20, 1.35)
tube('hamac', [(-0.9, 0.62, 0.08), (-0.65, 0.42, 0.12), (-0.4, 0.36, 0.14), (-0.15, 0.44, 0.13), (0.08, 0.62, 0.12)], 0.075, 0xf08a76, seg=8, steps=3)
st = mark()
bar('mat', (0, 0, 0), (0.06, 0.55, 0), 0.02, 0xfdf6ea, seg=6)
for k in range(8):
    a0, a1 = math.tau * k / 8, math.tau * (k + 1) / 8
    raw('toile', [(0.06, 0.6, 0), (0.06 + math.cos(a0) * 0.34, 0.44, math.sin(a0) * 0.34), (0.06 + math.cos(a1) * 0.34, 0.44, math.sin(a1) * 0.34), (0.06, 0.55, 0)], [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)], [[0xf08a76, 0xfdf6ea][k % 2]] * 4)
rbox('serviette', (0.24, 0.02, 0.44), (0.4, 0.02, 0.1), 0x3fb8b0, r=0.008, seg=1)
xf(st, (1.0, 0.15, 0.3), (0, 0.5, 0))
cull(-0.12, -0.55)
vc('isle_bar', ao=0.42, ao_dist=0.35, edge=0.12, vary=0.05, decimate=0.75)

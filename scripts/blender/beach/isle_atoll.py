"""L'atoll : un anneau de sable autour d'un lagon turquoise, une paillote sur pilotis et sa passerelle, des palmiers, une barque. Voir _isle.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _isle import *

reset()
bl = []
for k in range(15):
    a = math.tau * k / 16.5 + 0.9
    r = 1.45 + 0.08 * math.sin(k * 1.7)
    w = 0.42 + 0.14 * math.sin(k * 2.1) ** 2
    bl.append(((math.cos(a) * r, -0.09, math.sin(a) * r * 0.86), (w, 0.27 + 0.05 * (k % 3), w * 0.9)))
sand(bl, seed=6, h=0.11)
ell('lagon', (1.42, 0.03, 1.22), (0, 0.035, 0), 0x86dccb, seg=36)
ell('lagon2', (0.9, 0.012, 0.72), (0.1, 0.062, 0.05), 0x5fc9c0, seg=30)
hut(0.1, 0.42, 0.1, 0.45, 0.95, stilts=0.42)
for k in range(5):
    rbox('passerelle', (0.17, 0.035, 0.22), (-0.38 - k * 0.19, 0.3, -0.02 - k * 0.1), 0xc4a27a, r=0.012, rot=(0, 0.48, 0), seg=1)
puffs([((-1.35, 0.0, -0.6), (0.42, 0.4, 0.4)), ((0.55, 0.0, -1.2), (0.38, 0.32, 0.3))], 4, 12, 0.22)
for i, (x, z, h) in enumerate(((1.35, 0.55, 0.85), (1.5, 0.2, 0.62), (-1.0, 0.98, 0.75), (-1.45, -0.3, 0.9), (0.6, -1.2, 0.8), (0.95, 0.9, 0.6))):
    ipalm(x, 0.16, z, h, i * 1.1 + 0.3, i + 5)
cull(-0.12, -0.55)
vc('isle_atoll', ao=0.42, ao_dist=0.35, edge=0.12, vary=0.05, decimate=0.7)

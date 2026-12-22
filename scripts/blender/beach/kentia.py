"""Un kentia dans son panier tressé : des stipes annelés, neuf palmes arquées aux folioles épaisses qui retombent, une jeune palme encore fermée.
Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _plants import *

reset()
basket(1.0, 1, (0xf08a76,))
G0, G1, G2, RIB = 0x2f8a5e, 0x5cb87c, 0x92d29a, 0x7da85a
R = rnd(12)
for i in range(4):
    a = i * 1.7 + 0.4
    x, z = math.cos(a) * 0.05, math.sin(a) * 0.05
    tube('stipe', [(x, 0.38, z), (x * 1.2, 0.56, z * 1.2), (x * 1.7, 0.74, z * 1.7)], 0.026, 0x8fae66, seg=8, r_end=0.018, steps=3)
    for k in range(3):
        torus('anneau', 0.026 - k * 0.002, 0.005, (x * (1.05 + k * 0.12), 0.45 + k * 0.08, z * (1.05 + k * 0.12)), 0x6e8a4c, seg=12, minor=5)
for i in range(9):
    yaw = i / 9 * math.tau + (R.random() - 0.5) * 0.35
    hi = i % 3 == 0
    L = (1.0 if hi else 0.88) * (0.95 + 0.12 * R.random())
    b = (math.cos(yaw) * 0.05, 0.66 + 0.06 * (i % 3), math.sin(yaw) * 0.05)
    frond('palme%d' % i, b, yaw, 1.32 if hi else 0.98 - 0.16 * (i % 2), L, mix(G0, G1, 0.25 * (i % 3)), mix(G1, G2, 0.3 + 0.35 * (i % 2)), RIB, n=10, W=0.042, leaf=0.36, arch=1.25 if hi else 1.15, thick=0.007, start=0.2, droop=0.32, vee=0.4, rib_r=0.012, seed=i)
bar('jeune', (0.0, 0.6, 0.0), (0.03, 1.36, 0.02), 0.016, 0xa8d68a, seg=8, r_end=0.004)
vc('kentia', ao=0.3, ao_dist=0.14, edge=0.1, decimate=0.8)

"""Un palmier de la plage, haut de 4,3 et penché vers +x de 1,0 : tronc en bagues empilées, pied évasé, manchon de fibres, quatre noix de coco, dix
palmes arquées aux folioles épaisses et deux palmes sèches qui pendent. TSX en pose quatre copies tournées et mises à l'échelle ; il calcule la
part du vent d'après la distance au coeur de la couronne (0,98 ; 4,3 ; 0). Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

H, LEAN = 4.3, 0.98
reset()
R = rnd(5)
cen = lambda t: Vector((LEAN * t ** 1.8, H * t, 0.05 * math.sin(t * 5)))
rad = lambda t: 0.135 * (1 - t) + 0.088 * t + 0.11 * math.exp(-t * 15)
N = 21
rows, meta = [], []
for i in range(N):
    t0, t1 = i / N, (i + 1) / N
    for q, k in ((0.0, 0.93), (0.55, 1.06), (0.9, 1.13), (1.0, 0.98)):
        t = t0 + (t1 - t0) * q
        c = cen(t)
        tg = (cen(min(1, t + 0.01)) - cen(max(0, t - 0.01))).normalized()
        nx = tg.cross(Vector((0, 0, 1))).normalized()
        nz = nx.cross(tg)
        rr = rad(t) * k
        rows.append([tuple(c + nx * math.cos(a) * rr * (1 + 0.03 * math.sin(a * 3 + i * 2)) + nz * math.sin(a) * rr) for a in (math.tau * j / 14 for j in range(14))])
        meta.append((i, q))
def paint(i, j):
    k, q = meta[i]
    base = [0xb48d63, 0xc29b6f, 0xa9835b][k % 3]
    return mix(base, 0xdcbd8e, 0.55) if q in (0.55, 0.9) else mix(base, 0x6f5238, 0.24)
grid('tronc', rows, 0xb48d63, paint=paint)
top = cen(1)
T = (top.x, top.y, top.z)
lathe('manchon', [(0.001, -0.3), (0.092, -0.28), (0.13, -0.16), (0.142, -0.04), (0.12, 0.07), (0.06, 0.14), (0.001, 0.16)], T, 0x9c7a4e, seg=16)
for k in range(7):
    a = k * 0.9
    ell('fibre', (0.04, 0.12, 0.03), (T[0] + math.cos(a) * 0.115, T[1] - 0.1, T[2] + math.sin(a) * 0.115), [0xb99460, 0x86a45a][k % 2], rot=(0, -a, 0), seg=10)
for k, a in enumerate((0.4, 1.7, 3.0, 4.6)):
    c = (T[0] + math.cos(a) * 0.19, T[1] - 0.2 - 0.05 * (k % 2), T[2] + math.sin(a) * 0.19)
    ell('coco', (0.115, 0.125, 0.115), c, [0x8a6343, 0x9dbd62, 0x7a5639, 0x8a6343][k], seg=14)
    ell('oeil', (0.024, 0.02, 0.024), (c[0] + math.cos(a) * 0.075, c[1] + 0.085, c[2] + math.sin(a) * 0.075), 0xe3c79a, seg=8)
G0, G1, G2 = 0x2f8f5f, 0x5cba7a, 0x9ad68f
for i in range(10):
    yaw = i / 10 * math.tau + (R.random() - 0.5) * 0.3
    hi = i % 3 == 0
    L = 1.85 * (0.92 + 0.16 * R.random())
    b = (T[0] + math.cos(yaw) * 0.06, T[1] + 0.08 + 0.04 * hi, T[2] + math.sin(yaw) * 0.06)
    frond('palme', b, yaw, 1.15 if hi else 0.52 + 0.18 * (i % 2), L, mix(G0, G1, 0.3 * (i % 3)), mix(G1, G2, 0.25 + 0.4 * (i % 2)), 0x9cc06a, n=12, W=0.052, leaf=0.3, arch=1.2 if hi else 1.0, thick=0.014, start=0.13, droop=0.4, vee=0.55, rib_r=0.026, seed=i + 30)
for i, yaw in enumerate((2.0, 4.4)):
    frond('seche', (T[0] + math.cos(yaw) * 0.1, T[1] - 0.05, T[2] + math.sin(yaw) * 0.1), yaw, -0.55, 1.15, 0xb98f52, 0xe0bd78, 0xa9824c, n=8, W=0.05, leaf=0.26, arch=0.6, thick=0.012, start=0.2, droop=0.3, vee=0.7, rib_r=0.02, seed=50 + i)
thin(0.68, ('tronc',))
vc('palm', ao=0.35, ao_dist=0.25, edge=0.12, vary=0.05)

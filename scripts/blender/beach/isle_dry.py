"""L'île sèche : des dunes dorées, des agaves, des rochers ronds, un arbre à parasol et un vieux bateau échoué. Voir _isle.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _isle import *
from _isle import _noise

reset()
st = mark()
for p, r in (((0, -0.1, 0), (2.0, 0.36, 1.55)), ((-0.4, 0.05, -0.1), (1.25, 0.95, 0.95)), ((0.8, 0.0, 0.2), (0.85, 0.55, 0.7))):
    ell('dune', r, p, 0xe6c274, seg=26)
o = fuse(st, 0.14, 4)
jitter(o, 0.05, 1.4, 3)
A_, B1, C1 = rgb(0xe8c67e), rgb(0xb5ad62), rgb(SAND_L)
def dune(p, n, k):
    w = _noise.noise(Vector((p[0] * 1.6, p[1], p[2] * 1.6)))
    c = lerp3(lerp3(rgb(0xd9b068), A_, 0.5 + 0.5 * math.sin((p[1] * 1.0 + 0.2 * w) * 16)), B1, 0.6 * max(0, w * 1.6 + 0.2) * (p[1] > 0.4))
    return lerp3(rgb(SAND_W), lerp3(C1, c, (p[1] - 0.2) / 0.2), (p[1] - 0.03) / 0.07)
paint_by(o, dune)
cliff([((-1.0, 0.12, 0.75), (0.32, 0.3, 0.28)), ((-0.7, 0.06, 0.95), (0.2, 0.18, 0.2))], 4, h=0.06)
R = rnd(4)
for (x, y, z, s) in ((0.2, 0.62, 0.62, 1), (0.95, 0.5, 0.45, 0.8), (-0.75, 0.75, 0.45, 0.9), (1.3, 0.28, 0.6, 0.7), (-0.1, 0.88, 0.3, 0.7)):
    for k in range(9):
        a = math.tau * k / 9 + x
        e = 0.35 if k % 2 else 0.8
        bar('agave', (x, y - 0.03, z), (x + math.cos(a) * 0.2 * s * math.cos(e), y + 0.24 * s * math.sin(e) + 0.02, z + math.sin(a) * 0.2 * s * math.cos(e)), 0.038 * s, [0x86b08a, 0xa9cca0][k % 2], seg=6, r_end=0.008)
tube('tronc', [(-0.45, 0.85, -0.1), (-0.4, 1.12, -0.08), (-0.5, 1.35, -0.05)], 0.06, 0xa07a54, seg=8, r_end=0.04, steps=3)
for (x, y, z, r) in ((-0.5, 1.5, -0.05, 0.42), (-0.85, 1.42, 0.05, 0.26), (-0.18, 1.42, -0.1, 0.28), (-0.5, 1.62, -0.1, 0.28)):
    ell('parasol', (r, r * 0.42, r * 0.85), (x, y, z), [0x7fae64, 0x99c274][int(r * 100) % 2], seg=14)
st = mark()
ell('barque', (0.34, 0.12, 0.14), (0, 0.08, 0), 0xf08a76, seg=14)
ell('dedans', (0.29, 0.04, 0.1), (0, 0.185, 0), 0xecd3a6, seg=14)
xf(st, (0.95, 0.12, 1.12), (0.25, 0.5, 0))
ipalm(1.55, 0.12, -0.25, 0.7, 0.4, 2)
cull(-0.12, -0.55)
vc('isle_dry', ao=0.42, ao_dist=0.35, edge=0.12, vary=0.05, decimate=0.8)

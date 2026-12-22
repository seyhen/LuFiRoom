"""Un tronc de bois flotté échoué, blanchi par le sel : une souche à racines d'un côté, deux branches cassées, un trou de pic, une étoile, deux
coquillages et un flotteur de filet pris dans une racine. Long de 2 m le long de x, posé à y = 0. Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

A, B_, C_ = 0xdccbb0, 0xbfa88a, 0x9c856c
reset()
st = mark()
tube('tronc', [(-0.95, 0.13, 0.02), (-0.4, 0.13, -0.06), (0.2, 0.12, 0.05), (0.75, 0.13, -0.04), (1.05, 0.2, -0.1)], 0.135, A, seg=12, r_end=0.06, steps=5)
for p, r, e in (([(-0.85, 0.15, 0.0), (-1.05, 0.36, 0.05), (-1.12, 0.52, 0.0)], 0.07, 0.03), ([(-0.88, 0.12, 0.05), (-1.12, 0.14, 0.24), (-1.22, 0.07, 0.38)], 0.065, 0.028), ([(-0.86, 0.12, -0.05), (-1.12, 0.12, -0.2), (-1.28, 0.2, -0.26)], 0.06, 0.028), ([(0.1, 0.18, 0.04), (0.2, 0.38, 0.1), (0.32, 0.46, 0.18)], 0.058, 0.03), ([(0.55, 0.13, -0.02), (0.72, 0.12, 0.18), (0.82, 0.06, 0.32)], 0.05, 0.024)):
    tube('branche', p, r, A, seg=9, r_end=e, steps=4)
o = fuse(st, 0.036, 3)
jitter(o, 0.014, 7, 2)
def f(p, n, c):
    g = 0.5 + 0.5 * math.sin((p[1] * 1.4 + p[2] + 0.12 * _nz(p)) * 70)
    k = lerp3(rgb(A), rgb(B_), 0.55 * g)
    return lerp3(k, rgb(C_), max(0, -n[1]) * 0.8)
from _kit import _noise
_nz = lambda p: _noise.noise(Vector((p[0] * 3, p[1] * 3, p[2] * 3)))
paint_by(o, f)
torus('noeud', 0.05, 0.014, (-0.25, 0.2, 0.09), B_, rot=(1.0, 0, 0), seg=16, minor=6)
ell('trou', (0.042, 0.02, 0.042), (-0.25, 0.198, 0.088), 0x6f5a48, rot=(1.0, 0, 0), seg=12)
star((-0.55, 0.265, 0.02), 0.11, 0xf08a76, rot=(0.15, 0.4, 0.05))
scallop((0.35, 0.0, 0.3), 0.075, rot=(0, 0.4, 0.05))
whelk((-0.35, 0.0, 0.36), 0.06, rot=(0, -0.5, 0))
ell('flotteur', (0.1, 0.1, 0.1), (-1.05, 0.07, 0.45), 0x3fb8b0, seg=18)
for r in ((0, 0, 0), (PI2, 0, 0), (0, 0, PI2)):
    torus('resille', 0.102, 0.009, (-1.05, 0.07, 0.45), 0xe6d5b0, rot=r, seg=20, minor=5)
vc('driftwood', ao=0.4, ao_dist=0.2, edge=0.2, decimate=0.6)

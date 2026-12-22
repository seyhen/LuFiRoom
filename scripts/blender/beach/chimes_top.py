"""Le haut du carillon (repère de l'objet interactif) : une branche de bois flotté cerclée de corde, sa suspente en triangle, deux glands,
trois coquilles et une étoile. Les tubes, qui se balancent, sont dans chime_a.glb et chime_b.glb."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

ROPE, ROPE_D, DRIFT, CORAL = 0xe6d5b0, 0xc4a878, 0xd2bfa4, 0xf08a76
reset()
o = tube('branche', [(-0.27, 0.0, 0), (-0.1, 0.012, 0.004), (0.1, -0.006, 0), (0.27, 0.01, 0.003)], 0.032, DRIFT, seg=12, r_end=0.027, steps=5)
jitter(o, 0.007, 16)
for x in (-0.18, -0.09, 0, 0.09, 0.18):
    for d in (-0.008, 0.008):
        torus('tour', 0.0335, 0.008, (x + d, 0.003, 0), ROPE, rot=(0, 0, PI2), seg=16, minor=6)
for s in (-1, 1):
    rope('suspente', [(s * 0.225, 0.03, 0), (s * 0.11, 0.1, 0), (0, 0.17, 0)], 0.009, ROPE, ROPE_D, pitch=0.03)
    torus('tour', 0.034, 0.01, (s * 0.225, 0.004, 0), ROPE_D, rot=(0, 0, PI2), seg=16, minor=6)
    tassel('gland', (s * 0.262, -0.02, 0.01), 0.16, 0.026, CORAL, 0xf6d071)
torus('anneau', 0.022, 0.007, (0, 0.18, 0), 0xe6b95a, rot=(PI2, 0, 0), seg=18, minor=7)
star((0, 0.0, 0.042), 0.05, 0xf6d071, 0xfff4e6, rot=(PI2, 0.2, 0), nseg=40, nr=5)
for x in (-0.13, 0.13):
    scallop((x, 0.004, 0.034), 0.034, 0xfde7da, 0xf7a993, rot=(PI2, 0, 0), ribs=5)
vc('chimes_top', ao=0.35, ao_dist=0.08, decimate=0.7)

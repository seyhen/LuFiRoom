"""Le tapis de bain d'éponge (côtes roses et crème, franges aux deux bouts) et ses deux chaussons moelleux, un peu décalés."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
rbox('tapis', (1.12, 0.024, 0.58), (0, 0.012, 0), 0xf4ead8, r=0.011, seg=4, kind='knit')
for i in range(7):
    cyl('cote', 0.024, 1.02, (0, 0.03, -0.21 + i * 0.07), 0xf4ead8 if i % 2 else 0xeeb0bd, rot=(0, 0, math.pi / 2), seg=12, kind='knit')
for x in (-0.58, 0.58):
    for i in range(8):
        cyl('frange', 0.0075, 0.06, (x, 0.012, -0.245 + i * 0.07), 0xfbf4ea, rot=(0, 0, math.pi / 2), seg=6)
for z in (-0.16, 0.16):
    ry = -0.3 + z
    c, s = math.cos(ry), math.sin(ry)
    cx, cz = 0.15, z
    def P(dx, dy, dz):
        return (cx + dx * c + dz * s, dy, cz - dx * s + dz * c)
    ell('semelle', (0.17, 0.026, 0.07), P(0, 0.05, 0), 0xe496a6, rot=(0, ry, 0), seg=16)
    ell('avant', (0.12, 0.058, 0.072), P(0.05, 0.085, 0), 0xf2bcc6, rot=(0, ry, 0), seg=16, kind='knit')
    ell('talon', (0.075, 0.048, 0.068), P(-0.1, 0.077, 0), 0xf2bcc6, rot=(0, ry, 0), seg=16, kind='knit')
    ell('bord', (0.08, 0.035, 0.05), P(-0.045, 0.13, 0), 0xfffaf4, rot=(0, ry, 0), seg=14, kind='knit')
    ell('pompon', (0.042, 0.038, 0.042), P(0.085, 0.143, 0), 0xfffaf4, seg=12, kind='knit')
n = export(os.path.join(OUT, 'bathmat.glb'), bake=BAKE, bake_ao=0.25, normal=0.5, pattern=0.5)
print('bathmat', n, 'faces')

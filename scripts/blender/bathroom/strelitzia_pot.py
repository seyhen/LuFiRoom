"""Le grand pot blanc du strelitzia : panse galbée, lèvre roulée, terre en monticule, une soucoupe basse en dessous. Les tiges et les feuilles restent dans le TSX. Pied au centre."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
reset()
h, r = 0.46, 0.28
prof = [(0.001, 0), (0.5, 0), (0.56, 0.02), (0.8, 0.14), (0.97, 0.38), (1.0, 0.6), (0.92, 0.82), (0.84, 0.93), (0.86, 0.96), (0.93, 1.0), (0.9, 1.02), (0.8, 1.0), (0.78, 0.94), (0.8, 0.88)]
lathe_p('pot', [(a * r, 0.012 + b * h) for a, b in prof], (0, 0, 0), 0xfdf8f2, seg=32)
lathe_p('soucoupe', [(0.001, 0), (0.17, 0), (0.22, 0.012), (0.255, 0.02), (0.22, 0.026), (0.001, 0.026)], (0, 0, 0), 0xe5d8c8, seg=28)
ell('terre', (r * 0.78, h * 0.12, r * 0.78), (0, 0.012 + h * 0.89, 0), 0x4e3a2c, seg=18)
for i in range(5):
    a = i * 1.3
    ell('caillou', (0.03, 0.02, 0.03), (math.cos(a) * 0.14, 0.012 + h * 0.89 + 0.03, math.sin(a) * 0.14), 0xd9c9bd, seg=8)
n = export(os.path.join(OUT, 'strelitzia_pot.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.3)
print('strelitzia_pot', n, 'faces')

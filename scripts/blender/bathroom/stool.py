"""Le tabouret rond de rotin sur trois pieds tournés, avec son anneau d'entretoise, son dessus de bois et le pli de serviette rose où repose le kalimba.
Pied au centre ; le kalimba reste dans le TSX."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
lathe_p('assise', [(0.001, 0.43), (0.21, 0.43), (0.24, 0.44), (0.255, 0.458), (0.25, 0.48), (0.22, 0.486), (0.001, 0.482)], (0, 0, 0), 0xdcb98c, seg=32, kind='wood')
lathe_p('rotin', [(0.19, 0.36), (0.236, 0.375), (0.246, 0.4), (0.24, 0.426), (0.19, 0.432)], (0, 0, 0), 0xe6c98f, seg=32, kind='knit')
for i in range(3):
    a = i / 3 * math.tau + 0.5
    x, z = math.cos(a) * 0.19, math.sin(a) * 0.19
    tx, tz = math.cos(a) * 0.09, math.sin(a) * 0.09
    p = [(0.001, 0), (0.017, 0), (0.024, 0.025), (0.018, 0.11), (0.016, 0.22), (0.021, 0.33), (0.031, 0.4), (0.036, 0.435), (0.001, 0.44)]
    # pied tourné, évasé vers l'extérieur de 0,09 rad
    lathe_p('pied', p, (x + math.cos(a) * 0.0, 0, z), 0xc29866, seg=12, kind='wood', rot=(-math.sin(a) * 0.09, 0, math.cos(a) * 0.09))
torus('entretoise', 0.172, 0.012, (0, 0.2, 0), 0xc29866, rot=(0, 0, 0), seg=28, minor=6, kind='wood')
# le pli de serviette (trois plis d'éponge rose) sur l'assise
for i in range(3):
    rbox('pli', (0.44 - i * 0.02, 0.013, 0.3), (0, 0.4905 + i * 0.012, 0), 0xeeb0bc if i != 1 else 0xfbe6e6, r=0.006, seg=3, kind='fabric', rot=(0, 0.2, 0))
n = export(os.path.join(OUT, 'stool.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.3)
print('stool', n, 'faces')

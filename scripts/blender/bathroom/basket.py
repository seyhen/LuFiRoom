"""Le panier d'osier de serviettes roulées, posé au sol (fût évasé, jonc de bois, deux anses de corde) avec ses trois serviettes roulées pêche, rose et crème."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
lathe_p('fut', [(0.001, 0), (0.2, 0), (0.222, 0.012), (0.238, 0.12), (0.262, 0.3), (0.272, 0.342), (0.255, 0.342), (0.001, 0.3)], (0, 0, 0), 0xd6b27a, seg=32, kind='knit')
lathe_p('jonc', [(0.255, 0.318), (0.283, 0.322), (0.291, 0.342), (0.283, 0.366), (0.262, 0.368)], (0, 0, 0), 0x8f6644, seg=32, kind='wood')
for sg in (-1, 1):
    torus('anse', 0.04, 0.009, (sg * 0.268, 0.27, 0), 0xe9a9b4, rot=(0, 0, math.pi / 2), seg=16, minor=6)
for (x, y, ry, r, ln, c, c2) in ((-0.1, 0.37, 0.4, 0.065, 0.3, 0xf2b99a, 0xfdf1e2), (0.1, 0.37, -0.5, 0.065, 0.3, 0xeeb0bc, 0xfbe6e6), (0.0, 0.485, 0.1, 0.06, 0.28, 0xf4ead8, 0xe6a9b6)):
    place(cyl('serv', r, ln, (0, 0, 0), c, seg=18, bevel=0.015, kind='fabric'), (x, y, 0), eul(0, ry, 0) @ eul(math.pi / 2))
    for s in (-1, 1):
        ox, oz = math.sin(ry) * s * (ln / 2 + 0.003), math.cos(ry) * s * (ln / 2 + 0.003)
        place(cyl('spi', r * 0.7, 0.012, (0, 0, 0), c2, seg=14), (x + ox, y, oz), eul(0, ry, 0) @ eul(math.pi / 2))
n = export(os.path.join(OUT, 'basket.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.4)
print('basket', n, 'faces')

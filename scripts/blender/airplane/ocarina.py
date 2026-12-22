"""L'ocarina en oiseau de céramique ivoire (repère de l'oiseau dans Ocarina.tsx, avant son échelle de 1,4 : le ventre posé à l'origine,
le bec-embouchure vers +x) : le corps en œuf, la tête ronde, le bec, la queue relevée, les ailes d'émail bleu et leurs plumes, les yeux,
les trous de jeu et ceux des pouces, le cordon rouge noué à la queue et son gros gland. Il se soulève à chaque note : modèle à part."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

IVORY, IVORY_D, BLUE, BLUE_D, CREAM, HOLE, CORD, CORD_D = 0xf0dcb4, 0xe0c898, 0x4f7fc8, 0x3f68b0, 0xf6ead2, 0x3a2418, 0xe8604a, 0xc84a38
reset()
ell('corps', (0.15, 0.09, 0.1), (0, 0.09, 0), IVORY, seg=32)
ell('ventre', (0.12, 0.05, 0.085), (0.0, 0.055, 0), CREAM, seg=24)
ell('tete', (0.068, 0.066, 0.066), (0.13, 0.155, 0), IVORY, seg=26)
ell('bec', (0.05, 0.02, 0.026), (0.2, 0.145, 0), CREAM, rot=(0, 0, -0.15), seg=18)
cyl('embouchure', 0.008, 0.01, (0.248, 0.138, 0), HOLE, rot=(0, 0, math.pi / 2), seg=10)
tube('queue', [(-0.11, 0.1, 0), (-0.16, 0.14, 0), (-0.2, 0.2, 0)], 0.05, IVORY, seg=16, r_end=0.02, steps=6)
ell('queue_b', (0.03, 0.022, 0.03), (-0.205, 0.205, 0), BLUE, seg=14)
for z in (-1, 1):
    ell('aile', (0.1, 0.05, 0.024), (-0.02, 0.105, z * 0.082), BLUE, rot=(0, 0, 0.25), seg=22)
    for i in range(3):
        ell('plume', (0.03, 0.012, 0.01), (-0.08 - i * 0.025, 0.09 + i * 0.012, z * 0.1), BLUE_D, rot=(0, 0, 0.5), seg=10)
    ell('oeil', (0.012, 0.012, 0.008), (0.157, 0.172, z * 0.052), HOLE, seg=10)
    ell('joue', (0.016, 0.01, 0.006), (0.15, 0.145, z * 0.058), 0xf0a890, seg=10)
for x, z in ((-0.06, -0.035), (0, -0.04), (0.06, -0.035), (-0.06, 0.035), (0, 0.04), (0.06, 0.035)):
    y = 0.09 + 0.09 * math.sqrt(max(0, 1 - (x / 0.15) ** 2 - (z / 0.1) ** 2))
    cyl('trou', 0.012, 0.012, (x, y - 0.001, z), HOLE, seg=12)
    torus('trou_b', 0.0135, 0.003, (x, y + 0.003, z), IVORY_D, seg=12, minor=4)
# le cordon noué à la queue, qui retombe, et son gland
torus('noeud', 0.03, 0.007, (-0.17, 0.12, 0), CORD, rot=(0, math.pi / 2, 0), seg=16, minor=6)
tube('cordon', [(-0.17, 0.09, 0.02), (-0.21, 0.05, 0.035), (-0.24, 0.03, 0.05)], 0.006, CORD, seg=6, kind='knit')
ell('gland_t', (0.016, 0.014, 0.016), (-0.245, 0.024, 0.052), CORD_D, seg=12)
lathe('gland', [(0.0001, 0.0), (0.024, 0.0), (0.026, 0.02), (0.016, 0.045), (0.0001, 0.05)], (-0.245, -0.03, 0.052), CORD, seg=16, kind='knit')
save('ocarina', bake=256, normal=0.3, pattern=0.2)

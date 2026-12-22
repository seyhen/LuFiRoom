"""Un sapin chargé de neige, 2 m (le TSX le met à l'échelle) : un tronc à pied évasé et ses racines, cinq étages de branches arrondies
(un cœur conique et une couronne de rameaux qui retombent, en deux verts alternés), chaque étage coiffé d'une neige qui déborde et coule
par endroits, la boule de neige au sommet, deux pommes de pin tombées et la congère au pied. Rien de pointu. Pied au sol."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
PINE, PINE_D, BARK, CONE_C, SNOW_S = 0x3f6e56, 0x2f5a48, 0x5a3e2e, 0x7a5236, 0xd2e0ee
reset()
# la congère au pied, le tronc, ses racines
ell('congere', (0.42, 0.06, 0.4), (0, 0.01, 0), SNOW_S, seg=24)
lathe('tronc', [(0.0001, 0.0), (0.12, 0.0), (0.09, 0.05), (0.075, 0.15), (0.068, 0.34), (0.0001, 0.34)], (0, 0, 0), BARK, seg=16, bevel=0.0, kind='wood_v')
for k in range(4):
    a = k * math.tau / 4 + 0.4
    ell('racine', (0.08, 0.035, 0.035), (math.cos(a) * 0.1, 0.03, math.sin(a) * 0.1), BARK, rot=(0, -a, 0), seg=10, kind='wood_v')
# les étages : [rayon, hauteur du bas, épaisseur]
TIERS = [(0.56, 0.28, 0.4), (0.47, 0.6, 0.36), (0.38, 0.9, 0.32), (0.29, 1.17, 0.28), (0.19, 1.41, 0.24)]
for i, (w, y, hh) in enumerate(TIERS):
    col = PINE_D if i % 2 == 0 else PINE
    lathe('etage', [(0.0001, y), (w * 0.9, y + 0.03), (w * 0.82, y + hh * 0.35), (w * 0.4, y + hh), (0.0001, y + hh * 1.02)], (0, 0, 0), col, seg=24, bevel=0.0)
    # la couronne de rameaux qui retombent : longs et plats, couchés vers le bas (des branches, pas des boules)
    n = 9 if w > 0.3 else 7
    for k in range(n):
        a = k / n * math.tau + i * 0.6
        ell('rameau', (w * 0.36, hh * 0.13, w * 0.17), (math.cos(a) * w * 0.74, y + 0.05, math.sin(a) * w * 0.74), mix(col, 0x4f8a6a, 0.25 * (k % 2)), rot=(0, -a, -0.35), seg=14)
        if k % 2 == 0:
            ell('neige_r', (w * 0.2, hh * 0.07, w * 0.12), (math.cos(a) * w * 0.7, y + 0.05 + hh * 0.12, math.sin(a) * w * 0.7), SNOW, rot=(0, -a, -0.3), seg=12)
    # la neige qui coiffe l'étage : une couche posée sur le haut du cône, qui descend jusqu'à mi-hauteur, bord épais et arrondi
    lathe('neige', [(0.0001, y + hh * 1.07), (w * 0.3, y + hh * 1.04), (w * 0.62, y + hh * 0.72), (w * 0.78, y + hh * 0.46), (w * 0.8, y + hh * 0.4), (w * 0.72, y + hh * 0.38), (0.0001, y + hh * 0.5)], (0, 0, 0), SNOW, seg=24)
ell('sommet', (0.12, 0.14, 0.12), (0, 1.66, 0), SNOW, seg=18)
# deux pommes de pin tombées sur la congère
for (x, z, r) in ((0.3, 0.22, 0.4), (-0.2, 0.3, 1.6)):
    ell('pomme', (0.035, 0.022, 0.022), (x, 0.06, z), CONE_C, rot=(0, r, 0), seg=10, kind='wood')
n = export(os.path.join(OUT, 'fir.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.3)
print('fir', n)

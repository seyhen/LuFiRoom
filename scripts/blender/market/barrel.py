"""Le tonneau-table de l'izakaya de rue : douelles bombées, plateau de bois clair, quatre cerclages de fer, assiette de brochettes. Pied au sol, 0,73 de haut,
rayon 0,35. Les deux verres de bière (transparents) restent en TSX, posés sur le plateau à y = 0,74."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD, WOOD_P, WOOD_D, IRON, BOWL, SCAL, CHICK = 0x8a5636, 0xd8a878, 0x4e3128, 0x2c2838, 0xf6f0e4, 0x6fcf6a, 0xe0a860
reset()
barrel_r = lambda y: 0.3 + 0.05 * math.sin(math.pi * y / 0.69)
prof = [(0.0001, 0.0)] + [(barrel_r(i / 12 * 0.69) - (0.012 if i in (0, 12) else 0), i / 12 * 0.69) for i in range(13)] + [(0.0001, 0.69)]
lathe('tonneau', prof, (0, 0, 0), WOOD, seg=36, bevel=0.006, kind='wood_v')
cyl('plateau', 0.345, 0.04, (0, 0.71, 0), WOOD_P, seg=36, bevel=0.012, kind='wood')
for y in (0.06, 0.2, 0.49, 0.63):
    band('cerclage', barrel_r(y) + 0.004, 0.014, y, IRON, seg=36, minor=7)
# deux planches qui dépassent du plateau, la bonde, les rainures du plateau
for k in (-0.1, 0.1):
    rbox('rainure', (0.66, 0.004, 0.006), (0, 0.732, k), WOOD_D, r=0.002, seg=1)
cyl('bonde', 0.035, 0.02, (0.0, 0.5, barrel_r(0.5) - 0.006), WOOD_D, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.005)
# l'assiette de brochettes
cyl('assiette', 0.1, 0.012, (0.05, 0.746, 0.2), BOWL, seg=24, bevel=0.003, r_top=0.11)
for i in range(3):
    link('brochette', (-0.03, 0.765 + i * 0.006, 0.2 + (i - 1) * 0.025), (0.13, 0.765 + i * 0.006, 0.2 + (i - 1) * 0.025), 0.005, WOOD_P, seg=5)
    ell('morceau', (0.018, 0.016, 0.016), (0.0 + i * 0.01, 0.775 + i * 0.006, 0.2 + (i - 1) * 0.025), CHICK if i != 1 else SCAL, seg=8)
print('barrel', export(os.path.join(OUT, 'barrel.glb'), bake=BAKE), 'faces')

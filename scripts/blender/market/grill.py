"""Le gril à yakitori (le corps fixe) : auge de fonte sur quatre pieds, rebords, braises de pierre noire au fond, grille, six brochettes en travers
(poulet, oignon vert), éventail posé contre un pied. Repère du groupe du TSX (position [−1,05 ; 0 ; 1,05], rotation y 0,3). Le plan de braise rougeoyant,
le halo et la fumée restent en TSX (le plan est à y = 0,385)."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
IRON, IRON_L, COAL, WOOD, WOOD_D, SCAL, CREAM, CHICK = 0x2c2838, 0x4b5568, 0x1a1620, 0xd8a878, 0x4e3128, 0x6fcf6a, 0xf0e6d0, 0xe0a860
reset()
for x in (-0.38, 0.38):
    for z in (-0.1, 0.1):
        cyl('pied', 0.02, 0.34, (x, 0.17, z), IRON, seg=10, bevel=0.005, r_top=0.026)
rbox('auge-fond', (0.84, 0.03, 0.28), (0, 0.355, 0), IRON, r=0.01, kind='metal')
for z in (-0.135, 0.135):
    rbox('auge-long', (0.84, 0.11, 0.028), (0, 0.42, z), IRON, r=0.012, kind='metal')
for x in (-0.41, 0.41):
    rbox('auge-court', (0.028, 0.11, 0.28), (x, 0.42, 0), IRON, r=0.012, kind='metal')
for i in range(9):
    ell('braise', (0.04, 0.026, 0.035), (-0.34 + i * 0.085, 0.4, ((i * 37) % 5 - 2) * 0.03), COAL, seg=8)
rbox('entretoise', (0.8, 0.02, 0.02), (0, 0.2, 0), IRON_L, r=0.006, seg=2)
for i in range(6):
    x = -0.3 + i * 0.12
    link('brochette', (x, 0.485, -0.19), (x, 0.485, 0.19), 0.008, WOOD, seg=6)
    for j in range(3):
        ell('morceau', (0.026, 0.021, 0.026), (x, 0.49, -0.07 + j * 0.07), SCAL if j == 1 else (CHICK if i % 2 else WOOD_D), seg=10)
RF = eul(-0.3, 0, 0.2)
G = Vector((0.46, 0.2, 0.2))
place(cyl('eventail', 0.1, 0.008, (0, 0, 0), CREAM, seg=20, bevel=0.002), tuple(G + RF @ Vector((0, 0.09, 0))), RF @ eul(math.pi / 2, 0, 0))
place(cyl('eventail-bord', 0.1, 0.004, (0, 0, 0), 0xd6334f, seg=20), tuple(G + RF @ Vector((0, 0.09, 0.006))), RF @ eul(math.pi / 2, 0, 0))
place(cyl('eventail-manche', 0.008, 0.12, (0, 0, 0), WOOD_D, seg=6), tuple(G + RF @ Vector((0, -0.04, 0))), RF)
print('grill', export(os.path.join(OUT, 'grill.glb'), bake=BAKE), 'faces')

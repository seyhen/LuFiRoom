"""Le tabouret du comptoir de ramen : assise de vinyle rouge capitonnée (bourrelet, bouton, pièce de ruban adhésif), collerette et fût chromés,
repose-pied en anneau sur trois entretoises, socle en cloche. Pied au sol, 0,66 de haut, rayon 0,2. Le TSX en pose trois."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
RED, RED_D, RED_L, STEEL, STEEL_D, TAPE = 0xd6334f, 0x8a2036, 0xe9647a, 0xa5b0c2, 0x4b5568, 0xf0e6d0
reset()
lathe('assise', [(0.0001, 0.53), (0.17, 0.53), (0.19, 0.542), (0.205, 0.572), (0.2, 0.608), (0.175, 0.628), (0.1, 0.638), (0.0001, 0.642)], (0, 0, 0), RED, seg=32, bevel=0.01, kind='leather')
band('bourrelet', 0.197, 0.014, 0.585, RED_L, seg=32, minor=8)
for i in range(8):
    a = i / 8 * math.tau
    link('couture', (0.05 * math.cos(a), 0.641, 0.05 * math.sin(a)), (0.17 * math.cos(a), 0.62, 0.17 * math.sin(a)), 0.006, RED_D, seg=5)
ell('bouton', (0.026, 0.016, 0.026), (0, 0.642, 0), RED_D, seg=12)
# la pièce de ruban adhésif collée sur l'assise (trace d'usage)
place(rbox('ruban', (0.09, 0.005, 0.045), (0.07, 0.642, 0.06), TAPE, r=0.0015, seg=1), (0.07, 0.642, 0.06), eul(0, 0.5, 0))
cyl('collerette', 0.21, 0.022, (0, 0.52, 0), STEEL, seg=32, bevel=0.007, kind='metal')
cyl('fut', 0.026, 0.5, (0, 0.27, 0), STEEL, seg=14, kind='metal')
band('anneau', 0.13, 0.013, 0.2, STEEL, seg=28, minor=8)
for i in range(3):
    a = i / 3 * math.tau + 0.5
    link('entretoise', (0.02 * math.cos(a), 0.2, 0.02 * math.sin(a)), (0.13 * math.cos(a), 0.2, 0.13 * math.sin(a)), 0.01, STEEL, seg=6)
lathe('socle', [(0.0001, 0.0), (0.2, 0.0), (0.206, 0.014), (0.18, 0.03), (0.08, 0.042), (0.036, 0.07), (0.0001, 0.07)], (0, 0, 0), STEEL_D, seg=32, bevel=0.006, kind='metal')
band('joint', 0.036, 0.01, 0.07, STEEL, seg=16, minor=6)
print('stool', export(os.path.join(OUT, 'stool.glb'), bake=BAKE), 'faces')

"""L'étagère d'angle en chêne clair de la salle de bain : deux montants, quatre planches, plinthe ; serviettes roulées, trois serviettes pliées, soucoupe
et savon, coton du bocal, pot rose du pothos. Les vignes, la bougie et le verre du bocal restent dans le TSX. Pied au centre, face à +z."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
OAK, OAK_L, OAK_D = 0xc29866, 0xdcb98c, 0x8f6644
w, d = 0.74, 0.3
ys = [0.22, 0.62, 1.02, 1.42]
reset()
for x in (-w / 2, w / 2):
    rbox('montant', (0.04, 1.46, d), (x, 0.73, 0), OAK_L, r=0.016, seg=4, kind='wood_v')
for y in ys:
    rbox('planche', (w, 0.034, d), (0, y, 0), OAK, r=0.014, seg=4, kind='wood')
rbox('plinthe', (w, 0.06, 0.03), (0, 0.06, d / 2 - 0.02), OAK_D, r=0.012, seg=3, kind='wood')
rbox('traverse', (w, 0.05, 0.02), (0, 1.38, -d / 2 + 0.03), OAK_D, r=0.01, seg=3, kind='wood')
def towel(name, pos, r, ln, c, c2):
    cyl(name, r, ln, pos, c, rot=(math.pi / 2, 0, 0), seg=18, bevel=0.015, kind='fabric')
    for s in (-1, 1):
        cyl(name + '_b', r * 0.72, 0.012, (pos[0], pos[1], pos[2] + s * (ln / 2 + 0.003)), c2, rot=(math.pi / 2, 0, 0), seg=14)
for x, c, c2 in ((-0.2, 0xeeb0bc, 0xfbe6e6), (0.0, 0xf4ead8, 0xe6a9b6), (0.2, 0xa9c9ac, 0xeef4e6)):
    towel('roulee', (x, 0.2 + 0.017 + 0.058, 0), 0.058, 0.26, c, c2)
# la pile de serviettes pliées, avec leur liseré
for i, (c, c2) in enumerate(((0xa9c9ac, 0xeef4e6), (0xf4ead8, 0xe6a9b6), (0xeeb0bc, 0xfbe6e6))):
    y = 0.62 + 0.017 + 0.03 + i * 0.062
    rbox('pliee', (0.32, 0.06, 0.22), (-0.17, y, 0.004 * i), c, r=0.022, seg=4, kind='fabric', rot=(0, 0.05 * (i - 1), 0))
    rbox('liseré', (0.322, 0.012, 0.222), (-0.17, y - 0.012, 0.004 * i), c2, r=0.005, seg=2, rot=(0, 0.05 * (i - 1), 0))
# soucoupe et savon
cyl('soucoupe', 0.07, 0.016, (0.2, 0.655, 0), 0xfdf8f2, seg=20, bevel=0.005, r_top=0.075)
rbox('savon', (0.09, 0.032, 0.056), (0.2, 0.682, 0), 0xf6c6cf, r=0.014, seg=4)
rbox('savon2', (0.06, 0.026, 0.04), (0.24, 0.692, 0.04), 0xcfe6c4, r=0.012, seg=4, rot=(0, 0.6, 0))
# le coton du bocal, et son socle de bois
cyl('socle_bocal', 0.065, 0.012, (-0.2, 1.044, 0), OAK_D, seg=16, bevel=0.003)
for i in range(6):
    ell('coton', (0.03, 0.03, 0.03), (math.cos(i * 1.7) * 0.03 - 0.2, 1.068 + i * 0.013, math.sin(i * 1.7) * 0.03), 0xf4ead8, seg=10)
# la bougie : son socle de plateau de bois, le verre est dans le TSX
cyl('socle_bougie', 0.05, 0.01, (0.18, 1.04, 0), OAK_D, seg=16, bevel=0.003)
# le pot rose du pothos : panse galbée et terre
lathe_p('pot', [(0.001, 0.0), (0.06, 0.0), (0.092, 0.03), (0.105, 0.075), (0.1, 0.115), (0.108, 0.125), (0.1, 0.13), (0.09, 0.12)], (0, ys[3] + 0.017, 0), 0xf2bcc6, seg=24)
cyl('terre', 0.09, 0.014, (0, ys[3] + 0.017 + 0.112, 0), 0x4e3a2c, seg=18)
# le pothos du haut : une touffe de feuilles en cœur sur le pot, cinq lianes qui passent le bord et retombent devant l'étagère
P0 = Vector((0, ys[3] + 0.017 + 0.12, 0))
for k in range(9):
    a = k / 9 * math.tau
    paddle(tuple(P0 + Vector((math.cos(a) * 0.04, 0.0, math.sin(a) * 0.04))), (math.cos(a), 0.9, math.sin(a)), 0.1, 0.08, 0x58a56a if k % 2 else 0x93c978, th=0.006, seg=10)
for j, (dx, L) in enumerate(((0.09, 0.62), (-0.07, 0.46), (0.15, 0.78), (-0.13, 0.36), (0.02, 0.55))):
    pts = [tuple(P0), tuple(P0 + Vector((dx * 0.6, 0.02, 0.12))), tuple(Vector((dx, ys[3] + 0.03, d / 2 + 0.05))), tuple(Vector((dx * 1.1, ys[3] - L * 0.5, d / 2 + 0.07))), tuple(Vector((dx * 1.2, ys[3] - L, d / 2 + 0.06)))]
    sweep('liane', pts, 0.004, 0x3f8a5a, seg=5, sub=4)
    for k in range(5):
        t = 0.3 + k * 0.17
        q = Vector((dx * (0.9 + t * 0.3), ys[3] + 0.03 - L * (t - 0.2) / 0.8, d / 2 + 0.075))
        paddle(tuple(q), ((-1) ** k * 0.6, -0.5, 0.7), 0.075, 0.06, 0x58a56a if (k + j) % 2 else 0x93c978, th=0.005, seg=10)
n = export(os.path.join(OUT, 'shelf.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.3)
print('shelf', n, 'faces')

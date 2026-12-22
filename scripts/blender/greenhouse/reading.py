"""La table de lecture près du fauteuil (origine : le pied de la table au sol, plateau à y = 0,7) : un guéridon de noyer au plateau
rond mouluré et marqueté d'une étoile claire, un fût tourné à bague, trois pieds galbés à griffe ; dessus un livre ouvert aux pages
bombées et son signet, une tasse de thé (on voit le thé dedans) sur sa soucoupe avec sa cuillère, une paire de lunettes pliées. La
boîte à musique (musicbox.py et TSX) se pose au milieu."""
import os
from _lib import *
reset()
top = 0.7
WD, WDD, INL = 0x8a6240, 0x6e4c30, 0xe2bf8a
lathe('plateau', [(0.001, top - 0.04), (0.4, top - 0.04), (0.425, top - 0.03), (0.43, top - 0.012), (0.42, top), (0.001, top)], (0, 0, 0), WD, seg=48, kind='wood')
torus('jonc', 0.415, 0.009, (0, top - 0.032, 0), WDD, seg=48, minor=6, kind='wood')
cyl('marqueterie', 0.36, 0.004, (0, top + 0.001, 0), 0xa87a50, seg=48, kind='wood')
for k in range(8):
    a = k * PI / 4
    rbox('rayon', (0.3, 0.003, 0.03 if k % 2 else 0.05), (math.cos(a) * 0.15, top + 0.004, math.sin(a) * 0.15), INL, r=0.0015, seg=1, rot=(0, -a, 0), kind='wood')
torus('filet', 0.33, 0.005, (0, top + 0.003, 0), INL, seg=48, minor=4)
# le fût tourné et sa bague de laiton
lathe('fut', [(0.001, 0.08), (0.075, 0.08), (0.08, 0.1), (0.05, 0.14), (0.04, 0.22), (0.075, 0.33), (0.07, 0.38), (0.04, 0.42), (0.035, 0.58), (0.06, 0.62), (0.07, top - 0.04), (0.001, top - 0.04)], (0, 0, 0), WD, seg=24, kind='wood')
torus('bague', 0.042, 0.01, (0, 0.5, 0), BRASS, seg=20, minor=6, kind='metal')
# les trois pieds galbés et leur griffe
for i in range(3):
    a = i * math.tau / 3 + 0.4
    c, s = math.cos(a), math.sin(a)
    P = lambda r, y: (c * r, y, s * r)
    tube('pied', [P(0.03, 0.16), P(0.12, 0.13), P(0.22, 0.07), P(0.29, 0.035)], 0.03, WD, seg=10, steps=4, kind='wood', r_end=0.02)
    ell('griffe', (0.04, 0.03, 0.04), P(0.3, 0.028), WDD, seg=12, kind='wood')
# le livre ouvert : la couverture rouille, deux blocs de pages bombés, le signet
bx, bz, br = -0.2, -0.13, 0.35
def B(x, y, z):
    return (bx + x * math.cos(br) + z * math.sin(br), top + y, bz - x * math.sin(br) + z * math.cos(br))
rbox('couverture', (0.29, 0.008, 0.2), B(0, 0.006, 0), RUST, r=0.004, seg=2, rot=(0, br, 0), kind='leather')
for sx in (-1, 1):
    rbox('pages', (0.13, 0.016, 0.185), B(sx * 0.068, 0.018, 0), 0xf6efdc, r=0.007, seg=3, rot=(0, br, sx * -0.07), kind='fabric')
rbox('signet', (0.012, 0.003, 0.12), B(0.03, 0.03, 0.12), PLAID, r=0.0015, seg=1, rot=(0, br, 0))
# la tasse et la soucoupe : on voit le thé
cx, cz = 0.22, 0.18
lathe('soucoupe', [(0.001, 0), (0.05, 0), (0.07, 0.01), (0.078, 0.016), (0.074, 0.018), (0.05, 0.01), (0.001, 0.008)], (cx, top + 0.001, cz), CREAM, seg=28)
lathe('tasse', [(0.001, 0), (0.032, 0), (0.036, 0.006), (0.046, 0.04), (0.05, 0.062), (0.048, 0.066), (0.044, 0.062), (0.04, 0.035), (0.028, 0.012), (0.001, 0.012)], (cx, top + 0.009, cz), CREAM, seg=28)
torus('liseré', 0.0485, 0.003, (cx, top + 0.071, cz), BRASS, seg=28, minor=4)
cyl('the', 0.041, 0.004, (cx, top + 0.056, cz), 0x8a4a26, seg=24)
torus('anse', 0.02, 0.006, (cx + 0.055, top + 0.045, cz), CREAM, rot=(PI / 2, 0, 0), seg=14, minor=6)
link('cuillere', (cx - 0.02, top + 0.016, cz + 0.06), (cx + 0.06, top + 0.016, cz + 0.035), 0.004, STEEL, seg=6)
ell('cuilleron', (0.016, 0.005, 0.011), (cx - 0.03, top + 0.015, cz + 0.063), STEEL, rot=(0, 0.3, 0), seg=10, kind='metal')
# les lunettes pliées, près du livre
for k in (-1, 1):
    torus('verre', 0.022, 0.0035, (-0.05 + k * 0.026, top + 0.006, 0.26), IRON_D, seg=18, minor=4, kind='metal')
    cyl('verre_v', 0.019, 0.002, (-0.05 + k * 0.026, top + 0.006, 0.26), 0xdfeee8, seg=16)
link('branche', (-0.08, top + 0.006, 0.255), (-0.02, top + 0.009, 0.245), 0.002, IRON_D, seg=4)
print('reading', export(os.path.join(OUT, 'reading.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

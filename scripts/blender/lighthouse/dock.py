"""Le ponton du gardien, au ras de l'eau (repère du groupe de Landing.tsx, y = 0 au niveau de la mer) : l'échelle de fer qui descend
le long de la roche, le plancher à lames disjointes sur ses moises, quatre pieux à chapeau et à collier d'algues, la bitte d'amarrage et
son aussière, un pneu-défense, le poteau de la lanterne et sa potence (la lanterne qui s'allume reste dans le TSX), un casier à homards,
un rouleau de cordage et un seau de pêche."""
from _lib import *
reset()
WOOD, WOOD_D = 0x9a7a5a, 0x5e4634
ALGUE = 0x3d6448
# l'échelle
with grp((-0.6, 1.05, -0.62), rx=0.18):
    for dx in (-0.2, 0.2):
        cyl('montant', 0.028, 2.2, (dx, 0, 0), IRON, seg=8, kind='metal')
        ell('tete', (0.035, 0.035, 0.035), (dx, 1.1, 0), IRON, seg=8, kind='metal')
    for i in range(8):
        cyl('barreau', 0.018, 0.4, (0, -0.9 + i * 0.272, 0), IRON_L, rot=(0, 0, PI2), seg=6, kind='metal')
# le plancher : lames disjointes, moises dessous
for i in range(7):
    rbox('lame', (0.2, 0.06, 0.98), (-0.66 + i * 0.22, 0.29, 0), WOOD if i % 3 else 0x8c6c4c, r=0.02, seg=2, kind='wood_v')
for dz in (-0.38, 0.38):
    rbox('moise', (1.5, 0.1, 0.07), (0, 0.21, dz), WOOD_D, r=0.025, seg=2, kind='wood')
for dx in (-0.62, 0.62):
    for dz in (-0.38, 0.38):
        cyl('pieu', 0.065, 1.0, (dx, 0.0, dz), WOOD_D, seg=12, bevel=0.02, kind='wood_v')
        ell('chapeau', (0.07, 0.035, 0.07), (dx, 0.5, dz), WOOD, seg=10, kind='wood')
        torus('algue', 0.066, 0.03, (dx, 0.03, dz), ALGUE, seg=14, minor=6, kind='knit')
# la bitte d'amarrage et l'aussière
lathe('bitte', [(0.0001, 0.32), (0.07, 0.32), (0.07, 0.36), (0.05, 0.38), (0.045, 0.48), (0.07, 0.5), (0.065, 0.53), (0.0001, 0.53)], (0.45, 0, 0.3), IRON, seg=14, kind='metal')
tube('aussiere', [(0.45, 0.42, 0.35), (0.6, 0.25, 0.55), (0.8, 0.14, 0.62), (1.05, 0.25, 0.85)], 0.016, ROPE, seg=6, kind='knit')
for k in range(3):
    torus('tour', 0.075, 0.016, (0.45, 0.4 + k * 0.025, 0.3), ROPE_D if k % 2 else ROPE, seg=14, minor=5, kind='knit')
# le pneu-défense, pendu au bord côté barque
torus('pneu', 0.13, 0.055, (0.1, 0.14, 0.5), 0x2a2e36, rot=(PI2, 0, 0), seg=20, minor=10, kind='leather')
tube('pneu_c', [(0.1, 0.3, 0.46), (0.1, 0.25, 0.5)], 0.01, ROPE, seg=5, kind='knit')
# le poteau de la lanterne et sa potence
cyl('poteau', 0.035, 0.95, (0.62, 0.75, -0.38), WOOD_D, r_top=0.03, seg=10, bevel=0.01, kind='wood_v')
rbox('potence', (0.2, 0.03, 0.04), (0.7, 1.18, -0.38), IRON, r=0.01, seg=2, kind='metal')
cyl('tige', 0.008, 0.08, (0.78, 1.13, -0.38), IRON, seg=6, kind='metal')
lathe('chapeau_l', [(0.0001, 1.045), (0.075, 1.045), (0.06, 1.08), (0.02, 1.1), (0.0001, 1.1)], (0.78, 0, -0.38), IRON, seg=14, kind='metal')
cyl('socle_l', 0.065, 0.03, (0.78, 0.89, -0.38), IRON, seg=14, bevel=0.008, kind='metal')
# le casier à homards
with grp((-0.3, 0.43, 0.15), ry=0.3):
    rbox('fond_c', (0.42, 0.03, 0.3), (0, -0.095, 0), WOOD_D, r=0.01, seg=2, kind='wood')
    for k in range(7):
        a = k / 6 * PI
        cyl('latte', 0.01, 0.42, (0, -0.08 + math.sin(a) * 0.19, math.cos(a) * 0.15), WOOD, rot=(0, 0, PI2), seg=6, kind='wood_v')
    for x in (-0.19, 0.19):
        tube('arceau', [(x, -0.08 + math.sin(k / 8 * PI) * 0.2, math.cos(k / 8 * PI) * 0.155) for k in range(9)], 0.013, WOOD_D, seg=6, kind='wood')
    ell('flotteur', (0.06, 0.05, 0.05), (0.08, 0.14, 0.0), RED, seg=12)
# le rouleau de cordage et le seau
for k in range(4):
    torus('rouleau', 0.12 - k * 0.012, 0.022, (0.25, 0.345 + k * 0.035, -0.2), ROPE if k % 2 else ROPE_D, seg=18, minor=6, kind='knit')
lathe('seau', [(0.0001, 0.32), (0.09, 0.32), (0.11, 0.5), (0.115, 0.505), (0.105, 0.51), (0.1, 0.5), (0.08, 0.33), (0.0001, 0.33)], (-0.05, 0, -0.3), 0x5c8a6e, seg=18, kind='metal')
cyl('eau_s', 0.098, 0.01, (-0.05, 0.47, -0.3), 0x3a6a7c, seg=14)
save('dock', bake=256, normal=0.4, pattern=0.3, bake_ao=0.45)

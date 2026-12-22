"""La bouée à cloche du large (repère : y = 0 au niveau de la mer) : un flotteur rouge à ceinture blanche et défense de caoutchouc,
quatre montants rouges en pyramide entretoisés, la cloche de bronze et ses trois battants pendus, la plateforme de la lanterne verte
(le feu, qui s'allume, reste dans le TSX), un voyant de tête, de l'algue et des coquillages sur la ligne de flottaison."""
from _lib import *
reset()
BRED, BWHITE = 0xd8404a, 0xf4efe3
lathe('flotteur', [(0.0001, -0.18), (0.25, -0.17), (0.4, -0.08), (0.43, 0.04), (0.42, 0.12), (0.36, 0.17), (0.0001, 0.18)], (0, 0, 0), BRED, seg=28, kind='metal')
torus('ceinture', 0.425, 0.05, (0, 0.08, 0), BWHITE, seg=32, minor=8, kind='metal')
torus('defense', 0.42, 0.035, (0, -0.02, 0), 0x2a2e36, seg=32, minor=8, kind='leather')
torus('algue', 0.39, 0.03, (0, -0.1, 0), 0x3d6448, seg=28, minor=6, kind='knit')
for k in range(9):
    a = k / 9 * TAU + 0.3
    ell('bernique', (0.025, 0.02, 0.025), (math.cos(a) * 0.41, -0.06, math.sin(a) * 0.41), 0xe6dcc8, seg=8)
for k in range(4):
    a = k / 4 * TAU + 0.4
    tube('montant', [(math.cos(a) * 0.3, 0.16, math.sin(a) * 0.3), (math.cos(a) * 0.1, 1.02, math.sin(a) * 0.1)], 0.03, BRED, seg=8, kind='metal')
for y, rr in ((0.45, 0.24), (0.82, 0.14)):
    torus('entretoise', rr, 0.018, (0, y, 0), BRED, rot=(0, PI / 4, 0), seg=4, minor=6, kind='metal')
lathe('cloche', [(0.0001, 0.48), (0.08, 0.49), (0.11, 0.56), (0.12, 0.66), (0.135, 0.7), (0.1, 0.72), (0.0001, 0.74)], (0, 0, 0), 0xc89a48, seg=20, kind='metal')
for k in range(3):
    a = k / 3 * TAU
    cyl('tige', 0.006, 0.18, (math.cos(a) * 0.15, 0.6, math.sin(a) * 0.15), IRON, seg=5, kind='metal')
    ell('battant', (0.03, 0.03, 0.03), (math.cos(a) * 0.15, 0.5, math.sin(a) * 0.15), IRON, seg=8, kind='metal')
cyl('plateforme', 0.13, 0.05, (0, 1.05, 0), BRED, seg=16, bevel=0.015, kind='metal')
lathe('toit', [(0.0001, 1.21), (0.09, 1.21), (0.08, 1.24), (0.03, 1.27), (0.0001, 1.28)], (0, 0, 0), 0x2a2e36, seg=14, kind='metal')
for k in range(3):
    a = k / 3 * TAU
    cyl('cage', 0.008, 0.13, (math.cos(a) * 0.075, 1.145, math.sin(a) * 0.075), 0x2a2e36, seg=5, kind='metal')
ell('voyant', (0.05, 0.05, 0.05), (0, 1.33, 0), 0x2a2e36, seg=10, kind='metal')
save('bellbuoy', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)

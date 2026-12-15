"""Le meuble à plans de l'atelier : cinq tiroirs larges de chêne alternés clair et foncé, poignées de laiton, étiquettes de papier, socle,
plateau mouluré ; dessus, la jarre de grès des pinceaux (poils en gerbe), un bloc de papier à grain, la boîte d'aquarelle ouverte, un verre
d'eau trouble et trois dessins roulés ficelés d'un ruban. Repère : le pied du meuble, face à +z."""
import math
from _lib import *

reset()
TOP = 0.708
STONE, STONE_D = 0xe8dcc6, 0xcdbfa6
rbox('socle', (0.84, 0.06, 0.5), (0, 0.03, 0), OAK_D, r=0.02, seg=3, kind='wood')
rbox('corps', (0.9, 0.6, 0.54), (0, 0.36, 0), OAK, r=0.025, seg=4, kind='wood')
rbox('plateau', (0.96, 0.045, 0.6), (0, 0.685, 0), OAK_D, r=0.02, seg=4, kind='wood')
rbox('plateau_nez', (0.96, 0.016, 0.62), (0, 0.66, 0), OAK_L, r=0.007, seg=2, kind='wood')
for i in range(5):
    y = 0.12 + i * 0.113
    c = OAK_L if i % 2 else OAK_D
    rbox('tiroir', (0.82, 0.098, 0.03), (0, y, 0.275), c, r=0.012, seg=3, kind='wood')
    rbox('poignee', (0.2, 0.014, 0.022), (0, y + 0.012, 0.305), BRASS, r=0.006, seg=3, kind='metal')
    for sx in (-1, 1):
        rbox('poignee_pied', (0.014, 0.02, 0.022), (sx * 0.095, y + 0.004, 0.296), BRASS, r=0.005, seg=2, kind='metal')
    for sx in (-1, 1):
        rbox('etiquette', (0.1, 0.04, 0.006), (sx * 0.27, y - 0.004, 0.292), PAPER, r=0.002, seg=1)
        rbox('etiquette_cadre', (0.11, 0.05, 0.004), (sx * 0.27, y - 0.004, 0.289), BRASS, r=0.002, seg=1, kind='metal')
# la jarre de pinceaux : grès tourné, bande de glaçure, poils en gerbe
hollow('jarre', [(0.05, 0.0), (0.056, 0.01), (0.062, 0.07), (0.05, 0.13), (0.04, 0.15), (0.044, 0.16), (0.04, 0.162), (0.034, 0.155), (0.034, 0.02), (0.0001, 0.018)], (-0.3, TOP, -0.06), STONE, seg=22)
torus('jarre_bande', 0.0585, 0.006, (-0.3, TOP + 0.06, -0.06), TERRA, seg=22, minor=6)
for x, z, h, t, c, tip in [(-0.015, 0.01, 0.25, 0.1, TERRA, INK), (0.012, -0.012, 0.3, -0.08, OAK, OCHRE), (0.0, 0.02, 0.26, 0.02, TERRA, 0xdcc9a0), (0.02, 0.016, 0.28, -0.2, OAK, INK), (-0.02, -0.01, 0.22, 0.2, PRUSS, OCHRE)]:
    p0 = Vector((-0.3 + x, TOP + 0.06, -0.06 + z))
    d = Vector((-math.sin(t), math.cos(t), 0))
    link('pinceau', p0, p0 + d * h, 0.0045, c, seg=6)
    link('pinceau_poils', p0 + d * (h - 0.01), p0 + d * (h + 0.045), 0.0065, tip, r1=0.002, seg=8)
# le bloc de papier à grain, une feuille qui dépasse
rbox('bloc', (0.3, 0.06, 0.22), (0.02, TOP + 0.03, 0.05), PAPER, r=0.006, seg=3, rot=(0, -0.2, 0), kind='fabric')
rbox('bloc_reliure', (0.31, 0.012, 0.23), (0.02, TOP + 0.006, 0.05), TERRA, r=0.005, seg=3, rot=(0, -0.2, 0), kind='leather')
rbox('feuille', (0.26, 0.004, 0.2), (0.05, TOP + 0.062, 0.065), WHITE, r=0.002, seg=1, rot=(0, -0.08, 0))
# la boîte d'aquarelle : fond de tôle, six godets, couvercle relevé (charnière au fond), pinceau en travers
Y2 = eul(0, 0.35, 0)
C = Vector((0.29, TOP, 0.14))


def bp(lx, ly, lz):
    return C + Y2 @ Vector((lx, ly, lz))


place(rbox('boite', (0.24, 0.025, 0.14), (0, 0, 0), STEEL, r=0.008, seg=3, kind='metal'), bp(0, 0.0125, 0), Y2)
for i, c in enumerate([TERRA, PRUSS, OCHRE, SAGE, 0xe0586e, 0x5a9a68]):
    place(rbox('godet', (0.05, 0.012, 0.04), (0, 0, 0), c, r=0.005, seg=3), bp(-0.075 + (i % 3) * 0.075, 0.03, -0.03 + (i // 3) * 0.06), Y2)
LID = Y2 @ eul(1.25)
place(rbox('couvercle', (0.24, 0.012, 0.14), (0, 0, 0), STEEL, r=0.006, seg=3, kind='metal'), bp(0, 0.025 + 0.066, -0.07 - 0.022), LID)
place(rbox('couvercle_melange', (0.06, 0.006, 0.04), (0, 0, 0), PRUSS, r=0.002, seg=2), bp(-0.05, 0.025 + 0.066 + 0.01, -0.07 - 0.022 + 0.004), LID)
place(cyl('pinceau_boite', 0.004, 0.17, (0, 0, 0), OAK, seg=5), bp(0.02, 0.045, 0.08), Y2 @ eul(0, 0.4, math.pi / 2))
# le verre d'eau des rinçages
hollow('verre', [(0.03, 0.0), (0.035, 0.09), (0.031, 0.09), (0.0001, 0.006)], (0.34, TOP, -0.15), 0xcfe3e6, seg=18)
cyl('eau', 0.031, 0.055, (0.34, TOP + 0.034, -0.15), 0x7d9aa0, seg=18)
# trois dessins roulés, ficelés d'un ruban, couchés en pile
Y = eul(0, 0.2, 0)
for x, y, c in [(-0.03, 0.022, PAPER), (0.03, 0.022, WHITE), (0.0, 0.062, CREAM)]:
    base = Vector((-0.05, TOP + y, -0.17)) + Y @ Vector((x, 0, 0))
    place(cyl('dessin', 0.022, 0.42, (0, 0, 0), c, seg=14, kind='fabric'), base, Y @ eul(math.pi / 2))
    place(cyl('ruban', 0.0235, 0.02, (0, 0, 0), TERRA, seg=14), base + Y @ Vector((0, 0, 0.1)), Y @ eul(math.pi / 2))
save('planchest', bake=256)

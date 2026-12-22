"""Le guéridon de la réussite (une seule texture) : plateau d'acajou chantourné, cerclage de laiton, tapis de jeu vert à galon doré, fût
tourné, trépied à griffes, le talon de cartes au dos bleu et or, les cinq cartes de dessous, une boîte à cartes et un carnet de score.
Les cartes qui volent et se posent restent dans le TSX (CardTable.tsx). Repère : le pied du guéridon."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

TOP = 0.632
LIV, BAIZE = 0x1f2f5a, 0x3f7a52
CW, CH, CT = 0.115, 0.165, 0.006
reset()
lathe('plateau', [(0.001, 0), (0.32, 0), (0.345, 0.012), (0.35, 0.026), (0.335, 0.04), (0.001, 0.04)], (0, 0.58, 0), MAHO, seg=40, kind='wood')
torus('cerclage', 0.343, 0.008, (0, 0.593, 0), BR, seg=40, minor=6, kind='metal')
cyl('tapis', 0.285, 0.012, (0, TOP - 0.006, 0), BAIZE, seg=40, kind='fabric')
torus('galon', 0.285, 0.006, (0, TOP - 0.002, 0), GOLD, seg=40, minor=5, kind='fabric')
lathe('fut', [(0.001, 0), (0.065, 0), (0.055, 0.04), (0.032, 0.1), (0.042, 0.2), (0.028, 0.32), (0.038, 0.42), (0.05, 0.5), (0.065, 0.54), (0.001, 0.54)], (0, 0.04, 0), MAHO_D, seg=18, kind='wood_v')
for i in range(3):
    a = i * math.tau / 3 + 0.5
    pts = [(math.cos(a) * r, y, math.sin(a) * r) for r, y in ((0.04, 0.12), (0.12, 0.09), (0.2, 0.05), (0.24, 0.035))]
    tube('jambe', pts, 0.026, MAHO_D, seg=8)
    ell('griffe', (0.038, 0.03, 0.038), (math.cos(a) * 0.25, 0.03, math.sin(a) * 0.25), BR, seg=10, kind='metal')
# le talon : une pile de cartes au dos bleu, un losange doré sur le dessus
sx, sz = -0.2, -0.12
for i in range(5):
    rbox('talon', (CW, CT, CH), (sx + (i % 2) * 0.002, TOP + CT / 2 + i * CT, sz), LIV, r=0.003, rot=(0, (i - 2) * 0.03, 0), seg=1, kind='fabric')
rbox('talon_or', (0.05, 0.002, 0.08), (sx, TOP + 5 * CT + 0.001, sz), GOLD, r=0.001, rot=(0, PI2 / 2, 0), seg=1, kind='fabric')
for x in (-0.2, -0.1, 0.0, 0.1, 0.2):
    rbox('dessous', (CW, CT, CH), (x, TOP + CT / 2, 0.11 - 0.018), LIV, r=0.003, seg=1, kind='fabric')
# la boîte à cartes de cuir et le carnet de score et son crayon, au bord
rbox('boite', (0.08, 0.04, 0.11), (0.2, TOP + 0.02, -0.14), VEL, r=0.012, rot=(0, 0.4, 0), seg=3, kind='leather')
rbox('boite_couv', (0.084, 0.012, 0.06), (0.21, TOP + 0.046, -0.15), VEL_D, r=0.005, rot=(0, 0.4, 0), seg=2, kind='leather')
rbox('carnet', (0.09, 0.008, 0.12), (0.06, TOP + 0.004, -0.17), CREAM_W, r=0.003, rot=(0, -0.2, 0), seg=1, kind='fabric')
cyl('crayon', 0.006, 0.12, (0.06, TOP + 0.014, -0.16), MUST, rot=(PI2, 0, 0.3), seg=6, kind='wood') if False else rbox('crayon', (0.012, 0.012, 0.12), (0.075, TOP + 0.014, -0.16), MUST, r=0.005, rot=(0, -0.5, 0), seg=2, kind='wood')
save('cardtable', 256)

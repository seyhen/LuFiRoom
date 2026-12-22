"""Le poteau télégraphique et le signal du canton (couleurs de sommets, sans texture, ils défilent le long de la voie).
Poteau : fût de bois à cerclages, traverse, deux consoles et leurs isolateurs de verre turquoise en cloche, jambe de force, échelons.
Signal : socle de pierre, mât à treillis, cible noire à liseré blanc, deux visières, échelle et sa crinoline, garde-corps ; les lentilles
(la verte s'allume) restent dans le TSX. Repère : le pied au sol."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

POLE, POLE_D, IRONC, INS, WHITE, BLACK, STONE = 0x7a5a44, 0x5e4432, 0x2a2730, 0x7fc8b8, 0xf4f0e8, 0x2a2730, 0xb8b0a8
reset()
lathe('fut', [(0.001, 0), (0.1, 0), (0.09, 0.05), (0.075, 3.4), (0.06, 3.6), (0.001, 3.62)], (0, -0.05, 0), POLE, seg=12)
for y in (0.3, 2.9):
    torus('cerclage', 0.083 if y > 1 else 0.092, 0.012, (0, y, 0), IRONC, seg=14, minor=5)
rbox('traverse', (0.1, 0.1, 1.0), (0, 3.32, 0), POLE_D, r=0.035, seg=3)
cyl('jambe', 0.022, 0.62, (0, 3.05, 0.2), IRONC, rot=(-0.7, 0, 0), seg=6)
for dz in (-0.36, 0.36):
    cyl('console', 0.014, 0.08, (0, 3.39, dz), IRONC, seg=6)
    lathe('isolateur', [(0.001, 0), (0.05, 0), (0.054, 0.02), (0.036, 0.05), (0.04, 0.07), (0.03, 0.1), (0.001, 0.11)], (0, 3.42, dz), INS, seg=14)
for k in range(5):
    cyl('echelon', 0.012, 0.22, (0, 1.4 + k * 0.32, 0), IRONC, rot=(0, 0, PI2), seg=6)
save('pole', 0)

reset()
rbox('socle', (0.4, 0.16, 0.4), (0, 0.08, 0), STONE, r=0.05, seg=3)
cyl('mat', 0.05, 2.7, (0, 1.45, 0), BLACK, seg=12)
for k in range(6):
    torus('bague', 0.055, 0.01, (0, 0.4 + k * 0.42, 0), 0x3a3640, seg=12, minor=4)
sy = 2.75
rbox('cible', (0.34, 0.66, 0.08), (0, sy, 0.04), BLACK, r=0.12, seg=4)
rbox('cible_fond', (0.38, 0.7, 0.04), (0, sy, -0.01), WHITE, r=0.13, seg=4)
for dy in (0.15, -0.15):
    lathe('visiere', [(0.1, 0.0), (0.11, 0.0), (0.1, 0.12), (0.09, 0.12)], (0, sy + dy, 0.09), BLACK, rot=(PI2, 0, 0), seg=18)
    cyl('lentille_bague', 0.095, 0.02, (0, sy + dy, 0.085), 0x3a3640, rot=(PI2, 0, 0), seg=18)
# l'échelle de service à l'arrière, sa crinoline, la petite plateforme et son garde-corps
for dx in (-0.1, 0.1):
    cyl('montant', 0.012, 1.8, (dx, 1.5, -0.12), IRONC, seg=6)
for k in range(7):
    cyl('barreau', 0.01, 0.2, (0, 0.8 + k * 0.26, -0.12), IRONC, rot=(0, 0, PI2), seg=5)
rbox('plateforme', (0.5, 0.04, 0.36), (0, 2.38, -0.08), IRONC, r=0.015, seg=2)
for dx in (-0.24, 0.24):
    cyl('garde_corps', 0.01, 0.4, (dx, 2.58, -0.22), IRONC, seg=5)
tube('lisse', [(-0.24, 2.78, -0.22), (-0.24, 2.78, -0.26), (0.24, 2.78, -0.26), (0.24, 2.78, -0.22)], 0.012, IRONC, seg=5)
save('signal', 0)

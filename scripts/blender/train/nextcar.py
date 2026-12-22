"""La voiture-lits suivante, derrière la paroi de gauche (couleurs de sommets, sans texture : elle est loin et prend la neige et le fondu du
dehors) : caisse bleu nuit à filet doré, toit bombé gris et ses gouttières, six aérateurs en champignon, une passerelle de toit, le
soufflet d'intercirculation à plis, le châssis (tirants en V, coffre à batteries, réservoir), le marchepied et les mains courantes de la
porte. Le flanc peint (fenêtres qui s'allument) reste un plan dans le TSX (Cars.tsx).
Repère : le milieu de la caisse au niveau du plancher (x = -7,25, z = -0,07 dans la pièce)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

LIV, ROOF, ROOF_D, CGOLD, CIRON, BEL = 0x1f2f5a, 0x6f7484, 0x5a5e6c, 0xe2b25a, 0x2a2730, 0x3a3640
L = 6.86
reset()
rbox('caisse', (L, 4.6, 6.86), (0, 1.58, 0), LIV, r=0.24, seg=5)
rbox('filet', (L + 0.04, 0.05, 6.9), (0, -0.3, 0), CGOLD, r=0.02, seg=2)
rbox('corniche', (L + 0.02, 0.08, 6.9), (0, 3.82, 0), LIV, r=0.03, seg=2)
# le toit bombé : un arc extrudé le long de la voiture
arc_pts = [(-3.46 + 6.92 * i / 24, 3.84 + 0.52 * math.sin(math.pi * i / 24)) for i in range(25)]
poly = arc_pts + [(3.46, 3.8), (-3.46, 3.8)]
prism('toit', poly[::-1], L - 0.04, ROOF, pos=(0, 0, 0), rot=(0, PI2, 0), r=0.06, seg=3)
for s in (-1, 1):
    cyl('gouttiere', 0.05, L, (0, 3.86, s * 3.47), ROOF_D, rot=(0, 0, PI2), seg=10)
# les aérateurs en champignon, sur la ligne de faîte
for x in (-2.6, -1.55, -0.5, 0.55, 1.6, 2.65):
    lathe('aerateur', [(0.001, 0), (0.17, 0), (0.15, 0.12), (0.12, 0.16), (0.23, 0.2), (0.24, 0.25), (0.15, 0.31), (0.001, 0.33)], (x, 4.28, 0), ROOF_D, seg=18)
# la passerelle de toit (planches sur deux supports), d'un bout à l'autre, côté caméra
for x in range(-3, 4):
    rbox('passerelle_support', (0.06, 0.1, 0.5), (x * 0.95, 4.28, 1.0), CIRON, r=0.02, seg=2)
rbox('passerelle', (L - 0.4, 0.04, 0.42), (0, 4.35, 1.0), 0x7a6a5a, r=0.015, seg=2)
# le soufflet d'intercirculation, à plis, qui rejoint le compartiment
for i in range(7):
    rbox('soufflet', (0.07, 3.3 - (i % 2) * 0.08, 2.5 - (i % 2) * 0.08), (L / 2 + 0.035 + i * 0.05, 1.75, -0.33), BEL if i % 2 == 0 else 0x4a4652, r=0.03, seg=3)
# le châssis : tirants en V, coffre à batteries, réservoir d'eau, sous la caisse côté caméra
for s in (-1, 1):
    tube('tirant', [(-1.6, -0.75, s * 2.6), (-0.8, -1.05, s * 2.6), (0.8, -1.05, s * 2.6), (1.6, -0.75, s * 2.6)], 0.035, CIRON, seg=6)
    for x in (-0.8, 0.8):
        rbox('poincon', (0.06, 0.3, 0.06), (x, -0.9, s * 2.6), CIRON, r=0.02, seg=2)
rbox('batteries', (1.2, 0.42, 0.5), (0.0, -0.98, 2.3), CIRON, r=0.06, seg=3)
for k in range(3):
    rbox('batteries_volet', (0.34, 0.3, 0.02), (-0.4 + k * 0.4, -0.98, 2.56), 0x3a3640, r=0.02, seg=2)
cyl('reservoir', 0.3, 1.4, (0.0, -0.95, -1.6), CIRON, rot=(0, 0, PI2), seg=18)
# le marchepied doré et les mains courantes de la porte (bout +x, côté caméra)
rbox('marchepied', (0.8, 0.06, 0.3), (2.7, -0.55, 3.57), CGOLD, r=0.02, seg=2)
for x in (2.35, 3.05):
    rbox('etrier', (0.04, 0.3, 0.04), (x, -0.4, 3.55), CIRON, r=0.015, seg=2)
    tube('main_courante', [(x, 0.0, 3.44), (x, 0.0, 3.5), (x, 1.3, 3.5), (x, 1.3, 3.44)], 0.022, CGOLD, seg=6)
save('nextcar', 0)

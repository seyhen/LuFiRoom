"""Le bassin (origine : le centre au sol ; l'eau reste un plan en TSX à y = 0,2) : une cuve ronde de pierre taillée, sa paroi intérieure
sombre et son fond, une margelle de quatorze dalles irrégulières à joints, de la mousse dans les joints et au pied, deux pierres
moussues à l'arrière et une grenouille de pierre qui crache (sans eau, décor) au bord du fond."""
import os
from _lib import *
reset()
R, WALL = 1.05, 0.3
ST, ST_D, ST_L, MOSS = 0xb9b4a6, 0x8c897c, 0xc8c3b4, 0x6f9a5e
# la cuve : paroi extérieure qui s'évase un peu, bord arrondi, paroi intérieure qui plonge, fond sombre
lathe('cuve', [(0.001, 0.0), (R - 0.04, 0.0), (R - 0.02, 0.02), (R, WALL - 0.03), (R - 0.01, WALL), (R - 0.05, WALL + 0.005), (R - 0.07, WALL - 0.02), (R - 0.075, 0.05), (R - 0.1, 0.025), (0.001, 0.022)], (0, 0, 0), ST, seg=72, kind='stone')
cyl('fond', R - 0.1, 0.006, (0, 0.028, 0), 0x2f5a58, seg=48)
lathe('paroi', [(R - 0.078, 0.04), (R - 0.074, WALL - 0.03), (R - 0.071, WALL - 0.02)], (0, 0, 0), 0x3f6a64, seg=72)
# la margelle : quatorze dalles un peu inégales, posées sur le bord, des touffes de mousse dans les joints
for i in range(14):
    a = (i / 14) * math.tau
    w = 0.44 + 0.04 * ((i * 5) % 3)
    rbox('dalle', (0.32, 0.055 + 0.01 * (i % 2), w), (math.cos(a) * (R + 0.05), WALL + 0.028, math.sin(a) * (R + 0.05)), ST if i % 2 else ST_L, r=0.025, seg=3, rot=(0, -a + 0.02 * ((i % 3) - 1), 0), kind='stone')
    aj = a + math.tau / 28
    if i % 3 != 1:
        ell('mousse', (0.05, 0.02, 0.035), (math.cos(aj) * (R + 0.12), WALL + 0.045, math.sin(aj) * (R + 0.12)), MOSS, rot=(0, -aj, 0), seg=10)
# le pied de la cuve, mousse côté ombre
for a in (3.6, 4.1, 4.6):
    ell('mousse_p', (0.12, 0.05, 0.05), (math.cos(a) * (R + 0.02), 0.03, math.sin(a) * (R + 0.02)), MOSS, rot=(0, -a, 0), seg=12)
# deux pierres moussues à l'arrière
for (x, z, s, ry) in ((-0.2, -1.2, (0.3, 0.22, 0.26), 0.6), (0.5, -1.24, (0.22, 0.16, 0.2), 2.0)):
    ell('roche', s, (x, WALL + s[1] * 0.4, z), ST_D, rot=(0, ry, 0.08), seg=16, kind='stone')
    ell('roche_m', (s[0] * 0.8, s[1] * 0.4, s[2] * 0.8), (x - 0.02, WALL + s[1] * 1.05, z - 0.02), MOSS, rot=(0, ry, 0.08), seg=14)
print('pond', export(os.path.join(OUT, 'pond.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

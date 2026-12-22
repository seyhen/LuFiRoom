"""La pomme de douche à effet pluie (objet « douche ») : la rosace au mur de gauche, le bras de chrome qui sort, se coude et descend,
la rotule, la grande tête bombée (capot, joint de laiton, anneau en relief) et la plaque de buses de porcelaine avec ses rangs de picots.
La pluie reste dans Shower.tsx. Repère : HEAD (le centre de la tête) ; le mur est à x = -0,62."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
CHROME, CHROME_D, BRASS, PORC = 0xeaf0f3, 0xc9d3d8, 0xd9b25a, 0xfdf8f2
ARM = 0.62
reset()
cyl('rosace', 0.06, 0.03, (-ARM + 0.015, 0, 0), CHROME, rot=(0, 0, math.pi / 2), seg=20, bevel=0.008, r_top=0.05, kind='metal')
sweep('bras', [(-ARM + 0.02, 0.0, 0), (-0.3, 0.04, 0), (-0.08, 0.05, 0), (-0.02, 0.05, 0), (0, 0.03, 0)], 0.02, CHROME, seg=12, sub=6, kind='metal')
ball('rotule', 0.035, (0, 0.025, 0), CHROME_D, seg=14)
# la tête : un capot bombé, le joint de laiton, l'anneau en relief, la plaque de buses
lathe_p('capot', [(0.001, 0.045), (0.08, 0.042), (0.16, 0.025), (0.2, 0.0), (0.205, -0.025), (0.19, -0.04), (0.001, -0.04)], (0, 0, 0), CHROME, seg=40, kind='metal')
torus('joint', 0.2, 0.008, (0, -0.002, 0), BRASS, seg=40, minor=6, kind='metal')
torus('anneau', 0.1, 0.007, (0, 0.036, 0), CHROME_D, seg=28, minor=6, kind='metal')
cyl('buses', 0.172, 0.01, (0, -0.045, 0), PORC, seg=36, bevel=0.003)
for ring, n in ((0.05, 8), (0.095, 14), (0.14, 20)):
    for k in range(n):
        a = k / n * math.tau + ring * 9
        ball('picot', 0.007, (math.cos(a) * ring, -0.051, math.sin(a) * ring), 0xc8d6dc, seg=6, sy=0.6)
ball('picot', 0.008, (0, -0.051, 0), 0xc8d6dc, seg=6, sy=0.6)
n = export(os.path.join(OUT, 'shower_head.glb'), bake=BAKE, bake_ao=0.3, normal=0.2, pattern=0.15)
print('shower_head', n, 'faces')

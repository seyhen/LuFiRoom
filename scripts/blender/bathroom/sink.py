"""Le lavabo sur colonne de la salle de bain, contre le mur de gauche (dos au mur, la vasque regarde +x) : colonne tournée, vasque creusée
à rebord épais et dosseret, robinets de laiton, gobelet de brosses à dents, flacon de savon, cadre ovale de laiton du miroir (le verre reste dans le TSX).
Repère : celui du composant Sink (le pied de la colonne en (0.14, 0, 0))."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
CREAM, BRASS, BRASS_D = 0xfdf8f2, 0xd9b25a, 0xb98c3c
reset()
lathe_p('colonne', [(0.001, 0), (0.17, 0), (0.2, 0.012), (0.195, 0.035), (0.13, 0.075), (0.1, 0.16), (0.085, 0.3), (0.092, 0.45), (0.12, 0.6), (0.15, 0.7), (0.15, 0.78), (0.001, 0.78)], (0.14, 0, 0), CREAM, seg=32)
lathe_p('collier', [(0.1, 0.1), (0.108, 0.115), (0.1, 0.13)], (0.14, 0, 0), 0xf0e4d8, seg=28)
vasque = rbox('vasque', (0.46, 0.15, 0.66), (0.2, 0.82, 0), CREAM, r=0.07, seg=6)
carve(vasque, ell('cuvette', (0.19, 0.105, 0.265), (0.22, 0.935, 0), CREAM, seg=28))
rbox('dosseret', (0.04, 0.2, 0.66), (-0.005, 0.96, 0), CREAM, r=0.018, seg=4)
rbox('bourrelet', (0.05, 0.03, 0.62), (0.03, 0.89, 0), 0xf6ece2, r=0.012, seg=3)
cyl('bonde', 0.024, 0.012, (0.22, 0.832, 0), 0xeaf0f3, seg=14, bevel=0.003, kind='metal')
# le mélangeur : un col, un bec, deux manettes en croix (rose et bleue)
cyl('col', 0.02, 0.12, (0.02, 0.97, 0), BRASS, seg=12, bevel=0.004, kind='metal', r_top=0.016)
cyl('bec', 0.011, 0.13, (0.085, 1.03, 0), BRASS, rot=(0, 0, math.pi / 2), seg=10, kind='metal')
cyl('bec_b', 0.017, 0.03, (0.15, 1.015, 0), BRASS, seg=10, r_top=0.012, kind='metal')
for i, z in enumerate((-0.13, 0.13)):
    cyl('manette_p', 0.014, 0.05, (0.04, 0.92, z), BRASS, seg=10, kind='metal')
    rbox('manette_b', (0.05, 0.016, 0.016), (0.04, 0.955, z), 0xeaf0f3, r=0.006, seg=3, kind='metal')
    cyl('manette_t', 0.02, 0.014, (0.04, 0.968, z), 0x9ccbe0 if i else 0xf2bcc6, seg=14, bevel=0.004)
# le gobelet bleu aux deux brosses, côté -z du rebord
cyl('gobelet', 0.04, 0.1, (0.34, 0.955, -0.275), 0x9ccbe0, seg=18, bevel=0.01, r_top=0.045)
for i, (x, t) in enumerate(((-0.012, 0.1), (0.014, -0.15))):
    link('brosse', (0.34 + x, 0.97, -0.275), (0.34 + x + math.sin(t) * 0.14 * -1, 0.97 + math.cos(t) * 0.14, -0.275), 0.0075, 0xeeb0bd if i else 0x8dbd9d, seg=8)
    rbox('poils', (0.02, 0.035, 0.016), (0.34 + x - math.sin(t) * 0.14, 0.97 + math.cos(t) * 0.14 + 0.015, -0.275), 0xfbf4ea, r=0.006, seg=3)
# le flacon de savon liquide à pompe, côté +z
cyl('flacon', 0.034, 0.11, (0.34, 0.955, 0.275), 0xee9fb0, seg=18, bevel=0.012, r_top=0.03)
cyl('flacon_e', 0.015, 0.03, (0.34, 1.025, 0.275), 0xf4e5c8, seg=10)
cyl('pompe', 0.008, 0.04, (0.34, 1.055, 0.275), 0xf4e5c8, seg=8)
rbox('pompe_t', (0.05, 0.014, 0.014), (0.36, 1.078, 0.275), 0xf4e5c8, r=0.005, seg=3)
# un savon rose sur le rebord, côté mur, et une serviette de main pliée sur le bord de la vasque
rbox('savon', (0.07, 0.03, 0.045), (0.3, 0.9, 0.06), 0xf6c6cf, r=0.013, seg=4)
# le cadre ovale du miroir : un jonc de laiton, un second filet plus fin, deux vis de fixation (le verre est dans le TSX)
ellipse_ring('cadre', 0.052, 2.1, 0, 0.504, 0.36, 0.024, BRASS, plane='yz', n=36, seg=8, kind='metal')
ellipse_ring('cadre2', 0.046, 2.1, 0, 0.535, 0.385, 0.012, BRASS_D, plane='yz', n=36, seg=6, kind='metal')
for y in (2.6, 1.6):
    ell('vis', (0.02, 0.02, 0.02), (0.045, y + (0.02 if y > 2 else 0), 0), BRASS_D, seg=10)
n = export(os.path.join(OUT, 'sink.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.25)
print('sink', n, 'faces')

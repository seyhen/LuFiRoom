"""La petite table de rotin sous le phonographe (plateau à y = 0,72, origine : le centre au sol) : un plateau rond au bord roulé et
creusé, une ceinture tressée, trois pieds galbés évasés cerclés d'un jonc, un plateau de rangement bas, une pochette de disques
rouille dessous. Le phonographe (TSX) se pose sur le plateau."""
import os
from _lib import *
reset()
top = 0.72
lathe('plateau', [(0.001, 0), (0.31, 0), (0.335, 0.01), (0.352, 0.026), (0.35, 0.042), (0.335, 0.05), (0.322, 0.04), (0.31, 0.036), (0.001, 0.036)], (0, top - 0.04, 0), HONEY, seg=40, kind='knit')
lathe('ceinture', [(0.3, 0.0), (0.312, 0.01), (0.312, 0.035), (0.3, 0.045), (0.296, 0.02)], (0, top - 0.09, 0), HONEY_D, seg=40, kind='knit')
for i in range(3):
    a = i * 2 * PI / 3 + 0.5
    c, s = math.cos(a), math.sin(a)
    P = lambda r, y: (c * r, y, -s * r)
    tube('pied', [P(0.2, top - 0.08), P(0.215, 0.55), P(0.235, 0.34), P(0.255, 0.1), P(0.27, 0.0)], 0.03, HONEY_D, seg=10, steps=4, kind='knit', r_end=0.022)
    tube('renflement', [P(0.195, top - 0.07), P(0.205, top - 0.2)], 0.042, HONEY, seg=10, steps=2, kind='knit', r_end=0.03)
    ell('sabot', (0.03, 0.012, 0.03), P(0.27, 0.012), HONEY, seg=8)
# les jonc de cerclage entre les pieds, à deux hauteurs
torus('jonc', 0.23, 0.012, (0, 0.36, 0), HONEY, seg=40, minor=6, kind='knit')
lathe('rangement', [(0.001, 0), (0.2, 0), (0.225, 0.012), (0.225, 0.028), (0.2, 0.04), (0.001, 0.036)], (0, 0.2, 0), HONEY, seg=32, kind='knit')
# sous le plateau : une pochette de disques posée à plat sur le plateau bas
rbox('pochette', (0.24, 0.012, 0.24), (0, 0.246, 0), RUST, r=0.005, seg=2, rot=(0, 0.3, 0), kind='fabric')
rbox('pochette2', (0.24, 0.01, 0.24), (0, 0.258, 0), CREAM, r=0.005, seg=2, rot=(0, 0.1, 0), kind='fabric')
print('rattan', export(os.path.join(OUT, 'rattan.glb'), bake=BAKE if BAKE == 0 else 128, bake_ao=0.3, normal=0.6, pattern=0.5), 'faces')

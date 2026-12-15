"""Le fauteuil à oreilles du café, version « meuble gummy » : assise en coussin gonflé, dossier capitonné (creux et coussins en losange),
oreilles et accoudoirs roulés, passepoil. Formes propres (rbox à gros congés, ellipsoïdes, jonc) sans remaillage ni grain.
Les pieds tournés, les boutons de laiton, les coussins et le plaid restent dans Armchair.tsx."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
import gummy

WINE, WINE_L, WINE_D, PIPE = 0x8e2f3a, 0xa8404d, 0x6e2230, 0x5a1a26
PI2 = math.pi / 2
reset()
# la caisse : socle bas, avec son passepoil sur le dessus et le long du bas
rbox('base', (0.94, 0.30, 0.86), (0, 0.35, 0.02), WINE, r=0.12, seg=6, kind='fabric')
cyl('pp_av', 0.026, 0.62, (0, 0.235, 0.415), PIPE, rot=(0, 0, PI2), seg=12)
for s in (-1, 1):
    cyl('pp_c', 0.026, 0.56, (s * 0.435, 0.235, 0.02), PIPE, rot=(PI2, 0, 0), seg=12)
# l'assise : un gros coussin gonflé, avec son jonc
rbox('coussin', (0.72, 0.22, 0.72), (0, 0.585, 0.09), WINE_L, r=0.1, seg=6, kind='fabric')
cyl('pp_cous', 0.024, 0.50, (0, 0.664, 0.425 + 0.09 - 0.09 + 0.0), PIPE, rot=(0, 0, PI2), seg=12)
# le dossier : un fond creux, des coussins en losange qui se touchent, un gros rouleau en haut
rbox('dossier', (0.92, 1.04, 0.24), (0, 0.97, -0.33), WINE_D, r=0.1, seg=6)
rows = [(0.64, (-0.2, 0.2)), (0.81, (-0.4, 0, 0.4)), (0.98, (-0.2, 0.2)), (1.15, (-0.4, 0, 0.4)), (1.32, (-0.2, 0.2))]
for y, xs in rows:
    for x in xs:
        w = 0.17 if abs(x) < 0.39 else 0.11
        sx = (x * 1.0) if abs(x) < 0.39 else x * 1.0
        ell('capiton', (w, 0.15, 0.06), (sx, y, -0.2), WINE_L, seg=18)
ell('sommet', (0.5, 0.11, 0.16), (0, 1.5, -0.33), WINE, seg=22)
# les oreilles : deux ailes bombées qui avancent
for s in (-1, 1):
    rbox('oreille', (0.16, 0.68, 0.5), (s * 0.43, 0.96, -0.12), WINE, r=0.07, rot=(0, s * -0.18, 0), seg=6)
    ell('epaule', (0.15, 0.13, 0.17), (s * 0.40, 1.4, -0.31), WINE, seg=16)
    ell('oreille_haut', (0.09, 0.08, 0.25), (s * 0.43, 1.3, -0.12), WINE, rot=(0, s * -0.18, 0), seg=16)
    # accoudoir : un bloc, un gros rouleau, la volute de face
    rbox('accoudoir', (0.2, 0.34, 0.84), (s * 0.46, 0.62, 0.02), WINE, r=0.08, seg=6)
    cyl('rouleau', 0.125, 0.82, (s * 0.46, 0.81, 0.02), WINE_L, rot=(PI2, 0, 0), seg=20)
    ell('bout_r', (0.125, 0.125, 0.05), (s * 0.46, 0.81, 0.43), WINE_L, seg=18)
    torus('volute', 0.088, 0.026, (s * 0.46, 0.81, 0.462), WINE, rot=(PI2, 0, 0), seg=24, minor=8)
    ell('boss', (0.04, 0.04, 0.03), (s * 0.46, 0.81, 0.485), WINE_D, seg=12)
for o in gummy._objs if False else []:
    pass
n = export(os.path.join(os.path.dirname(__file__), '../../../public/models/cafe/armchair.glb'), bake=256, normal=0.5, pattern=0.35)
print('armchair', n, 'faces')

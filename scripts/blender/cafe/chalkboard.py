"""L'ardoise du menu, passe 4b : cadre de noyer mouluré (corniche double, baguette intérieure), tablette à craies avec trois craies et une éponge-feutre, rivets et plaque de laiton ;
un seul modèle. Origine : le centre de l'ardoise ; le texte peint reste dans Chalkboard.tsx."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _bar import *

WAL, WAL_D, WAL_L, BRASS = 0x86502f, 0x56301d, 0xa46438, 0xe8b040
reset()
rbox('fond', (1.6, 1.0, 0.06), (0, 0, 0), 0x2f3a3a, r=0.01, seg=2, kind='stone')
for y in (-0.485, 0.485):
    rbox('traverse', (1.66, 0.13, 0.12), (0, y, 0.005), WAL, r=0.06, seg=6, kind='wood')
for x in (-0.77, 0.77):
    rbox('montant', (0.13, 0.9, 0.12), (x, 0, 0.005), WAL, r=0.06, seg=6, kind='wood_v')
rbox('corniche', (1.78, 0.09, 0.16), (0, 0.6, 0.015), WAL_D, r=0.04, seg=5, kind='wood')
rbox('corniche2', (1.62, 0.05, 0.12), (0, 0.67, 0.015), WAL, r=0.025, seg=4, kind='wood')
for s in (-1, 1):
    ell('fleuron', (0.065, 0.065, 0.065), (s * 0.87, 0.65, 0.015), BRASS, seg=14, kind='metal')
    for y in (0.485, -0.485):
        ell('rivet', (0.034, 0.034, 0.034), (s * 0.77, y, 0.072), BRASS, seg=10, kind='metal')
rbox('plaque', (0.46, 0.08, 0.016), (0, 0.485, 0.072), BRASS, r=0.008, kind='metal')
rbox('tablette', (1.5, 0.08, 0.2), (0, -0.59, 0.11), WAL, r=0.035, seg=5, kind='wood')
rbox('lèvre', (1.5, 0.06, 0.04), (0, -0.52, 0.2), WAL_L, r=0.018, seg=3, kind='wood')
for x, c, ln in ((-0.55, 0xf6ead6, 0.14), (-0.4, 0xf08aa8, 0.12), (-0.28, 0x8fd8c6, 0.07)):
    cyl('craie', 0.028, ln, (x, -0.5, 0.11), c, rot=(0, 0, math.pi / 2), seg=12, bevel=0.005)
rbox('éponge_bois', (0.2, 0.05, 0.1), (0.45, -0.495, 0.11), 0xa46438, r=0.02, kind='wood')
rbox('éponge_feutre', (0.2, 0.04, 0.1), (0.45, -0.532, 0.11), 0x25365e, r=0.015)
n = export(os.path.join(OUT, 'chalkboard.glb'), bake=bk(256), pattern=0.3)
print('chalkboard', n, 'faces')

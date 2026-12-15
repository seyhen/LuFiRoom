"""Les rideaux de velours de la fenêtre : deux drapés aux plis ronds, retenus par une embrasse dorée à gland, et la cantonnière festonnée
à galon et franges. Repère : le centre de la fenêtre (x = 0.9), pied au sol, z = -2.86 à l'origine."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
VEL, VEL_D, VEL_L, GOLD = 0x8e2f3a, 0x6a1f2a, 0xa43f4b, 0xe2b25a
PI2 = math.pi / 2
reset()
for side in (-1, 1):
    X0 = side * 1.62
    for i in range(5):
        x = X0 + side * i * 0.075
        z = (i % 2) * 0.035
        col = (VEL_L if i == 0 else VEL_D if i % 2 else VEL)
        # chaque pli : un haut large qui tombe jusqu'à l'embrasse, un bas évasé qui s'ouvre
        ell('pli_haut', (0.085 + (i % 2) * 0.012, 0.78, 0.065), (x - side * 0.01 * i, 2.78, z), col, rot=(0, 0, side * (0.015 + i * 0.01)), seg=14, kind='fabric')
        ell('pli_bas', (0.11 + (i % 2) * 0.015, 0.55, 0.07), (x + side * (0.03 + i * 0.012), 1.7, z), col, rot=(0, 0, side * (-0.04)), seg=14, kind='fabric')
    # l'embrasse : un cordon d'or noué autour du drapé, et son gland
    cx = X0 + side * 0.15
    pts = [(cx + 0.22 * math.cos(a) , 2.04 + (0.0), 0.045 + 0.1 * math.sin(a)) for a in [math.tau * k / 16 for k in range(17)]]
    tube('embrasse', pts, 0.02, GOLD, seg=8, kind='fabric')
    ell('noeud', (0.045, 0.045, 0.04), (cx + side * 0.2, 2.04, 0.15), GOLD, seg=10, kind='fabric')
    ell('gland_tete', (0.03, 0.035, 0.03), (cx + side * 0.2, 1.9, 0.15), GOLD, seg=10, kind='fabric')
    lathe('gland', [(0.0001, 0.0), (0.03, 0.01), (0.045, 0.06), (0.05, 0.12), (0.0001, 0.12)], (cx + side * 0.2, 1.72, 0.15), GOLD, seg=12, kind='fabric') if False else None
    lathe('gland', [(0.0001, 0.0), (0.045, 0.0), (0.05, 0.06), (0.03, 0.15), (0.0001, 0.15)], (cx + side * 0.2, 1.74, 0.15), GOLD, seg=12, kind='fabric')
# la cantonnière : un coffre bas, huit festons, un galon d'or, des franges
rbox('cantonniere', (3.7, 0.2, 0.14), (0, 3.57, -0.02), VEL, r=0.05, seg=5, kind='fabric')
for i in range(9):
    x = -1.85 + 0.0 + i * (3.5 / 8) - 0.0 + 0.0 - 0.0
    ell('feston', (0.2, 0.085, 0.065), (-1.75 + i * 0.4375, 3.43, 0.03), VEL_L if i % 2 else VEL, seg=16, kind='fabric')
    cyl('frange', 0.012, 0.09, (-1.75 + i * 0.4375, 3.33, 0.03), GOLD, seg=6, kind='fabric')
rbox('galon', (3.75, 0.035, 0.16), (0, 3.68, -0.01), GOLD, r=0.012, seg=3, kind='metal')
for s in (-1, 1):
    ell('rosette', (0.06, 0.06, 0.03), (s * 1.75, 3.57, 0.07), GOLD, seg=12, kind='metal')
print('curtains', export(OUT + 'curtains.glb', bake=BK(256), normal=0.5, pattern=0.35))

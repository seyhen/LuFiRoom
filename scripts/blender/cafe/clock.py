"""L'horloge comtoise, passe 4b : coffre à porte vitrée cerclée, tête en arche à colonnettes de laiton et couronne de perles, plinthe à boules ; un seul modèle.
Origine : le pied du coffre. Aiguilles, balancier, cadran peint et vitre restent dans Clock.tsx."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _bar import *

WAL, WAL_D, WAL_L, BRASS, BURG = 0x86502f, 0x56301d, 0xa46438, 0xe8b040, 0x8e2f3a
reset()
rbox('plinthe', (0.46, 0.13, 0.19), (0, 0.065, 0.095), WAL_D, r=0.05, seg=5, kind='wood')
rbox('moulure', (0.5, 0.06, 0.21), (0, 0.145, 0.105), WAL, r=0.025, seg=4, kind='wood')
for s in (-1, 1):
    ell('boule_pied', (0.045, 0.045, 0.045), (s * 0.17, 0.0, 0.1), BRASS, seg=12, kind='metal')
for x in (-0.175, 0.175):
    rbox('montant', (0.075, 0.62, 0.16), (x, 0.42, 0.08), WAL, r=0.035, seg=5, kind='wood_v')
for y in (0.17, 0.68):
    rbox('traverse', (0.42, 0.08, 0.16), (0, y, 0.08), WAL, r=0.03, seg=5, kind='wood')
rbox('fond', (0.34, 0.56, 0.05), (0, 0.42, 0.03), BURG, r=0.01, seg=2)
# le cadre de la porte vitrée, devant le balancier
for x in (-0.15, 0.15):
    rbox('porte_montant', (0.035, 0.52, 0.035), (x, 0.42, 0.165), WAL_L, r=0.015, seg=3, kind='wood')
for y in (0.17, 0.67):
    rbox('porte_traverse', (0.33, 0.035, 0.035), (0, y, 0.165), WAL_L, r=0.015, seg=3, kind='wood')
ell('poignée', (0.02, 0.03, 0.02), (0.13, 0.42, 0.195), BRASS, seg=10, kind='metal')
rbox('corniche', (0.5, 0.06, 0.21), (0, 0.74, 0.105), WAL, r=0.025, seg=4, kind='wood')
extrude('tête', arch_pts(0.42, 0.77, 0.93), 0.14, (0, 0, 0.077), WAL, r=0.05, seg=6, kind='wood')
extrude('tête_bord', arch_pts(0.48, 0.77, 0.93), 0.08, (0, 0, 0.04), WAL_D, r=0.035, seg=4, kind='wood')
for s in (-1, 1):
    lathe('colonnette', [(0.0001, 0), (0.03, 0), (0.036, 0.02), (0.026, 0.05), (0.03, 0.12), (0.04, 0.17), (0.036, 0.2), (0.0001, 0.2)], (s * 0.225, 0.76, 0.12), BRASS, seg=16, kind='metal')
beads('perle_couronne', (0, 0.93), 0.232, 0.15, math.pi - 0.15, 9, 0.02, 0.08, BRASS, kind='metal')
torus('lunette', 0.165, 0.02, (0, 0.93, 0.16), BRASS, rot=(math.pi / 2, 0, 0), seg=48, minor=10, kind='metal')
cyl('socle_fleuron', 0.045, 0.03, (0, 1.17, 0.077), BRASS, seg=16, bevel=0.01, kind='metal')
ell('fleuron', (0.042, 0.042, 0.042), (0, 1.205, 0.077), BRASS, seg=14, kind='metal')
rbox('plaque', (0.18, 0.05, 0.014), (0, 0.065, 0.2), BRASS, r=0.008, kind='metal')
ell('pendeloque', (0.045, 0.065, 0.045), (0, -0.09, 0.07), BRASS, seg=16, kind='metal')
cyl('tige', 0.014, 0.05, (0, -0.02, 0.07), BRASS, seg=10, kind='metal')
# la clef de remontage, accrochée à un clou de laiton planté dans le montant de droite, collée au bois
ell('clou', (0.02, 0.02, 0.02), (0.185, 0.66, 0.168), BRASS, seg=8, kind='metal')
rbox('ruban', (0.03, 0.14, 0.01), (0.185, 0.58, 0.168), BURG, r=0.004, seg=2)
torus('anneau', 0.04, 0.016, (0.185, 0.47, 0.172), BRASS, rot=(math.pi / 2, 0, 0), seg=28, minor=8, kind='metal')
cyl('tige_clef', 0.016, 0.14, (0.185, 0.36, 0.172), BRASS, seg=10, kind='metal')
rbox('panneton', (0.07, 0.04, 0.02), (0.21, 0.3, 0.172), BRASS, r=0.008, kind='metal')
n = export(os.path.join(OUT, 'clock.glb'), bake=bk(256), pattern=0.3)
print('clock', n, 'faces')

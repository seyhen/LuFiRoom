"""Le socle du tourne-disque : un coffre de noyer (bord de laiton, quatre pieds de caoutchouc), le plateau d'acier fixe en dessous du
disque, la fosse du plateau, le support du bras et le pied du pivot, les deux boutons de vitesse et une plaque de laiton. Le disque qui
tourne, le bras, la coque, la diode et le geste restent dans Desk.tsx. Repère : le centre du socle (le groupe `radio`) : la face avant regarde +z."""
import math
from _lib import *

reset()
WAL, WAL_L = 0x6b4430, 0x8a5e3a
rbox('coffre', (0.6, 0.1, 0.44), (0, 0.06, 0), WAL, r=0.03, seg=4, kind='wood')
rbox('bande', (0.604, 0.012, 0.444), (0, 0.028, 0), BRASS, r=0.005, seg=2, kind='metal')
rbox('dessus', (0.56, 0.008, 0.4), (0, 0.113, 0), WAL_L, r=0.003, seg=2, kind='wood')
for x, z in ((-0.25, -0.18), (0.25, -0.18), (-0.25, 0.18), (0.25, 0.18)):
    cyl('pied', 0.025, 0.012, (x, 0.006, z), INK, seg=12, r_top=0.022)
cyl('assiette', 0.19, 0.02, (-0.06, 0.12, 0), STEEL, seg=36, kind='metal')
torus('assiette_bord', 0.19, 0.006, (-0.06, 0.128, 0), BRASS, seg=36, minor=6, kind='metal')
cyl('pivot', 0.035, 0.03, (0.21, 0.125, -0.14), STEEL, seg=18, kind='metal')
cyl('pivot_bague', 0.04, 0.008, (0.21, 0.138, -0.14), BRASS, seg=18, kind='metal')
cyl('support', 0.008, 0.04, (0.21, 0.13, 0.11), STEEL, seg=8, kind='metal')
rbox('support_tete', (0.03, 0.008, 0.016), (0.21, 0.152, 0.11), STEEL, r=0.003, seg=2, kind='metal')
for x in (-0.24, -0.185):
    cyl('bouton', 0.017, 0.02, (x, 0.12, 0.18), CREAM, seg=14)
    cyl('bouton_c', 0.011, 0.004, (x, 0.132, 0.18), PRUSS, seg=12)
rbox('plaque', (0.08, 0.004, 0.025), (0.12, 0.1145, 0.19), BRASS, r=0.002, seg=1, kind='metal')
ell('voyant_bague', (0.014, 0.006, 0.014), (0.12, 0.116, 0.19), STEEL, seg=10, kind='metal')
save('turntable', bake=128)

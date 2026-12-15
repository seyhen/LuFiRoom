"""Le mannequin de couture : buste de toile écrue aux hanches, taille, poitrine et épaules d'une seule peau, col, pommeau de bois, tige de
chêne réglable à molette de laiton, pied rond sur trois patins, mètre ruban jaune noué à la taille, épingles à tête de couleur, une pelote
à épingles et une craie de tailleur sur le pied. Repère : le sol, le dos à -z (le devant regarde +z)."""
import math
from _lib import *

reset()
CALICO, CALICO_D = 0xf0e2c8, 0xdccdb0
# le pied : galette de chêne, collet tourné
lathe('pied', [(0.0001, 0), (0.2, 0), (0.22, 0.012), (0.22, 0.03), (0.18, 0.04), (0.06, 0.05), (0.035, 0.07), (0.0001, 0.07)], (0, 0, 0), OAK_D, seg=32, kind='wood')
for a in (0.5, 2.6, 4.7):
    ell('patin', (0.03, 0.012, 0.03), (math.cos(a) * 0.16, 0.006, math.sin(a) * 0.16), INK, seg=8)
cyl('tige', 0.016, 0.74, (0, 0.46, 0), OAK, seg=12, kind='wood')
lathe('molette', [(0.0001, 0), (0.028, 0.0), (0.03, 0.02), (0.02, 0.03), (0.0001, 0.03)], (0, 0.52, 0), BRASS, seg=14, kind='metal')
lathe('collet', [(0.0001, 0), (0.05, 0), (0.05, 0.03), (0.03, 0.04), (0.0001, 0.04)], (0, 0.78, 0), BRASS, seg=16, kind='metal')
# le buste : une jupe qui s'évase, hanches, taille fine, poitrine, épaules, col, d'une seule toile (lathe aplati devant/derrière)
prof = [(0.0001, 0.8), (0.16, 0.82), (0.2, 0.9), (0.185, 1.0), (0.145, 1.08), (0.15, 1.16), (0.185, 1.25), (0.2, 1.33), (0.19, 1.38), (0.15, 1.42), (0.07, 1.45), (0.0001, 1.46)]
o = lathe('buste', prof, (0, 0, 0), CALICO, seg=36, kind='fabric')
for v in o.data.vertices:
    v.co.y *= 0.66  # repère Blender : y = -z three : on aplatit le buste d'avant en arrière
cyl('cou', 0.042, 0.1, (0, 1.5, 0), CALICO_D, seg=14, kind='fabric')
ell('pommeau', (0.05, 0.05, 0.05), (0, 1.58, 0), OAK, seg=16, kind='wood')
cyl('pointe', 0.007, 0.06, (0, 1.64, 0), BRASS, seg=6, kind='metal')
# les coutures : une princesse de chaque côté, en relief léger (jonc de toile plus foncée)
for s in (-1, 1):
    tube_pts = [(s * 0.065, 1.38, 0.088), (s * 0.075, 1.28, 0.115), (s * 0.06, 1.17, 0.11), (s * 0.06, 1.08, 0.095), (s * 0.1, 0.98, 0.115)]
    sweep('couture', tube_pts, 0.005, CALICO_D, seg=6, sub=4, kind='fabric')
# le mètre ruban jaune noué à la taille et son bout qui pend
m = torus('metre', 0.154, 0.011, (0, 1.1, 0), OCHRE, rot=(0, 0, 0), seg=30, minor=6, kind='fabric')
for v in m.data.vertices:
    v.co.y *= 0.66

rbox('metre_bout', (0.026, 0.26, 0.006), (0.1, 0.97, 0.1), OCHRE, r=0.002, seg=2, kind='fabric', rot=(0, 0.6, 0))
for i in range(6):
    rbox('graduation', (0.026, 0.004, 0.0065), (0.1, 0.87 + i * 0.04, 0.1), INK, r=0.0005, seg=1, rot=(0, 0.6, 0))
# les épingles à tête de couleur dans la poitrine
for x, y, c in ((-0.08, 1.3, TERRA), (0.0, 1.24, PRUSS), (0.08, 1.31, BLUSH), (0.11, 1.22, OCHRE), (-0.12, 1.2, SAGE)):
    z = 0.126 * math.sqrt(max(0.0, 1 - (x / 0.19) ** 2)) + 0.012
    ell('epingle', (0.011, 0.011, 0.011), (x, y, z), c, seg=8)
    cyl('epingle_t', 0.0025, 0.03, (x, y, z - 0.012), STEEL, rot=(math.pi / 2, 0, 0), seg=5, kind='metal')
# sur le pied : une pelote à épingles de velours rouge et une craie de tailleur
ell('pelote', (0.04, 0.026, 0.04), (0.12, 0.078, 0.1), 0xb8434e, seg=14, kind='fabric')
for a in (0.3, 1.2, 2.1):
    cyl('pelote_epingle', 0.0025, 0.04, (0.12 + math.cos(a) * 0.015, 0.1, 0.1 + math.sin(a) * 0.015), STEEL, rot=(0.2 * math.sin(a), 0, -0.2 * math.cos(a)), seg=5, kind='metal')
rbox('craie', (0.06, 0.012, 0.035), (-0.12, 0.05, 0.12), 0x8fb0d8, r=0.005, seg=2, rot=(0, 0.5, 0))
save('dressform', bake=256)

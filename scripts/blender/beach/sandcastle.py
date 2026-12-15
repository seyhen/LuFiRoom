"""Le château de sable : un monticule humide, une enceinte crénelée, un donjon à créneaux, trois tourelles coiffées de cônes (formés au seau),
une porte voûtée, des meurtrières, des coquillages plantés, un fanion corail. Origine : le pied du donjon."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

SAND, SAND_W, SAND_D, SHELL, SHELLP, CORAL, TRIM = 0xf0d9a8, 0xe0c690, 0xd2b47c, 0xfde7da, 0xf7c3b4, 0xf08a76, 0xfaf6ef
reset()
# le socle humide, plus sombre
lathe('socle', [(0.0001, 0), (0.66, 0), (0.62, 0.05), (0.55, 0.13), (0.0001, 0.14)], (0, 0, 0), SAND_W, seg=32, kind='stone')
# l'enceinte : un mur épais, ses merlons
lathe('mur', [(0.5, 0.1), (0.56, 0.1), (0.54, 0.3), (0.47, 0.3)], (0, 0, 0), SAND, seg=40, kind='stone')
for i in range(16):
    a = i / 16 * math.tau
    rbox('merlon', (0.075, 0.07, 0.1), (math.cos(a) * 0.505, 0.335, math.sin(a) * 0.505), SAND, r=0.016, seg=2, rot=(0, -a + PI2 * 0 , 0), kind='stone')
# le donjon : un tronc de cône, son corniche et ses créneaux
lathe('donjon', [(0.0001, 0.1), (0.27, 0.1), (0.21, 0.5), (0.0001, 0.5)], (0, 0, 0), SAND, seg=32, kind='stone')
lathe('corniche', [(0.0001, 0.52), (0.255, 0.52), (0.255, 0.58), (0.22, 0.6), (0.0001, 0.6)], (0, 0, 0), SAND, seg=32, kind='stone')
for i in range(10):
    a = i / 10 * math.tau
    rbox('merlon', (0.085, 0.09, 0.11), (math.cos(a) * 0.235, 0.65, math.sin(a) * 0.235), SAND, r=0.02, seg=2, rot=(0, -a, 0), kind='stone')
# la porte voûtée et trois meurtrières
rbox('porte', (0.13, 0.19, 0.06), (0.0, 0.2, 0.245), SAND_D, r=0.03, seg=3, kind='stone')
ell('arche', (0.065, 0.05, 0.03), (0.0, 0.29, 0.245), SAND_D, seg=14, kind='stone')
for dx in (-0.1, 0.1):
    rbox('meurtriere', (0.028, 0.09, 0.04), (dx, 0.38, 0.215), SAND_D, r=0.008, seg=2)
# les tourelles : fût, couronne, cône
for i in range(3):
    a = i * 2.1 + 0.4
    cx, cz = math.cos(a) * 0.46, math.sin(a) * 0.46
    lathe('tour', [(0.0001, 0.08), (0.13, 0.08), (0.1, 0.48), (0.0001, 0.48)], (cx, 0, cz), SAND, seg=24, kind='stone')
    lathe('toit', [(0.0001, 0.45), (0.12, 0.45), (0.12, 0.5), (0.0001, 0.78)], (cx, 0, cz), SAND_W, seg=24, kind='stone')
    rbox('fenetre', (0.03, 0.06, 0.04), (cx + math.cos(a) * 0.1, 0.32, cz + math.sin(a) * 0.1), SAND_D, r=0.008, seg=2, rot=(0, -a + PI2, 0))
# des coquillages plantés dans le mur, un galet, des empreintes
for a, c, s in ((0.3, SHELL, 0.04), (1.1, SHELLP, 0.035), (2.7, SHELL, 0.035), (4.4, SHELLP, 0.04), (5.5, SHELL, 0.03)):
    ell('coquille', (s, s * 0.6, s * 0.25), (math.cos(a) * 0.565, 0.17, math.sin(a) * 0.565), c, rot=(0, -a + PI2, 0.3), seg=10)
for a in (0.9, 3.6):
    ell('galet', (0.035, 0.022, 0.03), (math.cos(a) * 0.5, 0.31, math.sin(a) * 0.5), 0x8f857f, seg=8)
# le fanion : une baguette, un petit drapeau corail à pointe
bar('mat', (0, 0.6, 0), (0, 0.98, 0), 0.007, TRIM, seg=6)
rbox('drapeau', (0.16, 0.09, 0.012), (0.085, 0.93, 0), CORAL, r=0.005, seg=2)
ell('pointe', (0.012, 0.012, 0.012), (0, 0.995, 0), CORAL, seg=6)
save('sandcastle', bake=256, normal=0.5, pattern=0.35, bake_ao=0.5)

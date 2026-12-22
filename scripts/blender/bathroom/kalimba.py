"""Le kalimba de la salle de bain (sa caisse, sans les lames) : une caisse de noyer clair aux coins très ronds, une table plus claire, un trou
de résonance rond cerclé de bois sombre, deux ouïes rondes au dos, un chevalet de laiton, la barre de maintien et ses vis, une fleur gravée
sous les lames, un cordon de poignet noué au bout. Les neuf lames restent dans Kalimba.tsx (elles tremblent sur le temps fort).
Repère : celui du kalimba avant son échelle (1,75) : le dessous de la caisse à y = 0, les lames vers +x depuis le chevalet."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
WOOD, TOP, DARK, BRASS, BRASS_D = 0xd4a56a, 0xe2bc86, 0x8f6644, 0xd9b25a, 0xb98c3c
reset()
rbox('caisse', (0.36, 0.07, 0.27), (0, 0.035, 0), WOOD, r=0.03, seg=5, kind='wood')
rbox('table', (0.34, 0.014, 0.25), (0, 0.0725, 0), TOP, r=0.012, seg=3, kind='wood')
# un filet sombre autour de la table (la marqueterie)
for z in (-0.118, 0.118):
    rbox('filet', (0.33, 0.004, 0.006), (0, 0.0795, z), DARK, r=0.002, seg=2)
for x in (-0.163, 0.163):
    rbox('filet', (0.006, 0.004, 0.23), (x, 0.0795, 0), DARK, r=0.002, seg=2)
# le trou de résonance : un fond noir enfoncé, un anneau de bois sombre qui le borde
cyl('trou', 0.05, 0.006, (0.08, 0.077, 0), 0x2a2026, seg=24)
torus('rosace', 0.055, 0.008, (0.08, 0.08, 0), DARK, seg=28, minor=6, kind='wood')
# une petite fleur gravée près du trou : cinq pétales et un cœur
for k in range(5):
    a = k / 5 * math.tau
    ell('petale', (0.012, 0.003, 0.007), (0.15 + math.cos(a) * 0.012, 0.0805, 0.085 + math.sin(a) * 0.012), 0xeeb0bd, rot=(0, -a, 0), seg=8)
ball('coeur', 0.006, (0.15, 0.081, 0.085), BRASS, seg=8)
# le chevalet (où les lames s'appuient), la barre de maintien et ses deux vis
rbox('chevalet', (0.022, 0.02, 0.23), (-0.09, 0.0885, 0), BRASS, r=0.008, seg=3, kind='metal')
rbox('barre', (0.018, 0.014, 0.24), (-0.125, 0.0855, 0), BRASS_D, r=0.006, seg=3, kind='metal')
for z in (-0.1, 0.1):
    cyl('vis', 0.008, 0.012, (-0.125, 0.096, z), BRASS, seg=10, bevel=0.002, kind='metal')
# le sillet arrière (une baguette de bois sombre sur laquelle reposent les talons des lames)
rbox('sillet', (0.016, 0.012, 0.22), (-0.15, 0.084, 0), DARK, r=0.005, seg=2, kind='wood')
# deux ouïes au dos, sur le flanc arrière, et le cordon de poignet noué à un œillet
for z in (-0.06, 0.06):
    cyl('ouie', 0.014, 0.006, (-0.181, 0.04, z), 0x2a2026, rot=(0, 0, math.pi / 2), seg=12)
cyl('oeillet', 0.008, 0.014, (0.181, 0.04, 0.09), BRASS, rot=(0, 0, math.pi / 2), seg=10, kind='metal')
sweep('cordon', [(0.185, 0.04, 0.09), (0.22, 0.03, 0.11), (0.25, 0.012, 0.07), (0.23, 0.008, 0.02), (0.19, 0.01, 0.04)], 0.005, 0xeeb0bd, seg=6, kind='knit')
ball('perle', 0.012, (0.25, 0.012, 0.07), 0x9ccbe0, seg=10)
n = export(os.path.join(OUT, 'kalimba.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.3)
print('kalimba', n, 'faces')

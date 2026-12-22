"""Le robinet col de cygne de la baignoire (sans les manettes, qui tournent dans Faucet.tsx) : une plaque de laiton ovale moulurée, deux
rosaces et leurs fûts, le corps du mélangeur, le grand col de cygne qui s'avance et plonge, son embout de chrome et son brise-jet ;
à côté, le crochet de laiton et la luffa qui sèche sur sa ficelle. Repère : MOUNT de Faucet.tsx (face du soubassement à z = 0)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
BRASS, BRASS_D, CHROME = 0xd9b25a, 0xb98c3c, 0xeaf0f3
SPOUT_Y, REACH = -0.1, 0.54
reset()
# la plaque : un stade de laiton sombre, un filet plus clair
rbox('plaque', (0.64, 0.12, 0.02), (0, 0, 0.012), BRASS_D, r=0.009, seg=4, kind='metal')
rbox('moulure', (0.6, 0.09, 0.01), (0, 0, 0.026), BRASS, r=0.008, seg=3, kind='metal')
for x in (-0.25, 0.25):
    cyl('rosace', 0.058, 0.02, (x, 0, 0.04), BRASS, rot=(math.pi / 2, 0, 0), seg=22, bevel=0.006, r_top=0.05, kind='metal')
    cyl('fut', 0.03, 0.05, (x, 0, 0.07), BRASS, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.004, kind='metal')
# le corps du mélangeur au milieu, le col qui en sort
cyl('corps', 0.055, 0.05, (0, 0, 0.045), BRASS, rot=(math.pi / 2, 0, 0), seg=20, bevel=0.01, r_top=0.045, kind='metal')
torus('bague', 0.043, 0.008, (0, 0, 0.072), BRASS_D, rot=(math.pi / 2, 0, 0), seg=20, minor=6, kind='metal')
sweep('col', [(0, 0, 0.06), (0, 0, 0.2), (0, 0.05, 0.36), (0, 0.085, 0.47), (0, 0.04, REACH), (0, -0.04, REACH), (0, SPOUT_Y + 0.02, REACH)], 0.023, BRASS, seg=14, sub=7, kind='metal')
torus('collier', 0.025, 0.007, (0, 0.0, 0.2), BRASS_D, rot=(math.pi / 2, 0, 0), seg=16, minor=6, kind='metal')
cyl('embout', 0.03, 0.04, (0, SPOUT_Y, REACH), CHROME, seg=16, bevel=0.006, r_top=0.026, kind='metal')
cyl('brise_jet', 0.022, 0.008, (0, SPOUT_Y - 0.022, REACH), 0x9aa6ac, seg=12)
# le crochet de laiton et la luffa : platine, tige, ficelle, la luffa et sa boucle
cyl('platine', 0.03, 0.014, (0.4, 0.03, 0.015), BRASS, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.003, kind='metal')
link('tige', (0.4, 0.03, 0.02), (0.4, 0.045, 0.085), 0.008, BRASS, seg=8)
ball('bout', 0.013, (0.4, 0.047, 0.088), BRASS, seg=10)
link('ficelle', (0.4, 0.035, 0.08), (0.4, -0.04, 0.075), 0.003, 0xf4ecdc, seg=5)
ell('luffa', (0.045, 0.1, 0.038), (0.4, -0.13, 0.075), 0xe8c36a, seg=18, kind='knit')
for y in (-0.08, -0.13, -0.18):
    torus('cote', 0.04 if y != -0.13 else 0.046, 0.006, (0.4, y, 0.075), 0xd4ad55, seg=16, minor=5, kind='knit')
n = export(os.path.join(OUT, 'faucet.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.2)
print('faucet', n, 'faces')

"""Le phonographe à pavillon, sans ce qui bouge (origine : le pied du coffret ; le disque, la manivelle et le pavillon restent en TSX,
le pavillon dans horn.py) : un coffret de noyer verni à panneaux moulurés, colonnettes d'angle et pieds en boule, couvercle à moulure,
plaque de laiton de la marque, plateau de feutre vert, la colonne du pavillon et son coude, le bras de lecture et son diaphragme, une
boîte d'aiguilles en fer-blanc ouverte sur le couvercle."""
import os
from _lib import *
reset()
LAC, LAC_L, LAC_D = 0x6e3a26, 0x7e4630, 0x56301e
# le coffret : la caisse, un socle mouluré, les panneaux en relief sur les quatre faces
rbox('caisse', (0.6, 0.2, 0.5), (0, 0.2, 0), LAC, r=0.03, seg=4, kind='wood')
rbox('socle', (0.65, 0.04, 0.55), (0, 0.105, 0), LAC_D, r=0.018, seg=3, kind='wood')
for sx in (-1, 1):
    rbox('panneau', (0.012, 0.13, 0.38), (sx * 0.302, 0.2, 0), LAC_L, r=0.01, seg=3, kind='wood')
for sz in (-1, 1):
    rbox('panneau', (0.48, 0.13, 0.012), (0, 0.2, sz * 0.252), LAC_L, r=0.01, seg=3, kind='wood')
# les colonnettes d'angle tournées
for sx in (-1, 1):
    for sz in (-1, 1):
        lathe('colonnette', [(0.001, 0), (0.022, 0), (0.026, 0.02), (0.018, 0.05), (0.02, 0.1), (0.018, 0.15), (0.026, 0.18), (0.022, 0.2), (0.001, 0.2)], (sx * 0.3, 0.1, sz * 0.25), LAC_D, seg=14, kind='wood')
        ell('pied', (0.04, 0.05, 0.04), (sx * 0.26, 0.05, sz * 0.21), LAC_D, seg=14, kind='wood')
# le couvercle fixe, à moulure, la ceinture de laiton
rbox('couvercle', (0.66, 0.035, 0.56), (0, 0.318, 0), LAC_D, r=0.016, seg=3, kind='wood')
rbox('moulure', (0.63, 0.018, 0.53), (0, 0.297, 0), LAC_L, r=0.008, seg=2, kind='wood')
# la plaque de laiton de la marque, face à la caméra (+x), ses deux vis
rbox('plaque', (0.012, 0.07, 0.2), (0.313, 0.2, 0), BRASS, r=0.008, seg=3, kind='metal')
for z in (-0.085, 0.085):
    ell('vis', (0.006, 0.01, 0.01), (0.32, 0.2, z), 0xb88a36, seg=8)
# la plaque de la manivelle sur le flanc +z
cyl('rosace', 0.035, 0.012, (0, 0.22, 0.262), BRASS, rot=(PI / 2, 0, 0), seg=18, kind='metal')
# le plateau : le feutre vert, son bord de laiton (le disque tourne dessus en TSX, à y = 0,37)
cyl('plateau', 0.22, 0.022, (0, 0.347, 0), PLAID, seg=40, kind='fabric')
torus('bord', 0.222, 0.006, (0, 0.356, 0), BRASS, seg=40, minor=6, kind='metal')
# la colonne du pavillon : un fût de laiton, une bague, le coude (le pavillon part de là en TSX)
lathe('colonne', [(0.001, 0), (0.05, 0), (0.05, 0.012), (0.036, 0.03), (0.03, 0.15), (0.04, 0.17), (0.04, 0.19), (0.001, 0.19)], (-0.2, 0.335, 0), BRASS, seg=18, kind='metal')
ell('coude', (0.065, 0.065, 0.065), (-0.2, 0.57, 0), 0xd8aa4a, seg=18, kind='metal')
torus('bague', 0.045, 0.01, (-0.2, 0.52, 0), 0xb88a36, seg=18, minor=6)
# le bras de lecture : du pied de colonne au diaphragme posé sur le disque
link('bras', (-0.2, 0.42, 0.05), (0.07, 0.43, 0.15), 0.012, 0xd8aa4a, seg=10, kind='metal')
cyl('pivot', 0.025, 0.03, (-0.2, 0.42, 0.05), BRASS, seg=14, kind='metal')
cyl('diaphragme', 0.034, 0.022, (0.08, 0.41, 0.15), BRASS, rot=(0, 0, 0.35), seg=20, kind='metal')
cyl('mica', 0.024, 0.024, (0.088, 0.412, 0.15), 0xe8e4d6, rot=(0, 0, 0.35), seg=18)
link('aiguille', (0.085, 0.39, 0.15), (0.085, 0.375, 0.15), 0.003, STEEL, seg=6)
# la boîte d'aiguilles ouverte sur le couvercle, devant
rbox('boite', (0.06, 0.018, 0.045), (0.24, 0.345, 0.19), 0xc8553d, r=0.006, seg=2, kind='metal')
rbox('boite_c', (0.06, 0.006, 0.045), (0.24, 0.36, 0.145), 0xc8553d, r=0.003, seg=2, rot=(-0.9, 0, 0), kind='metal')
for k in range(5):
    link('aiguilles', (0.22 + k * 0.009, 0.356, 0.185), (0.225 + k * 0.009, 0.358, 0.2), 0.002, STEEL, seg=4)
print('phonograph', export(os.path.join(OUT, 'phonograph.glb'), bake=512, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

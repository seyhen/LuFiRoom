"""La valise ouverte sur son porte-bagages pliant : couvercle doublé de velours à poche, pulls pliés, écharpe roulée à franges,
appareil photo, carte et passeport. Repère : le pied du porte-bagages, la valise ouverte vers +z, le couvercle vers -z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
LEATHER, LEATHER_D, VELVET, VELVET_D = 0x8a5a3a, 0x5e3a26, 0x8e2f3a, 0x6a1f2a
MAHO_D, GOLD, MUST, WOOL, NAVY, IRON, CREAM = 0x5a2418, 0xe2b25a, 0xd9a441, 0xe8dcc6, 0x2c3f6b, 0x2a2730, 0xf3e6cf
PI2 = math.pi / 2
Y0 = 0.57
TILT = 0.55
reset()
# le porte-bagages : deux X de bois sur les côtés, deux sangles de velours
for x in (-0.32, 0.32):
    for s in (-1, 1):
        cyl('jambe', 0.018, 0.64, (x, 0.28, 0), MAHO_D, rot=(s * 0.45, 0, 0), seg=10, kind='wood')
    cyl('axe', 0.014, 0.05, (x, 0.28, 0), GOLD, rot=(0, 0, PI2), seg=8, kind='metal')
    cyl('traverse', 0.016, 0.34, (x, 0.58, 0), MAHO_D, rot=(PI2, 0, 0), seg=8, kind='wood') if False else None
for z in (-0.15, 0.15):
    rbox('sangle', (0.74, 0.024, 0.05), (0, 0.55, z), VELVET, r=0.011, seg=3, kind='fabric')
# la valise : caisse de cuir, lisse de laiton, doublure, coins
rbox('caisse', (0.8, 0.14, 0.5), (0, Y0 + 0.07, 0), LEATHER, r=0.05, seg=5, kind='leather')
rbox('doublure', (0.72, 0.02, 0.42), (0, Y0 + 0.142, 0), VELVET_D, r=0.008, seg=3, kind='fabric')
for s in (-1, 1):
    rbox('liseré', (0.04, 0.15, 0.51), (s * 0.24, Y0 + 0.07, 0), LEATHER_D, r=0.016, seg=3, kind='leather')
    for t in (-1, 1):
        ell('coin', (0.032, 0.032, 0.032), (s * 0.385, Y0 + 0.01, t * 0.235), GOLD, seg=10, kind='metal')
ell('serrure', (0.03, 0.025, 0.012), (0, Y0 + 0.09, 0.255), GOLD, seg=10, kind='metal')
# le couvercle grand ouvert vers l'arrière
hy, hz = Y0 + 0.14, -0.25
cs, sn = math.cos(TILT), math.sin(TILT)
lid = lambda u, v, n: (u, hy + v * cs + n * sn, hz - v * sn + n * cs)
rbox('couvercle', (0.8, 0.5, 0.05), lid(0, 0.25, 0), LEATHER, r=0.04, rot=(-TILT, 0, 0), seg=5, kind='leather')
rbox('lid_doublure', (0.72, 0.42, 0.02), lid(0, 0.26, 0.03), VELVET, r=0.01, rot=(-TILT, 0, 0), seg=3, kind='fabric')
rbox('poche', (0.32, 0.15, 0.02), lid(-0.14, 0.16, 0.05), VELVET_D, r=0.008, rot=(-TILT, 0, 0), seg=3, kind='fabric')
rbox('rabat', (0.34, 0.03, 0.026), lid(-0.14, 0.235, 0.052), VELVET_D, r=0.01, rot=(-TILT, 0, 0), seg=3, kind='fabric')
for s in (-1, 1):
    rbox('sangle_lid', (0.04, 0.5, 0.054), lid(s * 0.24, 0.25, 0), LEATHER_D, r=0.015, rot=(-TILT, 0, 0), seg=3, kind='leather')
# les affaires : pulls pliés, écharpe roulée et ses franges, carte, passeport, appareil photo
rbox('pull', (0.36, 0.1, 0.38), (-0.18, Y0 + 0.2, 0.02), MUST, r=0.048, seg=5, kind='knit')
rbox('pull2', (0.32, 0.09, 0.34), (-0.17, Y0 + 0.285, 0.03), WOOL, r=0.042, rot=(0, 0.12, 0), seg=5, kind='knit')
rbox('carte', (0.2, 0.012, 0.14), (-0.15, Y0 + 0.342, 0.06), CREAM, r=0.004, rot=(0, 0.5, 0), seg=2, kind='fabric')
rbox('passeport', (0.07, 0.014, 0.1), (-0.12, Y0 + 0.356, 0.07), VELVET, r=0.006, rot=(0, 0.2, 0), seg=2, kind='leather')
ex, ey, ez, ea = 0.2, Y0 + 0.205, 0.12, 0.3
cyl('echarpe', 0.06, 0.3, (ex, ey, ez), NAVY, rot=(PI2, ea, 0), seg=16, kind='knit') if False else None
cyl('echarpe', 0.06, 0.3, (ex, ey, ez), NAVY, rot=(0, 0, PI2 if False else 0), seg=16, kind='knit') if False else None
cyl('echarpe', 0.062, 0.3, (ex, ey, ez), NAVY, rot=(PI2, 0, ea), seg=16, kind='knit') if False else None
cyl('echarpe', 0.062, 0.3, (ex, ey, ez), NAVY, rot=(0, 0, PI2), seg=16, kind='knit')
for z in (-0.07, 0.07):
    cyl('echarpe_ray', 0.0635, 0.03, (ex + 0.0 + 0.0, ey, ez), MUST, rot=(0, 0, PI2), seg=16, kind='knit') if False else None
for dx in (-0.07, 0.07):
    cyl('echarpe_ray', 0.0635, 0.03, (ex + dx, ey, ez), MUST, rot=(0, 0, PI2), seg=16, kind='knit')
for s in (-1, 1):
    for k in (-0.035, 0, 0.035):
        cyl('frange', 0.007, 0.07, (ex + s * 0.17, ey - 0.03, ez + k), NAVY, rot=(0, 0, PI2), seg=5, kind='knit')
rbox('appareil', (0.16, 0.09, 0.06), (0.17, Y0 + 0.2, -0.1), IRON, r=0.02, seg=4, kind='metal')
rbox('appareil_dessus', (0.164, 0.03, 0.064), (0.17, Y0 + 0.235, -0.1), 0xc9ccd2, r=0.012, seg=3, kind='metal')
cyl('objectif', 0.036, 0.05, (0.17, Y0 + 0.2, -0.05), IRON, rot=(PI2, 0, 0), seg=16, kind='metal')
cyl('objectif_verre', 0.026, 0.006, (0.17, Y0 + 0.2, -0.023), 0x6a8ab8, rot=(PI2, 0, 0), seg=14, kind='metal')
ell('declencheur', (0.012, 0.01, 0.012), (0.21, Y0 + 0.255, -0.1), GOLD, seg=8, kind='metal')
print('opensuitcase', export(OUT + 'opensuitcase.glb', bake=BK(256), normal=0.5, pattern=0.35))

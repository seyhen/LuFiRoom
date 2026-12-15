"""Le fauteuil club du gardien : caisse de cuir cognac, assise bombée, dossier capitonné incliné (boutons de laiton dans les creux),
deux accoudoirs roulés à volutes, passepoil et clous de tapissier, quatre pieds de chêne tournés ; une couverture rayée marine et crème
jetée sur l'accoudoir droit, bordée de rouge. Il regarde vers +z ; pied au sol, centré."""
from _lib import *
COG, DARK, DEEP = 0xb8663f, 0x84472c, 0x6a3722
WNAVY, WCREAM, WRED = 0x2b4a6f, 0xf0e6cc, 0xc4483f
NAIL = 0xd9b45a
reset()
# la caisse sombre et l'assise bombée
rbox('cadre', (0.94, 0.28, 0.84), (0, 0.36, 0.02), DEEP, r=0.1, seg=5, kind='leather')
rbox('assise', (0.74, 0.18, 0.72), (0, 0.55, 0.07), COG, r=0.08, seg=5, kind='leather')
ell('bombe', (0.33, 0.06, 0.3), (0, 0.62, 0.05), COG, seg=22, kind='leather')
ell('ourlet', (0.38, 0.07, 0.06), (0, 0.5, 0.44), DARK, seg=18, kind='leather')
# le dossier incliné, son rouleau de tête
rbox('dossier', (1.0, 0.92, 0.24), (0, 0.86, -0.38), COG, r=0.1, seg=5, rot=(-0.12, 0, 0), kind='leather')
ell('rouleau_tete', (0.5, 0.085, 0.11), (0, 1.32, -0.43), DARK, seg=20, kind='leather')
# les creux du capitonnage : un bouton de laiton posé au fond de chacun
def bz(y): return -0.38 - 0.12 * (y - 0.86) + 0.118
for x, y in [(-0.26, 1.08), (0, 1.08), (0.26, 1.08), (-0.13, 0.93), (0.13, 0.93), (-0.26, 0.78), (0, 0.78), (0.26, 0.78)]:
    ell('creux', (0.05, 0.05, 0.02), (x, y, bz(y) - 0.006), DEEP, rot=(-0.12, 0, 0), seg=12, kind='leather')
    ell('bouton', (0.02, 0.02, 0.013), (x, y, bz(y) + 0.004), NAIL, rot=(-0.12, 0, 0), seg=10, kind='metal')
# les losanges de cuir entre les boutons : coussinets légers
for x, y in [(-0.13, 1.08), (0.13, 1.08), (0, 0.93), (-0.26, 0.93), (0.26, 0.93), (-0.13, 0.78), (0.13, 0.78)]:
    ell('coussinet', (0.075, 0.07, 0.03), (x, y, bz(y) + 0.02), COG, rot=(-0.12, 0, 0), seg=12, kind='leather')
# les accoudoirs : un corps, un rouleau, une volute devant, des clous le long du flanc
for s in (-1, 1):
    rbox('accoudoir', (0.2, 0.28, 0.82), (s * 0.47, 0.58, 0.02), COG, r=0.08, seg=5, kind='leather')
    cyl('rouleau', 0.085, 0.84, (s * 0.47, 0.76, 0.02), COG, rot=(PI2, 0, 0), seg=18, kind='leather')
    ell('bout', (0.1, 0.1, 0.06), (s * 0.47, 0.76, 0.44), DARK, seg=16, kind='leather')
    torus('volute', 0.06, 0.016, (s * 0.47, 0.76, 0.49), COG, rot=(PI2, 0, 0), seg=20, minor=6, kind='leather')
    ell('boss', (0.026, 0.026, 0.02), (s * 0.47, 0.76, 0.51), NAIL, seg=10, kind='metal')
    for i in range(6):
        ell('clou', (0.016, 0.016, 0.014), (s * 0.575, 0.6, -0.28 + i * 0.12), NAIL, seg=8, kind='metal')
for i in range(9):
    ell('clou', (0.016, 0.016, 0.014), (-0.34 + i * 0.085, 0.5, 0.488), NAIL, seg=8, kind='metal')
# le fond du dossier derrière (le dos qu'on voit un peu de côté)
# quatre pieds tournés : boule aplatie, fuseau, collier
for x, z in [(-0.4, -0.36), (0.4, -0.36), (-0.4, 0.36), (0.4, 0.36)]:
    lathe('pied', [(0.0001, 0), (0.03, 0), (0.045, 0.02), (0.05, 0.05), (0.036, 0.09), (0.034, 0.15), (0.042, 0.19), (0.04, 0.24), (0.0001, 0.24)], (x, 0, z), OAK_D, seg=14, kind='wood')
# la couverture : bandes marine et crème qui courent d'avant en arrière ; elle passe sur l'assise, remonte, coiffe l'accoudoir droit
SW = 0.075
n = 8
for i in range(n):
    z0 = -0.2 + SW * (i + 0.5)
    c = WNAVY if i % 2 == 0 else WCREAM
    rbox('plaid_assise', (0.66, 0.035, SW), (0.0, 0.685, z0 + 0.1), c, r=0.012, seg=2, kind='fabric')
    rbox('plaid_mont', (0.035, 0.2, SW), (0.34, 0.77, z0 + 0.1), c, r=0.012, seg=2, kind='fabric')
    rbox('plaid_dessus', (0.3, 0.035, SW), (0.47, 0.862, z0 + 0.1), c, r=0.012, seg=2, kind='fabric')
    rbox('plaid_ext', (0.035, 0.28, SW), (0.62, 0.72, z0 + 0.1), c, r=0.012, seg=2, kind='fabric')
for z in (-0.2 + 0.1 - 0.012, -0.2 + 0.1 + SW * n + 0.012):
    rbox('frange', (0.04, 0.04, 0.026), (0.62, 0.58, z), WRED, r=0.01, seg=2, kind='fabric')
    rbox('bord', (0.66, 0.038, 0.026), (0.0, 0.685, z), WRED, r=0.01, seg=2, kind='fabric')
save('clubchair', bake=256, normal=0.4, pattern=0.25, bake_ao=0.5)

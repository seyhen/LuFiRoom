"""L'ancre à jas appuyée au mur : bras en croissant épais, deux pattes à larges flukes, fût effilé, jas de bois ferré aux boules,
organeau, trois tours de cordage, des coquilles collées. Dans le plan xy, face à +z ; le pied du fût est à l'origine (y = 0) ."""
from _lib import *
reset()
CY, RO = 0.4, 0.36
arc = []
for i in range(25):
    a = PI + 0.12 + (TAU - 0.24 - PI) * i / 24
    arc.append((math.cos(a) * RO, CY + math.sin(a) * RO, 0))
tube('bras', arc, 0.043, RUST, seg=10, kind='metal')
for s in (-1, 1):
    ell('fluke', (0.085, 0.14, 0.024), (s * 0.405, 0.43, 0), RUST, rot=(0, 0, -s * 0.5), seg=16, kind='metal')
    ell('nervure', (0.012, 0.11, 0.032), (s * 0.405, 0.43, 0), RUST_D, rot=(0, 0, -s * 0.5), seg=8, kind='metal')
tube('fut', [(0, 0.03, 0), (0, 0.5, 0), (0, 1.02, 0)], [0.05, 0.034, 0.027], RUST, seg=10, kind='metal')
ell('croisement', (0.075, 0.07, 0.05), (0, 0.06, 0), RUST_D, seg=14, kind='metal')
# le jas : une barre de bois ferré perpendiculaire (le long de z), boules aux bouts, ferrure au milieu
tube('jas', [(0, 1.04, -0.26), (0, 1.04, 0.26)], 0.034, OAK_D, seg=10, kind='wood')
for s in (-1, 1):
    ell('boule', (0.04, 0.04, 0.04), (0, 1.04, s * 0.27), RUST_D, seg=10, kind='metal')
rbox('ferrure', (0.07, 0.07, 0.09), (0, 1.04, 0), RUST_D, r=0.02, seg=3, kind='metal')
torus('organeau', 0.075, 0.018, (0, 1.31, 0), RUST_D, rot=(PI2, 0, 0), seg=20, minor=7, kind='metal')
cyl('manille', 0.03, 0.14, (0, 1.14, 0), RUST_D, seg=8, kind='metal')
for y in (0.72, 0.78, 0.84):
    torus('cordage', 0.033, 0.014, (0, y, 0), ROPE, seg=14, minor=5, kind='knit')
for x, y in ((0.12, 0.18), (-0.2, 0.22), (0.3, 0.3)):
    ell('coquille', (0.03, 0.02, 0.012), (x, y, 0.044), 0xe6dcc6, seg=8)
save('anchor', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)

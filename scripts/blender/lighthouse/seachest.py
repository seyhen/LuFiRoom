"""Le coffre de marin : caisse de chêne à planches, couvercle en demi-cylindre, bandes de fer à rivets, cantonnières de laiton,
patins, fermoir et serrure, bride de corde, poignées de cordage lové aux deux bouts, lettrage au pochoir (bande crème). Le concertina est
posé dessus (TSX). Origine : centre au sol, tourné comme dans la scène (longueur selon x, façade +z)."""
from _lib import *
reset()
rbox('corps', (1.1, 0.5, 0.62), (0, 0.27, 0), OAK_D, r=0.06, seg=5, kind='wood')
cyl('couvercle', 0.31, 1.08, (0, 0.52, 0), OAK_D, rot=(0, 0, PI2), seg=28, kind='wood')
# les planches du corps : joints clairs, un ton un peu différent par planche
for i, y in enumerate((0.06, 0.185, 0.315, 0.44)):
    rbox('planche', (1.0, 0.12, 0.636), (0, y + 0.02, 0), (0x6e4a32, 0x7c5539, 0x65432d, 0x74502f)[i], r=0.012, seg=2, kind='wood')
for x in (-0.4, 0, 0.4):
    rbox('bande', (0.07, 0.5, 0.645), (x, 0.27, 0), IRON, r=0.02, seg=3, kind='metal')
    torus('arceau', 0.322, 0.03, (x, 0.52, 0), IRON, rot=(0, 0, PI2), seg=28, minor=8, kind='metal')
    for y in (0.1, 0.27, 0.44):
        ell('rivet', (0.022, 0.022, 0.014), (x, y, 0.326), BRASS_D, seg=8, kind='metal')
for sx in (-1, 1):
    for sz in (-1, 1):
        rbox('canton', (0.1, 0.5, 0.1), (sx * 0.52, 0.27, sz * 0.285), BRASS_D, r=0.03, seg=3, kind='metal')
for x in (-0.42, 0.42):
    rbox('patin', (0.1, 0.045, 0.7), (x, 0.022, 0), OAK_D, r=0.018, seg=3, kind='wood')
# le fermoir
rbox('platine', (0.16, 0.2, 0.03), (0, 0.44, 0.33), BRASS, r=0.02, seg=3, kind='metal')
rbox('moraillon', (0.09, 0.2, 0.025), (0, 0.6, 0.345), BRASS_D, r=0.02, seg=3, kind='metal')
ell('trou', (0.018, 0.018, 0.012), (0, 0.45, 0.35), 0x2a2a34, seg=10)
rbox('trou_f', (0.01, 0.045, 0.012), (0, 0.415, 0.35), 0x2a2a34, r=0.004, seg=2)
rbox('pochoir', (0.5, 0.012, 0.014), (0, 0.7, 0.29), CREAM, r=0.004, seg=2, rot=(0.95, 0, 0))
# les poignées de cordage, aux deux bouts
for s in (-1, 1):
    torus('poignee', 0.085, 0.017, (s * 0.575, 0.33, 0), ROPE, rot=(0, 0, PI2), seg=18, minor=6, kind='knit')
    ell('noeud', (0.025, 0.03, 0.03), (s * 0.575, 0.245, 0), ROPE_D, seg=8, kind='knit')
    rbox('ancrage', (0.03, 0.05, 0.1), (s * 0.56, 0.4, 0), IRON, r=0.01, seg=2, kind='metal')
# un cordage lové par-dessus le coin, usé : un petit rouleau posé contre la façade en bas
save('seachest', bake=256, normal=0.4, pattern=0.25, bake_ao=0.4)

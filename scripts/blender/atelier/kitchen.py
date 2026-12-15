"""Le coin cuisine de l'atelier : un buffet sauge à portes à cadre creux et à boutons de laiton, plateau de chêne à nez rond, soubassement ;
dessus, la théière ronde en grès bleu de Prusse (filet crème, anse en anneau, bec, fil de sachet), deux tasses à anse sur leurs soucoupes,
la boîte à biscuits en fer, un torchon à carreaux sur la poignée, la baguette dans son sac de papier. La bouilloire (qui fume) et
l'étagère de tasses restent dans Kitchenette.tsx. Repère : le centre du buffet au sol (X, 0, Z) de la scène, les portes regardent +x."""
import math
from _lib import *

reset()
TOP = 0.9
rbox('soubassement', (0.56, 0.08, 1.26), (0, 0.04, 0), OAK_D, r=0.016, seg=3, kind='wood')
rbox('corps', (0.6, 0.82, 1.3), (0, 0.45, 0), SAGE, r=0.03, seg=4, kind='wood')
rbox('plateau', (0.66, 0.05, 1.38), (0, TOP - 0.02, 0), OAK, r=0.02, seg=4, kind='wood')
rbox('plateau_nez', (0.66, 0.022, 1.4), (0, TOP - 0.05, 0), OAK_D, r=0.008, seg=2, kind='wood')
for z in (-0.32, 0.32):
    rbox('porte', (0.022, 0.62, 0.56), (0.31, 0.44, z), 0x8fa98c, r=0.012, seg=3, kind='wood')
    rbox('panneau', (0.012, 0.46, 0.4), (0.322, 0.44, z), SAGE, r=0.012, seg=3, kind='wood')
    ell('bouton', (0.022, 0.022, 0.022), (0.338, 0.6, z - math.copysign(0.2, z)), BRASS, seg=12, kind='metal')
    rbox('bouton_rosace', (0.006, 0.04, 0.04), (0.327, 0.6, z - math.copysign(0.2, z)), BRASS, r=0.0025, seg=2, kind='metal')
# le torchon à carreaux sur un bouton : deux pans, bandes de bleu de Prusse
rbox('torchon', (0.01, 0.3, 0.18), (0.348, 0.46, 0.12), CREAM, r=0.004, seg=2, kind='fabric')
for dy in (-0.08, 0.0, 0.08):
    rbox('torchon_bande', (0.012, 0.022, 0.182), (0.349, 0.46 + dy, 0.12), PRUSS, r=0.002, seg=1)
for dz in (-0.05, 0.05):
    rbox('torchon_bande_v', (0.012, 0.3, 0.02), (0.349, 0.46, 0.12 + dz), PRUSS, r=0.002, seg=1)


def rp(x, z, a):
    return (x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a))


def cup(cx, cz, a, c, saucer):
    y0 = TOP + (0.012 if saucer else 0.0)
    if saucer:
        lathe('soucoupe', [(0.0001, 0.0), (0.045, 0.0), (0.065, 0.012), (0.06, 0.014), (0.03, 0.006), (0.0001, 0.006)], (cx, TOP, cz), WHITE, seg=24)
    hollow('tasse', [(0.032, 0.0), (0.042, 0.075), (0.044, 0.077), (0.037, 0.077), (0.036, 0.07), (0.0001, 0.008)], (cx, y0, cz), c, seg=22)
    cyl('the', 0.037, 0.004, (cx, y0 + 0.062, cz), 0x9a5a2a, seg=18)
    hx, hz = rp(0.04, 0, a)
    place(torus('anse', 0.02, 0.006, (0, 0, 0), c, seg=14, minor=6), (cx + hx, y0 + 0.04, cz + hz), eul(0, a, 0) @ eul(math.pi / 2))


cup(0.06, 0.4, -0.4, BLUSH, True)
cup(0.15, 0.53, 0.5, CREAM, True)
# la théière ronde en grès bleu de Prusse
tx, tz, ta = 0.02, 0.12, 0.75
cyl('theiere_pied', 0.06, 0.015, (tx, TOP + 0.008, tz), PRUSS, seg=18)
ell('theiere', (0.105, 0.09, 0.105), (tx, TOP + 0.09, tz), PRUSS, seg=24)
torus('theiere_filet', 0.103, 0.006, (tx, TOP + 0.1, tz), CREAM, seg=28, minor=6)
torus('theiere_filet2', 0.085, 0.005, (tx, TOP + 0.045, tz), CREAM, seg=28, minor=6)
cyl('couvercle', 0.055, 0.014, (tx, TOP + 0.178, tz), PRUSS, seg=18)
ell('couvercle_dome', (0.048, 0.025, 0.048), (tx, TOP + 0.186, tz), PRUSS, seg=18)
ell('bouton_c', (0.017, 0.02, 0.017), (tx, TOP + 0.215, tz), CREAM, seg=10)
ax, az = rp(-0.11, 0, ta)
place(torus('anse', 0.045, 0.013, (0, 0, 0), PRUSS, seg=18, minor=8), (tx + ax, TOP + 0.1, tz + az), eul(0, ta, 0) @ eul(math.pi / 2))
a0 = Vector((tx, TOP + 0.075, tz)) + Vector((rp(0.1, 0, ta)[0], 0, rp(0.1, 0, ta)[1]))
d = Vector((rp(1, 0, ta)[0], 0, rp(1, 0, ta)[1]))
link('bec', a0, a0 + d * 0.07 + Vector((0, 0.09, 0)), 0.026, PRUSS, r1=0.012, seg=12)
link('bec_bout', a0 + d * 0.07 + Vector((0, 0.09, 0)), a0 + d * 0.085 + Vector((0, 0.108, 0)), 0.016, PRUSS, r1=0.014, seg=12)
sx, sz = rp(0.04, 0.04, ta)
link('fil', (tx + sx, TOP + 0.17, tz + sz), (tx + sx + 0.03, TOP + 0.12, tz + sz + 0.01), 0.0025, PAPER, seg=4)
rbox('sachet', (0.022, 0.026, 0.004), (tx + sx + 0.035, TOP + 0.108, tz + sz + 0.012), OCHRE, r=0.002, seg=1)
# la boîte à biscuits en fer
cyl('boite', 0.07, 0.13, (-0.12, TOP + 0.065, 0.45), TERRA, seg=24, kind='metal')
cyl('boite_couv', 0.076, 0.03, (-0.12, TOP + 0.145, 0.45), 0xb85f31, seg=24, kind='metal')
ell('boite_poignee', (0.018, 0.014, 0.018), (-0.12, TOP + 0.168, 0.45), BRASS, seg=10, kind='metal')
cyl('boite_bande', 0.0715, 0.05, (-0.12, TOP + 0.065, 0.45), CREAM, seg=24)
# la baguette dans son sac de papier, appuyée au mur
bx, bz = -0.18, -0.55
place(rbox('sac', (0.12, 0.3, 0.1), (0, 0, 0), PAPER, r=0.02, seg=3, kind='fabric'), (bx, TOP + 0.15 * math.cos(0.25), bz + 0.15 * math.sin(0.25)), eul(0.25))
place(cyl('baguette', 0.03, 0.62, (0, 0, 0), 0xd9a066, seg=12, kind='leather'), (bx, TOP + 0.3 * math.cos(0.25) + 0.0, bz + 0.3 * math.sin(0.25)), eul(0.25))
for k in range(4):
    place(ell('baguette_coup', (0.032, 0.004, 0.012), (0, 0, 0), 0xf0cf92, seg=8), (bx + 0.0, TOP + (0.38 + k * 0.1) * math.cos(0.25), bz + (0.38 + k * 0.1) * math.sin(0.25) + 0.026), eul(0.25, 0, 0.5))
save('kitchen', bake=256)

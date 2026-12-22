"""La radio de secours à manivelle (l'objet « radio » de l'igloo), dans le repère du groupe de CrankRadio.tsx (avant son échelle 1,25) :
boîtier orange bombé, gros coins de caoutchouc, façade grise en relief, haut-parleur à grille cerclée, lunette du cadran (le cadran peint
reste en TSX), deux boutons crantés, lunette du voyant, poignée de transport, panneau solaire, antenne télescopique, moyeu de la manivelle
(le bras qui tourne reste en TSX). Trace d'usage : peinture éraflée aux coins, un ruban adhésif gris sur l'arête, une dragonne.
Pied au sol, face avant +z."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
RUBBER, SOLAR, ORANGE_L, TAPE = 0x2a2a2e, 0x1e2e52, 0xf6a26a, 0xb4bcc4
reset()
# le boîtier : une boîte très arrondie, un bandeau creux au milieu du flanc
rbox('boitier', (0.44, 0.27, 0.17), (0, 0.145, 0), ORANGE, r=0.055, seg=6)
for s in (-1, 1):
    rbox('nervure', (0.012, 0.19, 0.12), (s * 0.221, 0.145, -0.005), 0xd86a22, r=0.005, seg=3)
# les coins de caoutchouc : des boudins qui embrassent chaque arête verticale, et les patins
for x in (-0.205, 0.205):
    for y in (0.045, 0.245):
        ell('coin', (0.042, 0.045, 0.098), (x, y, 0), RUBBER, seg=16)
for x in (-0.16, 0.16):
    rbox('patin', (0.09, 0.022, 0.15), (x, 0.009, 0), RUBBER, r=0.009, seg=3)
# la façade grise, en léger relief (son devant à z = 0,093 : le cadran peint du TSX est à 0,0945)
rbox('facade', (0.36, 0.205, 0.02), (0, 0.145, 0.083), STEEL_D, r=0.018, seg=4, kind='metal')
# le haut-parleur : un creux, trois anneaux de grille, la bague d'acier et ses quatre vis
cyl('hp_fond', 0.072, 0.006, (-0.09, 0.14, 0.094), 0x262c32, rot=(math.pi / 2, 0, 0), seg=28)
for R in (0.022, 0.042, 0.06):
    place(torus('grille', R, 0.0045, (0, 0, 0), 0x56606a, seg=28, minor=6, kind='metal'), (-0.09, 0.14, 0.097), eul(math.pi / 2, 0, 0))
ell('hp_coeur', (0.012, 0.012, 0.006), (-0.09, 0.14, 0.098), 0x56606a, seg=10)
place(torus('bague', 0.077, 0.008, (0, 0, 0), STEEL, seg=32, minor=8, kind='metal'), (-0.09, 0.14, 0.097), eul(math.pi / 2, 0, 0))
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    ell('vis', (0.006, 0.006, 0.004), (-0.09 + math.cos(a) * 0.077, 0.14 + math.sin(a) * 0.077, 0.104), STEEL, seg=8)
# la lunette du cadran (le cadran peint du TSX, 0,15 × 0,056 centré en (0,095 ; 0,195), se voit dedans)
for y in (0.195 + 0.034, 0.195 - 0.034):
    rbox('lunette', (0.17, 0.012, 0.012), (0.095, y, 0.097), STEEL, r=0.005, seg=3, kind='metal')
for x in (0.095 - 0.084, 0.095 + 0.084):
    rbox('lunette', (0.012, 0.08, 0.012), (x, 0.195, 0.097), STEEL, r=0.005, seg=3, kind='metal')
# les deux boutons crantés, leurs crans et leur repère
for x in (0.055, 0.12):
    cyl('bouton', 0.024, 0.026, (x, 0.085, 0.104), RUBBER, rot=(math.pi / 2, 0, 0), seg=20, bevel=0.005)
    for k in range(10):
        a = k / 10 * math.tau
        rbox('cran', (0.005, 0.005, 0.02), (x + math.cos(a) * 0.024, 0.085 + math.sin(a) * 0.024, 0.104), RUBBER, r=0.002, seg=1, rot=(0, 0, a))
    rbox('repere', (0.004, 0.014, 0.004), (x, 0.094, 0.118), PAPER, r=0.0015, seg=1)
# la lunette du voyant (la diode du TSX est en (0,165 ; 0,135 ; 0,095))
place(torus('voyant', 0.013, 0.004, (0, 0, 0), STEEL, seg=16, minor=6, kind='metal'), (0.165, 0.135, 0.096), eul(math.pi / 2, 0, 0))
# le dessus : la poignée de transport (un arc de caoutchouc sur deux pattes), le panneau solaire et ses cellules
for x in (-0.13, 0.13):
    rbox('patte', (0.036, 0.045, 0.055), (x, 0.29, -0.035), RUBBER, r=0.012, seg=3)
sweep('poignee', [(-0.13, 0.3, -0.035), (-0.12, 0.37, -0.035), (-0.06, 0.41, -0.035), (0.06, 0.41, -0.035), (0.12, 0.37, -0.035), (0.13, 0.3, -0.035)], 0.017, RUBBER, seg=10, sub=5)
rbox('solaire_cadre', (0.25, 0.012, 0.085), (0, 0.283, 0.035), STEEL_D, r=0.004, seg=2, kind='metal')
for i in range(4):
    for j in range(2):
        rbox('cellule', (0.056, 0.006, 0.036), (-0.093 + i * 0.062, 0.29, 0.016 + j * 0.039), SOLAR, r=0.002, seg=1)
# l'antenne télescopique, à demi sortie, penchée (repère de l'ancien TSX : pied en (-0,17 ; 0,28 ; -0,05), rotation (-0,1 ; 0 ; 0,3))
A = Vector((-0.17, 0.28, -0.05)); RA = eul(-0.1, 0, 0.3)
def ant(o, loc):
    return place(o, tuple(A + RA @ Vector(loc)), RA)
ant(cyl('ant_pied', 0.016, 0.04, (0, 0, 0), RUBBER, seg=12, bevel=0.004), (0, 0.012, 0))
ant(ell('ant_rotule', (0.016, 0.014, 0.016), (0, 0, 0), STEEL, seg=10), (0, 0.035, 0))
ant(cyl('ant_1', 0.009, 0.24, (0, 0, 0), STEEL, seg=10, kind='metal'), (0, 0.15, 0))
ant(cyl('ant_bague', 0.011, 0.012, (0, 0, 0), STEEL_D, seg=10), (0, 0.27, 0))
ant(cyl('ant_2', 0.0065, 0.16, (0, 0, 0), STEEL, seg=10, kind='metal'), (0, 0.345, 0))
ant(ell('ant_bout', (0.014, 0.014, 0.014), (0, 0, 0), STEEL, seg=10), (0, 0.43, 0))
# le moyeu de la manivelle, sur le flanc droit (le bras du TSX part de x = 0,255)
cyl('moyeu', 0.048, 0.03, (0.232, 0.15, 0), RUBBER, rot=(0, 0, math.pi / 2), seg=20, bevel=0.006)
cyl('axe', 0.016, 0.03, (0.248, 0.15, 0), STEEL, rot=(0, 0, math.pi / 2), seg=12, kind='metal')
# trace d'usage : la peinture éraflée sur les arêtes de devant, un ruban adhésif gris replié sur l'arête du haut à gauche
for (x, y, sx, sy) in ((-0.15, 0.262, 0.03, 0.012), (0.18, 0.03, 0.025, 0.01), (0.2, 0.2, 0.012, 0.03)):
    ell('eraflure', (sx, sy, 0.006), (x, y, 0.082), ORANGE_L, seg=10)
rbox('scotch', (0.05, 0.08, 0.012), (-0.06, 0.258, 0.066), TAPE, r=0.004, seg=2, rot=(0.9, 0, 0.2), kind='fabric')
# la dragonne de toile noire qui pend de la patte gauche de la poignée
sweep('dragonne', [(-0.148, 0.3, -0.035), (-0.22, 0.29, -0.01), (-0.262, 0.22, 0.02), (-0.27, 0.13, 0.03), (-0.263, 0.11, 0.0), (-0.258, 0.2, -0.02), (-0.2, 0.29, -0.04)], 0.007, 0x2f3f5a, seg=6, sub=5, kind='fabric')
n = export(os.path.join(OUT, 'radio.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.3)
print('radio', n)

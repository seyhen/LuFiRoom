"""Le caoutchouc (ficus elastica) de l'atelier, dans son panier tressé : panier de rotin à cordons et à deux anses, soucoupe, terre et
galets, tronc souple qui se courbe, seize grandes feuilles ovales vernies (les jeunes, plus claires, vers le haut, avec leur gaine rouge au
bout des bourgeons), une feuille tombée au sol et un petit arrosoir de tôle sauge à côté. Repère : le pied du panier."""
import math
from _lib import *

reset()
BASKET, BASKET_D = 0xc9a26a, 0xa8834e
G_D, G, G_L = 0x2f6a48, 0x3a6e50, 0x5a9468
# le panier : paroi évasée, bords roulés, cordons horizontaux, deux anses
lathe('panier', [(0.0001, 0.0), (0.24, 0.0), (0.25, 0.02), (0.29, 0.2), (0.31, 0.4), (0.3, 0.425), (0.27, 0.425), (0.275, 0.4), (0.0001, 0.39)], (0, 0, 0), BASKET, seg=32, kind='knit')
for y, r in ((0.1, 0.267), (0.2, 0.289), (0.3, 0.301)):
    torus('cordon', r, 0.011, (0, y, 0), BASKET_D, seg=32, minor=6, kind='knit')
torus('bord', 0.292, 0.018, (0, 0.425, 0), BASKET_D, seg=32, minor=8, kind='knit')
for s in (-1, 1):
    torus('anse', 0.05, 0.012, (s * 0.31, 0.34, 0), BASKET_D, rot=(0, math.pi / 2, 0), seg=14, minor=6, kind='knit')
cyl('terre', 0.27, 0.02, (0, 0.395, 0), 0x5a4030, seg=28)
for a, r in ((0.4, 0.15), (1.7, 0.2), (3.0, 0.12), (4.3, 0.18), (5.4, 0.22)):
    ell('galet', (0.034, 0.016, 0.026), (math.cos(a) * r, 0.41, math.sin(a) * r), 0xe3d9c8 if int(a * 10) % 2 else 0xc9bba3, rot=(0, a, 0), seg=10, kind='stone')
# le tronc : un tube qui se courbe un peu, plus fin en haut
sweep('tronc', [(0.0, 0.38, 0.0), (0.012, 0.8, 0.0), (0.028, 1.2, -0.01), (0.02, 1.6, 0.0)], 0.048, OAK_D, r1=0.028, seg=10, sub=5, kind='wood')
rbox('noeud', (0.01, 0.01, 0.01), (0, 0.38, 0), OAK_D, r=0.002, seg=1)


def trunk_x(y):
    t = (y - 0.38) / 1.22
    return 0.03 * t * (2 - t) * 1.0


# les feuilles : un pétiole qui sort du tronc, un limbe ovale vernis tombant sous son poids, une nervure claire
for i in range(16):
    a = i * 2.4
    y = 0.64 + i * 0.058
    pitch = 0.5 - (i / 15.0) * 0.95 + ((i % 3) - 1) * 0.08  # les basses tombent, les hautes se redressent
    col = G_L if i > 11 else (G_D if i % 2 else G)
    L, W = 0.25 - (0.05 if i > 12 else 0), 0.085
    c, s = math.cos(a), math.sin(a)
    px, pz = trunk_x(y) + c * 0.04, s * 0.04
    # le centre du limbe : à 0,04 + L du tronc dans la direction a, incliné de `pitch` vers le bas
    d = 0.05 + L
    lx, lz = px + c * d * math.cos(pitch), pz + s * d * math.cos(pitch)
    ly = y - d * math.sin(pitch)
    o = ell('feuille', (W, 0.011, L), (lx, ly, lz), col, seg=14, kind='leather')
    # le limbe est allongé selon z : on l'oriente le long de la direction (c, 0, s) avec le tangage `pitch`
    R3 = eul(0, -(a - math.pi / 2) * 1.0, 0) @ eul(pitch, 0, 0)
    place(o, (lx, ly, lz), R3)
    o = ell('nervure', (0.005, 0.006, L * 0.95), (lx, ly + 0.009, lz), G_L if i <= 11 else 0xd9d9a0, seg=8)
    place(o, (lx + 0.0, ly + 0.009 * math.cos(pitch), lz), R3)
    link('petiole', (px, y - 0.004, pz), (px + c * 0.07, y - 0.004 - 0.07 * math.sin(pitch), pz + s * 0.07), 0.007, BASKET_D, seg=6)
# le bourgeon du sommet : une gaine rouge en pointe
cone('bourgeon', 0.026, 0.16, (0.02, 1.68, 0.0), 0xa8434a, seg=10)
# une feuille tombée sur le sol, devant le panier, et un petit arrosoir de tôle sauge
o = ell('feuille_tombee', (0.07, 0.008, 0.16), (0.16, 0.009, 0.46), G, seg=12, kind='leather')
place(o, (0.16, 0.009, 0.46), eul(0, 0.6, 0))
wx, wz = -0.5, 0.42
lathe('arrosoir', [(0.0001, 0.0), (0.09, 0.0), (0.1, 0.02), (0.1, 0.16), (0.09, 0.18), (0.08, 0.18), (0.0001, 0.18)], (wx, 0.0, wz), SAGE, seg=24, kind='metal')
torus('arrosoir_bord', 0.092, 0.008, (wx, 0.18, wz), 0x86a083, seg=24, minor=6, kind='metal')
torus('arrosoir_cercle', 0.1, 0.006, (wx, 0.08, wz), 0x86a083, seg=24, minor=6, kind='metal')
link('bec', (wx - 0.08, 0.06, wz), (wx - 0.26, 0.22, wz + 0.02), 0.022, SAGE, r1=0.014, seg=10)
ell('pomme', (0.03, 0.022, 0.03), (wx - 0.27, 0.225, wz + 0.02), 0x86a083, seg=12, kind='metal')
torus('anse', 0.085, 0.009, (wx + 0.085, 0.1, wz), 0x86a083, rot=(0, math.pi / 2, 0), seg=18, minor=6, kind='metal')
save('ficus', bake=256)

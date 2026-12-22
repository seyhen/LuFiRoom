"""Le relief du flanc et de la cloison, en un seul modèle dans le repère du monde (origine de la pièce ; layout.ts : IN = -3,
PORTS x = -1,7 et 0,7, BIN.y0 = 3,1, EXIT_DOOR x de 1,95 à 3,05) :
les couples du fuselage (nervures d'ivoire entre les hublots, chacune avec sa main courante), la baguette d'aluminium du soubassement,
les deux rebords de hublot et leurs objets (un carnet à élastique et son stylo, une banane ; un gobelet à couvercle, un livre de poche
appuyé au mur, une plante grasse dans son pot), le poste de l'équipage sur la cloison (boîtier, clavier, combiné et son cordon en
spirale ; l'écran reste un plan peint), l'extincteur sous ses bracelets, et la poignée de la porte de secours (levier, moyeu, goupille
et son ruban rouge). L'écran du poste et les écriteaux restent peints dans le TSX."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

IVORY, IVORY_D, ALU, ALU_D, STEEL, RUBBER = 0xe9e4d8, 0xd6d0c2, 0xcbd1da, 0x9aa1ad, 0xdde2e8, 0x2b2d36
TOMATO, CREAM, NAPKIN, FOLIO, BOOK, PAGES, BANANA, BANANA_D = 0xe8604a, 0xfff6ec, 0xf6f2e6, 0x7a63c0, 0x4a8f86, 0xf4ecdc, 0xf4d27c, 0xc9a24a
SUCC, SUCC_D, POT, POT_D, BLUE, NAVY, CARTTOP = 0x7fb892, 0x5f9a74, 0xe0826e, 0xc86c5a, 0x4d6ad0, 0x31407c, 0xb9bfc9
IN = -3.0
PI2 = math.pi / 2

reset()

# ------------------------------------------------------------------------------------------------- les couples et la baguette
for x in (-2.45, -0.98, -0.52, 1.42):
    y0, y1 = 0.7, 3.08
    rbox('couple', (0.09, y1 - y0, 0.04), (x, (y0 + y1) / 2, IN + 0.02), IVORY, r=0.02, seg=4)
    rbox('couple_j', (0.03, y1 - y0 - 0.04, 0.012), (x, (y0 + y1) / 2, IN + 0.044), IVORY_D, r=0.006, seg=2)
    for y in (0.95, 2.85):
        rbox('rivet_b', (0.06, 0.04, 0.02), (x, y, IN + 0.048), ALU_D, r=0.01, seg=2)
x0, x1 = -2.95, 1.9
rbox('baguette', (x1 - x0, 0.045, 0.055), ((x0 + x1) / 2, 0.665, IN + 0.022), ALU, r=0.018, seg=3, kind='metal')


# ------------------------------------------------------------------------------------------------- les rebords des hublots
def sill(x):
    rbox('rebord', (0.72, 0.034, 0.18), (x, 1.19, IN + 0.09), IVORY, r=0.014, seg=3)
    bar('rebord_nez', (x - 0.36, 1.19, IN + 0.178), (x + 0.36, 1.19, IN + 0.178), 0.016, ALU, seg=10, kind='metal')
    for sx in (-1, 1):
        rbox('console', (0.03, 0.08, 0.12), (x + sx * 0.3, 1.14, IN + 0.06), IVORY_D, r=0.012, seg=2)


Y = 1.19 + 0.017
sill(-1.7)
sill(0.7)
# rebord 1 : un carnet à élastique et son stylo, une banane
k = mark()
rbox('carnet', (0.24, 0.03, 0.17), (0, 0.015, 0), FOLIO, r=0.01, seg=3, kind='leather')
rbox('carnet_p', (0.232, 0.022, 0.162), (0.004, 0.015, 0), PAGES, r=0.006, seg=2)
rbox('elastique', (0.014, 0.034, 0.172), (0.08, 0.015, 0), CREAM, r=0.005, seg=2)
bar('stylo', (-0.1, 0.04, -0.07), (0.06, 0.04, 0.06), 0.009, STEEL, seg=10, kind='metal')
ell('stylo_bout', (0.01, 0.01, 0.01), (0.065, 0.04, 0.065), BLUE, seg=8)
group(k, T(-1.7 - 0.17, Y, IN + 0.12) @ Ry(0.25))
k = mark()
tube('banane', [(-0.13, 0.03, 0), (-0.06, 0.02, 0.012), (0.03, 0.02, 0.012), (0.11, 0.04, 0)], 0.026, BANANA, seg=10, r_end=0.016, steps=8)
ell('banane_b', (0.03, 0.022, 0.022), (-0.13, 0.03, 0), BANANA, seg=12)
bar('queue', (0.11, 0.04, 0), (0.15, 0.06, 0), 0.01, BANANA_D, seg=8)
ell('pointe', (0.012, 0.012, 0.012), (-0.155, 0.03, 0), 0x5a4a30, seg=8)
group(k, T(-1.7 + 0.17, Y, IN + 0.12) @ Ry(-0.5))
# rebord 2 : un gobelet à couvercle, un livre de poche appuyé au mur, une plante grasse
k = mark()
lathe('gobelet', [(0.0001, 0), (0.036, 0), (0.05, 0.11), (0.0001, 0.11)], (0, 0, 0), NAPKIN, seg=22)
cyl('gob_bande', 0.046, 0.04, (0, 0.06, 0), TOMATO, r_top=0.049, seg=22)
lathe('gob_couv', [(0.0001, 0.108), (0.054, 0.108), (0.055, 0.122), (0.042, 0.13), (0.0001, 0.13)], (0, 0, 0), CREAM, seg=22)
cyl('gob_bec', 0.008, 0.006, (0.03, 0.132, 0), RUBBER, seg=8)
group(k, T(0.7 - 0.22, Y, IN + 0.12))
k = mark()
rbox('livre', (0.13, 0.2, 0.03), (0, 0.1, 0), BOOK, r=0.01, seg=3, kind='leather')
rbox('livre_p', (0.122, 0.19, 0.028), (0.006, 0.1, -0.002), PAGES, r=0.006, seg=2)
rbox('livre_t', (0.09, 0.035, 0.004), (0, 0.14, 0.016), CREAM, r=0.002, seg=1)
group(k, T(0.7 - 0.04, Y, IN + 0.09) @ Rx(-0.2))
k = mark()
lathe('pot', [(0.0001, 0), (0.042, 0), (0.054, 0.07), (0.06, 0.072), (0.06, 0.085), (0.05, 0.085), (0.048, 0.075), (0.0001, 0.075)], (0, 0, 0), POT, seg=22)
cyl('terre', 0.049, 0.008, (0, 0.078, 0), 0x6a4a36, seg=18)
for i in range(11):
    age = 1 - i / 11
    a = i * 2.39996
    L = 0.07 * (0.55 + 0.45 * age)
    tilt = 1.15 - age * 0.85
    ex, ez = math.cos(a), math.sin(a)
    ell('feuille', (L * 0.45, L * 0.22, L), (ex * L * 0.5 * math.sin(tilt), 0.09 + L * 0.35 * math.cos(tilt), ez * L * 0.5 * math.sin(tilt)), SUCC if i % 2 else SUCC_D, rot=(0, -a + PI2, 0), seg=12)
group(k, T(0.7 + 0.2, Y, IN + 0.12))

# ------------------------------------------------------------------------------------------------- le poste de l'équipage (sur la cloison, face +x)
k = mark()
rbox('poste', (0.42, 0.52, 0.05), (0, 0, 0.025), CARTTOP, r=0.02, seg=3, kind='metal')
rbox('ecran_cadre', (0.29, 0.19, 0.012), (-0.03, 0.12, 0.052), RUBBER, r=0.012, seg=2)
for i in (-1, 0, 1):
    for j in range(3):
        c = TOMATO if (j == 2 and i == 1) else BLUE
        cyl('touche', 0.019, 0.016, (-0.03 + i * 0.062, -0.03 - j * 0.058, 0.055), c, rot=(PI2, 0, 0), seg=14)
rbox('berceau', (0.075, 0.31, 0.05), (0.15, 0.0, 0.07), RUBBER, r=0.02, seg=3)
rbox('combine', (0.05, 0.27, 0.045), (0.15, 0.0, 0.105), STEEL, r=0.02, seg=4, kind='metal')
for yy in (0.11, -0.11):
    ell('combine_e', (0.034, 0.04, 0.03), (0.15, yy, 0.13), 0x4a5068, seg=12)
pts = [(0.15 + 0.02 * math.cos(t * 1.4), -0.15 - t * 0.012, 0.075 + 0.02 * math.sin(t * 1.4)) for t in range(0, 22)]
tube('cordon', pts, 0.005, RUBBER, seg=6, steps=3)
group(k, T(IN + 0.012, 1.9, -2.4) @ Ry(PI2))

# ------------------------------------------------------------------------------------------------- l'extincteur
k = mark()
rbox('support', (0.03, 0.28, 0.16), (-0.07, 0.08, 0), ALU, r=0.012, seg=3, kind='metal')
lathe('bouteille', [(0.0001, -0.17), (0.06, -0.17), (0.068, -0.15), (0.068, 0.13), (0.055, 0.19), (0.03, 0.215), (0.0001, 0.215)], (0, 0, 0), TOMATO, seg=26)
cyl('col', 0.026, 0.05, (0, 0.235, 0), STEEL, seg=14, kind='metal')
rbox('tete', (0.14, 0.045, 0.055), (0, 0.275, 0), STEEL, r=0.018, seg=3, kind='metal')
rbox('levier', (0.12, 0.014, 0.03), (0.01, 0.305, 0), ALU_D, r=0.006, rot=(0, 0, 0.15), seg=2)
cyl('mano', 0.018, 0.012, (-0.03, 0.275, 0.03), CREAM, rot=(PI2, 0, 0), seg=14)
tube('flexible', [(0.06, 0.27, 0), (0.09, 0.2, 0.04), (0.08, 0.06, 0.075), (0.03, 0.02, 0.075), (0.0, 0.0, 0.07)], 0.01, RUBBER, seg=8)
cyl('buse', 0.016, 0.06, (0.0, -0.02, 0.07), RUBBER, r_top=0.012, seg=10)
rbox('etiq', (0.012, 0.15, 0.11), (0.064, 0.0, 0), CREAM, r=0.005, seg=2)
rbox('etiq_b', (0.014, 0.03, 0.09), (0.066, 0.04, 0), NAVY, r=0.004, seg=2)
for y in (-0.1, 0.1):
    torus('bracelet', 0.071, 0.008, (0, y, 0), ALU, seg=24, minor=6)
group(k, T(IN + 0.075, 1.64, -0.98))

# ------------------------------------------------------------------------------------------------- la poignée de la porte de secours
k = mark()
cyl('moyeu', 0.045, 0.07, (-0.1, 0, 0.0), ALU_D, rot=(PI2, 0, 0), seg=18, kind='metal')
rbox('levier', (0.34, 0.06, 0.04), (0.03, 0, 0.03), ALU, r=0.025, seg=4, kind='metal')
rbox('grip', (0.12, 0.07, 0.05), (0.15, 0, 0.032), RUBBER, r=0.025, seg=4)
cyl('goupille', 0.009, 0.08, (0.2, -0.045, 0.02), STEEL, seg=8)
tube('ruban', [(0.2, -0.09, 0.02), (0.21, -0.17, 0.035), (0.205, -0.26, 0.03)], 0.004, TOMATO, seg=5)
rbox('ruban_f', (0.04, 0.14, 0.008), (0.205, -0.27, 0.032), TOMATO, r=0.004, seg=2)
for y in (0.5, 1.5, 2.4):
    rbox('gond', (0.05, 0.16, 0.018), (0.5, y - 1.07, -0.025), ALU_D, r=0.008, seg=2, kind='metal')
group(k, T(2.5, 1.07, IN + 0.1))

save('flank', bake=512, normal=0.35, pattern=0.3)

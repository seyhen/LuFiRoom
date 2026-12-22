"""La bibliothèque haute de l'atelier, contre le mur du fond : un caisson blanc à plinthe et à corniche moulurée, un fond à rainures, cinq
planches de chêne ; des livres d'art à dos de couleur (bandes de titre, certains penchés, une pile couchée par étagère, un serre-livres),
un vase de grès, un cadre posé contre le fond, trois bocaux de pigments à bouchon de laiton et étiquette, un pot de terre cuite sur le
dessus (la plante qui retombe, la bougie et le jeu de la pièce restent dans Corner.tsx). Repère : le pied du meuble, face à +z."""
import math, random
from _lib import *

reset()
rnd = random.Random(7)
SPINES = [PRUSS, TERRA, CREAM, SAGE, OCHRE, BLUSH, WHITE, PRUSS, SAGE, OAK_D, 0x6e8aa8, 0xb2582c]
# le caisson : fond à rainures, deux montants, dessus, plinthe, corniche
rbox('fond', (1.45, 2.4, 0.04), (0, 1.2, -0.17), 0xf3e6cf, r=0.012, seg=2)
for x in (-0.71, 0.71):
    rbox('montant', (0.045, 2.4, 0.38), (x, 1.2, 0), WHITE, r=0.016, seg=3, kind='wood')
    rbox('pied', (0.06, 0.06, 0.4), (x, 0.03, 0.0), OAK_D, r=0.02, seg=3, kind='wood')
rbox('dessus', (1.51, 0.05, 0.42), (0, 2.425, 0.0), WHITE, r=0.02, seg=4, kind='wood')
rbox('corniche', (1.55, 0.035, 0.45), (0, 2.46, 0.01), OAK_L, r=0.014, seg=3, kind='wood')
rbox('plinthe', (1.4, 0.06, 0.04), (0, 0.03, 0.19), OAK_D, r=0.012, seg=3, kind='wood')
for y in (0.04, 0.62, 1.2, 1.78, 2.36):
    rbox('planche', (1.38, 0.04, 0.34), (0, y, 0.03), OAK, r=0.012, seg=3, kind='wood')
    rbox('planche_nez', (1.38, 0.04, 0.012), (0, y, 0.205), OAK_L, r=0.005, seg=2, kind='wood')


def book(x, base, w, h, d, c, tilt=0.0, band=True, z=0.04):
    """Un livre debout dont le pied est en (x, base) ; incliné de `tilt` autour de son coin bas."""
    cy = base + h / 2 * math.cos(tilt) + w / 2 * abs(math.sin(tilt))
    cx = x
    o = rbox('livre', (w, h, d), (cx, cy, z), c, r=0.007, seg=2, kind='leather')
    put(o, (cx, cy, z), 0, 0, -tilt)
    if band and w > 0.04:
        bc = PRUSS if c in (CREAM, WHITE, PAPER, BLUSH) else CREAM
        off = h * 0.22 - h / 2  # distance du centre du livre à la bande, le long de son axe
        bx, by = cx + off * math.sin(tilt), cy + off * math.cos(tilt)
        o = rbox('titre', (w * 0.8, 0.03, 0.004), (bx, by, z + d / 2 + 0.003), bc, r=0.0012, seg=1)
        put(o, (bx, by, z + d / 2 + 0.003), 0, 0, -tilt)


def stack(x, base, n, z=0.04):
    y = base
    for k in range(n):
        w, h, d = 0.24 - k * 0.025, 0.035, 0.2 - k * 0.012
        rbox('pile', (w, h, d), (x + rnd.uniform(-0.01, 0.01), y + h / 2, z), rnd.choice(SPINES), r=0.007, seg=2, rot=(0, rnd.uniform(-0.25, 0.25), 0), kind='leather')
        rbox('pile_pages', (w - 0.02, h - 0.012, d + 0.004), (x, y + h / 2, z), PAPER, r=0.003, seg=1)
        y += h + 0.002
    return y


def row(base, x0, x1, stack_at=None, lean_at=None):
    x = x0
    while x < x1:
        if stack_at is not None and x >= stack_at:
            stack(x + 0.13, base, rnd.choice((2, 3)))
            x += 0.3
            stack_at = None
            continue
        w, h, d = rnd.uniform(0.035, 0.085), rnd.uniform(0.27, 0.46), rnd.uniform(0.2, 0.27)
        if x + w > x1:
            break
        book(x + w / 2, base, w, h, d, rnd.choice(SPINES))
        x += w + 0.004
        if lean_at is not None and x >= lean_at and x < x1 - 0.2:
            lw, lh = rnd.uniform(0.04, 0.07), rnd.uniform(0.25, 0.33)
            book(x + 0.1, base, lw, lh, 0.22, rnd.choice(SPINES), tilt=0.3)
            x += 0.2
            lean_at = None
    return x


# rangée 0 : gros livres d'art et une pile ; rangée 1 : des livres, un vase de grès, un cadre contre le fond ; rangée 2 : une suite penchée
row(0.06, -0.66, 0.05, lean_at=-0.4)
stack(0.34, 0.06, 3)
book(0.6, 0.06, 0.05, 0.33, 0.24, PRUSS)
rbox('serre_livres', (0.015, 0.14, 0.16), (0.645, 0.13, 0.04), STEEL, r=0.006, seg=2, kind='metal')
row(0.64, -0.66, -0.12)
lathe('vase', [(0.0001, 0), (0.05, 0), (0.07, 0.05), (0.075, 0.1), (0.05, 0.17), (0.03, 0.21), (0.036, 0.235), (0.0001, 0.235)], (0.0, 0.64, 0.06), 0xe8dcc6, seg=24)
torus('vase_bande', 0.071, 0.005, (0.0, 0.64 + 0.085, 0.06), TERRA, seg=24, minor=6)
o = rbox('cadre', (0.26, 0.34, 0.025), (0.38, 0.64 + 0.17, -0.07), OAK_D, r=0.01, seg=3, rot=(-0.08, 0, 0), kind='wood')
put(o, (0.38, 0.64 + 0.17, -0.07), -0.08)
o = rbox('cadre_toile', (0.2, 0.28, 0.012), (0.38, 0.64 + 0.17, -0.055), SAGE, r=0.003, seg=1)
put(o, (0.38, 0.64 + 0.17, -0.055), -0.08)
o = ell('cadre_soleil', (0.045, 0.045, 0.006), (0.4, 0.64 + 0.21, -0.049), OCHRE, seg=14)
put(o, (0.4, 0.64 + 0.21, -0.049), -0.08)
row(0.64, 0.52, 0.66)
row(1.22, -0.66, 0.0, lean_at=-0.2)
rbox('serre_livres2', (0.015, 0.14, 0.16), (0.012, 1.29, 0.04), STEEL, r=0.006, seg=2, kind='metal')
stack(0.3, 1.22, 2)
row(1.22, 0.45, 0.66)
# rangée 3 : trois bocaux de pigments (corps de la couleur, bouchon de laiton, étiquette), une boîte à crayons
for x, c in ((-0.5, OCHRE), (-0.3, TERRA), (-0.1, PRUSS)):
    cyl('bocal', 0.06, 0.15, (x, 1.8 + 0.075, 0.05), c, seg=22, bevel=0.012)
    cyl('bocal_epaule', 0.05, 0.03, (x, 1.8 + 0.165, 0.05), 0xcfe3df, seg=22, bevel=0.008)
    cyl('bouchon', 0.048, 0.03, (x, 1.8 + 0.2, 0.05), BRASS, seg=22, kind='metal')
    rbox('etiquette', (0.07, 0.05, 0.004), (x, 1.8 + 0.075, 0.05 + 0.062), CREAM, r=0.001, seg=1)
    rbox('etiquette_trait', (0.05, 0.008, 0.004), (x, 1.8 + 0.08, 0.05 + 0.0645), INK, r=0.0008, seg=1)
rbox('boite', (0.2, 0.07, 0.14), (0.52, 1.8 + 0.035, 0.05), TERRA, r=0.016, seg=3, kind='wood')
rbox('boite_couv', (0.205, 0.012, 0.145), (0.52, 1.8 + 0.076, 0.05), OCHRE_D, r=0.006, seg=2, kind='wood')
# le pot de terre cuite sur le dessus (le feuillage retombe : Corner.tsx)
hollow('pot', [(0.07, 0.0), (0.12, 0.16), (0.125, 0.165), (0.1, 0.165), (0.098, 0.14), (0.0001, 0.12)], (0.35, 2.45, 0.02), TERRA, seg=24)
cyl('terre', 0.1, 0.01, (0.35, 2.45 + 0.13, 0.02), 0x5a4030, seg=20)
save('bookcase', bake=512, bake_ao=0.45)

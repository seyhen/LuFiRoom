"""Le présentoir à trois gradins de pots (contre le mur de gauche, face à +x) : trois planchers de lattes, qui MONTENT vers le mur (le
gradin du haut est contre lui, comme un vrai présentoir), montants de bois à l'extérieur des planchers (rien ne traverse un autre
plancher), traverses, soucoupes, pots de terre cuite de trois tailles avec leur terre (les plantes restent en TSX), étiquettes.
Origine : milieu du pied du gradin du milieu au sol. Gradin i : centre x = -0,12 i, hauteur 0,3 + 0,4 i, largeur 0,5 - 0,12 i."""
import os
from _lib import *
reset()
HALF = 0.62      # demi-longueur des lattes (z)
for i in range(3):
    x0, y, w = -i * 0.12, 0.3 + i * 0.4, 0.5 - i * 0.12
    for j in range(3):
        rbox('latte', (w / 3 - 0.004, 0.04, 2 * HALF), (x0 - w / 2 + w / 6 + j * w / 3, y, 0), (WOOD, WOOD_L, WOOD)[j], r=0.014, seg=3, kind='wood')
    # le liseré de devant : une planche debout qui retient les pots
    rbox('lisere', (0.025, 0.07, 2 * HALF + 0.04), (x0 + w / 2 - 0.004, y + 0.03, 0), WOOD_D, r=0.01, seg=3, kind='wood')
    # les montants, hors des lattes : devant et derrière du gradin, jusqu'au sol
    for s in (-1, 1):
        for fx in (x0 + w / 2 - 0.03, x0 - w / 2 + 0.03):
            rbox('montant', (0.05, y - 0.02, 0.05), (fx, (y - 0.02) / 2 + 0.0, s * (HALF + 0.04)), WOOD_D, r=0.018, seg=3, kind='wood')
    # une entretoise longitudinale sous le plancher, sur les côtés (devant les pots)
    for s in (-1, 1):
        rbox('longeron', (0.04, 0.05, 0.04), (x0, y - 0.045, s * (HALF - 0.02)), WOOD_D, r=0.012, seg=3, kind='wood')
# des traverses de côté qui relient les montants de tous les gradins : deux marches en bois à chaque bout
for s in (-1, 1):
    z = s * (HALF + 0.04)
    rbox('traverse', (0.5, 0.035, 0.035), (-0.06, 0.16, z), WOOD_D, r=0.012, seg=3, kind='wood')
    rbox('traverse', (0.4, 0.035, 0.035), (-0.14, 0.58, z), WOOD_D, r=0.012, seg=3, kind='wood')
# la lame du dos, pleine, pour qu'on ne voie pas le mur à travers (contre le mur : x ≈ -0,3)
for i in range(3):
    rbox('dos', (0.02, 0.34, 2 * HALF), (-i * 0.12 - (0.5 - i * 0.12) / 2 - 0.01, 0.3 + i * 0.4 + 0.19, 0), WOOD_D, r=0.008, seg=2, kind='wood')
# les pots : rangée basse (x 0, y 0,32), moyenne (x -0,12, y 0,72), haute (x -0,24, y 1,12)
for z in (-0.45, -0.15, 0.15, 0.45):
    pot(0, 0.32, z, 0.1, 0.14)
    saucer(0, 0.32, z, 0.08)
for z in (-0.4, 0.0, 0.4):
    pot(-0.12, 0.72, z, 0.09, 0.12, TERRA_D)
for z in (-0.25, 0.25):
    pot(-0.24, 1.12, z, 0.08, 0.11)
# des pots vides de réserve et une étiquette de bois plantée devant chaque pot de la rangée basse
pot(0.1, 0.32, -0.55, 0.045, 0.06, TERRA_D, soil=False, seg=14)
pot(0.1, 0.32, 0.56, 0.05, 0.07, TERRA, soil=False, seg=14)
for z in (-0.45, -0.15, 0.15, 0.45):
    rbox('tige', (0.008, 0.09, 0.006), (0.13, 0.36, z + 0.05), WOOD_L, r=0.003, seg=2)
    rbox('etiquette', (0.006, 0.045, 0.045), (0.13, 0.41, z + 0.05), 0xf3e6c8, r=0.003, seg=2)
# une petite pelle qui dort sur le plancher haut
link('manche', (-0.2, 1.15, 0.52), (-0.08, 1.15, 0.38), 0.009, WOOD_D, seg=8)
rbox('lame', (0.07, 0.012, 0.05), (-0.25, 1.145, 0.55), STEEL, r=0.005, seg=2, rot=(0, 0.8, 0), kind='metal')
print('plantstand', export(os.path.join(OUT, 'plantstand.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

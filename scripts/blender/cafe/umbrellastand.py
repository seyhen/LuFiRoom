"""Le porte-parapluies du café : une jarre émaillée vert bouteille, évasée, ouverte (on voit le dedans sombre), au bord de laiton roulé,
avec une bague de pied, une bague au milieu, une rangée de clous, des anses, quatre pieds de laiton ; le bas est plus foncé (l'eau des parapluies).
Les parapluies qu'on y range restent dans Umbrellas.tsx. Repère : le pied de la jarre à l'origine."""
from deco import *

GREEN, GREEN_L, GREEN_D, INNER, BRASS = 0x1f6a52, 0x34a07c, 0x164c3b, 0x123a2e, 0xe0a93c
TAU = math.tau
reset()
jar = lathe('jarre', [(0.0001, 0.012), (0.165, 0.012), (0.178, 0.03), (0.176, 0.07), (0.185, 0.25), (0.2, 0.54), (0.2, 0.552), (0.17, 0.552),
                     (0.155, 0.3), (0.14, 0.06), (0.13, 0.03), (0.0001, 0.03)], (0, 0, 0), GREEN, seg=36)
def tint(r, y, nr, ny):
    if nr < -0.2:
        return INNER           # le dedans
    if ny > 0.5 and y > 0.5:
        return BRASS           # le dessus du bord
    if y < 0.2:
        return GREEN_D         # le bas, mouillé
    if y > 0.44:
        return GREEN_L         # l'épaule, plus claire
    return None
recolor(jar, tint)
torus('bord', 0.188, 0.032, (0, 0.543, 0), BRASS, seg=36, minor=8)
torus('bague_pied', 0.178, 0.026, (0, 0.06, 0), BRASS, seg=36, minor=7)
torus('bague_milieu', 0.1945, 0.016, (0, 0.34, 0), BRASS, seg=36, minor=6)
for i in range(9):
    a = i / 9 * TAU
    ell('clou', (0.024, 0.024, 0.024), (math.cos(a) * 0.1935, 0.43, math.sin(a) * 0.1935), BRASS, seg=6)
for i in range(4):
    a = i / 4 * TAU + 0.8
    ell('pied', (0.05, 0.045, 0.05), (math.cos(a) * 0.15, 0.0, math.sin(a) * 0.15), BRASS, seg=8)
for sd in (-1, 1):
    tube('anse', [(sd * 0.19, 0.46, 0), (sd * 0.236, 0.44, 0), (sd * 0.248, 0.38, 0), (sd * 0.222, 0.33, 0), (sd * 0.19, 0.32, 0)], 0.016, BRASS, seg=8)
kinds(bord='metal', bague='metal', clou='metal', pied='metal', anse='metal')
print(save('umbrellastand', bake=128))

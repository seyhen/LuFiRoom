"""Une feuille de bambou, pour les bouquets de la bambouseraie du dehors (instanciée par Trees.tsx, matériau `bambooLeaf` peint) : une
lance épaisse et arrondie, pliée le long de sa nervure et un peu arquée. Repère de l'ancienne sphère étirée qu'elle remplace : la longueur
de -1 à 1 en y, la largeur de -1 à 1 en x, l'épaisseur en z ; l'instance l'étire (0,03 × 0,2 × 0,01). 30 triangles au lieu de 168."""
from _lib import *

reset()
# la lance : de la base (y -1) à la pointe (y 1), pliée en V le long de la nervure (z), arquée vers l'arrière
blade('feuille', [(0, -1.0, 0.0), (0, -0.3, -0.25), (0, 0.4, -0.45), (0, 1.0, -0.2)], 1.9, 0.0, 0x7aa856, up=(0, 0, 1), t=0.5, steps=4)
save('bambooleaf', bake=0)

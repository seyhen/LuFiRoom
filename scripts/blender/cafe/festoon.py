"""Les ampoules de la guirlande guinguette : une ampoule de verre à col (bulb.glb, centrée sur le globe) et sa douille de laiton et de
prune, avec un œillet pour le fil (socket.glb, centrée sur son milieu). Le fil, la lueur, l'émission et la lumière restent dans Festoon.tsx.
Dimensions du TSX : le globe fait 0,045 de rayon en x/z et 0,06 en y ; la douille est 0,07 au-dessus du centre de l'ampoule."""
import math
from _street import *

PLUM, BRASS, BRASS_D = 0x6a4a8a, 0xf2b93a, 0xc88a22

# l'ampoule : un globe à col effilé, d'une seule pièce tournée (la couleur ne compte pas, le TSX met l'émission)
reset()
# globe : un œuf (rayon 0,045 au ventre), col qui se resserre vers le haut
pts = [(0.0001, -0.062), (0.02, -0.058), (0.036, -0.045), (0.044, -0.025), (0.045, -0.005), (0.042, 0.015), (0.034, 0.033), (0.025, 0.047), (0.021, 0.058), (0.0001, 0.058)]
lathe('ampoule', pts, (0, 0, 0), 0xffe2a8, seg=16, bevel=0)
n = export(os.path.join(OUT, 'bulb.glb'))
print('bulb', n, 'faces')

# la douille : culot de laiton à gorges, corps de prune, œillet pour le fil, centrée sur son milieu (y = 0 ; elle fait 0,07 de haut)
reset()
sp = [(0.0001, -0.035), (0.022, -0.035), (0.026, -0.028), (0.02, -0.02), (0.027, -0.012), (0.02, -0.004), (0.026, 0.004), (0.024, 0.016), (0.03, 0.022), (0.03, 0.03), (0.02, 0.035), (0.0001, 0.035)]
lathe('douille', sp, (0, 0, 0), BRASS, seg=10)
lathe('corps', [(0.0001, 0.028), (0.03, 0.028), (0.032, 0.034), (0.026, 0.04), (0.0001, 0.04)], (0, 0, 0), PLUM, seg=10)
torus('oeillet', 0.016, 0.007, (0, 0.056, 0), BRASS_D, rot=(math.pi / 2, 0, 0), seg=8, minor=4)
link('oeillet-pied', (0, 0.038, 0), (0, 0.044, 0), 0.012, BRASS_D, seg=6)
n = export(os.path.join(OUT, 'socket.glb'))
print('socket', n, 'faces')

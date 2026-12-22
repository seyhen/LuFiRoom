"""Le bord du tapis de lecture et ses glands (origine : le centre du tapis au sol ; la trame peinte reste un plan en TSX, posé sur le
bord à y = 0,0255) : un liseré épais de laine rouille, et aux deux bouts une rangée de glands tricotés crème (un brin court, un pompon
épais : pas de franges fines qui font peigne). Couleurs de sommets."""
import os
from _plants import *
reset()
rbox('lisere', (2.34, 0.024, 1.74), (0, 0.012, 0), RUST, r=0.012, seg=3)
bag = Bag()
for sx in (-1, 1):
    for i in range(14):
        z = -0.78 + i * (1.56 / 13)
        x0 = sx * 1.17
        tube_bm(bag(0xe9dfc6), [(x0, 0.014, z), (x0 + sx * 0.05, 0.012, z + 0.004 * ((i % 3) - 1))], 0.012, 0.01, seg=6)
        ellipsoid_bm(bag(CREAM if i % 2 else 0xf2e8d2), (x0 + sx * 0.075, 0.016, z + 0.006 * ((i % 3) - 1)), (0.03, 0.022, 0.016), d=(sx, 0, 0), up=(0, 1, 0), seg=8)
bag.flush('glands')
print('rug', export(os.path.join(OUT, 'rug.glb'), **PLANT_EXPORT), 'faces')

"""Le panier à linge de bain (repère : pied au sol) : corps évasé tressé, lattes verticales, deux cerclages de bambou, couvercle plat
de hinoki avec sa poignée. La serviette roulée dessus reste dans le TSX."""
from _lib import *

reset()
cyl('corps', 0.19, 0.24, (0, 0.12, 0), DECK, r_top=0.21, seg=28, bevel=0.01, kind='wood_v')
for y, r in ((0.06, 0.19), (0.18, 0.2)):
    torus('cerclage', r + 0.004, 0.009, (0, y, 0), BAMBOO, seg=32, minor=8, kind='wood_v')
for i in range(20):
    a = i / 20 * TAU
    rbox('latte', (0.012, 0.22, 0.01), (math.cos(a) * 0.205, 0.12, math.sin(a) * 0.205), 0x73482c, r=0.004, seg=2, rot=(0, -a, 0))
cyl('couvercle', 0.215, 0.018, (0, 0.249, 0), HINOKI, seg=28, bevel=0.006, kind='wood')
rbox('poignee', (0.12, 0.022, 0.03), (-0.1, 0.275, 0.06), HINOKI_D, r=0.01, seg=3, rot=(0, 0.3, 0), kind='wood')
# le noeud de corde qui ferme le panier
torus('corde', 0.215, 0.006, (0, 0.235, 0), 0xe8dcc0, seg=32, minor=5)
save('basket', bake=128)

"""La caisse de vivres du fond : claire-voie de bois, couvercle de planches, deux poignées de corde sur les flancs, une sangle de cuir et
une étiquette de livraison clouée. Le pochoir peint reste en TSX. Pied au sol, face avant +z. Dessus à y = 0,5, la lampe tempête dessus."""
import os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
W, D, TOP = 0.6, 0.44, 0.5
slat_crate(W, D, TOP)
# la sangle de cuir qui fait le tour (en travers des lattes), clouée
for s in (-1, 1):
    rbox('sangle', (0.04, TOP - 0.07, D + 0.016), (s * 0.22, (TOP - 0.07) / 2 + 0.01, 0), LEATHER_D, r=0.008, seg=3, kind='leather')
# les poignées de corde sur les flancs : un arc de corde passé dans deux trous
for s in (-1, 1):
    sweep('corde', [(s * 0.3, TOP * 0.5, -0.06), (s * 0.335, TOP * 0.62, -0.05), (s * 0.34, TOP * 0.7, 0), (s * 0.335, TOP * 0.62, 0.05), (s * 0.3, TOP * 0.5, 0.06)], 0.012, ROPE, seg=8, sub=5)
    for z in (-0.06, 0.06):
        ell('noeud', (0.018, 0.018, 0.018), (s * 0.3, TOP * 0.5, z), ROPE, seg=8)
# une étiquette de livraison (papier) clouée sur le coin avant, et une éraflure claire
rbox('etiquette', (0.09, 0.06, 0.008), (0.07, TOP * 0.3, D / 2 + 0.005), PAPER, r=0.003, seg=2)
rbox('eraflure', (0.1, 0.012, 0.01), (-0.1, TOP * 0.18, D / 2 + 0.0), 0xd9b27a, r=0.004, seg=2, kind='wood')
n = export(os.path.join(OUT, 'supplycrate.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.5)
print('supplycrate', n)

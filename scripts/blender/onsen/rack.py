"""Le séchoir à serviettes (repère : le groupe de TowelRack, pied au sol, barre selon x) : deux montants de hinoki sur patins, chapiteaux
tournés, grande barre de bambou, traverse basse. Les serviettes (étoffe) restent dans le TSX."""
from _lib import *

reset()
for x in (-0.5, 0.5):
    cyl('montant', 0.034, 1.0, (x, 0.5, 0), HINOKI, r_top=0.028, seg=16, bevel=0.008, kind='wood_v')
    rbox('patin', (0.1, 0.035, 0.34), (x, 0.0175, 0), HINOKI_D, r=0.012, seg=4, kind='wood')
    lathe('chapiteau', [(0.0001, 0), (0.03, 0.0), (0.036, 0.015), (0.026, 0.04), (0.03, 0.06), (0.018, 0.085), (0.0001, 0.1)], (x, 1.0, 0), HINOKI, seg=14, bevel=0.003, kind='wood')
    # un petit contrefort de chaque côté du pied
    rbox('contrefort', (0.04, 0.16, 0.04), (x, 0.1, 0.1), HINOKI_D, r=0.012, seg=3, rot=(-0.35, 0, 0), kind='wood')
    rbox('contrefort', (0.04, 0.16, 0.04), (x, 0.1, -0.1), HINOKI_D, r=0.012, seg=3, rot=(0.35, 0, 0), kind='wood')
cyl('barre', 0.02, 1.08, (0, 0.94, 0), BAMBOO, rot=(0, 0, PI2), seg=12, bevel=0.005, kind='wood_v')
for x in (-0.54, -0.2, 0.2, 0.54):
    torus('noeud_bambou', 0.021, 0.005, (x, 0.94, 0), 0x8f7d3e, rot=(0, 0, PI2), seg=12, minor=5)
cyl('traverse', 0.016, 1.0, (0, 0.3, 0), HINOKI, rot=(0, 0, PI2), seg=10, bevel=0.004, kind='wood_v')
save('rack', bake=256)

"""La caisse du gramophone (une seule texture) : coffret d'acajou à pilastres et chapiteaux, façade à claire-voie de laiton, coins de laiton,
couvercle mouluré, pieds en boule, plateau de laiton, manivelle et sa poignée, col du pavillon, boîte d'aiguilles. Le disque, le bras
et le pavillon bougent : ils restent dans le TSX (Gramophone.tsx). Repère : celui du groupe à l'échelle 1 du TSX (le pied de la caisse)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

reset()
rbox('caisse', (0.48, 0.19, 0.44), (0, 0.12, 0), MAHO, r=0.035, seg=5, kind='wood')
rbox('couvercle', (0.52, 0.03, 0.48), (0, 0.232, 0), MAHO_D, r=0.014, seg=4, kind='wood')
rbox('socle', (0.52, 0.03, 0.48), (0, 0.035, 0), MAHO_D, r=0.014, seg=4, kind='wood')
for x in (-0.2, 0.2):
    for z in (-0.18, 0.18):
        ell('pied', (0.03, 0.022, 0.03), (x, 0.02, z), MAHO_D, seg=10, kind='wood')
        cyl('pilastre', 0.022, 0.17, (x * 1.18, 0.135, z * 1.18), MAHO_L, seg=10, kind='wood_v')
        ell('chapiteau', (0.03, 0.016, 0.03), (x * 1.18, 0.218, z * 1.18), BR, seg=10, kind='metal')
# façade à claire-voie : un cadre de laiton et ses barreaux devant un fond de velours
rbox('facade_fond', (0.26, 0.1, 0.01), (0, 0.13, 0.222), VEL_D, r=0.004, seg=2, kind='fabric')
rbox('facade_cadre', (0.29, 0.13, 0.012), (0, 0.13, 0.218), BR, r=0.01, seg=3, kind='metal')
for k in range(7):
    cyl('barreau', 0.006, 0.1, (-0.105 + k * 0.035, 0.13, 0.232), BR, seg=6, kind='metal')
for x in (-0.12, 0.12):
    ell('rosace', (0.016, 0.016, 0.008), (x * 1.55, 0.13, 0.226), GOLD, seg=10, kind='metal')
# le plateau de laiton (le disque tourne dessus, dans le TSX)
lathe('plateau', [(0.001, 0), (0.215, 0), (0.222, 0.008), (0.215, 0.016), (0.001, 0.016)], (0, 0.246, 0.02), BR, seg=36, kind='metal')
# la manivelle sur le côté +x : axe, coude, poignée d'acajou
cyl('manivelle_axe', 0.009, 0.07, (0.275, 0.14, 0), BR, rot=(0, 0, PI2), seg=8, kind='metal')
rbox('manivelle_bras', (0.016, 0.11, 0.016), (0.31, 0.14, 0.04), BR, r=0.007, rot=(PI2, 0, 0), seg=2, kind='metal')
cyl('manivelle_poignee', 0.016, 0.06, (0.33, 0.14, 0.09), MAHO_D, rot=(0, 0, PI2), seg=10, kind='wood')
# le col du pavillon : il sort du couvercle à l'arrière et monte vers le pavillon
tube('col', [(-0.12, 0.24, -0.14), (-0.12, 0.27, -0.14)], 0.04, BR, seg=12)
torus('col_bague', 0.042, 0.01, (-0.12, 0.25, -0.14), GOLD, seg=16, minor=6, kind='metal')
# la boîte d'aiguilles en fer-blanc, posée sur le couvercle
cyl('aiguilles', 0.03, 0.02, (0.18, 0.257, -0.17), 0x6a8ab8, seg=14, kind='metal')
cyl('aiguilles_couv', 0.032, 0.008, (0.18, 0.27, -0.17), GOLD, seg=14, kind='metal')
save('gramophone', 256)

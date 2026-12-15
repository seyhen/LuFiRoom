"""Le buffet bas du tourne-disque : caisson de chêne à plateau mouluré, quatre pieds fuselés évasés, deux portes coulissantes sauge à
poignées de laiton, une bande de laiton au soubassement, et dessus, à gauche, un bac de disques (cadre de chêne, pochettes colorées debout) ;
le tourne-disque lui-même (socle, plateau d'acier, support du bras, boutons : `turntable`) est dans un autre modèle. Repère : le centre
du buffet au sol, les portes regardent +z ; le dessus est à 0,5."""
import math
from _lib import *

reset()
rbox('corps', (1.3, 0.35, 0.46), (0, 0.295, 0), OAK, r=0.03, seg=4, kind='wood')
rbox('plateau', (1.36, 0.04, 0.5), (0, 0.48, 0), OAK_L, r=0.016, seg=4, kind='wood')
rbox('soubassement', (1.2, 0.03, 0.4), (0, 0.105, 0), OAK_D, r=0.01, seg=3, kind='wood')
for sx in (-1, 1):
    for sz in (-1, 1):
        post('pied', (sx * 0.5, 0.0, sz * 0.14), (sx * 0.52, 0.12, sz * 0.15), 0.045, 0.045, OAK_D, r=0.018)
    for dx in (-0.32, 0.32):
        pass
for x in (-0.32, 0.32):
    rbox('porte', (0.6, 0.3, 0.02), (x, 0.31, 0.235), SAGE, r=0.012, seg=3, kind='wood')
    rbox('porte_cadre', (0.5, 0.22, 0.012), (x, 0.31, 0.248), 0x8fa98c, r=0.01, seg=3, kind='wood')
    rbox('poignee', (0.016, 0.07, 0.018), (x - math.copysign(0.22, x), 0.33, 0.258), BRASS, r=0.006, seg=3, kind='metal')
rbox('rail', (1.28, 0.012, 0.018), (0, 0.164, 0.245), BRASS, r=0.004, seg=2, kind='metal')
# le bac de disques : cadre de chêne, pochettes debout de couleurs, un disque sorti à moitié
cx, cz = -0.42, -0.03
rbox('bac_fond', (0.36, 0.014, 0.34), (cx, 0.5 + 0.007, cz), OAK_D, r=0.005, seg=2, kind='wood')
for z in (-0.17, 0.17):
    rbox('bac_bout', (0.36, 0.2, 0.014), (cx, 0.5 + 0.1, cz + z), OAK_D, r=0.006, seg=3, kind='wood')
for sx in (-1, 1):
    rbox('bac_cote', (0.014, 0.12, 0.34), (cx + sx * 0.18, 0.5 + 0.06, cz), OAK_D, r=0.006, seg=3, kind='wood')
cols = [TERRA, PRUSS, OCHRE, CREAM, BLUSH, SAGE, 0xe0586e, PRUSS]
for i, c in enumerate(cols):
    z = cz - 0.135 + i * 0.038
    tilt = (i - 3.5) * 0.012
    o = rbox('pochette', (0.31, 0.3, 0.012), (cx, 0.5 + 0.015 + 0.15, z), c, r=0.004, seg=2, kind='fabric')
    put(o, (cx, 0.5 + 0.015 + 0.15, z), tilt)
    # un rond de couleur imprimé sur la pochette, du côté de la caméra
    o = cyl('pochette_rond', 0.07, 0.003, (cx, 0.5 + 0.015 + 0.19, z + 0.0075), PAPER if c not in (CREAM, BLUSH) else PRUSS, rot=(math.pi / 2, 0, 0), seg=14)
    put(o, (cx, 0.5 + 0.015 + 0.19, z + 0.0075), math.pi / 2 + tilt)
save('sideboard', bake=256)

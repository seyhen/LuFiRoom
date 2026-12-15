"""Le casier à toiles de l'atelier : un socle de chêne, deux montants bas aux bouts, une barre de maintien en laiton, et sept toiles qui s'y
tiennent debout comme des disques dans un bac (certaines de face, peintes à plat d'un jour sur l'autre, d'autres retournées sur leur
châssis), une toile de protection tachée de peinture jetée sur le montant de devant. Repère : le centre du socle, le casier court
le long de z, les toiles regardent +z/-z."""
import math
from _lib import *

reset()
rbox('socle', (0.5, 0.06, 1.0), (0, 0.03, 0), OAK_D, r=0.02, seg=3, kind='wood')
for z in (-0.48, 0.48):
    rbox('montant', (0.5, 0.36, 0.04), (0, 0.21, z), OAK_D, r=0.016, seg=3, kind='wood')
    ell('montant_haut', (0.1, 0.02, 0.025), (0, 0.39, z), OAK, seg=10, kind='wood')
for x in (-0.2, 0.2):
    cyl('barre', 0.01, 0.96, (x, 0.3, 0), BRASS, rot=(math.pi / 2, 0, 0), seg=8, kind='metal')
# les toiles : (couleur de la face, hauteur, face visible côté +z ?) ; la face peinte porte une touche de couleur, le dos son châssis
tw = [(WHITE, 0.62, True), (PRUSS, 0.8, True), (OAK_L, 0.56, False), (TERRA, 0.74, True), (WHITE, 0.66, False), (CREAM, 0.84, True), (PRUSS, 0.6, False)]
for i, (c, h, front) in enumerate(tw):
    z = -0.4 + i * 0.133
    tilt = (0.05 if i % 2 else -0.05)
    cy = h / 2 + 0.07
    o = rbox('toile', (0.44, h, 0.03), (0, cy, z), c, r=0.01, seg=3, kind='fabric' if front else 'wood')
    put(o, (0, cy, z), tilt)
    # sur une face peinte, une masse de couleur ; au dos, le châssis (deux traverses de chêne)
    sgn = 1 if front else -1
    if front:
        col = [SAGE, OCHRE, BLUSH, PRUSS, TERRA, SAGE, CREAM][i]
        o = ell('masse', (0.15, h * 0.2, 0.004), (0.02, cy + h * 0.1, z + 0.016), col, seg=14)
        put(o, (0.02, cy + h * 0.1, z + 0.016), tilt)
    else:
        o = rbox('traverse', (0.4, 0.04, 0.02), (0, cy, z + sgn * 0.017), OAK, r=0.006, seg=2, kind='wood')
        put(o, (0, cy, z + sgn * 0.017), tilt)
# une toile de protection jetée sur le montant de devant, tachée de peinture
rbox('bache_dessus', (0.4, 0.014, 0.1), (0.0, 0.4, 0.48), CREAM, r=0.006, seg=3, kind='fabric')
rbox('bache_pan', (0.4, 0.24, 0.014), (0.0, 0.29, 0.54), CREAM, r=0.006, seg=3, kind='fabric')
ell('bache_tache', (0.06, 0.05, 0.004), (0.08, 0.3, 0.549), TERRA, seg=10)
ell('bache_tache2', (0.035, 0.03, 0.004), (-0.1, 0.25, 0.549), PRUSS, seg=10)
save('canvasrack', bake=256)

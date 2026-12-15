"""Le fauteuil de lecture de l'atelier : velours ocre moelleux (assise creusée sous un gros coussin, dossier en coquille qui enveloppe les
épaules, accoudoirs ronds), clous de laiton le long du bas, boutons capitonnés, passepoil ; coussin de velours bleu de Prusse calé dans le
dossier, plaid de laine crème rayé de terre cuite jeté sur l'accoudoir gauche avec ses franges, pieds tournés de chêne. Repère : le pied
du fauteuil, dos à -z, l'assise regarde +z."""
import math
from _lib import *

reset()
VEL, VEL_D, VEL_L = 0xd9a441, 0xc08d2e, 0xe6b95a
NAVY, NAVY_L = 0x2c4a6e, 0x3b5f88
tilt = -0.14
# l'assise : un socle bas, un coussin d'assise gonflé, son dessus bombé
rbox('socle', (0.8, 0.26, 0.74), (0, 0.3, 0.0), VEL_D, r=0.1, seg=6, kind='fabric')
rbox('coussin', (0.56, 0.16, 0.62), (0, 0.46, 0.06), VEL_L, r=0.07, seg=6, kind='fabric')
ell('coussin_haut', (0.27, 0.06, 0.3), (0, 0.5, 0.07), VEL_L, seg=24, kind='fabric')
# le dossier en coquille : un mur épais penché, une lentille bombée devant, des épaules qui avancent
rbox('dossier', (0.8, 0.68, 0.2), (0, 0.72, -0.3), VEL, r=0.1, seg=6, rot=(tilt, 0, 0), kind='fabric')
ell('dossier_haut', (0.36, 0.3, 0.08), (0, 0.8, -0.24), VEL_L, rot=(tilt, 0, 0), seg=24, kind='fabric')
ell('crete', (0.34, 0.09, 0.1), (0, 1.07, -0.35), VEL, rot=(tilt, 0, 0), seg=20, kind='fabric')
for s in (-1, 1):
    ell('aile', (0.09, 0.28, 0.12), (s * 0.37, 0.62, -0.2), VEL, rot=(tilt, 0, 0), seg=18, kind='fabric')
    # l'accoudoir : un massif, un gros rouleau qui avance, sa volute de face
    rbox('accoudoir', (0.17, 0.32, 0.68), (s * 0.4, 0.46, 0.04), VEL, r=0.08, seg=6, kind='fabric')
    ell('rouleau', (0.105, 0.06, 0.36), (s * 0.4, 0.62, 0.05), VEL_L, seg=20, kind='fabric')
    ell('volute', (0.1, 0.1, 0.03), (s * 0.4, 0.58, 0.40), VEL_L, seg=16, kind='fabric')
    torus('volute_r', 0.055, 0.013, (s * 0.4, 0.58, 0.425), VEL_D, rot=(math.pi / 2, 0, 0), seg=18, minor=6, kind='fabric')
    ell('bouton_v', (0.022, 0.022, 0.016), (s * 0.4, 0.58, 0.438), VEL_D, seg=10)
# passepoil le long de l'avant du coussin d'assise et du socle
cyl('passepoil_s', 0.014, 0.52, (0, 0.382, 0.365), VEL_D, rot=(0, 0, math.pi / 2), seg=10, kind='fabric')
cyl('passepoil_a', 0.012, 0.5, (0, 0.545, 0.38), VEL_D, rot=(0, 0, math.pi / 2), seg=10, kind='fabric')
# les boutons du capitonnage, trois sur le dossier
for x, y in ((-0.17, 0.73), (0.17, 0.73), (0.0, 0.88), (0.0, 0.6)):
    ell('capiton', (0.022, 0.022, 0.014), (x * 1.0, y, -0.18 + (y - 0.73) * -0.14 * -0.0), VEL_D, seg=10)
# les clous de laiton sous l'assise, sur l'avant
for i in range(9):
    ell('clou', (0.011, 0.011, 0.009), (-0.32 + i * 0.08, 0.215, 0.372), BRASS, seg=8, kind='metal')
# le coussin bleu de Prusse, calé contre le dossier
o = rbox('coussin_bleu', (0.38, 0.34, 0.1), (0.1, 0.66, -0.15), NAVY, r=0.045, seg=5, kind='fabric')
put(o, (0.1, 0.66, -0.15), -0.2, 0.1, 0.15)
o = ell('coussin_bleu_h', (0.18, 0.16, 0.055), (0.1, 0.66, -0.12), NAVY_L, seg=18, kind='fabric')
put(o, (0.1, 0.66, -0.12), -0.2, 0.1, 0.15)
ell('coussin_bouton', (0.02, 0.02, 0.012), (0.098, 0.665, -0.085), NAVY, seg=8)
# le plaid : le dessus de l'accoudoir gauche, le pan qui retombe dehors, bordé de terre cuite, frangé
rbox('plaid_assise', (0.17, 0.02, 0.42), (-0.4, 0.682, 0.05), CREAM, r=0.012, seg=3, kind='fabric')
rbox('plaid_dehors', (0.02, 0.28, 0.42), (-0.497, 0.54, 0.05), CREAM, r=0.012, seg=3, kind='fabric')
rbox('plaid_coin', (0.04, 0.04, 0.42), (-0.485, 0.68, 0.05), CREAM, r=0.018, seg=3, kind='fabric')
for z in (-0.12, 0.2):
    rbox('plaid_raie', (0.172, 0.022, 0.03), (-0.4, 0.682, z), TERRA, r=0.005, seg=2, kind='fabric')
    rbox('plaid_raie2', (0.023, 0.28, 0.03), (-0.497, 0.54, z), TERRA, r=0.005, seg=2, kind='fabric')
for i in range(10):
    cyl('frange', 0.005, 0.06, (-0.497, 0.37, -0.145 + i * 0.045), CREAM, seg=5, r_top=0.004, kind='fabric')
# un livre ouvert à plat sur l'accoudoir droit (trace d'usage) : couvertures bleue, pages crème
rbox('livre_c', (0.2, 0.025, 0.14), (0.4, 0.69, 0.15), NAVY, r=0.01, seg=3, rot=(0, 0.3, 0), kind='leather')
ell('livre_p', (0.095, 0.012, 0.065), (0.4, 0.712, 0.15), PAPER, rot=(0, 0.3, 0), seg=14)
# les pieds tournés, évasés
LEG = [(0.0001, 0), (0.026, 0.004), (0.032, 0.02), (0.022, 0.06), (0.018, 0.1), (0.03, 0.14), (0.034, 0.165), (0.0001, 0.165)]
for x, z in ((-0.3, -0.28), (0.3, -0.28), (-0.3, 0.28), (0.3, 0.28)):
    lathe('pied', LEG, (x, 0, z), OAK_D, rot=(-z * 0.35, 0, x * 0.35), seg=14, kind='wood')
save('armchair', bake=256)

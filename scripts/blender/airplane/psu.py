"""Un bloc de services sous le coffre à bagages (repère : le dessous du coffre en y = 0, au-dessus de la rangée) : un caisson d'ivoire
arrondi, le logement de la lampe de lecture (la lentille, qui s'allume, reste dans le TSX), la bouche d'air orientable dans sa rotule,
le bouton d'appel et le bouton de lampe, la grille du haut-parleur, les deux pictogrammes allumés (ceinture, sortie) en pastilles."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

PSU, PSU_D, NOZ, NOZ_D, BLUE, GRILL, AMBER = 0xdedad0, 0xc9c4b8, 0x8f8a7c, 0x6e6a60, 0x4d6ad0, 0xa9a395, 0xf2c060
reset()
rbox('caisson', (0.6, 0.065, 0.34), (0, -0.028, 0), PSU, r=0.028, seg=4)
rbox('joint', (0.61, 0.01, 0.35), (0, -0.0, 0), PSU_D, r=0.005, seg=2)
# le logement de la lampe : une bague autour de la lentille
torus('bague', 0.05, 0.01, (-0.17, -0.062, 0), PSU_D, seg=24, minor=6)
# la bouche d'air : une rotule, une buse, sa molette
ell('rotule', (0.05, 0.025, 0.05), (0.02, -0.06, 0), PSU_D, seg=18)
ell('buse', (0.034, 0.03, 0.034), (0.02, -0.08, 0), NOZ, seg=16)
cyl('buse_bout', 0.016, 0.014, (0.02, -0.105, 0), NOZ_D, seg=12)
# les boutons : appel (bleu), lampe (crème) ; la grille du haut-parleur
cyl('appel', 0.022, 0.014, (0.19, -0.062, 0.05), BLUE, seg=14)
cyl('lampe', 0.018, 0.012, (0.19, -0.061, -0.02), 0xf6f1e4, seg=14)
for i in range(4):
    rbox('grille', (0.09, 0.008, 0.008), (0.19, -0.059, -0.075 - i * 0.016), GRILL, r=0.003, seg=1)
# les pictogrammes : deux pastilles ambrées vers l'allée
for x in (-0.06, 0.08):
    cyl('picto', 0.02, 0.008, (x, -0.059, 0.12), AMBER, seg=14)
save('psu', bake=128, normal=0.3, pattern=0.2)

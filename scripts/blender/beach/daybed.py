"""Le lit de jour de la plage : cadre de rotin aux pieds tournés, flanc à barreaux d'osier, dossier roulé, matelas de lin capitonné
(boutons, passepoil), trois gros coussins (lin, rayé corail, turquoise), un traversin beurre, le plaid de verre de mer et ses franges,
un livre ouvert. Un seul modèle, origine = le pied du lit (centré), le dossier côté -x, le flanc côté pièce +x."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

LINEN, CREAM, CORAL, TURQ, SEAG, BUTTER = 0xf7f1e6, 0xf6efe4, 0xf08a76, 0x3fb8b0, 0xa8dccb, 0xf6d071
RAT, RAT_L, CANE, CANE_L, WOOD, BRASS = 0xd6ae78, 0xe3c08c, 0xd9b27c, 0xf0cf9c, 0xb98a5e, 0xe8c9a0
reset()
# pieds tournés sur une bague claire
LEG = [(0.0001, 0), (0.04, 0), (0.05, 0.015), (0.04, 0.03), (0.028, 0.06), (0.038, 0.1), (0.045, 0.14), (0.034, 0.175), (0.04, 0.2), (0.0001, 0.2)]
for x in (-0.38, 0.38):
    for z in (-1.0, 1.0):
        lathe('pied', LEG, (x, 0, z), WOOD, seg=18, kind='wood')
        cyl('bague', 0.046, 0.012, (x, 0.04, z), BRASS, seg=16, kind='metal')
# le cadre : caisse de rotin, un cordon de cane dessous, la ceinture claire en haut
rbox('caisse', (0.92, 0.2, 2.16), (0, 0.27, 0), RAT, r=0.07, seg=5, kind='wood_v')
rbox('ceinture', (0.94, 0.03, 2.18), (0, 0.375, 0), CANE_L, r=0.014, seg=4, kind='wood_v')
cyl('cordon', 0.025, 2.1, (0.465, 0.2, 0), CANE, rot=(PI2, 0, 0), seg=12, kind='wood_v')
cyl('cordon_bas', 0.02, 2.1, (-0.465, 0.18, 0), CANE, rot=(PI2, 0, 0), seg=12, kind='wood_v')
# les barreaux d'osier du flanc, serrés, alternés
for i in range(16):
    rbox('barreau', (0.03, 0.14, 0.06), (0.466, 0.285, -0.99 + i * 0.132), CANE_L if i % 2 == 0 else 0xe3bd8a, r=0.012, seg=3, kind='wood_v')
# dossier : panneau, gros rouleau en haut, boutons de bout
rbox('dossier', (0.14, 0.5, 2.16), (-0.44, 0.58, 0), RAT, r=0.06, seg=5, kind='wood_v')
cyl('rouleau', 0.075, 2.2, (-0.44, 0.84, 0), CANE, rot=(PI2, 0, 0), seg=18, kind='wood_v')
for z in (-1.1, 1.1):
    ell('bout', (0.085, 0.085, 0.07), (-0.44, 0.84, z), CANE_L, seg=14, kind='wood_v')
for z in (-1.06, 1.06):
    rbox('flanc', (0.92, 0.42, 0.12), (0, 0.54, z), RAT, r=0.06, seg=5, kind='wood_v')
    cyl('rouleau_f', 0.06, 0.94, (0, 0.77, z), CANE, rot=(0, 0, PI2), seg=16, kind='wood_v')
# le matelas : un bloc très rond, son passepoil sur le dessus et le long du bas
rbox('matelas', (0.84, 0.17, 1.96), (0.04, 0.455, 0), LINEN, r=0.075, seg=6, kind='fabric')
rbox('assise_creux', (0.7, 0.025, 1.8), (0.04, 0.545, 0), 0xefe6d4, r=0.012, seg=3, kind='fabric')
cyl('pp_g', 0.014, 1.88, (0.44, 0.535, 0), CREAM, rot=(PI2, 0, 0), seg=8, kind='fabric')
cyl('pp_g2', 0.014, 1.88, (-0.36, 0.535, 0), CREAM, rot=(PI2, 0, 0), seg=8, kind='fabric')
cyl('pp_av', 0.014, 0.8, (0.04, 0.535, 0.97), CREAM, rot=(0, 0, PI2), seg=8, kind='fabric')
cyl('pp_ar', 0.014, 0.8, (0.04, 0.535, -0.97), CREAM, rot=(0, 0, PI2), seg=8, kind='fabric')
# capitonnage : 2 x 5 boutons de lin, nichés dans un creux
for sx in (-1, 1):
    for z in (-0.76, -0.38, 0, 0.38, 0.76):
        ell('creux', (0.034, 0.012, 0.034), (0.04 + sx * 0.17, 0.552, z), 0xd9ccb6, seg=12, kind='fabric')
        ell('bouton', (0.017, 0.012, 0.017), (0.04 + sx * 0.17, 0.558, z), CORAL, seg=10)
# les trois gros coussins contre le dossier : lin, rayé corail, turquoise
pillow('cous_a', (0.5, 0.24, 0.62), (-0.3, 0.7, -0.62), LINEN, rot=(0, 0, -0.18), dimple=0.03, p=4.0)
pillow('cous_b', (0.48, 0.24, 0.6), (-0.3, 0.7, 0.02), CREAM, rot=(0, 0, -0.2), stripe=(CORAL, CREAM, 7), seg=72, dimple=0.03, p=4.0)
pillow('cous_c', (0.46, 0.24, 0.58), (-0.3, 0.69, 0.64), TURQ, rot=(0, 0, -0.18), dimple=0.03, p=4.0)
# le traversin beurre, posé en travers, deux ficelles aux bouts
cyl('traversin', 0.075, 0.38, (-0.04, 0.63, 0.4), BUTTER, rot=(0.25, 0.3, PI2 - 0.25), seg=18, kind='fabric')
for s in (-1, 1):
    ell('bout_t', (0.07, 0.07, 0.03), (-0.04 - 0.12 * s * math.cos(0.3) - 0, 0.63 + 0.0, 0.4), 0xe6bb55, rot=(0, 0, 0), seg=10)
# le plaid : posé sur le matelas, pan qui retombe sur le flanc, franges
rbox('plaid', (0.84, 0.022, 0.5), (0.1, 0.568, 0.72), SEAG, r=0.01, seg=3, kind='knit')
rbox('plaid_lis1', (0.84, 0.004, 0.03), (0.1, 0.581, 0.55), 0xfff4e6, r=0.002, seg=1)
rbox('plaid_lis2', (0.84, 0.004, 0.03), (0.1, 0.581, 0.89), 0xfff4e6, r=0.002, seg=1)
rbox('pan', (0.026, 0.28, 0.5), (0.512, 0.43, 0.72), SEAG, r=0.01, seg=3, kind='knit')
rbox('pan_h', (0.1, 0.03, 0.5), (0.46, 0.575, 0.72), SEAG, r=0.012, seg=3, kind='knit')
for i in range(11):
    cyl('frange', 0.006, 0.075, (0.514, 0.255, 0.49 + i * 0.047), LINEN, seg=5)
# un livre ouvert retourné
for s in (-1, 1):
    rbox('livre', (0.12, 0.022, 0.17), (0.2 + s * 0.052, 0.585, -0.2), CORAL, r=0.008, seg=2, rot=(0, 0.4, -s * 0.3))
    rbox('pages', (0.11, 0.012, 0.16), (0.2 + s * 0.052, 0.592, -0.2), 0xfff4e6, r=0.004, seg=1, rot=(0, 0.4, -s * 0.3))
save('daybed', bake=512, normal=0.6, pattern=0.25, bake_ao=0.45)

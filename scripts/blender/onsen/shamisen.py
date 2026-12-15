"""Le shamisen debout sur son support (repère de Shamisen.tsx, avant le groupe à l'échelle 1,3) : caisse carrée de cèdre tendue de
peau, plaque de cuir du plectre, chevalet d'ivoire, long manche de bois rouge, sillet noir, tête recourbée et ses trois chevilles,
cordon de soie rouge au bas du manche, plectre d'ivoire sur sa dalle de hinoki. Les cordes (qui vibrent) restent dans le TSX."""
from _lib import *

reset()
# le support : une dalle de hinoki sur deux patins
rbox('dalle', (0.38, 0.03, 0.22), (0, 0.045, 0), HINOKI, r=0.014, seg=4, kind='wood')
for x in (-0.14, 0.14):
    rbox('patin', (0.07, 0.03, 0.2), (x, 0.015, 0), HINOKI_D, r=0.012, seg=4, kind='wood')
# le plectre (bachi) : une feuille de ginkgo d'ivoire posée sur la dalle
ell('bachi', (0.07, 0.006, 0.085), (0.14, 0.066, 0.03), PAPER, rot=(0, 0.5, 0), seg=18)
ell('bachi_bord', (0.075, 0.004, 0.09), (0.14, 0.062, 0.03), RED, rot=(0, 0.5, 0), seg=18)
# la caisse : cadre de cèdre, peau tendue devant, plaque de cuir du plectre
rbox('caisse', (0.3, 0.3, 0.1), (0, 0.2, 0), CEDAR, r=0.05, seg=6, kind='wood')
rbox('caisse_cerclage', (0.31, 0.31, 0.03), (0, 0.2, -0.03), CEDAR_L, r=0.05, seg=5, kind='wood')
rbox('peau', (0.266, 0.266, 0.016), (0, 0.2, 0.057), PAPER, r=0.04, seg=5, kind='leather')
ell('plaque', (0.075, 0.045, 0.006), (0, 0.17, 0.066), DECK, seg=18, kind='leather')
ell('usure', (0.03, 0.02, 0.004), (0, 0.15, 0.07), 0x6b4630, seg=12)
# le chevalet d'ivoire sur deux pieds
rbox('chevalet', (0.1, 0.014, 0.03), (0, 0.2, 0.087), CERAMIC, r=0.006, seg=3)
for x in (-0.035, 0.035):
    rbox('chevalet_pied', (0.014, 0.03, 0.026), (x, 0.185, 0.077), CERAMIC, r=0.005, seg=3)
# le manche : long fuseau de bois rouge, sillet noir en haut du corps
cyl('manche', 0.03, 0.92, (0, 0.8, -0.006), DECK, r_top=0.024, seg=16, bevel=0.01, kind='wood')
rbox('sillet', (0.065, 0.02, 0.05), (0, 0.35, 0.016), INK, r=0.008, seg=3)
cyl('cordon', 0.034, 0.02, (0, 0.5, -0.006), RED, seg=14, bevel=0.005, kind='fabric')
cyl('cordon2', 0.033, 0.014, (0, 0.53, -0.006), 0xf2c84a, seg=14, bevel=0.004, kind='fabric')
# la tête recourbée, ses trois chevilles d'ivoire, le bout retourné
g = Grp((0, 1.215, -0.012), rx=-0.35)
rbox('tete', (0.07, 0.17, 0.055), g.p((0, 0.02, 0)), DECK, r=0.022, seg=5, rot=g.r(), kind='wood')
for y, s in ((-0.05, 1), (0.0, -1), (0.05, 1)):
    cyl('cheville', 0.009, 0.075, g.p((s * 0.065, y, 0)), CERAMIC, rot=g.r((0, 0, PI2)), seg=10, bevel=0.003)
    ell('cheville_bout', (0.022, 0.022, 0.022), g.p((s * 0.108, y, 0)), CERAMIC, seg=12)
rbox('tete_bout', (0.05, 0.05, 0.045), g.p((0, 0.105, -0.01)), DECK, r=0.018, seg=4, rot=g.r((0.4, 0, 0)), kind='wood')
ell('tete_laiton', (0.026, 0.012, 0.024), g.p((0, 0.128, -0.016)), 0xe8b040, seg=12, rot=g.r((0.4, 0, 0)), kind='metal')
save('shamisen', bake=256)

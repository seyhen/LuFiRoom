"""La table à cartes du gardien et son tabouret : plateau de chêne à filet de laiton, quatre pieds tournés (bille, fuseau, bagues),
tablier à planches, tiroir à bouton de laiton, traverses basses et planche sur laquelle sont roulées trois cartes marines ; le tabouret
rond à assise de cuir bombée cloutée, trois pieds évasés et leur cerclage. Origine : le centre de la table au sol ; le tabouret est à
(0,05 ; 0 ; 1,1) comme dans la scène. Le plateau est à y = 1,0 (la carte, les instruments et la lampe restent dans le TSX)."""
from _lib import *
reset()
TOP = 1.0
rbox('plateau', (1.7, 0.07, 0.92), (0, TOP - 0.035, 0), OAK, r=0.028, seg=5, kind='wood')
rbox('chant', (1.72, 0.02, 0.94), (0, TOP - 0.075, 0), OAK_D, r=0.008, seg=3, kind='wood')
LEG = [(0.0001, 0), (0.04, 0), (0.052, 0.03), (0.046, 0.065), (0.032, 0.12), (0.03, 0.26), (0.046, 0.3), (0.052, 0.34), (0.036, 0.4), (0.03, 0.62), (0.034, 0.76), (0.05, 0.79), (0.056, 0.82), (0.056, 0.93), (0.0001, 0.93)]
sc = (TOP - 0.07) / 0.93
for dx, dz in [(-0.76, -0.38), (0.76, -0.38), (-0.76, 0.38), (0.76, 0.38)]:
    lathe('pied', [(r, y * sc) for r, y in LEG], (dx, 0, dz), OAK_D, seg=16, kind='wood')
rbox('tablier_av', (1.5, 0.12, 0.03), (0, TOP - 0.14, 0.4), OAK, r=0.012, seg=3, kind='wood')
for dx in (-0.76, 0.76):
    rbox('tablier_c', (0.03, 0.12, 0.76), (dx, TOP - 0.14, 0), OAK, r=0.012, seg=3, kind='wood')
rbox('tablier_ar', (1.5, 0.12, 0.03), (0, TOP - 0.14, -0.4), OAK, r=0.012, seg=3, kind='wood')
rbox('filet', (0.012, 0.014, 0.7), (0.772, TOP - 0.1, 0), BRASS, r=0.004, seg=2, kind='metal')
rbox('filet_av', (1.3, 0.014, 0.012), (0, TOP - 0.1, 0.418), BRASS, r=0.004, seg=2, kind='metal')
# le tiroir : un panneau en saillie, une moulure, un bouton de laiton
rbox('tiroir', (0.6, 0.1, 0.04), (-0.2, TOP - 0.14, 0.43), OAK_P, r=0.015, seg=3, kind='wood')
rbox('moulure', (0.5, 0.06, 0.012), (-0.2, TOP - 0.14, 0.456), OAK, r=0.006, seg=2, kind='wood')
ell('bouton', (0.028, 0.028, 0.026), (-0.2, TOP - 0.14, 0.47), BRASS, seg=12, kind='metal')
# traverses basses et la planche aux cartes roulées
rbox('trav_av', (1.5, 0.05, 0.05), (0, 0.3, 0.38), OAK_D, r=0.015, seg=3, kind='wood')
rbox('trav_c', (0.05, 0.05, 0.76), (0.76, 0.3, 0), OAK_D, r=0.015, seg=3, kind='wood')
rbox('trav_g', (0.05, 0.05, 0.76), (-0.76, 0.3, 0), OAK_D, r=0.015, seg=3, kind='wood')
rbox('planche', (1.4, 0.025, 0.66), (0, 0.34, 0), OAK_P, r=0.008, seg=2, kind='wood')
for i, (c, r0, z) in enumerate(((0xe9dcc0, 0.04, -0.16), (0xdccfae, 0.034, -0.02), (0xefe4cc, 0.038, 0.14))):
    cyl('rouleau', r0, 0.6 - i * 0.08, (-0.1 + i * 0.12, 0.3725 + r0, z), c, rot=(0, 0, PI2), seg=14, kind='fabric')
    torus('ruban', r0 + 0.003, 0.006, (-0.1 + i * 0.12 + 0.08, 0.3725 + r0, z), RED, rot=(0, 0, PI2), seg=14, minor=5, kind='fabric')
# le tabouret
SX, SZ = 0.05, 1.1
lathe('assise', [(0.0001, 0.5), (0.19, 0.5), (0.205, 0.515), (0.2, 0.535), (0.17, 0.562), (0.1, 0.58), (0.0001, 0.585)], (SX, 0, SZ), LEATHER, seg=28, kind='leather')
cyl('couronne', 0.215, 0.05, (SX, 0.48, SZ), OAK_D, seg=28, bevel=0.012, kind='wood')
for i in range(14):
    a = i / 14 * TAU
    ell('clou', (0.012, 0.012, 0.012), (SX + math.cos(a) * 0.205, 0.512, SZ + math.sin(a) * 0.205), BRASS, seg=6, kind='metal')
for i in range(3):
    a = i / 3 * TAU + 0.4
    tube('pied_t', [(SX + math.cos(a) * 0.25, 0.0, SZ + math.sin(a) * 0.25), (SX + math.cos(a) * 0.2, 0.3, SZ + math.sin(a) * 0.2), (SX + math.cos(a) * 0.18, 0.48, SZ + math.sin(a) * 0.18)], [0.036, 0.028, 0.034], OAK_D, seg=10, kind='wood')
torus('cerclage', 0.205, 0.014, (SX, 0.22, SZ), OAK_D, seg=28, minor=6, kind='wood')
save('charttable', bake=256, normal=0.4, pattern=0.25, bake_ao=0.5)

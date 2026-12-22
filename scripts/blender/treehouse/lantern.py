"""La lanterne-tempête au coin de devant à gauche (repère de Extras.tsx `StormLantern`, avant l'échelle 1,4). Pied de fer embouti,
réservoir rouille à bouchon, molette de mèche, les deux montants de garde, le chapeau ajouré, l'anse et son anneau, la mèche ; une
boîte d'allumettes à ses pieds. Le verre reste dans le TSX."""
from _lib import *
reset()
RUST = 0xd8794e
lathe('pied', [(0.0001, 0.0), (0.06, 0.0), (0.064, 0.012), (0.056, 0.03), (0.0001, 0.03)], (0, 0, 0), IRON, seg=24, kind='metal')
lathe('reservoir', [(0.0001, 0.028), (0.048, 0.03), (0.05, 0.042), (0.036, 0.055), (0.0001, 0.055)], (0, 0, 0), RUST, seg=24)
cyl('bouchon', 0.01, 0.014, (0.035, 0.05, 0.015), BRASS, seg=10, rot=(0.3, 0, -0.3), kind='metal')
cyl('molette', 0.014, 0.006, (0.0, 0.058, 0.05), BRASS, rot=(PI2, 0, 0), seg=12)
cyl('porte_meche', 0.014, 0.02, (0, 0.064, 0), BRASS, seg=12, kind='metal')
cyl('meche', 0.005, 0.016, (0, 0.08, 0), 0x3a2a20, seg=6)
for k in (-1, 1):
    tube('montant', [(k * 0.046, 0.05, 0), (k * 0.05, 0.12, 0), (k * 0.042, 0.19, 0)], 0.0045, IRON, seg=6)
# le chapeau ajouré : un tronc de cône à trous, son déflecteur, la cheminée
lathe('chapeau', [(0.032, 0.18), (0.052, 0.18), (0.05, 0.195), (0.03, 0.21), (0.0001, 0.21)], (0, 0, 0), IRON, seg=24, kind='metal')
for k in range(8):
    a = k * PI / 4
    cyl('jour', 0.005, 0.004, (math.cos(a) * 0.042, 0.196, math.sin(a) * 0.042), 0x1c1612, rot=(0, 0, 0), seg=6)
cyl('cheminee', 0.014, 0.025, (0, 0.222, 0), IRON, r_top=0.011, seg=12)
lathe('coiffe', [(0.0001, 0.233), (0.022, 0.233), (0.018, 0.243), (0.0001, 0.247)], (0, 0, 0), IRON, seg=16)
tube('anse', [(math.cos(t) * 0.052, 0.2 + math.sin(t) * 0.052, 0) for t in [i / 12 * PI for i in range(13)]], 0.0055, IRON, seg=6)
torus('anneau', 0.012, 0.004, (0, 0.262, 0), IRON, rot=(PI2, 0, 0), seg=12, minor=4)
# la boîte d'allumettes à son pied, entrouverte
rbox('allumettes', (0.06, 0.016, 0.04), (0.1, 0.008, 0.05), 0xe2a93e, r=0.004, rot=(0, 0.5, 0))
rbox('allumettes_tiroir', (0.05, 0.012, 0.036), (0.115, 0.011, 0.06), LINEN, r=0.003, rot=(0, 0.5, 0))
for k in range(3):
    rod('allumette', (0.1 + k * 0.006, 0.019, 0.06), (0.15 + k * 0.006, 0.02, 0.08 + k * 0.004), 0.0022, PLANK, seg=4)
    ell('tete', (0.0035, 0.0035, 0.0035), (0.15 + k * 0.006, 0.02, 0.08 + k * 0.004), TERRA, seg=6)
finish('lantern', 128)

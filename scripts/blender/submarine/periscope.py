"""Le périscope d'observation de laiton (repère de SubDress.tsx : embase à l'origine, oculaires vers +z) : embase évasée, fût, trois
bagues, bague de rotation, deux poignées de bois à bout de laiton, boîte à oculaires avec œilletons, tête à prisme, vis de blocage.
Les petites lentilles de verre restent dans le TSX."""
from _lib import *

reset()
lathe('embase', [(0, 0), (0.22, 0), (0.235, 0.02), (0.2, 0.06), (0.12, 0.1), (0.075, 0.16), (0.07, 0.2), (0.0, 0.2)], (0, 0, 0), HULL_D, seg=32, kind='metal')
torus('embase_b', 0.225, 0.014, (0, 0.025, 0), BRASS_D, seg=32, minor=8, kind='metal')
cyl('fut', 0.055, 2.7, (0, 1.5, 0), BRASS_D, seg=20, kind='metal')
for y in (0.55, 1.15, 2.2):
    cyl('bague', 0.07, 0.06, (0, y, 0), BRASS, seg=20, bevel=0.01, kind='metal')
    torus('bague_f', 0.07, 0.008, (0, y + 0.03, 0), BRASS_D, seg=20, minor=6, kind='metal')
cyl('rotation', 0.09, 0.08, (0, 1.2, 0), IRON, seg=22, bevel=0.01, kind='metal')
for s in (-1, 1):
    cyl('poignee_t', 0.013, 0.42, (s * 0.25, 1.2, 0), BRASS, rot=(0, 0, PI2), seg=8, kind='metal')
    cyl('poignee', 0.024, 0.16, (s * 0.5, 1.2, 0), WOOD, rot=(0, 0, PI2), seg=12, kind='wood')
    ell('poignee_b', (0.028, 0.028, 0.028), (s * 0.585, 1.2, 0), BRASS, seg=12, kind='metal')
# la vis de blocage et sa molette, sur la bague du bas
ell('vis', (0.03, 0.03, 0.03), (0.0, 0.55, 0.09), BRASS, seg=10, kind='metal')
cyl('molette', 0.03, 0.025, (0.0, 0.55, 0.125), BRASS_D, rot=(PI2, 0, 0), seg=12, kind='metal')
# la boîte à oculaires
rbox('boite', (0.24, 0.26, 0.2), (0, 1.62, 0), HULL_D, r=0.04, seg=5, kind='leather')
rbox('boite_b', (0.26, 0.04, 0.22), (0, 1.76, 0), BAND, r=0.015, seg=3, kind='metal')
rbox('boite_b2', (0.26, 0.04, 0.22), (0, 1.48, 0), BAND, r=0.015, seg=3, kind='metal')
for x in (-0.055, 0.055):
    cyl('oeilleton', 0.034, 0.06, (x, 1.63, 0.12), 0x5e1f27, rot=(PI2, 0, 0), seg=14, r_top=0.045, kind='leather')
cyl('mise_au_point', 0.015, 0.14, (0, 1.44, 0.1), BRASS, rot=(PI2, 0, 0), seg=10, kind='metal')
ell('mise_pomme', (0.026, 0.026, 0.026), (0, 1.44, 0.17), BRASS_D, seg=10, kind='metal')
# la tête à prisme
cyl('tete', 0.085, 0.3, (0, 2.88, 0), BRASS, seg=22, r_top=0.07, kind='metal')
torus('tete_b', 0.095, 0.02, (0, 3.05, 0), BAND, seg=22, minor=8, kind='metal')
ell('capuchon', (0.07, 0.045, 0.07), (0, 3.08, 0), BRASS_D, seg=16, kind='metal')
torus('objectif', 0.042, 0.012, (0, 2.91, -0.072), BAND, rot=(PI2, 0, 0), seg=16, minor=6, kind='metal')
finish('periscope', 256)

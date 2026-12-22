"""Le lavabo d'angle du compartiment (une seule texture) : meuble d'acajou à porte et plinthe, dessus de marbre, cuvette de porcelaine
ouverte à liseré bleu (l'eau reste dans le TSX), robinet en col de cygne et ses deux croisillons, porte-serviette et serviette à liteaux,
porte-savon et savon, gobelet et blaireau, cadre de laiton du miroir (la glace reste dans le TSX).
Repère : le pied du meuble (x = -1,6, z = -2,85 dans la pièce) ; la paroi en z = -0,15, il regarde +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

MARBLE = 0xece6dc
reset()
rbox('meuble', (0.6, 0.86, 0.3), (0, 0.5, 0.0), MAHO, r=0.035, seg=5, kind='wood')
rbox('plinthe', (0.64, 0.08, 0.32), (0, 0.04, 0.005), MAHO_D, r=0.025, seg=3, kind='wood')
panel('porte', 0.44, 0.58, (0, 0.46, 0.15), MAHO_D, face='z', frame=MAHO_L)
knob('bouton', 0.16, 0.5, 0.19, BR, r=0.018)
rbox('marbre', (0.66, 0.05, 0.34), (0, 0.955, 0.01), MARBLE, r=0.02, seg=4, kind='marble')
rbox('dosseret', (0.66, 0.16, 0.03), (0, 1.06, -0.145), MARBLE, r=0.012, seg=3, kind='marble')
# la cuvette ouverte : paroi, bord roulé, intérieur, fond (dessus du marbre à 0,98)
lathe('cuvette', [(0.001, 0.0), (0.12, 0.0), (0.175, 0.075), (0.19, 0.09), (0.18, 0.098), (0.168, 0.09), (0.11, 0.012), (0.001, 0.012)], (0, 0.98, 0.02), PORC, seg=32, kind='stone')
torus('cuvette_lis', 0.181, 0.005, (0, 1.078, 0.02), RIM_B, seg=32, minor=5, kind='stone')
cyl('bonde', 0.02, 0.006, (0, 0.995, 0.02), STEEL, seg=12, kind='metal')
# le robinet en col de cygne et ses deux croisillons de laiton
cyl('robinet_pied', 0.022, 0.08, (0, 1.02, -0.13), BR, seg=12, kind='metal')
tube('robinet_col', [(0, 1.05, -0.13), (0, 1.15, -0.12), (0, 1.2, -0.08), (0, 1.19, -0.04), (0, 1.15, -0.02)], 0.013, BR, seg=8)
ell('robinet_bec', (0.016, 0.02, 0.016), (0, 1.14, -0.02), BR, seg=10, kind='metal')
for s in (-1, 1):
    cyl('tete', 0.016, 0.05, (s * 0.12, 1.005, -0.12), BR, seg=10, kind='metal')
    for a in (0, PI2):
        rbox('croisillon', (0.07, 0.012, 0.014), (s * 0.12, 1.038, -0.12), BR, r=0.005, rot=(0, a, 0), seg=2, kind='metal')
    ell('pastille', (0.012, 0.008, 0.012), (s * 0.12, 1.048, -0.12), 0xfbf8f2 if s < 0 else 0x6a8ab8, seg=8, kind='stone')
# le porte-savon et son savon rose, le gobelet et son blaireau
rbox('porte_savon', (0.1, 0.02, 0.07), (0.25, 0.99, 0.08), STEEL, r=0.009, seg=3, kind='metal')
rbox('savon', (0.07, 0.03, 0.045), (0.25, 1.012, 0.08), 0xf2b6c4, r=0.014, seg=4, kind='stone')
lathe('gobelet', [(0.001, 0), (0.028, 0), (0.034, 0.09), (0.03, 0.09), (0.024, 0.006), (0.001, 0.006)], (-0.24, 0.98, 0.0), PORC, seg=18, kind='stone')
torus('gobelet_lis', 0.032, 0.003, (-0.24, 1.07, 0.0), RIM_B, seg=18, minor=4, kind='stone')
cyl('blaireau_manche', 0.014, 0.07, (-0.235, 1.07, 0.0), WOOL_W, rot=(0, 0, 0.15), seg=10, kind='stone')
ell('blaireau_poils', (0.025, 0.035, 0.025), (-0.245, 1.12, 0.0), 0x8a6a52, seg=10, kind='knit')
# le porte-serviette de laiton sur le côté +x, une serviette à liteaux bordeaux pliée dessus
for z in (-0.08, 0.08):
    tube('ps_bras', [(0.3, 0.78, z), (0.36, 0.78, z)], 0.01, BR, seg=6)
cyl('ps_barre', 0.012, 0.2, (0.36, 0.78, 0.0), BR, rot=(PI2, 0, 0), seg=8, kind='metal')
rbox('serviette', (0.022, 0.42, 0.2), (0.37, 0.62, 0.0), SHEET_W, r=0.01, seg=3, kind='fabric')
rbox('serviette_dos', (0.022, 0.3, 0.2), (0.35, 0.67, 0.0), SHEET_W, r=0.01, seg=3, kind='fabric')
for y in (0.48, 0.51):
    rbox('liteau', (0.024, 0.014, 0.202), (0.371, y, 0.0), VEL, r=0.004, seg=1, kind='fabric')
# le cadre de laiton du miroir (glace dans le TSX, à z = -0,12, y = 1,6) et sa tablette de verre
rbox('miroir_cadre', (0.52, 0.64, 0.03), (0, 1.6, -0.14), BR, r=0.03, seg=4, kind='metal')
for s in (-1, 1):
    ell('miroir_rivet', (0.014, 0.014, 0.01), (s * 0.22, 1.6 + 0.28, -0.124), GOLD, seg=8, kind='metal')
    ell('miroir_rivet', (0.014, 0.014, 0.01), (s * 0.22, 1.6 - 0.28, -0.124), GOLD, seg=8, kind='metal')
rbox('tablette', (0.4, 0.016, 0.08), (0, 1.25, -0.1), BR, r=0.007, seg=2, kind='metal')
lathe('flacon', [(0.001, 0), (0.025, 0), (0.028, 0.06), (0.012, 0.08), (0.012, 0.1), (0.001, 0.1)], (0.12, 1.258, -0.1), 0x9ac4c8, seg=14, kind='stone')
ell('flacon_bouchon', (0.016, 0.014, 0.016), (0.12, 1.365, -0.1), GOLD, seg=8, kind='metal')
save('washstand', 256, decimate=0.6)

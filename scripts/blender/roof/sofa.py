"""Le canapé d'extérieur du toit : cadre de teck massif (pieds tournés, accoudoirs à chapeau, dossier à lattes), deux assises et deux dossiers
en coussins épais passepoilés, trois coussins de couleur, un plaid écossais frangé sur l'assise du bout, un livre sur l'accoudoir.
Repère : le centre du canapé, le dossier à -x, l'assise regarde +x, longueur sur z (2,9). Tout est fixe : le TSX ne fait que le poser."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))

TEAK, TEAK_L, TEAK_D = 0xa8754a, 0xbf8a5a, 0x6e4a32
CREAM, CREAM_D = 0xefe4cf, 0xdccfb2
reset()

# les pieds : une toupie tournée sous chaque coin
for x in (-0.38, 0.38):
    for z in (-1.36, 1.36):
        lathe('pied', [(0.001, 0), (0.05, 0), (0.058, 0.02), (0.045, 0.07), (0.052, 0.12), (0.06, 0.15), (0.001, 0.155)], (x, 0.0, z), TEAK_D, seg=14, kind='wood')
# le socle et sa latte de façade (en teck clair, pas au ras)
rbox('socle', (0.92, 0.24, 2.9), (0, 0.27, 0), TEAK, r=0.05, seg=4, kind='wood')
rbox('latte', (0.025, 0.07, 2.5), (0.465, 0.3, 0), TEAK_L, r=0.012, seg=3, kind='wood')
# les accoudoirs : un bloc plein, un chapeau plus large, une moulure
for s in (-1, 1):
    z = s * 1.37
    rbox('accoudoir', (0.92, 0.5, 0.18), (0, 0.5, z), TEAK, r=0.05, seg=4, kind='wood')
    rbox('chapeau', (1.0, 0.05, 0.24), (0.0, 0.775, z), TEAK_L, r=0.025, seg=3, kind='wood')
    rbox('moulure', (0.94, 0.04, 0.21), (0, 0.41, z), TEAK_D, r=0.018, seg=3, kind='wood')
    # un panneau en creux sur la face vue du bout
    rbox('panneau', (0.5, 0.26, 0.012), (0.04, 0.53, z + s * 0.095), TEAK_D, r=0.02, seg=3, kind='wood')
# le dossier : montants, lisses, barreaux
rbox('lisse', (0.11, 0.1, 2.9), (-0.43, 0.95, 0), TEAK_L, r=0.04, seg=4, kind='wood')
for y in (0.52, 0.68, 0.82):
    rbox('latte', (0.06, 0.08, 2.74), (-0.43, y, 0), TEAK, r=0.025, seg=3, kind='wood')
for z in (-1.25, -0.62, 0.0, 0.62, 1.25):
    rbox('barreau', (0.08, 0.5, 0.08), (-0.43, 0.62, z), TEAK_D, r=0.03, seg=3, kind='wood')

# les coussins d'assise : gonflés, un jonc sur le devant, un bouton au centre
for z in (-0.66, 0.66):
    rbox('assise', (0.8, 0.19, 1.24), (0.03, 0.485, z), CREAM, r=0.085, seg=6, kind='fabric')
    cyl('jonc', 0.017, 1.08, (0.43, 0.505, z), CREAM_D, rot=(math.pi / 2, 0, 0), seg=10)
    ell('bouton', (0.03, 0.012, 0.03), (0.03, 0.585, z), CREAM_D, seg=10)
# les coussins de dossier, appuyés au dossier, un peu penchés
for z in (-0.66, 0.66):
    rbox('dos', (0.22, 0.5, 1.24), (-0.29, 0.8, z), CREAM, r=0.09, seg=6, rot=(0, 0, -0.13), kind='fabric')
    ell('bouton', (0.012, 0.03, 0.03), (-0.17, 0.82, z), CREAM_D, seg=10)

# trois coussins de couleur (gros, moelleux), jetés contre le dossier
rbox('c_moutarde', (0.16, 0.38, 0.38), (-0.12, 0.78, -0.98), 0xd9a441, r=0.07, seg=5, rot=(0.15, 0.2, -0.28), kind='fabric')
rbox('c_rouille', (0.15, 0.36, 0.36), (-0.12, 0.77, 1.0), 0xb4573a, r=0.07, seg=5, rot=(-0.15, -0.2, -0.28), kind='fabric')
rbox('c_canard', (0.14, 0.32, 0.4), (-0.1, 0.75, 0.18), 0x2f6b6b, r=0.07, seg=5, rot=(0, 0.1, -0.22), kind='fabric')
# un passepoil sur le coussin rouille (une bande claire)
rbox('c_bande', (0.02, 0.37, 0.05), (-0.04, 0.77, 1.0), 0xe9c9a0, r=0.01, seg=2, rot=(-0.15, -0.2, -0.28), kind='fabric')

# le plaid écossais sur l'assise du bout : dessus + retombée devant, franges, quadrillage de bandes
RED, DK, GOLD = 0x8e2f3a, 0x3b1620, 0xd9b95a
PY = 0.595
rbox('plaid', (0.5, 0.035, 0.74), (0.1, PY, 0.66), RED, r=0.016, seg=3, kind='knit')
rbox('plaid_av', (0.035, 0.28, 0.74), (0.355, 0.47, 0.66), RED, r=0.016, seg=3, kind='knit')
for i, z in enumerate((0.42, 0.54, 0.78, 0.9)):
    rbox('bz', (0.52, 0.006, 0.045 if i % 2 == 0 else 0.02), (0.1, PY + 0.019, z), DK if i % 2 == 0 else GOLD, r=0.002, seg=1, kind='knit')
    rbox('bz_av', (0.007, 0.28, 0.045 if i % 2 == 0 else 0.02), (0.376, 0.47, z), DK if i % 2 == 0 else GOLD, r=0.002, seg=1, kind='knit')
for i, x in enumerate((-0.05, 0.1, 0.25)):
    rbox('bx', (0.045, 0.006, 0.76), (x, PY + 0.019, 0.66), DK, r=0.002, seg=1, kind='knit')
for k in range(11):
    z = 0.3 + k * 0.072
    cyl('frange', 0.008, 0.07, (0.355, 0.295, z), GOLD, seg=6)

# un livre refermé et une tasse posés sur le chapeau de l'accoudoir du fond
rbox('livre', (0.2, 0.045, 0.3), (0.0, 0.825, -1.37), 0x2a4a6a, r=0.012, seg=3, rot=(0, 0.35, 0))
rbox('pages', (0.19, 0.03, 0.28), (0.0, 0.826, -1.37), 0xf3ead2, r=0.006, seg=2, rot=(0, 0.35, 0))
rbox('livre2', (0.17, 0.035, 0.24), (0.0, 0.868, -1.37), 0xb4573a, r=0.012, seg=3, rot=(0, 0.1, 0))

n = export(os.path.join(OUT, 'sofa.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.4)
print('sofa', n, 'faces')

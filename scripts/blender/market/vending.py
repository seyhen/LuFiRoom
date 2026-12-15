"""Le distributeur de boissons (le caisson fixe) : corps indigo épais, socle de fonte, chapeau rouge, cadre de vitrine en quatre bandes autour d'un fond
sombre, panneau de monnaie, boutons colorés, fente, trappe à pièces, bac et canettes tombées, grille d'aération, pied de bac. Visage vers +z.
La vitrine éclairée (plan peint `K.vending`) et les halos restent en TSX : elle se pose à z = 0,412, le fond sombre est derrière."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
INDIGO, IRON, RED, RED_L, STEEL, STEEL_D, YELLOW, TEAL, CREAM = 0x27358c, 0x2c2838, 0xd6334f, 0xe9647a, 0xa5b0c2, 0x4b5568, 0xf2c04a, 0x2f9a98, 0xf0e6d0
reset()
rbox('corps', (0.95, 1.9, 0.78), (0, 0.98, 0), INDIGO, r=0.08, kind='metal')
rbox('socle', (0.99, 0.1, 0.82), (0, 0.07, 0), IRON, r=0.04, kind='metal')
rbox('chapeau', (0.99, 0.06, 0.82), (0, 1.92, 0), RED, r=0.03)
rbox('chapeau-bande', (0.97, 0.03, 0.8), (0, 1.86, 0), RED_L, r=0.012)
# le cadre de la vitrine : quatre bandes (la vitre peinte vient se loger à z = 0,412), fond sombre derrière
rbox('fond-vitrine', (0.82, 1.64, 0.03), (0, 1.02, 0.385), 0x15101a, r=0.01)
for y, h in ((1.86, 0.1), (0.15, 0.1)):
    rbox('cadre-h', (0.88, h, 0.03), (0, y, 0.395), IRON, r=0.014, kind='metal')
for x in (-0.42, 0.42):
    rbox('cadre-v', (0.07, 1.78, 0.03), (x, 1.0, 0.395), IRON, r=0.014, kind='metal')
rbox('tablette', (0.84, 0.035, 0.05), (0, 0.205, 0.42), STEEL_D, r=0.012, kind='metal')
# le panneau de monnaie et ses boutons : fente, trappe, trois boutons ronds, lecteur
rbox('panneau', (0.24, 0.36, 0.025), (0.28, 0.6, 0.41), STEEL_D, r=0.01, kind='metal')
rbox('fente', (0.1, 0.012, 0.015), (0.28, 0.72, 0.427), 0x15101a, r=0.004, seg=2)
rbox('lecteur', (0.12, 0.05, 0.015), (0.28, 0.66, 0.427), 0x15101a, r=0.008, seg=2)
rbox('trappe', (0.08, 0.06, 0.015), (0.28, 0.5, 0.427), IRON, r=0.01, seg=2)
for i, c in enumerate((RED, YELLOW, TEAL)):
    cyl('bouton', 0.022, 0.022, (0.22 + i * 0.06, 0.58, 0.435), c, rot=(math.pi / 2, 0, 0), seg=12, bevel=0.007)
# le bac de retrait, ses canettes tombées, le bandeau lumineux du bas, la grille d'aération
rbox('bac', (0.5, 0.07, 0.02), (-0.12, 0.15, 0.415), 0x15101a, r=0.01)
link('canette', (-0.22, 0.245, 0.43), (-0.1, 0.25, 0.43), 0.026, RED, seg=12)
link('canette', (-0.07, 0.245, 0.43), (0.04, 0.25, 0.43), 0.026, TEAL, seg=12)
# aération du flanc
for z in (-0.2, 0.0, 0.2):
    rbox('grille-flanc', (0.012, 0.4, 0.1), (0.48, 1.2, z), IRON, r=0.004, seg=1)
for sx in (-1, 1):
    rbox('pied', (0.1, 0.03, 0.82), (sx * 0.4, 0.015, 0), IRON, r=0.01, seg=2)
print('vending', export(os.path.join(OUT, 'vending.glb'), bake=BAKE), 'faces')

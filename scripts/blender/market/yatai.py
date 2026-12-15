"""La carriole de ramen (le corps fixe) : coffre de bois à lattes et poteaux d'angle, deux grandes roues à jante cerclée, cadre du menu à la craie et
deux portes coulissantes, plateau de bois clair à rebord crème, poteaux arrière et poutre, plaques de réchaud et boutons, bombonne de gaz et son tuyau,
essuie-mains pendu à la barre. Centre au sol (x, z de la carriole), comptoir à 0,99, comptoir au nord (z−), clients au sud (z+).
Reste en TSX : le menu peint, le noren, les lanternes, le wok, la marmite, le cuisinier, les clients, les bols, les tabourets, les condiments."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
WOOD, WOOD_D, WOOD_P, CREAM, STEEL, STEEL_D, RED, RED_D, BRASS, IRON, INDIGO = 0x8a5636, 0x4e3128, 0xd8a878, 0xf0e6d0, 0xa5b0c2, 0x4b5568, 0xd6334f, 0x8a2036, 0xf2b93a, 0x2c2838, 0x27358c
TOP = 0.99
reset()
# le coffre : un caisson épais, quatre montants d'angle, trois lattes en relief, un socle
rbox('coffre', (2.1, 0.7, 0.9), (0, 0.6, 0), WOOD, r=0.05, kind='wood_v')
rbox('socle', (2.14, 0.05, 0.94), (0, 0.27, 0), WOOD_D, r=0.02, kind='wood')
for x in (-1.02, 1.02):
    for z in (-0.42, 0.42):
        rbox('montant', (0.1, 0.78, 0.1), (x, 0.62, z), WOOD_D, r=0.03, kind='wood_v')
for y in (0.38, 0.6, 0.82):
    rbox('latte', (2.1, 0.014, 0.012), (0, y, 0.455), WOOD_D, r=0.004, seg=2)
# les deux roues : jante de bois cerclée de fer, huit rayons, moyeu de laiton, écrou
for x in (-0.88, 0.88):
    torus('jante', 0.3, 0.042, (x, 0.3, 0.52), WOOD_D, rot=(math.pi / 2, 0, 0), seg=32, minor=10, kind='wood')
    torus('cerclage', 0.335, 0.012, (x, 0.3, 0.52), IRON, rot=(math.pi / 2, 0, 0), seg=32, minor=6, kind='metal')
    for i in range(8):
        a = i / 8 * math.pi
        link('rayon', (x + 0.3 * math.cos(a), 0.3 + 0.3 * math.sin(a), 0.52), (x - 0.3 * math.cos(a), 0.3 - 0.3 * math.sin(a), 0.52), 0.014, WOOD, seg=6)
    cyl('moyeu', 0.062, 0.1, (x, 0.3, 0.52), BRASS, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.015, kind='metal')
    cyl('ecrou', 0.028, 0.03, (x, 0.3, 0.585), STEEL, rot=(math.pi / 2, 0, 0), seg=8, bevel=0.006, kind='metal')
# le cadre du menu (le panneau peint est en TSX) et les deux portes coulissantes
rbox('menu-cadre', (0.64, 0.47, 0.04), (0, 0.6, 0.47), WOOD_D, r=0.015, kind='wood')
for x, hx in ((-0.56, 0.12), (0.56, -0.12)):
    rbox('porte', (0.4, 0.42, 0.025), (x, 0.6, 0.462), WOOD_D, r=0.012, kind='wood')
    rbox('porte-cadre', (0.34, 0.36, 0.01), (x, 0.6, 0.478), WOOD, r=0.01, kind='wood')
    cyl('poignee', 0.012, 0.08, (x + hx, 0.6, 0.495), BRASS, seg=8, bevel=0.004, kind='metal')
# le plateau : bois clair, rebord crème, deux rainures de débord
rbox('plateau', (2.3, 0.08, 1.1), (0, TOP - 0.04, 0), WOOD_P, r=0.03, kind='wood')
rbox('rebord', (2.32, 0.03, 0.04), (0, TOP - 0.02, 0.55), CREAM, r=0.012)
rbox('rebord-g', (0.04, 0.03, 1.1), (-1.16, TOP - 0.02, 0), CREAM, r=0.012)
rbox('rebord-d', (0.04, 0.03, 1.1), (1.16, TOP - 0.02, 0), CREAM, r=0.012)
# poteaux arrière, poutre, barre à crochets
for x in (-1.12, 1.12):
    cyl('poteau', 0.04, 1.65, (x, 1.78, -0.52), WOOD_D, seg=12, bevel=0.01, r_top=0.036, kind='wood_v')
    ell('chapeau', (0.052, 0.03, 0.052), (x, 2.6, -0.52), WOOD, seg=12)
rbox('poutre', (2.5, 0.08, 0.08), (0, 2.55, -0.52), WOOD_D, r=0.03, kind='wood')
rbox('barre', (2.3, 0.05, 0.05), (0, 1.6, -0.52), WOOD_D, r=0.018, kind='wood')
# l'essuie-mains indigo qui pend à la barre (x 0,75), noué sur un crochet de laiton
cyl('crochet', 0.01, 0.07, (0.75, 1.63, -0.46), BRASS, rot=(math.pi / 2, 0, 0), seg=8)
rbox('essuie-mains', (0.2, 0.34, 0.025), (0.75, 1.44, -0.46), INDIGO, r=0.012, kind='fabric')
rbox('essuie-bande', (0.2, 0.03, 0.03), (0.75, 1.38, -0.46), CREAM, r=0.012, kind='fabric')
# les plaques des réchauds, les boutons de gaz sous le plateau
for x in (0.5, -0.62):
    rbox('plaque', (0.62, 0.04, 0.54), (x, TOP + 0.02, -0.12), STEEL_D, r=0.015, kind='metal')
    for sx in (-1, 1):
        for sz in (-1, 1):
            ell('brule', (0.03, 0.015, 0.03), (x + sx * 0.2, TOP + 0.045, -0.12 + sz * 0.17), IRON, seg=8)
for x in (-0.7, -0.54, 0.42, 0.58):
    cyl('bouton', 0.022, 0.04, (x, TOP - 0.09, 0.56), RED, rot=(math.pi / 2, 0, 0), seg=12, bevel=0.007)
    cyl('bouton-base', 0.032, 0.012, (x, TOP - 0.09, 0.545), STEEL, rot=(math.pi / 2, 0, 0), seg=12, kind='metal')
# la bombonne de gaz au flanc, son col, sa vanne et son tuyau qui monte à la carriole
cyl('bombonne', 0.15, 0.4, (1.4, 0.2, -0.35), RED_D, seg=28, bevel=0.04, kind='metal')
ell('bombonne-dome', (0.15, 0.07, 0.15), (1.4, 0.4, -0.35), RED_D, seg=24)
band('bombonne-frette', 0.153, 0.014, 0.1, IRON, pos=(1.4, 0, -0.35), seg=28, minor=6)
band('bombonne-pied', 0.15, 0.012, 0.02, IRON, pos=(1.4, 0, -0.35), seg=28, minor=6)
cyl('bombonne-col', 0.035, 0.05, (1.4, 0.48, -0.35), BRASS, seg=10, bevel=0.008, kind='metal')
band('bombonne-collerette', 0.09, 0.012, 0.47, STEEL_D, pos=(1.4, 0, -0.35), seg=20, minor=6)
cyl('vanne', 0.04, 0.02, (1.4, 0.53, -0.35), RED, seg=10, bevel=0.006)
sweep('tuyau', [(1.4, 0.54, -0.35), (1.36, 0.72, -0.3), (1.2, 0.8, -0.1), (1.08, 0.7, 0.0)], 0.014, IRON, seg=8, sub=5)
print('yatai', export(os.path.join(OUT, 'yatai.glb'), bake=BAKE), 'faces')

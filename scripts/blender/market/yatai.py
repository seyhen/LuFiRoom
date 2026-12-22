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

# ---- ce qui est posé sur le comptoir (repère de la carriole) : le réchaud du wok, les paniers vapeur, la pile de bols, la planche à découper,
# les condiments, la théière et ses tasses, les bras des lanternes d'angle
WX, WZ = -0.62, -0.12
lathe('wok-rechaud', [(0.0001, 0.0), (0.22, 0.0), (0.225, 0.02), (0.2, 0.05), (0.15, 0.055), (0.11, 0.035), (0.0001, 0.035)], (WX, TOP + 0.04, WZ), IRON, seg=32, kind='metal')
for i in range(3):
    a = i / 3 * math.tau + 0.5
    rbox('wok-patte', (0.03, 0.07, 0.03), (WX + math.cos(a) * 0.17, TOP + 0.125, WZ + math.sin(a) * 0.17), IRON, r=0.01, kind='metal')
cyl('wok-manette', 0.028, 0.03, (WX, TOP + 0.065, WZ + 0.235), RED, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.008)
# trois paniers vapeur de bambou empilés, leur couvercle à bouton
PX, PZ = -0.1, -0.3
for i in range(3):
    y = TOP + i * 0.075
    cyl('panier', 0.13, 0.062, (PX, y + 0.035, PZ), WOOD_P, seg=28, bevel=0.008, kind='wood_v')
    band('panier-cercle', 0.132, 0.008, y + 0.008, WOOD, pos=(PX, 0, PZ), seg=28, minor=6)
    band('panier-cercle', 0.132, 0.007, y + 0.062, WOOD, pos=(PX, 0, PZ), seg=28, minor=6)
lathe('panier-couvercle', [(0.0001, 0.0), (0.14, 0.0), (0.135, 0.02), (0.09, 0.04), (0.0001, 0.045)], (PX, TOP + 0.225, PZ), WOOD_P, seg=28, kind='wood')
ell('panier-bouton', (0.025, 0.02, 0.025), (PX, TOP + 0.275, PZ), WOOD_D, seg=10)
# la pile de bols propres, à liseré rouge
BX, BZ = 0.2, -0.36
for i in range(4):
    vessel('bol-pile', 0.055, 0.1, 0.05, 0.006, (BX, TOP + 0.005 + i * 0.04, BZ), 0xf6f0e4, seg=28)
    band('bol-liseré', 0.101, 0.004, TOP + 0.048 + i * 0.04, RED, pos=(BX, 0, BZ), seg=28, minor=5)
# la planche à découper : oignons verts hachés, chashu en éventail, grand couteau
m = mark()
rbox('planche', (0.5, 0.035, 0.28), (0, 0.0175, 0), WOOD_P, r=0.012, kind='wood')
rbox('planche-rainure', (0.44, 0.004, 0.006), (0, 0.036, 0.11), WOOD, r=0.002, seg=1)
for i in range(14):
    cyl('ciboule', 0.011, 0.012, (-0.17 + (i % 5) * 0.024 + (i // 5) * 0.008, 0.041, -0.06 + (i // 5) * 0.026), 0x6fcf6a, seg=8)
for i in range(4):
    place(cyl('chashu', 0.038, 0.012, (0, 0, 0), 0xe9a890, seg=16, bevel=0.003), (0.08 + i * 0.026, 0.045 + i * 0.006, 0.03), eul(0, 0, 0.25))
    place(torus('chashu-gras', 0.034, 0.005, (0, 0, 0), 0xb06a4a, seg=16, minor=5), (0.08 + i * 0.026, 0.045 + i * 0.006, 0.03), eul(0, 0, 0.25))
m2 = mark()
rbox('lame', (0.22, 0.008, 0.05), (0.0, 0.0, 0.0), STEEL, r=0.003, seg=2, kind='metal')
rbox('manche', (0.11, 0.022, 0.028), (0.16, 0.002, 0.0), WOOD_D, r=0.01, kind='wood')
ell('mitre', (0.012, 0.014, 0.016), (0.105, 0.002, 0), STEEL, seg=8)
group(m2, (0.04, 0.042, -0.08), Ry(0.3))
group(m, (-0.02, TOP, 0.22), Ry(0.1))
# les condiments au bout du comptoir : sauce soja, piment, poivre, pot de baguettes, boîte de mouchoirs
CX, CZ = 1.0, 0.36
lathe('soja', [(0.0001, 0), (0.035, 0), (0.037, 0.1), (0.03, 0.13), (0.014, 0.15), (0.0001, 0.152)], (CX - 0.1, TOP, CZ), 0xf6f0e4, seg=18)
cyl('soja-bouchon', 0.03, 0.035, (CX - 0.1, TOP + 0.165, CZ), RED, seg=16, bevel=0.008)
cyl('soja-etiquette', 0.0375, 0.04, (CX - 0.1, TOP + 0.06, CZ), 0x1d2b24, seg=18)
cyl('piment', 0.03, 0.1, (CX - 0.02, TOP + 0.05, CZ), RED_D, seg=16, bevel=0.008)
ell('piment-couvercle', (0.03, 0.02, 0.03), (CX - 0.02, TOP + 0.105, CZ), 0xf0e6d0, seg=12)
vessel('pot-baguettes', 0.04, 0.046, 0.11, 0.006, (CX + 0.17, TOP, CZ - 0.02), 0x2f9a98, seg=20)
for i in range(7):
    a = i * 0.9
    link('baguette', (CX + 0.17 + math.cos(a) * 0.012, TOP + 0.02, CZ - 0.02 + math.sin(a) * 0.012), (CX + 0.17 + math.cos(a) * 0.045, TOP + 0.26, CZ - 0.02 + math.sin(a) * 0.035), 0.0045, WOOD_P if i % 3 else RED, seg=5)
rbox('mouchoirs', (0.16, 0.08, 0.1), (CX + 0.02, TOP + 0.04, CZ - 0.12), 0xf0e6d0, r=0.02)
ell('mouchoir', (0.03, 0.03, 0.02), (CX + 0.02, TOP + 0.09, CZ - 0.12), 0xffffff, seg=10)
# la théière de fonte sarcelle, ses deux tasses
TX, TZ = -1.0, 0.3
cyl('theiere-pied', 0.05, 0.015, (TX, TOP + 0.0075, TZ), IRON, seg=16, kind='metal')
ell('theiere', (0.085, 0.066, 0.085), (TX, TOP + 0.07, TZ), 0x2f9a98, seg=22, kind='metal')
for i in range(5):
    band('theiere-picots', 0.07 - i * 0.004, 0.006, TOP + 0.07 + i * 0.016, 0x237a78, pos=(TX, 0, TZ), seg=22, minor=5)
cyl('theiere-col', 0.04, 0.02, (TX, TOP + 0.13, TZ), IRON, seg=16, kind='metal')
ell('theiere-bouton', (0.017, 0.015, 0.017), (TX, TOP + 0.15, TZ), IRON, seg=10)
link('theiere-bec', (TX + 0.06, TOP + 0.06, TZ), (TX + 0.13, TOP + 0.12, TZ), 0.02, 0x2f9a98, r1=0.01, seg=10)
sweep('theiere-anse', [(TX - 0.05, TOP + 0.13, TZ), (TX - 0.03, TOP + 0.2, TZ), (TX + 0.03, TOP + 0.2, TZ), (TX + 0.05, TOP + 0.13, TZ)], 0.007, IRON, seg=6)
for i, x in enumerate((0.15, 0.23)):
    vessel('tasse', 0.025, 0.033, 0.05, 0.005, (TX + x, TOP, TZ + i * 0.06 - 0.03), 0xf6f0e4, seg=18)
    cyl('the', 0.026, 0.004, (TX + x, TOP + 0.036, TZ + i * 0.06 - 0.03), 0x9a8a3a, seg=14)
# les bras des lanternes d'angle (les lanternes elles-mêmes restent en TSX), le bras de la grande lanterne
for x in (-1.1, 1.1, 0.68):
    rbox('bras', (0.03, 0.03, 0.3 if x != 0.68 else 0.56), (x, 2.55, -0.52 + (0.15 if x != 0.68 else 0.28)), WOOD_D, r=0.01, kind='wood')
for x in (-1.1, 1.1):
    cyl('corde', 0.006, 0.25, (x, 2.42, -0.3), IRON, seg=6)
print('yatai', export(os.path.join(OUT, 'yatai.glb'), bake=BAKE), 'faces')

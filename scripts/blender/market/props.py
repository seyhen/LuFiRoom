"""Ce qui est posé sur le pavé, en repère du monde : la poubelle d'acier nervurée (couvercle bombé, anses, étiquette de tri) et ses deux sacs noués,
le bonsaï dans son pot ovale d'émail bleu (tronc noueux en S, trois plateaux de feuillage en nuage, mousse, galets), le bassin de la pêche aux
poissons rouges (cuve bleue ouverte sur son tréteau, épuisette posée au bord, piquets et cadre de la pancarte, seau et bol de prises), les deux
pieds lestés des nobori et leurs perches, les deux caisses retournées qui servent de tabourets près du tonneau, le cadre de la plaque d'égout.
L'eau du bassin, les poissons, les bannières et les plans peints restent en TSX."""
import math, random
from _lib import *
import gummy as _g
BAKE = int(os.environ.get('BAKE', '384'))
STEEL, STEEL_D, IRON, YELLOW, RED, CREAM, GLAZE, WOOD_D, WOOD_P, MOSS, NEEDLE, NEEDLE_L, PEBBLE, TUB, TUB_IN, KRAFT = 0xa5b0c2, 0x4b5568, 0x2c2838, 0xf2c04a, 0xd6334f, 0xf0e6d0, 0x2f6f8a, 0x4e3128, 0xd8a878, 0x5f9a4a, 0x3a9a62, 0x5cb878, 0x8a8296, 0x2f86d6, 0x1f6ab4, 0xc9a878
random.seed(7)
reset()
# ---- la poubelle et ses sacs (pied en [−1,6 ; 0 ; −2,7])
m = mark()
canR = lambda y: 0.208 + 0.04 * (y / 0.7) + sum(0.013 * max(0, 1 - abs(y - c) / 0.025) for c in (0.15, 0.32, 0.49))
prof = [(0.0001, 0), (0.19, 0)] + [(canR(0.01 + i / 35 * 0.69), 0.01 + i / 35 * 0.69) for i in range(36)] + [(0.232, 0.705), (0.22, 0.7), (0.0001, 0.7)]
lathe('poubelle', prof, (0, 0, 0), STEEL, seg=32, kind='metal')
lathe('couvercle', [(0.0001, 0), (0.262, 0), (0.268, 0.01), (0.256, 0.024), (0.2, 0.036), (0.08, 0.048), (0.04, 0.054), (0.036, 0.066), (0.0001, 0.07)], (0, 0.7, 0), STEEL_D, seg=32, kind='metal')
torus('couvercle-poignee', 0.04, 0.009, (0, 0.78, 0), STEEL_D, rot=(math.pi / 2, 0, 0.4), seg=14, minor=6)
for s in (-1, 1):
    m2 = mark()
    torus('anse', 0.04, 0.009, (0, 0, 0), STEEL_D, seg=14, minor=6)
    group(m2, (s * 0.25, 0.55, 0), Ry(math.pi / 2))
place(rbox('etiquette', (0.13, 0.16, 0.012), (0, 0, 0), YELLOW, r=0.004, seg=2), (0.0, 0.4, 0.245), eul(-0.06, 0, 0))
ell('bosse', (0.04, 0.03, 0.01), (-0.12, 0.25, 0.2), STEEL_D, seg=8)
for (x, y, z) in ((0.4, 0.18, -0.02), (0.12, 0.14, 0.34)):
    ell('sac', (0.2, 0.17, 0.18), (x, y, z), IRON, seg=18, kind='leather')
    ell('sac-col', (0.05, 0.05, 0.05), (x + 0.02, y + 0.17, z), IRON, seg=10)
    link('sac-oreille', (x + 0.02, y + 0.2, z), (x + 0.07, y + 0.26, z + 0.02), 0.018, IRON, r1=0.01, seg=6)
    link('sac-oreille', (x + 0.02, y + 0.2, z), (x - 0.03, y + 0.25, z - 0.02), 0.018, IRON, r1=0.01, seg=6)
group(m, (-1.6, 0, -2.7))
# ---- le bonsaï (pied en [2,7 ; 0 ; 2,2], échelle 1,3)
m = mark()
lathe('pot', [(0.0001, 0.03), (0.15, 0.03), (0.205, 0.05), (0.248, 0.1), (0.252, 0.15), (0.245, 0.17), (0.268, 0.178), (0.275, 0.19), (0.262, 0.2), (0.232, 0.198), (0.225, 0.19), (0.0001, 0.19)], (0, 0, 0), GLAZE, seg=40)
for o in _g._objs[-1:]:
    o.scale = (1, 0.72, 1)
torus('pot-liseré', 0.2535, 0.0075, (0, 0.128, 0), CREAM, seg=40, minor=6)
_g._objs[-1].scale = (1, 0.72, 1)
for x in (-0.17, 0.17):
    for z in (-0.1, 0.1):
        ell('pot-pied', (0.045, 0.02, 0.04), (x, 0.016, z), GLAZE, seg=10)
cyl('terre', 0.228, 0.02, (0, 0.192, 0), WOOD_D, seg=32)
_g._objs[-1].scale = (1, 0.72, 1)
ell('mousse', (0.15, 0.025, 0.1), (-0.1, 0.204, 0.04), MOSS, seg=14, kind='knit')
ell('mousse', (0.1, 0.02, 0.08), (0.13, 0.203, -0.05), MOSS, seg=12, kind='knit')
ell('galet', (0.04, 0.025, 0.035), (0.15, 0.207, 0.09), PEBBLE, seg=10, kind='stone')
ell('galet', (0.03, 0.02, 0.028), (-0.17, 0.206, -0.08), PEBBLE, seg=10, kind='stone')
ell('racine', (0.065, 0.045, 0.06), (0, 0.2, 0), WOOD_D, seg=12, kind='wood')
sweep('tronc', [(0, 0.2, 0), (0.035, 0.32, 0), (-0.04, 0.44, 0.02), (0.03, 0.56, 0), (0.0, 0.66, 0)], 0.05, WOOD_D, r1=0.016, seg=10, sub=5, kind='wood_v')
for a, b, r0, r1 in (((-0.04, 0.44, 0.02), (-0.22, 0.5, 0.06), 0.022, 0.012), ((0.03, 0.56, 0), (0.22, 0.6, -0.04), 0.02, 0.011), ((0.035, 0.32, 0), (0.16, 0.4, 0.12), 0.02, 0.011)):
    sweep('branche', [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 0.02, (a[2] + b[2]) / 2), b], r0, WOOD_D, r1=r1, seg=8, sub=4, kind='wood_v')


def cloud(c, s, col):
    # un plateau de feuillage taillé : un coussin plat et des boules qui moutonnent dessus
    ell('nuage', (s[0], s[1] * 0.7, s[2]), c, col, seg=18, kind='knit')
    for k in range(9):
        a = k * 2.4 + random.uniform(0, 0.4)
        r = 0.45 + 0.4 * ((k * 37) % 10) / 10
        ell('nuage-boule', (s[0] * 0.38, s[1] * 0.55, s[0] * 0.38), (c[0] + math.cos(a) * s[0] * r * 0.85, c[1] + s[1] * 0.25, c[2] + math.sin(a) * s[2] * r * 0.85), col if k % 3 else NEEDLE_L, seg=12, kind='knit')


cloud((-0.23, 0.5, 0.06), (0.2, 0.085, 0.17), NEEDLE)
cloud((0.23, 0.6, -0.04), (0.18, 0.08, 0.15), NEEDLE_L)
cloud((0, 0.68, 0), (0.15, 0.085, 0.14), NEEDLE)
cloud((0.17, 0.4, 0.13), (0.1, 0.055, 0.09), NEEDLE_L)
group(m, (2.7, 0, 2.2), scale=1.3)
# ---- le bassin des poissons rouges (pied en [2,05 ; 0 ; 1,4], rotation y 0,2)
m = mark()
H = 0.17
for x, z in ((-0.28, -0.2), (0.28, -0.2), (-0.28, 0.2), (0.28, 0.2)):
    cyl('treteau-pied', 0.025, 0.2, (x, 0.1, z), WOOD_P, r_top=0.02, seg=10, kind='wood_v')
cyl('treteau-plateau', 0.4, 0.02, (0, 0.19, 0), WOOD_P, seg=32, kind='wood')
vessel('cuve', 0.4, 0.44, H, 0.012, (0, 0.2, 0), TUB, seg=40, lip=0.016)
band('cuve-bord', 0.445, 0.012, 0.2 + H + 0.004, 0x5aa8ee, seg=40, minor=8)
# l'épuisette posée sur le bord
m2 = mark()
torus('epuisette', 0.065, 0.008, (0, 0, 0), RED, seg=20, minor=6)
cyl('epuisette-papier', 0.06, 0.004, (0, 0.002, 0), CREAM, seg=20)
rbox('epuisette-manche', (0.2, 0.012, 0.025), (0.14, 0, 0), RED, r=0.006, seg=2)
group(m2, (0.2, 0.2 + H + 0.02, 0.41), Ry(0.5))
# le bol des prises et le seau à côté du tréteau
vessel('bol-prises', 0.06, 0.09, 0.07, 0.006, (-0.5, 0.0, 0.25), CREAM, seg=24)
vessel('seau', 0.1, 0.12, 0.2, 0.008, (0.52, 0, -0.15), STEEL, seg=24, kind='metal')
sweep('seau-anse', [(0.4, 0.2, -0.15), (0.45, 0.3, -0.12), (0.6, 0.3, -0.12), (0.64, 0.2, -0.15)], 0.006, IRON, seg=6, sub=4)
# la pancarte : deux piquets de bambou nouées, deux traverses (le carton peint reste en TSX, à z = −0,53)
for x in (-0.38, 0.38):
    cyl('piquet', 0.016, 0.9, (x - 0.1, 0.45, -0.55), WOOD_P, r_top=0.014, seg=8, kind='wood_v')
    for y in (0.3, 0.6):
        band('noeud', 0.018, 0.005, y, WOOD_D, pos=(x - 0.1, 0, -0.55), seg=10, minor=4)
for y in (0.94, 0.62):
    rbox('traverse', (0.84, 0.03, 0.03), (-0.1, y, -0.555), WOOD_D, r=0.01, kind='wood')
group(m, (2.05, 0, 1.4), Ry(0.2))
# ---- les nobori : pied lesté, perche de bambou à nœuds, traverse, bouton (la bannière reste en TSX)
for z in (0.78, 0.38):
    m = mark()
    lathe('nobori-pied', [(0.0001, 0), (0.15, 0), (0.155, 0.02), (0.13, 0.1), (0.04, 0.11), (0.0001, 0.11)], (0, 0, 0), STEEL_D, seg=24, kind='metal')
    cyl('nobori-perche', 0.02, 2.3, (0, 1.2, 0), WOOD_P, r_top=0.016, seg=10, kind='wood_v')
    for y in (0.6, 1.1, 1.6, 2.05):
        band('nobori-noeud', 0.02, 0.005, y, 0xb08858, seg=10, minor=4)
    link('nobori-traverse', (0, 2.28, 0), (0.34, 2.28, 0), 0.012, WOOD_P, seg=6)
    ell('nobori-bouton', (0.025, 0.025, 0.025), (0, 2.36, 0), WOOD_P, seg=8)
    group(m, (2.85, 0, z))
# ---- deux caisses à bouteilles retournées, en tabourets
for (x, z, r), col in (((-0.85, 2.55, 0.3), YELLOW), ((0.45, 2.45, -0.4), RED)):
    m = mark()
    rbox('caisse-ame', (0.38, 0.26, 0.28), (0, 0.17, 0), IRON, r=0.02)
    for y in (0.035, 0.31):
        rbox('caisse-ceinture', (0.42, 0.07, 0.32), (0, y, 0), col, r=0.02)
    for sx in (-0.19, 0.19):
        for sz in (-0.14, 0.14):
            rbox('caisse-montant', (0.06, 0.3, 0.06), (sx, 0.17, sz), col, r=0.015)
    rbox('caisse-siege', (0.42, 0.03, 0.32), (0, 0.355, 0), col, r=0.012)
    for k in range(3):
        rbox('caisse-fente', (0.3, 0.006, 0.03), (0, 0.371, -0.08 + k * 0.08), IRON, r=0.002, seg=1)
    for sx in (-1, 1):
        rbox('caisse-poignee', (0.012, 0.05, 0.12), (sx * 0.215, 0.31, 0), IRON, r=0.004, seg=1)
    group(m, (x, 0, z), Ry(r))
# ---- le cadre de la plaque d'égout
lathe('egout-cadre', [(0.36, 0.0), (0.39, 0.0), (0.392, 0.01), (0.385, 0.014), (0.36, 0.014)], (-0.55, 0, 0.55), STEEL_D, seg=40, kind='metal')
print('props', export(os.path.join(OUT, 'props.glb'), bake=BAKE), 'faces')

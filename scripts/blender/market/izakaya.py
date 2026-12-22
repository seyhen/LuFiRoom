"""Le mur de l'izakaya (mur de gauche, x ≈ −2,95), en repère du monde : cadre de porte, linteau, seuil d'acier, planche de l'enseigne, consoles des deux
lanternes murales, fenêtre à treillis (cadre en saillie, appui, deux pots de géraniums), auvent de tuiles rondes sur chevrons avec sa planche de rive et
sa gouttière, banc des habitués (coussin indigo, théière, tasse, cendrier), meuble bas de la télé (tiroir, poignée, cassettes, pieds), trois cordes de
kakis qui sèchent. Les plans peints (enseigne 酒処, intérieur, treillis), le noren, les lanternes et les poupées teru teru restent en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '384'))
WOOD, WOOD_D, WOOD_P, IRON, STEEL_D, INDIGO, CREAM, RED, TEAL, BOWL, KAKI, LEAF, RUST, BRASS, ROOF = 0x8a5636, 0x4e3128, 0xd8a878, 0x2c2838, 0x4b5568, 0x27358c, 0xf0e6d0, 0xd6334f, 0x2f9a98, 0xf6f0e4, 0xff8a2e, 0x6fcf6a, 0x9a5a3a, 0xf2b93a, 0x3a3450
DZ0, DZ1, DTOP = -0.15, 0.85, 2.2
CZ = (DZ0 + DZ1) / 2
reset()
# la porte : montants, linteau à bouts arrondis, seuil d'acier strié
for z in (DZ0 - 0.04, DZ1 + 0.04):
    rbox('montant', (0.1, DTOP + 0.08, 0.12), (-2.96, (DTOP + 0.08) / 2, z), WOOD_D, r=0.03, kind='wood_v')
rbox('linteau', (0.14, 0.14, 1.4), (-2.95, DTOP + 0.1, CZ), WOOD_D, r=0.04, kind='wood')
for z in (CZ - 0.72, CZ + 0.72):
    ell('linteau-bout', (0.075, 0.075, 0.03), (-2.95, DTOP + 0.1, z), WOOD, seg=12)
rbox('seuil', (0.3, 0.07, 1.2), (-2.86, 0.035, CZ), STEEL_D, r=0.025, kind='metal')
for i in range(6):
    rbox('seuil-strie', (0.24, 0.008, 0.02), (-2.86, 0.072, CZ - 0.45 + i * 0.18), IRON, r=0.003, seg=1)
# la planche de l'enseigne et ses deux clous
rbox('enseigne-planche', (0.05, 1.0, 0.52), (-2.985, DTOP + 0.72, CZ), WOOD_D, r=0.02, kind='wood')
for y in (DTOP + 1.15, DTOP + 0.29):
    ell('clou', (0.018, 0.018, 0.018), (-2.95, y, CZ), BRASS, seg=8)
# les consoles des lanternes murales
for z in (DZ0 - 0.38, DZ1 + 0.38):
    rbox('console', (0.36, 0.03, 0.03), (-2.8, 2.05, z), IRON, r=0.01, kind='metal')
    rbox('platine', (0.05, 0.12, 0.05), (-2.97, 2.05, z), IRON, r=0.015, kind='metal')
    sweep('console-volute', [(-2.94, 1.96, z), (-2.86, 1.98, z), (-2.76, 2.035, z)], 0.008, IRON, seg=6, sub=4)
    cyl('crochet', 0.006, 0.05, (-2.64, 2.02, z), IRON, seg=6)
# la fenêtre à treillis : cadre en saillie (le treillis peint se pose à x = −2,94), appui, deux pots de géraniums
WX, WY, WZ = -2.97, 2.38, 2.3
rbox('fenetre-fond', (0.05, 0.82, 1.04), (WX, WY, WZ), WOOD_D, r=0.03, kind='wood')
for dy in (-0.385, 0.385):
    rbox('fenetre-cadre-h', (0.06, 0.06, 1.04), (WX + 0.035, WY + dy, WZ), WOOD, r=0.02, kind='wood')
for dz in (-0.49, 0.49):
    rbox('fenetre-cadre-v', (0.06, 0.82, 0.06), (WX + 0.035, WY, WZ + dz), WOOD, r=0.02, kind='wood_v')
rbox('appui', (0.2, 0.06, 1.2), (WX + 0.07, WY - 0.45, WZ), WOOD_D, r=0.02, kind='wood')
for i, dz in enumerate((-0.3, 0.32)):
    vessel('pot-geranium', 0.05, 0.065, 0.1, 0.007, (WX + 0.08, WY - 0.42, WZ + dz), RUST, seg=18, kind='stone')
    cyl('terre', 0.058, 0.006, (WX + 0.08, WY - 0.33, WZ + dz), WOOD_D, seg=16)
    for k in range(7):
        a = k * 2.4
        ell('feuille', (0.035, 0.018, 0.035), (WX + 0.08 + math.cos(a) * 0.04, WY - 0.3 + (k % 3) * 0.02, WZ + dz + math.sin(a) * 0.04), LEAF, seg=10)
    for k in range(3):
        a = k * 2.1 + i
        ell('fleur', (0.022, 0.02, 0.022), (WX + 0.08 + math.cos(a) * 0.03, WY - 0.24 + k * 0.012, WZ + dz + math.sin(a) * 0.03), RED, seg=10)
# l'auvent : un plan de tuiles rondes sur chevrons, incliné vers la ruelle, planche de rive, gouttière
m = mark()
rbox('auvent-volige', (0.62, 0.05, 3.6), (0, 0, 0), IRON, r=0.02, kind='wood')
for i in range(12):
    z = -1.65 + i * 0.3
    m2 = mark()
    cyl('tuile', 0.07, 0.64, (0, 0, 0), ROOF, seg=12, bevel=0.01, kind='stone')
    group(m2, (0.0, 0.04, z), Rz(math.pi / 2))
    ell('tuile-bout', (0.025, 0.075, 0.075), (0.33, 0.045, z), INDIGO, seg=12)
rbox('rive', (0.05, 0.12, 3.64), (0.32, -0.02, 0), WOOD_D, r=0.02, kind='wood')
group(m, (-2.68, 3.58, 1.1), Rz(-0.2))
m = mark()
lathe('gouttiere', [(0.0001, -0.0), (0.05, 0.0), (0.06, 0.03), (0.055, 0.035), (0.04, 0.012), (0.0001, 0.012)], (0, 0, 0), STEEL_D, seg=12)
group(m, (-2.34, 3.44, 1.1), Rx(math.pi / 2), scale=(1, 1, 1))
link('gouttiere-long', (-2.34, 3.46, -0.7), (-2.34, 3.46, 2.9), 0.04, STEEL_D, seg=10)
for i in range(8):
    z = -1.55 + i * 0.44 + 1.1
    m2 = mark()
    rbox('chevron', (0.5, 0.05, 0.05), (0, 0, 0), WOOD_D, r=0.015, kind='wood')
    group(m2, (-2.72, 3.46, z), Rz(-0.2))
# le banc des habitués, son coussin, la théière, la tasse, un cendrier de fer
BX, BZ = -2.68, 1.4
rbox('banc-assise', (0.45, 0.07, 0.8), (BX, 0.46, BZ), WOOD_P, r=0.025, kind='wood')
for z in (-0.33, 0.33):
    rbox('banc-pied', (0.4, 0.44, 0.07), (BX, 0.22, BZ + z), WOOD_D, r=0.02, kind='wood')
rbox('banc-entretoise', (0.05, 0.05, 0.6), (BX, 0.12, BZ), WOOD_D, r=0.015, kind='wood')
rbox('coussin', (0.36, 0.06, 0.3), (BX, 0.525, BZ - 0.1), INDIGO, r=0.025, kind='fabric')
ell('coussin-noeud', (0.025, 0.012, 0.025), (BX, 0.557, BZ - 0.1), CREAM, seg=8)
lathe('theiere', [(0.0001, 0), (0.06, 0), (0.072, 0.03), (0.07, 0.07), (0.05, 0.09), (0.0001, 0.092)], (BX + 0.02, 0.495, BZ + 0.2), TEAL, seg=20)
ell('theiere-bouton', (0.018, 0.014, 0.018), (BX + 0.02, 0.6, BZ + 0.2), IRON, seg=8)
link('theiere-bec', (BX + 0.08, 0.54, BZ + 0.2), (BX + 0.13, 0.58, BZ + 0.2), 0.016, TEAL, r1=0.008, seg=8)
sweep('theiere-anse', [(BX - 0.04, 0.58, BZ + 0.2), (BX + 0.02, 0.64, BZ + 0.2), (BX + 0.08, 0.58, BZ + 0.2)], 0.006, IRON, seg=6)
vessel('tasse', 0.022, 0.028, 0.04, 0.004, (BX - 0.08, 0.495, BZ + 0.12), BOWL, seg=16)
vessel('cendrier', 0.04, 0.05, 0.025, 0.006, (BX - 0.1, 0.495, BZ + 0.3), IRON, seg=16, kind='metal')
# le meuble bas de la télé (le poste lui-même est un modèle à part), tourné d'un quart de tour vers la caméra
m = mark()
rbox('meuble', (0.86, 0.5, 0.62), (0, 0.34, 0), WOOD, r=0.05, kind='wood')
rbox('tiroir', (0.72, 0.17, 0.03), (0, 0.34, 0.325), WOOD_P, r=0.012, kind='wood')
rbox('poignee', (0.2, 0.025, 0.03), (0, 0.34, 0.352), BRASS, r=0.01, kind='metal')
rbox('joint', (0.8, 0.012, 0.03), (0, 0.2, 0.322), WOOD_D, r=0.004, seg=1)
for x in (-0.36, 0.36):
    for z in (-0.24, 0.24):
        cyl('pied', 0.03, 0.1, (x, 0.05, z), WOOD_D, seg=10, r_top=0.022)
for i, c in enumerate((IRON, 0x27358c, IRON)):
    rbox('cassette', (0.2, 0.03, 0.12), (-0.15 + i * 0.03, 0.125 + i * 0.035, 0.05), c, r=0.006, rot=(0, 0.1 * i, 0))
group(m, (-2.4, 0, 2.55), Ry(math.pi / 4))
# les kakis qui sèchent sous l'auvent : trois cordes, des paires de fruits orange aux calices verts
for z, ph in ((1.15, 0.0), (2.05, 0.4), (2.62, 0.8)):
    link('corde', (-2.5, 3.45, z), (-2.5, 2.93, z), 0.004, WOOD_P, seg=5)
    for i in range(4):
        y = 3.35 - i * 0.12
        tw = ph + i * 0.9
        for s in (-1, 1):
            px, pz = -2.5 + math.sin(tw) * s * 0.052, z + math.cos(tw) * s * 0.052
            ell('kaki', (0.046, 0.05 - i * 0.003, 0.046), (px, y - 0.06, pz), KAKI, seg=12)
            ell('calice', (0.03, 0.01, 0.03), (px, y - 0.018, pz), 0x4f7a3a, seg=8)
            link('queue', (px, y - 0.01, pz), (-2.5, y + 0.01, z), 0.003, WOOD_D, seg=4)
print('izakaya', export(os.path.join(OUT, 'izakaya.glb'), bake=BAKE), 'faces')

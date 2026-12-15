"""La table à dessin de l'atelier, de face : deux chevalets en A de chêne qui portent le plateau incliné, une tablette basse chargée de
papiers (rame, rouleau de calque, boîte de fusains), le plateau (cadre de chêne dessous, règle parallèle sur câbles, équerre rose, auget à
crayons devant, scotch de papier aux coins, compas de laiton), et la petite desserte du pot à crayons à gauche. Le croquis (une texture
peinte) reste un plan dans DraftingTable.tsx, de même que la lampe. Repère : au sol, au centre de la table ; le plateau regarde +z."""
import math
from _lib import *

reset()
TILT = 0.62
LEG = math.atan2(0.3, 0.9)
R = eul(TILT)


def bd(x, y, z):
    """Un point du repère du plateau (centre à (0, 1.0, 0), incliné de TILT) dans le repère de la table."""
    v = R @ Vector((x, y, z))
    return (v.x, 1.0 + v.y, v.z)


def on_board(o, x, y, z, rx=0.0, ry=0.0, rz=0.0):
    return place(o, bd(x, y, z), R @ eul(rx, ry, rz))


# les deux chevalets en A : pieds qui s'écartent, entretoise basse, tête sous le pivot, bouton de serrage
for x in (-0.55, 0.55):
    for s in (1, -1):
        post('pied', (x, 0.0, s * 0.3), (x, 0.9, 0.0), 0.065, 0.055, OAK_D, r=0.024)
        ell('sabot', (0.04, 0.018, 0.04), (x, 0.012, s * 0.3), INK, seg=10)
    rbox('tete', (0.09, 0.13, 0.12), (x, 0.875, 0), OAK_D, r=0.035, seg=4, kind='wood')
    rbox('entretoise', (0.05, 0.045, 0.5), (x, 0.3, 0), OAK_D, r=0.018, seg=3, kind='wood')
    sx = 1 if x > 0 else -1
    cyl('bouton', 0.032, 0.035, (x + sx * 0.062, 0.885, 0), BRASS, rot=(0, 0, math.pi / 2), seg=14, kind='metal')
    cyl('ecrou', 0.014, 0.05, (x + sx * 0.085, 0.885, 0), BRASS, rot=(0, 0, math.pi / 2), seg=10, kind='metal')
# la tablette basse entre les deux A
rbox('tablette', (1.16, 0.035, 0.5), (0, 0.3, 0.0), OAK, r=0.014, seg=3, kind='wood')
rbox('tablette_bord', (1.16, 0.05, 0.03), (0, 0.325, 0.255), OAK_D, r=0.012, seg=3, kind='wood')
# papiers : une rame cornée, un rouleau de calque ficelé, une boîte de fusains
for i, (w, c) in enumerate([(0.38, PAPER), (0.36, WHITE), (0.37, CREAM)]):
    rbox('feuilles', (w, 0.03, 0.27), (-0.38 + 0.01 * (i - 1), 0.3175 + 0.015 + i * 0.031, 0.01), c, r=0.008, seg=3, rot=(0, 0.1 * (i - 1), 0), kind='fabric')
rbox('rame_ruban', (0.04, 0.1, 0.275), (-0.37, 0.3675 + 0.016, 0.01), TERRA, r=0.008, seg=3, kind='fabric')
cyl('rouleau', 0.06, 0.5, (0.14, 0.3175 + 0.06, 0.02), PAPER, rot=(0, 0.06, math.pi / 2), seg=22, kind='fabric')
cyl('rouleau_in', 0.04, 0.505, (0.14, 0.3175 + 0.06, 0.02), CREAM, rot=(0, 0.06, math.pi / 2), seg=16, kind='fabric')
for dx in (-0.14, 0.12):
    torus('ficelle', 0.063, 0.006, (0.14 + dx, 0.3175 + 0.06, 0.02 - dx * 0.06), TERRA, rot=(0, 0.06, math.pi / 2), seg=22, minor=6)
rbox('boite_fusain', (0.2, 0.05, 0.12), (0.5, 0.3175 + 0.025, 0.1), TERRA, r=0.014, seg=3, kind='wood')
rbox('boite_fusain_couv', (0.2, 0.012, 0.125), (0.5, 0.3175 + 0.056, 0.1), OCHRE_D, r=0.006, seg=3, kind='wood')

# le plateau : un panneau blanc cassé sur un cadre de chêne
on_board(rbox('plateau', (1.3, 0.04, 0.9), (0, 0, 0), WHITE, r=0.02, seg=4, kind='wood'), 0, 0, 0)
on_board(rbox('cadre', (1.18, 0.05, 0.78), (0, 0, 0), OAK, r=0.018, seg=3, kind='wood'), 0, -0.04, 0)
# la règle parallèle et ses deux câbles qui filent vers les poulies
on_board(rbox('regle', (1.28, 0.02, 0.055), (0, 0, 0), STEEL, r=0.01, seg=3, kind='metal'), 0, 0.03, 0.2)
for x in (-0.64, 0.64):
    on_board(cyl('poulie', 0.03, 0.025, (0, 0, 0), BRASS, seg=14, kind='metal'), x, 0.028, 0.2)
    on_board(cyl('poulie2', 0.03, 0.025, (0, 0, 0), BRASS, seg=14, kind='metal'), x, 0.028, -0.4)
for x in (-0.64, 0.64):
    on_board(rbox('cable', (0.006, 0.006, 0.6), (0, 0, 0), INK, r=0.002, seg=2), x, 0.028, -0.1)
# l'équerre rose posée de travers, avec son trou de préhension
on_board(prism('equerre', [(-0.12, -0.1), (0.14, -0.1), (-0.12, 0.17)], 0.012, BLUSH, r=0.004, seg=2), 0.4, 0.027, -0.1, rx=-math.pi / 2, ry=0.0, rz=-0.5)
on_board(prism('equerre_trou', [(-0.075, -0.07), (0.0, -0.07), (-0.075, 0.015)], 0.016, 0xd9a49c, r=0.003, seg=1), 0.4, 0.0285, -0.1, rx=-math.pi / 2, rz=-0.5)
# l'auget à crayons, devant : un caisson bas aux deux bouts fermés, trois crayons taillés, une gomme
on_board(rbox('auget', (1.3, 0.05, 0.06), (0, 0, 0), OAK, r=0.016, seg=3, kind='wood'), 0, 0.03, 0.46)
on_board(rbox('auget_av', (1.3, 0.035, 0.012), (0, 0, 0), OAK_D, r=0.005, seg=2, kind='wood'), 0, 0.045, 0.495)
for x, c in ((-0.45, PRUSS), (-0.32, TERRA), (-0.2, SAGE), (0.5, OCHRE)):
    on_board(cyl('crayon', 0.01, 0.22, (0, 0, 0), c, seg=8, rot=(0, 0, 0)), x, 0.058, 0.455, rz=math.pi / 2, ry=0.06 * (x > 0))
    on_board(cone('mine', 0.01, 0.035, (0, 0, 0), CREAM, seg=8), x + 0.128, 0.058, 0.455, rz=-math.pi / 2)
    on_board(cone('mine2', 0.004, 0.016, (0, 0, 0), INK, seg=8), x + 0.153, 0.058, 0.455, rz=-math.pi / 2)
on_board(rbox('gomme', (0.07, 0.025, 0.04), (0, 0, 0), BLUSH, r=0.01, seg=3), -0.05, 0.062, 0.455, ry=0.3)
# du scotch de papier aux quatre coins du croquis (la feuille : x −0.47 à 0,37, z −0,28 à 0,32) et un crayon oublié dessus
for sx, sz, a in ((-0.46, -0.27, 0.6), (0.36, -0.27, -0.6), (-0.46, 0.31, -0.6), (0.36, 0.31, 0.6)):
    on_board(rbox('scotch', (0.09, 0.004, 0.032), (0, 0, 0), 0xe9d9a8, r=0.0015, seg=2, kind='fabric'), sx, 0.0262, sz, ry=a)
on_board(cyl('crayon_oublie', 0.0085, 0.19, (0, 0, 0), OCHRE, seg=8), -0.1, 0.0365, 0.05, rx=0, ry=0.9, rz=math.pi / 2)
on_board(cone('crayon_mine', 0.0085, 0.032, (0, 0, 0), CREAM, seg=8), -0.1 - math.cos(0.9) * 0.111, 0.0365, 0.05 + math.sin(0.9) * 0.111, ry=0.9, rz=math.pi / 2)
# le compas de laiton, ouvert, en haut à droite
for s in (-1, 1):
    on_board(rbox('compas', (0.012, 0.007, 0.13), (0, 0, 0), BRASS, r=0.003, seg=2, kind='metal'), 0.5 + s * 0.04, 0.03, -0.3, ry=s * 0.3)
on_board(ell('compas_t', (0.02, 0.012, 0.02), (0, 0, 0), BRASS, seg=10, kind='metal'), 0.5, 0.032, -0.37)
# les deux pinces de laiton du bord du haut
for x in (-0.55, 0.0):
    on_board(rbox('pince', (0.07, 0.022, 0.04), (0, 0, 0), STEEL, r=0.008, seg=3, kind='metal'), x, 0.03, -0.43)

# la petite desserte à gauche : plateau rond, pied central, base ; un pot à crayons de terre cuite, une tasse, un carnet
dx, dz = -0.85, 0.1
cyl('desserte', 0.2, 0.03, (dx, 0.82, dz), OAK, seg=28, bevel=0.01, kind='wood')
cyl('desserte_rebord', 0.205, 0.02, (dx, 0.81, dz), OAK_D, seg=28, kind='wood')
cyl('desserte_pied', 0.02, 0.8, (dx, 0.4, dz), STEEL, seg=10, kind='metal')
lathe('desserte_base', [(0.0001, 0), (0.2, 0), (0.2, 0.012), (0.12, 0.03), (0.03, 0.06), (0.0001, 0.06)], (dx, 0, dz), STEEL, seg=24, kind='metal')
hollow('pot', [(0.045, 0.0), (0.05, 0.03), (0.052, 0.1), (0.056, 0.122), (0.046, 0.122), (0.044, 0.1), (0.0001, 0.02)], (dx - 0.05, 0.835, dz), TERRA, seg=20)
for i, (a, tilt, c, h) in enumerate([(0.2, 0.18, OCHRE, 0.22), (1.6, 0.1, PRUSS, 0.2), (2.7, 0.2, SAGE, 0.21), (4.2, 0.15, BLUSH, 0.19), (5.2, 0.12, TERRA, 0.18)]):
    bx, bz = dx - 0.05 + math.cos(a) * 0.012, dz + math.sin(a) * 0.012
    cyl('crayon_pot', 0.0075, h, (bx + math.cos(a) * math.sin(tilt) * h / 2, 0.86 + math.cos(tilt) * h / 2, bz + math.sin(a) * math.sin(tilt) * h / 2), c, seg=6,
        rot=(math.sin(a) * tilt, 0, -math.cos(a) * tilt))
hollow('tasse', [(0.036, 0.0), (0.048, 0.09), (0.05, 0.095), (0.044, 0.095), (0.042, 0.085), (0.0001, 0.012)], (dx + 0.07, 0.835, dz + 0.06), CREAM, seg=22)
torus('tasse_anse', 0.02, 0.006, (dx + 0.07 + 0.06, 0.88, dz + 0.06), CREAM, rot=(0, math.pi / 2, 0), seg=14, minor=6)
cyl('the', 0.042, 0.004, (dx + 0.07, 0.835 + 0.07, dz + 0.06), 0x8b4a24, seg=18)
rbox('carnet', (0.16, 0.028, 0.11), (dx + 0.03, 0.835 + 0.014, dz - 0.14), PRUSS, r=0.01, seg=3, rot=(0, -0.4, 0), kind='leather')
rbox('carnet_elastique', (0.012, 0.03, 0.112), (dx + 0.07, 0.835 + 0.014, dz - 0.133), TERRA, r=0.003, seg=2, rot=(0, -0.4, 0))

save('drafting', bake=256)

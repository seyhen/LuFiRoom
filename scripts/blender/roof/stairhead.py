"""Ce qui habille la cage d'escalier (coordonnées de la pièce) : la porte verte à panneaux et son cadre de pierre, l'applique grillagée, la descente
d'eau et sa cuvette, le dévidoir et son tuyau enroulé, le paillasson, les bottes, le balai, une boîte aux lettres. Faces : z = -1,65 et x = -1,5."""
from _toy import *
reset()
X, Z = -1.5, -1.65
D = -2.42
G, GL, GD = 0x3b7462, 0x4d8a76, 0x2a5244
# le cadre : jambages de pierre, linteau à clé, seuil
boxes('cadre', [((0.11, 1.8, 0.09), (D - 0.455, 0.9, Z + 0.035), STONE), ((0.11, 1.8, 0.09), (D + 0.455, 0.9, Z + 0.035), STONE_L),
                ((1.12, 0.17, 0.12), (D, 1.875, Z + 0.045), STONE_L), ((0.17, 0.24, 0.16), (D, 1.89, Z + 0.05), STONE), ((1.16, 0.05, 0.17), (D, 1.985, Z + 0.06), STONE),
                ((0.96, 0.06, 0.17), (D, 0.03, Z + 0.07), STONE_D)], r=0.02, seg=2)
# le vantail : montants, traverses, deux panneaux bombés, une vitre à croisillons
rbox('vantail', (0.8, 1.72, 0.05), (D, 0.92, Z + 0.02), G, r=0.02, seg=2)
boxes('montants', [((0.11, 1.7, 0.045), (D - 0.335, 0.92, Z + 0.045), GL), ((0.11, 1.7, 0.045), (D + 0.335, 0.92, Z + 0.045), GL),
                   ((0.6, 0.11, 0.045), (D, 1.71, Z + 0.045), GL), ((0.6, 0.12, 0.045), (D, 1.02, Z + 0.045), GL), ((0.6, 0.16, 0.045), (D, 0.17, Z + 0.045), GL), ((0.1, 0.7, 0.045), (D, 0.6, Z + 0.045), GL)], r=0.014)
boxes('panneaux', [((0.17, 0.62, 0.045), (D - 0.165, 0.6, Z + 0.04), G), ((0.17, 0.62, 0.045), (D + 0.165, 0.6, Z + 0.04), G)], r=0.02, seg=2)
boxes('vitre', [((0.54, 0.56, 0.02), (D, 1.37, Z + 0.045), 0xbfe0e2)], r=0.005)
boxes('croisillons', [((0.03, 0.58, 0.03), (D, 1.37, Z + 0.06), GD), ((0.56, 0.03, 0.03), (D, 1.37, Z + 0.06), GD)], r=0.008)
rbox('reflet', (0.05, 0.3, 0.006), (D - 0.16, 1.4, Z + 0.057), 0xf2fbfa, r=0.003, seg=1, rot=(0, 0, -0.35))
boxes('laiton', [((0.62, 0.13, 0.012), (D, 0.17, Z + 0.07), BRASS), ((0.055, 0.2, 0.016), (D + 0.335, 0.92, Z + 0.072), BRASS_D)]
      + [((0.05, 0.1, 0.03), (D - 0.4, y, Z + 0.065), BRASS_D) for y in (0.4, 0.95, 1.5)], r=0.006)
ell('bouton', (0.045, 0.045, 0.04), (D + 0.335, 0.95, Z + 0.125), BRASS, seg=14)
link('tige', (D + 0.335, 0.95, Z + 0.07), (D + 0.335, 0.95, Z + 0.12), 0.018, BRASS_D, seg=8)
# l'applique : platine, col, abat-jour émaillé, cage (l'ampoule reste en TSX, centrée à (-2,42 ; 2,1 ; Z + 0,17))
rbox('platine', (0.16, 0.16, 0.05), (D, 2.2, Z + 0.025), STEEL, r=0.02, seg=2)
sweep('col', [(D, 2.2, Z + 0.04), (D, 2.25, Z + 0.1), (D, 2.22, Z + 0.17)], 0.018, STEEL, seg=8, sub=3)
lathe('abat', [(0.02, 0.09), (0.05, 0.085), (0.12, 0.04), (0.125, 0.03), (0.11, 0.035), (0.04, 0.07)], (D, 2.12, Z + 0.17), RUST, seg=18)
for a in range(4):
    c, s = math.cos(a * PI2 + 0.78), math.sin(a * PI2 + 0.78)
    sweep('cage', [(D + c * 0.095, 2.15, Z + 0.17 + s * 0.095), (D + c * 0.095, 2.06, Z + 0.17 + s * 0.095), (D + c * 0.02, 2.0, Z + 0.17 + s * 0.02)], 0.008, STEEL, seg=5, sub=2)
torus('cage', 0.098, 0.008, (D, 2.08, Z + 0.17), STEEL, seg=16, minor=5)
# le numéro et la boîte aux lettres
rbox('plaque', (0.13, 0.13, 0.02), (D + 0.66, 1.62, Z + 0.012), 0x34568a, r=0.03, seg=2)
boxes('chiffre', [((0.018, 0.07, 0.01), (D + 0.635, 1.62, Z + 0.025), CREAM), ((0.05, 0.018, 0.01), (D + 0.68, 1.645, Z + 0.025), CREAM), ((0.018, 0.075, 0.01), (D + 0.69, 1.615, Z + 0.025), CREAM, eul(0, 0, -0.25))], r=0.004)
rbox('boite', (0.2, 0.26, 0.1), (D + 0.68, 1.3, Z + 0.05), 0x3f6a9a, r=0.03, seg=3)
rbox('boite_c', (0.215, 0.06, 0.12), (D + 0.68, 1.42, Z + 0.055), 0x5482b4, r=0.024, seg=2)
rbox('lettre', (0.13, 0.07, 0.012), (D + 0.67, 1.475, Z + 0.05), CREAM, r=0.004, seg=1, rot=(0, 0, 0.12))

# la descente d'eau (face x = -1,5, z = -2,0) : cuvette, tube, colliers, coude au-dessus du tonneau
pz = -2.0
boxes('cuvette', [((0.14, 0.13, 0.2), (X + 0.08, 2.24, pz), ZINC), ((0.17, 0.035, 0.23), (X + 0.085, 2.31, pz), ZINC_L)], r=0.02, seg=2)
sweep('tube', [(X + 0.06, 2.2, pz), (X + 0.06, 1.6, pz), (X + 0.06, 1.0, pz), (X + 0.07, 0.86, pz), (X + 0.15, 0.79, pz), (X + 0.24, 0.74, pz)], 0.036, ZINC, seg=10, sub=3)
for y in (1.05, 1.55, 2.0):
    cyl('collier', 0.046, 0.05, (X + 0.06, y, pz), ZINC_D, seg=12, bevel=0.008)
    rbox('patte', (0.03, 0.05, 0.14), (X + 0.014, y, pz), ZINC_D, r=0.01, seg=1)

# le dévidoir : console, deux flasques à rayons, moyeu, tuyau enroulé, manivelle
H, HD, HL = 0x57a067, 0x458a55, 0x74b880
rx, ry, rz = X, 1.12, -2.62
rbox('console', (0.05, 0.42, 0.12), (rx + 0.03, ry, rz), STEEL, r=0.018, seg=2)
link('axe', (rx + 0.03, ry, rz), (rx + 0.42, ry, rz), 0.022, STEEL_L, seg=8)
for x in (0.12, 0.36):
    torus('flasque', 0.2, 0.017, (rx + x, ry, rz), RUST, rot=(0, 0, PI2), seg=26, minor=7)
    for k in range(3):
        a = k * PI / 3
        link('rayon', (rx + x, ry - math.sin(a) * 0.2, rz - math.cos(a) * 0.2), (rx + x, ry + math.sin(a) * 0.2, rz + math.cos(a) * 0.2), 0.011, RUST, seg=5)
for i, x in enumerate((0.155, 0.2, 0.245, 0.29, 0.33)):
    torus('tour', 0.135 + (i % 2) * 0.008, 0.026, (rx + x, ry, rz), (H, HL, H, HD, HL)[i], rot=(0, 0, PI2), seg=24, minor=8)
cyl('moyeu', 0.055, 0.08, (rx + 0.39, ry, rz), BRASS, rot=(0, 0, PI2), seg=14, bevel=0.012)
link('manivelle', (rx + 0.42, ry, rz), (rx + 0.42, ry + 0.12, rz + 0.09), 0.013, BRASS_D, seg=6)
cyl('poignee', 0.022, 0.09, (rx + 0.46, ry + 0.12, rz + 0.09), TEAK_L, rot=(0, 0, PI2), seg=10, bevel=0.008)
sweep('tuyau', [(rx + 0.26, ry - 0.14, rz + 0.02), (rx + 0.24, 0.7, -2.56), (rx + 0.2, 0.3, -2.48), (rx + 0.26, 0.05, -2.42), (rx + 0.42, 0.03, -2.36), (rx + 0.56, 0.03, -2.46), (rx + 0.62, 0.03, -2.3), (rx + 0.52, 0.03, -2.16), (rx + 0.36, 0.034, -2.2),
                (rx + 0.36, 0.04, -2.36), (rx + 0.5, 0.055, -2.42), (rx + 0.66, 0.035, -2.38), (rx + 0.74, 0.032, -2.24)], 0.024, H, seg=7, sub=4)
link('lance', (rx + 0.74, 0.034, -2.24), (rx + 0.78, 0.04, -2.1), 0.028, BRASS, r1=0.016, seg=10)

# le paillasson : fibre de coco, liseré, chevrons en relief
rbox('liseré', (0.92, 0.035, 0.5), (D, 0.02, Z + 0.4), 0x7a5438, r=0.016, seg=2)
rbox('coco', (0.82, 0.03, 0.4), (D, 0.03, Z + 0.4), 0xc79a62, r=0.012, seg=2)
boxes('chevrons', [((0.028, 0.012, 0.17), (D - 0.35 + i * 0.1, 0.047, Z + 0.4 + s * 0.07), 0x7a5438, s * 0.62) for i in range(8) for s in (-1, 1)], r=0.005)


def boot(px, pz, ry, lean=0.0):
    W, WL = 0xe0a83a, 0xf0c25e
    R = eul(0, ry, 0)
    P = lambda x, y, z: Vector((px, 0.045, pz)) + R @ Vector((x, y, z))
    place(rbox('semelle', (0.125, 0.035, 0.3), (0, 0, 0), 0x4a3a30, r=0.015, seg=2), P(0, 0.018, 0.03), R)
    place(rbox('talon', (0.115, 0.03, 0.1), (0, 0, 0), 0x3a2c26, r=0.012, seg=1), P(0, 0.0, -0.07), R)
    place(ell('pied', (0.066, 0.058, 0.105), (0, 0, 0), W, seg=14), P(0, 0.08, 0.075), R)
    place(ell('cou', (0.064, 0.075, 0.08), (0, 0, 0), W, seg=12), P(0, 0.09, -0.03), R)
    b, t = P(0, 0.08, -0.045), P(lean, 0.36, -0.055)
    link('tige', b, t, 0.062, W, r1=0.072, seg=14)
    place(torus('revers', 0.07, 0.013, (0, 0, 0), WL, seg=14, minor=6), t, R)
    place(cyl('dedans', 0.062, 0.01, (0, 0, 0), 0x6a4a24, seg=14), t + Vector((0, 0.002, 0)), R)


boot(D - 0.23, Z + 0.36, 0.2)
boot(D - 0.06, Z + 0.38, -0.12, 0.012)

# le balai de paille, appuyé au mur à gauche de la porte
bx = -3.06
link('manche', (bx, 0.3, Z + 0.24), (bx - 0.02, 1.42, Z + 0.06), 0.017, TEAK_L, seg=8)
place(ell('oeillet', (0.02, 0.03, 0.02), (0, 0, 0), RUST, seg=8), (bx - 0.02, 1.44, Z + 0.057))
RB = rot_to(Vector((-0.02, 1.12, -0.18)))
P = lambda x, y, z: Vector((bx, 0.3, Z + 0.24)) + RB @ Vector((x, y, z))
place(rbox('collier', (0.1, 0.1, 0.06), (0, 0, 0), RUST, r=0.024, seg=2), P(0, -0.01, 0), RB)
for k in range(5):
    x = (k - 2) * 0.035
    link('paille', P(x * 0.7, -0.03, 0), P(x * 1.8, -0.27, 0), 0.026, (0xe2bd68, 0xd3a94e)[k % 2], r1=0.03, seg=7)
place(rbox('couture', (0.16, 0.02, 0.066), (0, 0, 0), RED, r=0.009, seg=1), P(0, -0.11, 0), RB)
toy('stairhead', ao=0.5, ao_dist=0.12, edge=0.35)

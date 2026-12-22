"""Le fond de la laverie, sous la vitrine et au milieu (Props.tsx, Bench et Bin ; Details.tsx, Umbrellas ; BackRoom.tsx ; Vitrine.tsx),
dans le repère de la pièce : le banc de coques moutarde (l'ancien modèle), le grand sac de linge bleu à ses pieds, le gobelet de café ; la
poubelle à pédale ; le porte-parapluies et ses trois parapluies mouillés ; sur l'appui de la vitrine, un gobelet oublié et un gant perdu ;
la planche à repasser, son fer et la chemise pliée ; le cadre du tableau des objets trouvés et la chaussette orpheline.
Restent dans le TSX : le client assoupi, les couvertures de magazines, le liège du tableau."""
from _kit import *

reset()
include('_bench.py', (0, 0, -2.4))
Bn = Frame((0, 0, -2.4))
# le grand sac de linge bleu au pied du banc : la toile affaissée, ses deux coutures claires, le linge qui bombe, les anses rabattues
S = Frame((-0.95, 0, 0.42), 0.3, Bn)
S.box('sac', (0.5, 0.3, 0.3), (0, 0.16, 0), CANVAS, r=0.11, seg=6, kind='fabric')
S.ell('col', (0.22, 0.05, 0.13), (0, 0.3, 0), 0x5b84bb, seg=20, kind='fabric')
for y in (0.1, 0.2):
    S.box('couture', (0.505, 0.014, 0.305), (0, y, 0), 0xe8eef6, r=0.1, seg=5)
S.ell('linge', (0.15, 0.06, 0.09), (-0.05, 0.34, 0), WHITE, seg=16, kind='fabric')
S.ell('linge2', (0.085, 0.05, 0.065), (0.11, 0.355, 0.02), CORAL, seg=14, kind='fabric')
S.ell('linge3', (0.06, 0.04, 0.05), (-0.12, 0.355, -0.02), SKY, seg=12, kind='fabric')
for s in (-1, 1):
    S.put(torus('anse', 0.13, 0.017, (0, 0, 0), BUTTER, seg=24, minor=8), (0, 0.3, s * 0.155), R(PI2 + s * 0.5, 0, 0))
# le gobelet de café sur la coque de droite : le tronc de cône, le manchon menthe, le couvercle à bec
G = Frame((0.36, 0.45, 0.1), 0.0, Bn)
G.lathe('gobelet', [(0.0001, 0), (0.03, 0), (0.034, 0.01), (0.04, 0.1), (0.043, 0.106), (0.0001, 0.106)], (0, 0, 0), PAPER, seg=18)
G.cyl('manchon', 0.04, 0.04, (0, 0.05, 0), MINT_C, seg=18, r_top=0.042, kind='fabric')
G.lathe('couvercle', [(0.0001, 0.1), (0.046, 0.1), (0.047, 0.112), (0.03, 0.124), (0.0001, 0.128)], (0, 0, 0), FRAME_D, seg=18)
# --- la poubelle à pédale : la cuve d'inox tournée, le couvercle bombé, les cerclages, la pédale, le sac qui dépasse
P = Frame((-1.85, 0, -2.62))
P.lathe('cuve', [(0.0001, 0.0), (0.13, 0.0), (0.145, 0.012), (0.14, 0.04), (0.15, 0.22), (0.154, 0.4), (0.16, 0.425), (0.0001, 0.425)], (0, 0, 0), STEEL, seg=32, kind='metal')
P.lathe('couvercle', [(0.0001, 0.43), (0.166, 0.43), (0.168, 0.445), (0.13, 0.49), (0.06, 0.515), (0.0001, 0.522)], (0, 0, 0), STEEL, seg=32, kind='metal')
P.ell('bouton', (0.03, 0.017, 0.03), (0, 0.526, 0), RUBBER, seg=12)
P.cyl('pied', 0.152, 0.025, (0, 0.012, 0), RUBBER, seg=28, bevel=0.006)
for y in (0.1, 0.33):
    P.torus('cerclage', 0.152 + (y - 0.1) * 0.012, 0.008, (0, y, 0), CHROME, seg=32, minor=6)
P.ell('sac', (0.05, 0.035, 0.014), (0.0, 0.425, 0.164), WHITE, R3=R(0.3, 0, 0), seg=12)
P.box('pedale', (0.11, 0.024, 0.08), (0, 0.03, 0.2), STEEL_D, r=0.01, seg=3, kind='metal')
P.tube('tringle', (0, 0.04, 0.16), (0, 0.4, 0.155), 0.007, STEEL_D)
# --- le porte-parapluies : la cuve d'inox ajourée sur son bac d'égouttage, trois cerclages, les fentes, trois parapluies mouillés
U = Frame((1.1, 0, -2.78))
U.cyl('bac', 0.13, 0.024, (0, 0.012, 0), STEEL_D, seg=28, bevel=0.006, kind='metal')
tub(U, 'cuve', (0, 0.022, 0), 0.09, 0.1, 0.5, 0.012, STEEL, inner=STEEL_D)
for y in (0.14, 0.27, 0.4):
    U.torus('cerclage', 0.09 + (y / 0.5) * 0.01 + 0.004, 0.006, (0, y, 0), CHROME, seg=28, minor=6)
for a in (0.3, 0.8, 1.3):
    U.box('fente', (0.03, 0.2, 0.012), (math.cos(a) * 0.098, 0.26, math.sin(a) * 0.098), FRAME_D, r=0.006, seg=2, R3=R(0, -a + PI2, 0))
umbrella(U, 'parapluie_c', (-0.02, 0.1, 0.0), CORAL, h=0.78, lean=(0.0, -0.12), ry=0.4)
umbrella(U, 'parapluie_s', (0.03, 0.1, 0.03), SKY, h=0.7, lean=(0.0, 0.1), ry=1.2)
umbrella(U, 'parapluie_j', (0.0, 0.1, -0.04), YELLOW, h=0.62, lean=(0.0, 0.2), ry=2.2)
# --- sur l'appui intérieur de la vitrine : un gobelet de café oublié et un gant de laine lilas
V = Frame((0.62, 0.515, -2.86))
V.lathe('gobelet', [(0.0001, 0), (0.032, 0), (0.036, 0.01), (0.042, 0.12), (0.045, 0.126), (0.0001, 0.126)], (0, 0, 0), PAPER, seg=18)
V.cyl('manchon', 0.041, 0.035, (0, 0.05, 0), CORAL, seg=18, r_top=0.043, kind='fabric')
V.cyl('couvercle', 0.047, 0.014, (0, 0.13, 0), PLASTIC, seg=18, bevel=0.004)
Gl = Frame((-1.12, 0.52, -2.84), 0.5)
Gl.ell('paume', (0.07, 0.02, 0.05), (0, 0.014, 0), LILAC, seg=16, kind='knit')
for i, z in enumerate((-0.03, -0.01, 0.01, 0.03)):
    Gl.ell('doigt', (0.04, 0.015, 0.012), (0.07 + (-0.02 if i == 0 else 0), 0.013, z), LILAC, R3=R(0, z * 4, 0), seg=10, kind='knit')
Gl.ell('poignet', (0.03, 0.021, 0.05), (-0.07, 0.014, 0), WHITE, seg=12, kind='knit')
# --- la planche à repasser au milieu du fond : le plateau à bout rond et sa housse menthe, les pieds en X, le fer, la chemise pliée
I = Frame((-1.2, 0, -1.0), 1.45)
TOP = 0.84
I.box('plateau', (0.9, 0.04, 0.34), (0, TOP, 0), MINT_C, r=0.018, kind='fabric')
I.cyl('bout', 0.17, 0.04, (0.45, TOP, 0), MINT_C, seg=28, bevel=0.016, kind='fabric')
I.box('dessous', (0.9, 0.014, 0.3), (0, TOP - 0.03, 0), STEEL_D, r=0.006, seg=2, kind='metal')
for k in range(3):
    I.box('motif', (0.12, 0.003, 0.12), (-0.3 + k * 0.3, TOP + 0.021, 0), WHITE, r=0.05, seg=3, kind='fabric')
for z in (-0.1, 0.1):
    for s in (-1, 1):
        I.tube('pied', (-0.05 - s * 0.12, 0.01, z), (-0.05 + s * 0.12, TOP - 0.04, z), 0.013, CHROME)
    for s in (-1, 1):
        I.ell('patin', (0.03, 0.014, 0.02), (-0.05 + s * 0.12, 0.012, z), RUBBER, seg=10)
I.tube('axe', (-0.05, 0.42, -0.12), (-0.05, 0.42, 0.12), 0.01, CHROME)
I.box('repose_fer', (0.16, 0.012, 0.22), (-0.52, TOP - 0.01, 0), CHROME, r=0.005, seg=2, kind='metal')
# le fer : la semelle chromée en pointe, la coque menthe, la poignée, le voyant, le fil qui tombe
Fe = Frame((-0.28, TOP + 0.02, 0.02), 0.25, I)
Fe.box('semelle', (0.22, 0.026, 0.11), (0, 0.013, 0), CHROME, r=0.012, kind='metal')
Fe.ell('nez', (0.06, 0.013, 0.05), (0.09, 0.013, 0), CHROME, seg=14)
Fe.ell('coque', (0.1, 0.05, 0.055), (-0.01, 0.055, 0), MINT_P, seg=18)
Fe.sweep('poignee', [(-0.08, 0.07, 0), (-0.06, 0.12, 0), (0.02, 0.125, 0), (0.06, 0.08, 0)], 0.016, RUBBER, seg=8)
Fe.ell('voyant', (0.012, 0.012, 0.012), (0.07, 0.08, 0), CORAL, seg=8)
Fe.sweep('fil', [(-0.1, 0.06, 0), (-0.2, 0.04, 0.05), (-0.32, 0.0, 0.1), (-0.4, -0.2, 0.12), (-0.42, -0.5, 0.12)], 0.007, FRAME_D, seg=6)
# la chemise pliée, col visible
Ch = Frame((0.2, TOP + 0.02, -0.01), -0.08, I)
Ch.box('chemise', (0.3, 0.035, 0.26), (0, 0.0175, 0), WHITE, r=0.014, kind='fabric')
Ch.box('col', (0.06, 0.04, 0.2), (-0.13, 0.025, 0), SKY, r=0.016, seg=3, kind='fabric')
Ch.box('bande', (0.3, 0.012, 0.04), (0.0, 0.038, 0.09), SKY, r=0.005, seg=2, kind='fabric')
# --- le tableau des objets trouvés, au mur du fond : le cadre de bois, la chaussette orpheline rayée, deux annonces, un ticket, les punaises
T = Frame((-2.15, 2.4, -2.97))
T.box('cadre', (0.86, 0.62, 0.04), (0, 0, 0), WOOD_D, r=0.016, kind='wood')
T.box('rebord', (0.86, 0.03, 0.07), (0, -0.33, 0.02), WOOD_D, r=0.012, seg=3, kind='wood')
Sk = Frame((-0.2, -0.02, 0.045), R(0, 0, 0.12), T)
Sk.box('jambe', (0.09, 0.2, 0.024), (0, 0, 0), CORAL, r=0.01, seg=3, kind='knit')
Sk.box('pied', (0.17, 0.09, 0.024), (0.04, -0.12, 0), CORAL, r=0.012, seg=3, kind='knit')
for y in (0.06, -0.01):
    Sk.box('rayure', (0.094, 0.03, 0.026), (0, y, 0.001), WHITE, r=0.008, seg=2, kind='knit')
Sk.ell('punaise', (0.018, 0.018, 0.012), (0, 0.12, 0.016), CORAL, seg=10)
T.box('annonce', (0.2, 0.26, 0.01), (0.12, 0.08, 0.035), WHITE, r=0.004, seg=1, R3=R(0, 0, -0.06))
for k in range(3):
    T.box('ligne', (0.12, 0.012, 0.004), (0.12, 0.15 - k * 0.04, 0.042), FRAME_D if k == 0 else 0xa9b4ba, r=0.002, seg=1, R3=R(0, 0, -0.06))
T.box('annonce2', (0.16, 0.18, 0.01), (0.3, -0.1, 0.035), BUTTER, r=0.004, seg=1, R3=R(0, 0, 0.1))
T.box('ticket', (0.1, 0.07, 0.01), (0.0, 0.2, 0.034), SKY, r=0.004, seg=1, R3=R(0, 0, 0.05))
for x, y, c in ((0.12, 0.2, CORAL), (0.3, -0.03, SKY), (0.0, 0.23, YELLOW)):
    T.ell('punaise', (0.016, 0.016, 0.012), (x, y, 0.046), c, seg=10)

n = export(os.path.join(OUT, 'back.glb'), bake=BAKE and 512, bake_ao=0.35, normal=0.35, pattern=0.3)
print('back', n)

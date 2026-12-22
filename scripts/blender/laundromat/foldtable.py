"""La grande table à plier au milieu de la laverie (FoldingTable.tsx), et tout ce qui est posé dessus et dessous : le plateau de stratifié
crème à chant menthe, les pieds de tube et leurs patins, l'étagère du bas (la bassine de linge propre, la boîte de lingettes), la pile de
serviettes, le bidon d'adoucissant, le panier de linge à plier, les chaussettes roulées, un ticket. Repère du composant : le centre de la
table au sol. Ce qui bouge (la serviette qu'on plie) et l'étiquette peinte du bidon restent dans le TSX."""
from _kit import *

TOP = 0.9
reset()
F = Frame()
# le plateau : une dalle épaisse, son chant menthe roulé qui dépasse, les quatre coins renforcés, une auréole de café, un bout de scotch
F.box('plateau', (0.8, 0.05, 1.6), (0, TOP - 0.025, 0), LAMINATE, r=0.024, seg=5)
F.box('chant', (0.84, 0.034, 1.64), (0, TOP - 0.042, 0), MINT_P, r=0.016, seg=4)
F.box('dessous', (0.72, 0.03, 1.5), (0, TOP - 0.07, 0), STEEL_D, r=0.012, seg=3, kind='metal')
F.torus('aureole', 0.045, 0.004, (0.24, TOP + 0.001, 0.1), 0xd9c4a0, seg=24, minor=5)
F.box('scotch', (0.07, 0.004, 0.03), (-0.37, TOP + 0.002, 0.7), 0xe8e0b8, r=0.0015, seg=1, R3=R(0, 0.3, 0))
# les pieds : un tube épais, la bague sous le plateau, le patin de caoutchouc évasé
for sx in (-1, 1):
    for sz in (-1, 1):
        x, z = sx * 0.33, sz * 0.7
        F.cyl('pied', 0.032, TOP - 0.1, (x, (TOP - 0.1) / 2 + 0.02, z), STEEL, seg=16, kind='metal')
        F.cyl('bague', 0.042, 0.04, (x, TOP - 0.1, z), STEEL_D, seg=16, bevel=0.008, kind='metal')
        F.cyl('patin', 0.042, 0.034, (x, 0.017, z), RUBBER, seg=16, bevel=0.009, r_top=0.035)
    # les longerons de l'étagère
    F.tube('longeron', (sx * 0.33, 0.22, -0.72), (sx * 0.33, 0.22, 0.72), 0.014, STEEL)
for sz in (-1, 1):
    F.tube('traverse', (-0.33, 0.6, sz * 0.7), (0.33, 0.6, sz * 0.7), 0.012, STEEL)
F.box('etagere', (0.68, 0.024, 1.44), (0, 0.24, 0), STEEL_D, r=0.01, seg=3, kind='metal')
for k in range(6):
    F.box('nervure', (0.62, 0.01, 0.02), (0, 0.257, -0.6 + k * 0.24), 0x7d8a92, r=0.004, seg=2)

# sur l'étagère : la bassine de linge propre (ouverte, ses bords plus bas devant) et deux piles de linge plié
B = Frame((0.02, 0.252, -0.32), 0.0, F)
B.box('bassine_fond', (0.46, 0.02, 0.5), (0, 0.01, 0), BASKET, r=0.01, seg=3)
B.box('bassine_dos', (0.46, 0.17, 0.024), (0, 0.085, -0.238), BASKET, r=0.011, seg=3)
B.box('bassine_g', (0.024, 0.17, 0.5), (-0.218, 0.085, 0), BASKET, r=0.011, seg=3)
B.box('bassine_av', (0.46, 0.11, 0.024), (0, 0.055, 0.238), BASKET, r=0.011, seg=3)
B.box('bassine_d', (0.024, 0.11, 0.5), (0.218, 0.055, 0), BASKET, r=0.011, seg=3)
for k in range(4):
    B.box('jour', (0.06, 0.04, 0.01), (-0.15 + k * 0.1, 0.06, 0.252), 0x5f9cc0, r=0.008, seg=2)
towel(B, 'pile1', (-0.08, 0.022, -0.08), 0.24, 0.2, WHITE, SKY)
towel(B, 'pile2', (-0.075, 0.07, -0.08), 0.22, 0.19, PINK_C, WHITE, ry=0.08)
towel(B, 'pile3', (0.1, 0.022, 0.1), 0.2, 0.2, SKY, WHITE, ry=-0.1)
# la boîte de lingettes : la boîte menthe, son couvercle à clapet, la lingette qui sort
W = Frame((0.06, 0.252, 0.35), 0.2, F)
W.box('lingettes', (0.22, 0.1, 0.12), (0, 0.05, 0), MINT_P, r=0.025)
W.box('clapet', (0.12, 0.016, 0.07), (0, 0.104, 0), WHITE, r=0.008, seg=3)
W.ell('lingette', (0.04, 0.03, 0.03), (0, 0.12, 0), WHITE, seg=14, kind='fabric')

# sur le plateau, au bout du fond : la pile de quatre serviettes pliées
towel(F, 'serv1', (0.02, TOP, -0.52), 0.34, 0.26, CORAL, WHITE)
towel(F, 'serv2', (0.0, TOP + 0.046, -0.52), 0.34, 0.26, MINT_C, WHITE, ry=0.05)
towel(F, 'serv3', (0.03, TOP + 0.092, -0.53), 0.34, 0.26, BUTTER, CORAL, ry=-0.06)
towel(F, 'serv4', (0.01, TOP + 0.138, -0.51), 0.3, 0.24, LILAC, BUTTER, ry=0.1)
# le bidon d'adoucissant rose
jug(F, 'adoucissant', (-0.27, TOP, -0.31), BOT_PINK, CAP_PINK, w=0.1, h=0.19, d=0.075, ry=0.3)

# le panier de linge à plier, au bout de devant : ajouré (jours sombres), anses moulées, ses bords plus bas devant ; le linge en vrac
P = Frame((0.02, TOP, 0.6), 0.08, F)
P.box('panier_fond', (0.5, 0.022, 0.34), (0, 0.011, 0), BASKET, r=0.01, seg=3)
P.box('panier_dos', (0.5, 0.2, 0.024), (0, 0.1, -0.158), BASKET, r=0.011, seg=3)
P.box('panier_g', (0.024, 0.2, 0.34), (-0.238, 0.1, 0), BASKET, r=0.011, seg=3)
P.box('panier_av', (0.5, 0.13, 0.024), (0, 0.065, 0.158), BASKET, r=0.011, seg=3)
P.box('panier_d', (0.024, 0.13, 0.34), (0.238, 0.065, 0), BASKET, r=0.011, seg=3)
for k in range(4):
    P.box('jour', (0.055, 0.05, 0.01), (-0.15 + k * 0.1, 0.07, 0.172), 0x5f9cc0, r=0.01, seg=2)
for z in (-0.08, 0.08):
    P.box('jour', (0.01, 0.05, 0.06), (0.252, 0.07, z), 0x5f9cc0, r=0.01, seg=2)
for s in (-1, 1):
    P.torus('anse', 0.05, 0.012, (s * 0.252, 0.15, 0), BASKET, R3=R(0, 0, PI2), seg=16, minor=6)
# le linge : un T-shirt corail étalé, un drap blanc roulé, un pull lilas, la manche corail qui pend sur le bord
P.ell('tshirt', (0.2, 0.06, 0.12), (-0.03, 0.1, 0.0), CORAL, R3=R(0, 0.3, 0), seg=18, kind='fabric')
P.ell('drap', (0.13, 0.055, 0.09), (0.1, 0.125, 0.03), WHITE, R3=R(0, -0.4, 0), seg=16, kind='fabric')
P.cyl('drap_roule', 0.04, 0.2, (0.1, 0.15, -0.06), WHITE, R3=R(0, 0.4, PI2), seg=14, kind='fabric')
P.ell('pull', (0.1, 0.05, 0.075), (-0.12, 0.13, -0.04), LILAC, seg=16, kind='knit')
P.sweep('manche', [(0.04, 0.13, 0.08), (0.06, 0.15, 0.15), (0.07, 0.13, 0.19), (0.075, 0.06, 0.21)], 0.034, CORAL, r1=0.028, seg=10, kind='fabric')
P.torus('poignet', 0.028, 0.008, (0.075, 0.05, 0.21), WHITE, seg=14, minor=6)

# les chaussettes roulées et le ticket du pressing près de la serviette
socks(F, 'chaussettes', (0.27, TOP, -0.18), WHITE, CORAL, ry=0.5)
socks(F, 'chaussettes2', (0.27, TOP, -0.08), SKY, WHITE, ry=-0.3, s=0.85)
F.box('ticket', (0.06, 0.004, 0.1), (0.3, TOP + 0.003, 0.3), PAPER, r=0.0015, seg=1, R3=R(0, -0.4, 0))
F.box('ticket_n', (0.03, 0.002, 0.012), (0.3, TOP + 0.0055, 0.28), CORAL, r=0.001, seg=1, R3=R(0, -0.4, 0))

n = export(os.path.join(OUT, 'foldtable.glb'), bake=BAKE and 512, bake_ao=0.35, normal=0.35, pattern=0.3)
print('foldtable', n)

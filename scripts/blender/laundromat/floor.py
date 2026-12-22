"""Ce qui est posé sur le sol de devant (et les trois anciens modèles du devant : panier du chat, panier à linge, sansevieria) (Props.tsx, WetFloor ; Details.tsx, FloorBits), dans le repère de la pièce : le seau à essorer
jaune et sa serpillière, le panneau « sol glissant » en A, la bouche d'évacuation, le tapis antifatigue au pied des lave-linge.
Restent dans le TSX : l'eau grise du seau, les pictogrammes peints du panneau, la flaque."""
from _kit import *

YEL_D, MOP, MOP_D, GREY_W = 0xe0b42a, 0xeae4d4, 0xd6cdb8, 0x8fa8ad
reset()
W0 = Frame((0.3, 0, 2.45))
# --- le panneau en A : deux volets jaunes épais inclinés, leur charnière, la poignée moulée, les patins
A = Frame((0.55, 0, 0.0), 0.7, W0)
for s in (-1, 1):
    V = Frame((0, 0, s * 0.11), R(s * 0.24, 0, 0), A)
    V.box('volet', (0.34, 0.56, 0.03), (0, 0.28, 0), YELLOW, r=0.03, seg=5)
    V.box('liseré', (0.3, 0.025, 0.034), (0, 0.06, 0), YEL_D, r=0.01, seg=2)
    V.box('patin', (0.3, 0.03, 0.04), (0, 0.012, 0), RUBBER, r=0.012, seg=3)
A.box('poignee', (0.16, 0.04, 0.07), (0, 0.585, 0), YELLOW, r=0.018, seg=4)
A.cyl('charniere', 0.016, 0.3, (0, 0.555, 0), YEL_D, R3=R(0, 0, PI2), seg=12)
# --- le seau à essorer : la cuve jaune ouverte, ses roulettes, l'essoreuse grise accrochée au bord et son levier, l'anse d'inox
B = Frame((-0.1, 0, 0.0), 0.0, W0)
tub(B, 'seau', (0, 0.05, 0), 0.14, 0.17, 0.3, 0.014, YELLOW, inner=0xe8e0b0)
B.torus('bourrelet', 0.172, 0.012, (0, 0.33, 0), YEL_D, seg=32, minor=8)
for k in range(3):
    a = k / 3 * math.tau
    B.cyl('roulette', 0.028, 0.024, (math.cos(a) * 0.13, 0.028, math.sin(a) * 0.13), RUBBER, R3=R(PI2, 0, 0), seg=14, bevel=0.006)
    B.box('chape', (0.03, 0.03, 0.04), (math.cos(a) * 0.13, 0.055, math.sin(a) * 0.13), STEEL_D, r=0.01, seg=2)
B.box('essoreuse', (0.2, 0.13, 0.11), (0.0, 0.37, -0.1), PLASTIC, r=0.035, seg=5)
B.box('grille', (0.15, 0.03, 0.085), (0.0, 0.3, -0.07), STEEL_D, r=0.012, seg=3, kind='metal')
B.tube('levier', (0.06, 0.43, -0.12), (0.155, 0.78, -0.12), 0.015, STEEL_D)
B.cyl('grip', 0.025, 0.1, (0.162, 0.8, -0.12), RUBBER, R3=R(0, 0, -0.27), seg=12, bevel=0.006)
B.sweep('anse', [(-0.17, 0.34, 0), (-0.13, 0.47, 0.0), (0, 0.52, 0.0), (0.13, 0.47, 0), (0.17, 0.34, 0)], 0.008, STEEL, seg=6)
# la serpillière : la tête de franges épaisses (des mèches rondes qui retombent sur le bord), la bague, le manche appuyé
M = Frame((0.02, 0.27, 0.04), 0.0, B)
for k in range(11):
    a = k / 11 * math.tau
    rr = 0.06 + 0.02 * (k % 2)
    M.ell('meche', (0.03, 0.05, 0.03), (math.cos(a) * rr, 0.02 - 0.012 * (k % 3), math.sin(a) * rr), MOP if k % 3 else MOP_D, R3=R(math.sin(a) * 0.6, 0, -math.cos(a) * 0.6), seg=12, kind='knit')
M.ell('coeur', (0.07, 0.05, 0.07), (0, 0.04, 0), MOP, seg=16, kind='knit')
# deux mèches qui pendent par-dessus le bord de devant
for dx in (-0.04, 0.03):
    M.sweep('meche_pend', [(dx, 0.04, 0.08), (dx, 0.07, 0.13), (dx + 0.01, 0.02, 0.17), (dx + 0.01, -0.06, 0.18)], 0.022, MOP, r1=0.018, seg=8, kind='knit')
Rm = R(0.32, 0, 0.18)
C0 = Vector((-0.06, 0.88, 0.22))
B.put(cyl('manche', 0.019, 1.3, (0, 0, 0), WOOD, seg=12, kind='wood'), tuple(C0), Rm)
B.put(cyl('bague', 0.027, 0.07, (0, 0, 0), STEEL, seg=12, bevel=0.006, kind='metal'), tuple(C0 + Rm @ Vector((0, -0.6, 0))), Rm)
B.put(cyl('embout', 0.023, 0.05, (0, 0, 0), CORAL, seg=12, bevel=0.008), tuple(C0 + Rm @ Vector((0, 0.66, 0))), Rm)

# --- la bouche d'évacuation, à mi-pièce : la couronne, le disque, les fentes de la grille
D_ = Frame((-0.62, 0, 1.4))
D_.cyl('couronne', 0.145, 0.016, (0, 0.009, 0), STEEL_D, seg=32, bevel=0.005, kind='metal')
D_.cyl('disque', 0.115, 0.016, (0, 0.012, 0), STEEL, seg=32, bevel=0.004, kind='metal')
for z in (-0.06, -0.02, 0.02, 0.06):
    D_.box('fente', (0.17 * math.sqrt(1 - (z / 0.115) ** 2), 0.01, 0.016), (0, 0.017, z), FRAME_D, r=0.004, seg=2)
# --- le tapis antifatigue au pied des lave-linge : le plateau, le bourrelet de bord biseauté, les losanges en relief, un coin retroussé
T = Frame((-1.72, 0, 0.5))
T.box('tapis', (0.74, 0.022, 1.9), (0, 0.011, 0), RUBBER, r=0.01, seg=3, kind='leather')
T.box('plateau', (0.62, 0.012, 1.78), (0, 0.025, 0), FRAME_D, r=0.006, seg=2, kind='leather')
for z in (-0.8, -0.4, 0, 0.4, 0.8):
    for dx in (-0.16, 0.0, 0.16):
        T.box('losange', (0.1, 0.008, 0.1), (dx, 0.033, z), 0x46525a, r=0.004, seg=2, R3=R(0, math.pi / 4, 0))

# --- les anciens modèles du devant, réunis ici (un seul tracé) : le panier du chat, le panier à linge, la sansevieria du coin
include('_catbasket.py', (-1.55, 0, 2.4), 0.25)
include('_basket.py', (0.72, 0, 1.5), 0.5)
include('_plant.py', (-2.68, 0, 2.82))

n = export(os.path.join(OUT, 'floor.glb'), bake=BAKE and 512, bake_ao=0.35, normal=0.35, pattern=0.3)
print('floor', n)

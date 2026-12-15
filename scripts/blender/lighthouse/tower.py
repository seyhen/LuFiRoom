"""Le phare du large : un soubassement de granit à deux assises, la tour qui s'affine (rayon 0,95 → 0,62 sur 6 m) en quatre bandes blanc,
rouge, blanc, rouge, trois cordons de pierre, une porte de fer cintrée à son perron, deux fenêtres à chambranle (les vitres qui s'allument
sont dans le TSX), la galerie sur ses corbeaux avec son garde-corps à vingt-quatre barreaux et sa main courante, le tambour de la lanterne,
huit montants de fer sur deux couronnes (la vitre émissive est dans le TSX), la coupole rouge, sa cheminée de laiton, la girouette et le
paratonnerre. Origine : le centre de la tour, au pied (le pied de la tour est à y = 0) ; la porte et les fenêtres regardent la caméra
(azimut π/4)."""
from _lib import *
WHITE, WHITE_D, GREY, GREY_D = 0xf4f0e8, 0xe4dfd4, 0x8a909c, 0x6e7482
RED_L = 0xe85a62
IRONT = 0x2a2e36
reset()
H = 6.0
def R(y):
    return 0.95 - 0.33 * y / H
PSI = PI / 4
def polar(rho, y):
    return (rho * math.sin(PSI), y, rho * math.cos(PSI))
# le soubassement
cyl('socle1', 1.45, 0.14, (0, -0.13, 0), GREY_D, seg=32, bevel=0.03, kind='stone')
cyl('socle2', 1.32, 0.12, (0, -0.0, 0), GREY, seg=32, bevel=0.03, r_top=1.28, kind='stone')
# la tour : quatre bandes, chacune un tronc de cône avec un fin bourrelet au joint
for i in range(4):
    y0, y1 = i * H / 4, (i + 1) * H / 4
    col = WHITE if i % 2 == 0 else RED
    cyl('bande', R(y0) + 0.004, y1 - y0, (0, (y0 + y1) / 2, 0), col, seg=36, r_top=R(y1) + 0.004, kind='stone')
for y in (H / 4, H / 2, 3 * H / 4):
    torus('cordon', R(y) + 0.012, 0.028, (0, y, 0), GREY, seg=36, minor=8, kind='stone')
# la porte cintrée et son perron, côté caméra
for k, (w, d, y) in enumerate(((0.9, 0.26, 0.07), (0.7, 0.2, 0.2))):
    rbox('marche', (w, 0.14, d), polar(R(0) + 0.03 + d / 2 + (0.0 if k == 0 else 0.0) + (0.0 if k == 0 else -0.06), y), GREY, r=0.04, seg=3, rot=(0, PSI, 0), kind='stone')
rbox('porte', (0.5, 0.78, 0.08), polar(R(0.4) + 0.012, 0.52), IRONT, r=0.04, seg=4, rot=(0, PSI, 0), kind='metal')
ell('cintre', (0.25, 0.2, 0.05), polar(R(0.9) + 0.012, 0.9), IRONT, rot=(0, PSI, 0), seg=18, kind='metal')
rbox('linteau', (0.66, 0.09, 0.14), polar(R(1.0) + 0.045, 1.08), WHITE_D, r=0.035, seg=3, rot=(0, PSI, 0), kind='stone')
ell('poignee', (0.03, 0.03, 0.03), polar(R(0.4) + 0.07, 0.5), BRASS, rot=(0, PSI, 0), seg=8, kind='metal')
for dy in (0.25, 0.7):
    rbox('penture', (0.4, 0.04, 0.02), polar(R(0.4) + 0.06, dy), IRON_L, r=0.012, seg=2, rot=(0, PSI, 0), kind='metal')
# les fenêtres : un chambranle de pierre autour d'une ouverture de 0,22 × 0,36 (la vitre est dans le TSX), appui et linteau saillants
for wy in (2.1, 3.9):
    rho = R(wy) + 0.0
    p = lambda dx, dy, dz: (polar(rho + dz, wy + dy)[0] + dx * math.cos(PSI), wy + dy, polar(rho + dz, wy + dy)[2] - dx * math.sin(PSI))
    for dy in (-1, 1):
        rbox('cadre_h', (0.34, 0.06, 0.07), p(0, dy * 0.2, 0.03), WHITE_D, r=0.02, seg=3, rot=(0, PSI, 0), kind='stone')
    for dx in (-1, 1):
        rbox('cadre_v', (0.06, 0.34, 0.07), p(dx * 0.14, 0, 0.03), WHITE_D, r=0.02, seg=3, rot=(0, PSI, 0), kind='stone')
    rbox('appui', (0.4, 0.05, 0.13), p(0, -0.245, 0.06), GREY, r=0.02, seg=3, rot=(0, PSI, 0), kind='stone')
    rbox('clef', (0.1, 0.07, 0.08), p(0, 0.255, 0.05), GREY, r=0.02, seg=3, rot=(0, PSI, 0), kind='stone')
# la galerie : plancher conique à corbeaux, garde-corps, main courante
T = H
cyl('plancher', 1.0, 0.18, (0, T + 0.09, 0), IRONT, r_top=0.82, seg=32, bevel=0.02, kind='metal')
torus('plinthe', 1.0, 0.03, (0, T + 0.2, 0), IRON_L, seg=36, minor=8, kind='metal')
for i in range(12):
    a = i / 12 * TAU
    rbox('corbeau', (0.1, 0.22, 0.2), (math.cos(a) * 0.74, T - 0.08, math.sin(a) * 0.74), GREY_D, r=0.035, seg=3, rot=(0, -a + PI2, 0), kind='stone')
torus('lisse_h', 0.985, 0.032, (0, T + 0.64, 0), IRON_L, seg=40, minor=8, kind='metal')
torus('lisse_b', 0.985, 0.018, (0, T + 0.38, 0), IRONT, seg=40, minor=6, kind='metal')
for i in range(24):
    a = i / 24 * TAU
    cyl('barreau', 0.014, 0.44, (math.cos(a) * 0.985, T + 0.42, math.sin(a) * 0.985), IRONT, seg=6, kind='metal')
for i in range(8):
    a = i / 8 * TAU + 0.2
    cyl('poteau', 0.024, 0.46, (math.cos(a) * 0.985, T + 0.43, math.sin(a) * 0.985), IRON_L, seg=8, kind='metal')
    ell('poteau_t', (0.034, 0.034, 0.034), (math.cos(a) * 0.985, T + 0.67, math.sin(a) * 0.985), IRON_L, seg=8, kind='metal')
# le tambour de la lanterne, ses moulures
cyl('tambour', 0.6, 0.3, (0, T + 0.33, 0), WHITE, r_top=0.58, seg=30, bevel=0.02, kind='stone')
torus('moulure', 0.6, 0.03, (0, T + 0.48, 0), WHITE_D, seg=30, minor=8, kind='stone')
torus('moulure2', 0.61, 0.025, (0, T + 0.19, 0), GREY, seg=30, minor=8, kind='stone')
# la lanterne : couronnes basse et haute, huit montants (la vitre est au centre, dans le TSX : rayon 0,52)
torus('couronne_b', 0.53, 0.03, (0, T + 0.5, 0), IRONT, seg=30, minor=8, kind='metal')
torus('couronne_h', 0.53, 0.035, (0, T + 1.18, 0), IRONT, seg=30, minor=8, kind='metal')
for i in range(8):
    a = i / 8 * TAU
    rbox('montant', (0.05, 0.72, 0.05), (math.cos(a) * 0.535, T + 0.84, math.sin(a) * 0.535), IRONT, r=0.015, seg=3, rot=(0, -a, 0), kind='metal')
# la coupole rouge, sa bague, la cheminée et la girouette
ell('coupole', (0.64, 0.4, 0.64), (0, T + 1.2, 0), RED, seg=30, kind='metal')
torus('bague', 0.6, 0.035, (0, T + 1.23, 0), RED_L, seg=30, minor=8, kind='metal')
cyl('chem', 0.07, 0.16, (0, T + 1.62, 0), BRASS_D, r_top=0.055, seg=14, bevel=0.01, kind='metal')
ell('chapeau', (0.1, 0.04, 0.1), (0, T + 1.72, 0), BRASS, seg=14, kind='metal')
cyl('mat', 0.014, 0.34, (0, T + 1.9, 0), IRONT, seg=6, kind='metal')
ell('boule', (0.045, 0.045, 0.045), (0, T + 1.98, 0), BRASS, seg=10, kind='metal')
rbox('fleche', (0.34, 0.025, 0.012), (0.0, T + 1.86, 0), IRONT, r=0.006, seg=2, kind='metal')
rbox('pointe', (0.06, 0.05, 0.012), (0.18, T + 1.86, 0), IRONT, r=0.006, seg=2, rot=(0, 0, 0.0), kind='metal')
save('tower', bake=256, normal=0.4, pattern=0.25, bake_ao=0.5)

"""Le distributeur de lessive et de monnaie (Changer.tsx) : la caisse bleu lessive creusée à l'endroit de la vitrine, le socle, le chapeau
bombé, le cadre du bandeau, les étagères et leurs boîtes de lessive, le cadre d'inox de la vitrine, les boutons de choix, le monnayeur en
relief, le bac de rendu, la serrure, les ouïes, le pare-chocs d'inox éraflé, une pièce oubliée et un ticket froissé au pied.
Repère du composant : le pied au sol, la façade vers +z. Restent dans le TSX : le bandeau peint, le fond qui luit, les étiquettes des
boîtes, le verre, la plaque du monnayeur, le mot scotché, la lueur, les pièces qui tombent."""
from _kit import *

W, D, H = 0.62, 0.44, 1.72
FZ = D / 2
BODY, BODY_L, BODY_D = 0x2a63b8, 0x3a74c6, 0x22549e
TRAY_Y, TRAY_Z = 0.2, FZ + 0.05
reset()
F = Frame()
# la caisse creuse : le bas, le haut, le fond de la niche et ses deux montants
F.box('bas', (W, 0.88, D), (0, 0.44 + 0.02, 0), BODY, r=0.06, seg=5)
F.box('haut', (W, H - 1.55, D), (0, (H + 1.55) / 2, 0), BODY, r=0.06, seg=5)
F.box('fond', (W - 0.02, 0.72, D - 0.2), (0, 1.2, -0.1), BODY_D, r=0.04)
for s in (-1, 1):
    F.box('montant', (0.075, 0.72, D), (s * (W / 2 - 0.0375), 1.2, 0), BODY, r=0.03)
# le socle sombre et le chapeau bombé qui déborde
F.box('socle', (W + 0.03, 0.06, D + 0.03), (0, 0.03, 0), STEEL_D, r=0.022, kind='metal')
F.box('chapeau', (W + 0.04, 0.06, D + 0.04), (0, H + 0.02, 0), STEEL, r=0.028, seg=5, kind='metal')
F.ell('dome', (W / 2 - 0.07, 0.018, D / 2 - 0.07), (0, H + 0.035, 0), BODY_L, seg=24)
# le cadre du bandeau lumineux (la face peinte est posée par le TSX à FZ + 0,017)
F.box('cadre_bandeau', (W - 0.02, 0.2, 0.03), (0, H - 0.13, FZ), STEEL, r=0.014, kind='metal')
# la vitrine : trois étagères d'inox, leur bande de prix beurre, quatre boîtes de lessive par étagère
COLS = [CAP_BLUE, CAP_PINK, BOT_GREEN, BUTTER]
for row in range(3):
    y = 0.93 + row * 0.2
    F.box('etagere', (W - 0.13, 0.014, 0.12), (0, y, FZ - 0.1), STEEL, r=0.005, seg=2, kind='metal')
    F.box('prix', (W - 0.13, 0.026, 0.008), (0, y - 0.01, FZ - 0.036), BUTTER, r=0.003, seg=2)
    for k in range(4):
        i = (k + row) % 4
        # la boîte : son corps (l'étiquette peinte est posée devant par le TSX), son couvercle à rabat, une poignée de carton
        bx = -0.18 + k * 0.12
        F.box('boite', (0.09, 0.12, 0.08), (bx, y + 0.072, FZ - 0.1), COLS[i], r=0.012, seg=3)
        F.box('rabat', (0.094, 0.014, 0.084), (bx, y + 0.135, FZ - 0.1), WHITE, r=0.006, seg=2)
# le cadre d'inox de la vitrine, ses quatre vis
for y in (1.53, 0.88):
    F.box('cadre', (W - 0.06, 0.045, 0.034), (0, y, FZ + 0.008), STEEL, r=0.014, kind='metal')
for s in (-1, 1):
    F.box('cadre', (0.05, 0.69, 0.034), (s * (W / 2 - 0.055), 1.205, FZ + 0.008), STEEL, r=0.014, kind='metal')
    for y in (0.9, 1.51):
        F.ell('vis', (0.01, 0.01, 0.006), (s * (W / 2 - 0.055), y, FZ + 0.027), CHROME, seg=8)
# le monnayeur en relief sous la vitrine (sa plaque peinte est posée par le TSX à FZ + 0,006) : un cadre, la fente des billets
F.box('cadre_monnayeur', (0.37, 0.45, 0.012), (-0.07, 0.58, FZ - 0.001), STEEL_D, r=0.012, seg=3, kind='metal')
# les quatre boutons de choix : la bague chromée, le poussoir de la couleur de la lessive
for k in range(4):
    y = 0.76 - k * 0.1
    F.cyl('bague', 0.033, 0.03, (0.205, y, FZ + 0.012), CHROME, R3=R(PI2, 0, 0), seg=20, bevel=0.008, kind='metal')
    F.cyl('poussoir', 0.024, 0.022, (0.205, y, FZ + 0.03), COLS[k], R3=R(PI2, 0, 0), seg=20, bevel=0.007)
# le bac de rendu : le fond, les joues, la lèvre roulée, la visière (le creux sombre est un plan du TSX)
F.box('bac', (0.26, 0.014, 0.11), (0, TRAY_Y, TRAY_Z - 0.005), STEEL, r=0.005, seg=2, kind='metal')
for s in (-1, 1):
    F.box('joue', (0.016, 0.1, 0.11), (s * 0.132, TRAY_Y + 0.045, TRAY_Z - 0.005), STEEL, r=0.006, seg=2, kind='metal')
F.cyl('levre', 0.016, 0.28, (0, TRAY_Y + 0.018, TRAY_Z + 0.05), CHROME, R3=R(0, 0, PI2), seg=12, kind='metal')
F.box('visiere', (0.29, 0.016, 0.12), (0, TRAY_Y + 0.1, TRAY_Z - 0.01), CHROME, r=0.007, seg=3, kind='metal')
F.cyl('piece', 0.022, 0.006, (-0.08, TRAY_Y + 0.011, TRAY_Z - 0.02), GOLD, seg=18, bevel=0.0015)
# le pare-chocs d'inox en bas de façade, éraflé de coups de pied ; la serrure ronde et les ouïes sur le flanc visible (+x)
F.box('parechoc', (W - 0.04, 0.09, 0.016), (0, 0.11, FZ + 0.004), STEEL, r=0.008, seg=3, kind='metal')
for k, dx in enumerate((-0.17, -0.05, 0.13)):
    F.box('eraflure', (0.05, 0.005, 0.004), (dx, 0.1 + k * 0.012, FZ + 0.013), STEEL_D, r=0.002, seg=1, R3=R(0, 0, 0.2 * (k - 1)))
F.cyl('serrure', 0.026, 0.016, (W / 2 + 0.004, 1.3, 0.1), CHROME, R3=R(0, 0, PI2), seg=18, bevel=0.005, kind='metal')
F.box('cle', (0.006, 0.026, 0.006), (W / 2 + 0.014, 1.3, 0.1), INK, r=0.002, seg=1)
for k in range(5):
    F.box('ouie', (0.012, 0.014, 0.26), (W / 2 + 0.001, 0.3 + k * 0.04, -0.02), BODY_D, r=0.006, seg=2)
# un autocollant de la marque sur le flanc, à demi décollé, et un ticket froissé au pied
F.box('autocollant', (0.006, 0.1, 0.1), (W / 2 + 0.003, 1.62, -0.06), BUTTER, r=0.02, seg=3, R3=R(0.1, 0, 0))
F.ell('ticket', (0.035, 0.022, 0.03), (0.22, 0.02, FZ + 0.14), PAPER, seg=10, kind='fabric')
F.ell('ticket2', (0.025, 0.016, 0.02), (0.27, 0.015, FZ + 0.1), BUTTER, seg=10, kind='fabric')

n = export(os.path.join(OUT, 'changer.glb'), bake=BAKE, bake_ao=0.35, normal=0.3, pattern=0.3)
print('changer', n)

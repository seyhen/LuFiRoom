"""Le comptoir du dépôt-pressing, au coin de devant (Counter.tsx) : le meuble peint menthe à panneaux en relief et poignées de laiton, le
plateau de bois épais à chant arrondi, la plinthe sombre, le casier à tickets sur le côté ; dessus, la sonnette chromée, la pique à
tickets, le carnet de dépôt ouvert et son stylo, le pot à crayons, la boîte à monnaie ; derrière, le tabouret haut. Repère du composant :
le pied du comptoir, la façade vers +x. Restent dans le TSX : la plaque « PRESSING » et le magazine peints, la lampe (interactive)."""
from _kit import *

TOP = 0.95
MINT_D, MINT_L = 0x7cc4aa, 0xa6e2cc
reset()
F = Frame()
# le meuble : la caisse, deux panneaux en relief et leur moulure, les poignées de laiton, la plinthe
F.box('caisse', (0.55, TOP - 0.06, 1.2), (0, (TOP - 0.06) / 2 + 0.02, 0), MINT_P, r=0.045, seg=5, kind='wood_v')
for dz in (-0.3, 0.3):
    F.box('panneau', (0.024, 0.46, 0.48), (0.282, 0.4, dz), MINT_L, r=0.02, kind='wood_v')
    F.box('moulure', (0.012, 0.4, 0.42), (0.297, 0.4, dz), MINT_P, r=0.012, seg=3, kind='wood_v')
    F.ell('poignee', (0.014, 0.014, 0.05), (0.31, 0.6, dz + (0.17 if dz < 0 else -0.17)), BRASS, seg=12)
F.box('plinthe', (0.57, 0.07, 1.22), (0.0, 0.035, 0), WOOD_D, r=0.022, kind='wood')
# le plateau : épais, son chant roulé, une auréole de tasse, une entaille de cutter
F.box('plateau', (0.64, 0.05, 1.3), (0.02, TOP - 0.025, 0), WOOD, r=0.022, seg=5, kind='wood')
F.torus('aureole', 0.04, 0.004, (0.14, TOP + 0.001, -0.15), 0x9a6a40, seg=22, minor=5)
F.box('entaille', (0.08, 0.003, 0.005), (-0.05, TOP + 0.0005, 0.25), 0x8a5a36, r=0.0015, seg=1, R3=R(0, 0.6, 0))
# le casier à tickets accroché au flanc visible (+z) : une boîte de bois, ses trois tickets roses qui dépassent
K = Frame((0.0, 0.62, 0.6), 0.0, F)
K.box('casier', (0.3, 0.16, 0.05), (0, 0, 0.025), WOOD, r=0.014, kind='wood')
for k, c in enumerate((PINK_C, BUTTER, PINK_C)):
    K.box('ticket', (0.06, 0.07, 0.006), (-0.08 + k * 0.08, 0.08 + (k % 2) * 0.01, 0.03), c, r=0.003, seg=1)
# la sonnette : socle de bois tourné, dôme chromé, tige, bouton
S = Frame((0.12, TOP, 0.42), 0.0, F)
S.cyl('socle', 0.06, 0.022, (0, 0.011, 0), WOOD_D, seg=22, bevel=0.006, r_top=0.055, kind='wood')
S.lathe('dome', [(0.0001, 0.02), (0.048, 0.02), (0.046, 0.04), (0.03, 0.058), (0.0001, 0.064)], (0, 0, 0), CHROME, seg=24)
S.cyl('tige', 0.006, 0.02, (0, 0.072, 0), CHROME, seg=10)
S.ell('bouton', (0.013, 0.009, 0.013), (0, 0.084, 0), RUBBER, seg=12)
# la pique à tickets : socle, pointe émoussée, tickets enfilés de travers
P = Frame((-0.12, TOP, 0.45), 0.0, F)
P.cyl('socle', 0.04, 0.016, (0, 0.008, 0), STEEL_D, seg=18, bevel=0.005, r_top=0.035, kind='metal')
P.cyl('pique', 0.004, 0.16, (0, 0.09, 0), CHROME, seg=8)
P.ell('bout', (0.007, 0.007, 0.007), (0, 0.17, 0), CHROME, seg=8)
for i, ty in enumerate((0.03, 0.05, 0.07)):
    P.box('ticket', (0.07, 0.004, 0.1), (0, ty, 0), (PAPER, PINK_C, BUTTER)[i], r=0.0018, seg=1, R3=R(0.05 * i, i * 0.5, 0))
# le carnet de dépôt ouvert : la couverture bleue, deux cahiers de pages bombées, des lignes d'écriture, le stylo corail
C = Frame((0.06, TOP, 0.0), 0.15, F)
C.box('couverture', (0.25, 0.012, 0.35), (0, 0.006, 0), CAP_BLUE, r=0.005, seg=2, kind='leather')
for s in (-1, 1):
    C.box('pages', (0.225, 0.016, 0.16), (0, 0.02, s * 0.083), PAPER, r=0.006, seg=2)
C.cyl('reliure', 0.012, 0.23, (0, 0.016, 0), PAPER, R3=R(0, 0, PI2), seg=12)
for k in range(4):
    C.box('ligne', (0.14, 0.002, 0.005), (0.0, 0.029, 0.04 + k * 0.03), INK, r=0.001, seg=1)
Pn = Frame((0.03, 0.035, -0.08), 0.6, C)
Pn.cyl('stylo', 0.008, 0.15, (0, 0, 0), CORAL, R3=R(0, 0, PI2), seg=10)
Pn.cyl('pointe', 0.008, 0.02, (0.085, 0, 0), CHROME, R3=R(0, 0, -PI2), seg=10, r_top=0.002)
Pn.box('agrafe', (0.05, 0.004, 0.006), (-0.04, 0.008, 0), CHROME, r=0.002, seg=1)
# le pot à crayons (un gobelet de faïence menthe) et la boîte à monnaie de fer-blanc
G = Frame((-0.18, TOP, 0.15), 0.0, F)
tub(G, 'pot', (0, 0, 0), 0.04, 0.045, 0.11, 0.006, WHITE, inner=0xd8d2c4)
for k, (c, a) in enumerate(((CORAL, 0.15), (SKY, -0.2), (BUTTER, 0.05))):
    G.put(cyl('crayon', 0.006, 0.16, (0, 0, 0), c, seg=6), (0.012 * (k - 1), 0.11, 0.01 * (k - 1)), R(a, 0, a * 0.7))
M = Frame((-0.18, TOP, -0.02), 0.3, F)
M.box('caisse_monnaie', (0.16, 0.07, 0.11), (0, 0.035, 0), CAP_BLUE, r=0.016, kind='metal')
M.box('couvercle', (0.165, 0.012, 0.115), (0, 0.072, 0), SILVER, r=0.006, seg=2, kind='metal')
M.box('fente', (0.05, 0.004, 0.008), (0, 0.079, 0), INK, r=0.002, seg=1)
# le tabouret haut, derrière : l'assise moulée moutarde en cuvette, le fût chromé, trois pieds évasés, le repose-pied, les patins
T = Frame((-0.66, 0, 0.15), 0.0, F)
T.lathe('assise', [(0.0001, 0.0), (0.13, 0.0), (0.168, 0.012), (0.18, 0.032), (0.174, 0.054), (0.15, 0.062), (0.08, 0.048), (0.0001, 0.045)], (0, 0.625, 0), BENCH_Y, seg=32)
T.cyl('fut', 0.03, 0.55, (0, 0.35, 0), CHROME, seg=14, r_top=0.026, kind='metal')
T.cyl('collier', 0.052, 0.032, (0, 0.62, 0), STEEL_D, seg=16, bevel=0.008, kind='metal')
for i in range(3):
    a = i / 3 * math.tau + 0.6
    c, s_ = math.cos(a), math.sin(a)
    T.tube('pied', (c * 0.02, 0.5, s_ * 0.02), (c * 0.24, 0.025, s_ * 0.24), 0.017, CHROME, r1=0.015)
    T.ell('patin', (0.032, 0.017, 0.032), (c * 0.24, 0.015, s_ * 0.24), RUBBER, seg=12)
T.torus('repose', 0.13, 0.012, (0, 0.25, 0), CHROME, seg=32, minor=8)
n = export(os.path.join(OUT, 'counter.glb'), bake=BAKE, bake_ao=0.35, normal=0.35, pattern=0.3)
print('counter', n)

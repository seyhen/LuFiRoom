"""Le coin du pressing, à droite (Details.tsx, PressingRail ; Props.tsx, Cart), dans le repère de la pièce : le portant chromé sur roulettes et
les six pièces qui attendent leur client (chemises, robes, un manteau, chacune son ticket), la paire de souliers sur la traverse du bas ;
le chariot à linge (l'ancien modèle) et la chemise et la robe sur sa barre."""
from _kit import *

reset()
# --- le portant : deux pieds en T sur roulettes, deux montants, la barre du haut, la traverse du bas
P = Frame((2.6, 0, -0.55))
for s in (-1, 1):
    z = s * 0.62
    P.box('pied', (0.5, 0.035, 0.05), (0, 0.07, z), CHROME, r=0.016, kind='metal')
    P.cyl('montant', 0.017, 1.45, (0, 0.8, z), CHROME, seg=14, kind='metal')
    P.cyl('bague', 0.026, 0.04, (0, 0.11, z), STEEL_D, seg=14, bevel=0.008, kind='metal')
    P.ell('bout', (0.024, 0.02, 0.024), (0, 1.53, z), CHROME, seg=12)
    for sx in (-1, 1):
        P.cyl('roue', 0.038, 0.028, (sx * 0.22, 0.04, z), RUBBER, R3=R(PI2, 0, 0), seg=16, bevel=0.007)
        P.box('chape', (0.035, 0.045, 0.05), (sx * 0.22, 0.072, z), CHROME, r=0.012, seg=3, kind='metal')
P.cyl('barre', 0.019, 1.3, (0, 1.5, 0), CHROME, R3=R(PI2, 0, 0), seg=14, kind='metal')
P.cyl('traverse', 0.014, 1.3, (0, 0.3, 0), CHROME, R3=R(PI2, 0, 0), seg=12, kind='metal')
# les six pièces, devant vers +x (la caméra), chacune son ticket de papier épinglé
KINDS = ['shirt', 'dress', 'coat', 'shirt', 'dress', 'shirt']
TINTS = [SKY, CORAL, MINT_C, WHITE, BUTTER, YELLOW]
TRIMS = [WHITE, WHITE, 0x7cc4aa, SKY, CORAL, WHITE]
for i, (k, c) in enumerate(zip(KINDS, TINTS)):
    z = 0.52 - i * 0.208
    s = 0.72 if k == 'coat' else 0.78
    G = garment(P, 'habit%d' % i, (0, 1.5, z), c, kind=k, ry=PI2 + (0.1 if i % 2 else -0.08), s=s, hang=WHITE, trim=TRIMS[i])
    G.box('ticket', (0.05, 0.07, 0.006), (0.07 * s, -0.12 * s, 0.05 * s), PAPER if i % 2 else PINK_C, r=0.003, R3=R(0, 0, 0.1), seg=1)
# la paire de souliers vernis sur la traverse : la semelle, l'empeigne bombée, le talon, le lacet
for z in (0.12, 0.24):
    S = Frame((0.02, 0.32, z - 0.18), 0.0, P)
    S.box('semelle', (0.22, 0.016, 0.085), (0.01, 0.008, 0), RUBBER, r=0.007, seg=2)
    S.ell('empeigne', (0.1, 0.035, 0.045), (0.02, 0.03, 0), WOOD_D, seg=16, kind='leather')
    S.ell('talon', (0.045, 0.045, 0.042), (-0.07, 0.04, 0), WOOD_D, seg=14, kind='leather')
    S.box('talonnette', (0.05, 0.03, 0.07), (-0.08, 0.0, 0), RUBBER, r=0.01, seg=2)
    S.box('lacet', (0.05, 0.008, 0.05), (0.04, 0.062, 0), PAPER, r=0.003, seg=1)

# --- le chariot à linge (ancien modèle) et sur sa barre de penderie, devant vers +x, une chemise ciel et une robe corail
include('_cart.py', (1.75, 0, -0.95), 0.25)
C = Frame((1.75, 0, -0.95), 0.25)
garment(C, 'chemise', (0, 1.56, 0.12), SKY, kind='shirt', ry=PI2, s=0.72, hang=WOOD, trim=WHITE)
garment(C, 'robe', (-0.02, 1.56, -0.16), CORAL, kind='dress', ry=PI2, s=0.7, hang=WOOD, trim=BUTTER)

n = export(os.path.join(OUT, 'rail.glb'), bake=BAKE, bake_ao=0.35, normal=0.35, pattern=0.3)
print('rail', n)

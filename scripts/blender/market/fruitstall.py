"""L'étal de fruits du marchand (le corps fixe) : comptoir de bois sur quatre pieds et étagère basse (un panier de mandarines de réserve dessous),
deux cagettes à claire-voie pleines de mandarines (feuille), de pommes (fossette, queue) et de poires (ventre, col), le cadre du soroban appuyé dans sa
lisse (les boules restent en TSX, instanciées), le carnet de comptes ouvert et son pinceau, une pile de sacs kraft, une coupelle de monnaie.
Repère du groupe du TSX (STALL : [1,1 ; 0 ; 2,0], rotation y 0,25), pied au sol. Le plateau est à 0,66."""
import math, random
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD, WOOD_D, WOOD_P, BRASS, KRAFT, CREAM, MAND, APPLE, PEAR, PEAR_L, LEAF, STEM, IRON = 0x8a5636, 0x4e3128, 0xd8a878, 0xf2b93a, 0xc9a878, 0xf0e6d0, 0xf2902f, 0xd6334f, 0xa7c850, 0xb2cf5a, 0x4f9a46, 0x6a4024, 0x2c2838
TOP = 0.66
random.seed(4)
reset()
# le comptoir
rbox('plateau', (1.035, 0.05, 0.5), (-0.0425, TOP - 0.025, 0), WOOD, r=0.02, kind='wood')
rbox('ceinture', (0.98, 0.08, 0.02), (-0.0425, TOP - 0.09, 0.235), WOOD_D, r=0.008, kind='wood')
for x, z in ((-0.485, -0.2), (0.395, -0.2), (-0.485, 0.2), (0.395, 0.2)):
    rbox('pied', (0.05, TOP - 0.05, 0.05), (x, (TOP - 0.05) / 2, z), WOOD_D, r=0.015, kind='wood_v')
rbox('etagere', (0.935, 0.03, 0.42), (-0.0425, 0.2, 0), WOOD_D, r=0.012, kind='wood')
# sous l'étagère, un panier rond de mandarines de réserve
vessel('panier', 0.12, 0.15, 0.12, 0.01, (0.15, 0.215, 0.0), WOOD_P, seg=24, kind='fabric')
for i in range(6):
    a = i / 6 * math.tau
    ell('mandarine', (0.038, 0.03, 0.038), (0.15 + math.cos(a) * 0.075, 0.33, math.sin(a) * 0.075), MAND, seg=12)
ell('mandarine', (0.038, 0.03, 0.038), (0.15, 0.345, 0), MAND, seg=12)


def fruit(kind, x, y, z, s=1.0):
    if kind == 'mandarin':
        ell('mandarine', (0.038 * s, 0.03 * s, 0.038 * s), (x, y, z), MAND, seg=14)
        ell('mandarine-queue', (0.006, 0.005, 0.006), (x, y + 0.03 * s, z), STEM, seg=6)
        place(ell('feuille', (0.02, 0.004, 0.01), (0, 0, 0), LEAF, seg=8), (x + 0.012, y + 0.031 * s, z + 0.004), eul(0, random.uniform(0, 3), 0.25))
    elif kind == 'apple':
        lathe('pomme', [(0.0001, -0.03), (0.02, -0.032), (0.036, -0.018), (0.038, 0.004), (0.03, 0.024), (0.012, 0.03), (0.0001, 0.022)], (x, y, z), APPLE, seg=16)
        link('pomme-queue', (x, y + 0.02, z), (x + 0.006, y + 0.045, z), 0.0035, STEM, seg=5)
    else:
        ell('poire', (0.034, 0.03, 0.034), (x, y - 0.004, z), PEAR, seg=14)
        ell('poire-col', (0.021, 0.028, 0.021), (x + 0.004, y + 0.026, z), PEAR_L, seg=12)
        link('poire-queue', (x + 0.004, y + 0.05, z), (x + 0.01, y + 0.07, z), 0.0035, STEM, seg=5)


KINDS = ['mandarin', 'apple', 'mandarin', 'pear']
for ci, x0 in enumerate((0.12, 0.35)):
    # la cagette à claire-voie : fond, quatre coins, deux lattes par côté
    rbox('cagette-fond', (0.21, 0.012, 0.29), (x0, TOP + 0.008, 0), WOOD_P, r=0.004, seg=2, kind='wood')
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('cagette-coin', (0.02, 0.1, 0.02), (x0 + sx * 0.1, TOP + 0.05, sz * 0.14), WOOD, r=0.005, seg=2, kind='wood_v')
    for y in (0.03, 0.08):
        for sz in (-1, 1):
            rbox('cagette-latte', (0.22, 0.032, 0.01), (x0, TOP + y, sz * 0.145), WOOD_P, r=0.004, seg=2, kind='wood')
        for sx in (-1, 1):
            rbox('cagette-latte-c', (0.01, 0.032, 0.28), (x0 + sx * 0.105, TOP + y, 0), WOOD_P, r=0.004, seg=2, kind='wood')
    for i in range(8):
        k = KINDS[(i + ci * 2) % 4]
        fruit(k, x0 + ((i % 2) - 0.5) * 0.09, TOP + 0.1 + (i % 3) * 0.004, -0.105 + (i >> 1) * 0.07)
    # une seconde couche, au milieu
    for i in range(3):
        fruit(KINDS[(i + ci) % 4], x0 + (i - 1) * 0.04, TOP + 0.155, -0.03 + i * 0.03, 0.95)
# le soroban : cadre, fond, barre de compte à trois points, tiges (les boules sont en TSX)
rbox('lisse', (0.55, 0.04, 0.04), (-0.27, TOP + 0.02, 0.025), WOOD_D, r=0.012, kind='wood')
m = mark()
for s in (-1, 1):
    rbox('soroban-montant', (0.04, 0.34, 0.05), (s * 0.25, 0, 0), WOOD_D, r=0.014, kind='wood')
    rbox('soroban-traverse', (0.54, 0.04, 0.05), (0, s * 0.15, 0), WOOD_D, r=0.014, kind='wood')
rbox('soroban-fond', (0.47, 0.27, 0.012), (0, 0, -0.016), WOOD_D, r=0.004, seg=2, kind='wood')
rbox('soroban-barre', (0.47, 0.022, 0.032), (0, 0.04, 0), WOOD_P, r=0.006, kind='wood')
for r in (0, 3, 6):
    ell('point', (0.0065, 0.0065, 0.0065), ((r - 3) * 0.06, 0.04, 0.0165), BRASS, seg=8)
for r in range(7):
    cyl('tige', 0.0035, 0.27, ((r - 3) * 0.06, 0, 0), BRASS, seg=6)
group(m, (-0.27, TOP + 0.175, -0.05), Rx(-0.2))
# le carnet de comptes ouvert, ses lignes, le pinceau
m = mark()
rbox('carnet-couv', (0.22, 0.016, 0.15), (0, 0.008, 0), 0x27358c, r=0.006, kind='fabric')
for s in (-1, 1):
    rbox('carnet-page', (0.095, 0.01, 0.13), (s * 0.051, 0.019, 0), CREAM, r=0.003, seg=2)
for z in (-0.04, -0.015, 0.01, 0.035):
    rbox('ligne', (0.07, 0.002, 0.004), (0.051, 0.0245, z), WOOD_D, r=0.001, seg=1)
    rbox('ligne', (0.05, 0.002, 0.004), (-0.06, 0.0245, z), WOOD_D, r=0.001, seg=1)
link('pinceau', (-0.08, 0.03, 0.05), (0.08, 0.03, -0.02), 0.005, WOOD_D, seg=6)
link('pinceau-poils', (0.08, 0.03, -0.02), (0.11, 0.03, -0.034), 0.006, IRON, r1=0.002, seg=6)
group(m, (-0.27, TOP, 0.155), Ry(0.15))
# la pile de sacs kraft et la coupelle de monnaie
for i in range(4):
    rbox('sac', (0.14, 0.006, 0.2), (-0.46, TOP + 0.004 + i * 0.007, -0.1 + i * 0.004), KRAFT, r=0.002, seg=1, rot=(0, 0.1 * (i % 2), 0), kind='fabric')
vessel('coupelle', 0.035, 0.05, 0.02, 0.004, (-0.46, TOP, 0.13), 0x2f9a98, seg=20)
for i in range(3):
    cyl('piece', 0.012, 0.003, (-0.46 + (i - 1) * 0.015, TOP + 0.008 + i * 0.002, 0.13), BRASS, seg=10)
print('fruitstall', export(os.path.join(OUT, 'fruitstall.glb'), bake=BAKE), 'faces')

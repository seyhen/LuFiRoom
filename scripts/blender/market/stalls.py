"""Le dehors proche, en repère du monde : les cinq étals de street food des trottoirs (comptoir à planches, montants, auvent rayé rouge et crème à
bord roulé, noren, caisson de l'enseigne, culots des lanternes, et ce qu'on y cuit : plaque à takoyaki et ses boulettes, gril à yakitori et ses
brochettes, moule et pile de taiyaki, marmite d'oden et ses compartiments, un tabouret rouge devant) et le scooter menthe garé sur sa béquille.
Les enseignes peintes en kana et le papier des lanternes restent en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '384'))
WOOD, WOOD_P, STEEL, IRON, RED, INDIGO, CREAM, COAL, TAKO, BATTER, TAI, MEAT, BROTH, WHITE, MINT, STOOL = 0x5a3a2a, 0xc89a68, 0xb8bec8, 0x26242e, 0xd6334f, 0x27358c, 0xf2e8d2, 0x3a1a10, 0xb4722e, 0xe8c878, 0xd8923a, 0x9a5a30, 0xc98a3c, 0xf6f0e4, 0x8ad8c0, 0xe04a5a
WALK = -0.3
STALLS = [((-3.15, WALK, 5.5), math.pi / 2, 'takoyaki'), ((-3.15, WALK, 7.2), math.pi / 2, 'oden'), ((-3.15, WALK, 8.9), math.pi / 2, 'taiyaki'), ((6.3, WALK, -4.3), 0, 'yakitori'), ((8.1, WALK, -4.3), 0, 'takoyaki')]
reset()


def goods(kind):
    if kind == 'takoyaki':
        rbox('plaque', (0.8, 0.06, 0.4), (-0.2, 0.86, 0), IRON, r=0.02, kind='metal')
        for i in range(5):
            for j in range(2):
                ell('boulette', (0.05, 0.045, 0.05), (-0.5 + i * 0.15, 0.91, -0.08 + j * 0.16), TAKO if (i + j) % 2 else BATTER, seg=10)
                ell('sauce', (0.03, 0.01, 0.03), (-0.5 + i * 0.15, 0.95, -0.08 + j * 0.16), 0x5a2a1a, seg=8)
        vessel('bac-pate', 0.09, 0.11, 0.08, 0.008, (0.45, 0.83, 0.05), STEEL, seg=18, kind='metal')
        cyl('pate', 0.1, 0.01, (0.45, 0.895, 0.05), BATTER, seg=16)
        link('pique', (-0.15, 0.94, 0.2), (0.15, 0.94, 0.22), 0.006, WOOD_P, seg=5)
    elif kind == 'yakitori':
        rbox('gril', (1.0, 0.16, 0.28), (0, 0.9, 0.05), IRON, r=0.03, kind='metal')
        rbox('braises', (0.9, 0.012, 0.2), (0, 0.985, 0.05), COAL, r=0.004, seg=1)
        for i in range(9):
            x = -0.4 + i * 0.1
            link('brochette', (x, 1.0, -0.14), (x, 1.0, 0.24), 0.006, WOOD_P, seg=5)
            for z in (-0.1, -0.03, 0.04, 0.11):
                ell('viande', (0.028, 0.026, 0.028), (x, 1.012, z + 0.05), MEAT, seg=8)
    elif kind == 'taiyaki':
        rbox('moule', (0.7, 0.06, 0.36), (-0.25, 0.86, 0), IRON, r=0.02, kind='metal')
        for i in range(3):
            ell('taiyaki', (0.085, 0.03, 0.04), (-0.45 + i * 0.2, 0.92, 0), TAI, seg=12)
            ell('taiyaki-queue', (0.03, 0.022, 0.04), (-0.35 + i * 0.2, 0.92, 0), TAI, seg=8)
        rbox('boite', (0.28, 0.1, 0.22), (0.4, 0.88, 0.05), CREAM, r=0.02)
        for i in range(2):
            ell('taiyaki', (0.07, 0.025, 0.035), (0.4, 0.95 + i * 0.05, 0.05), TAI, seg=10)
    else:
        rbox('marmite', (0.9, 0.2, 0.5), (0, 0.9, 0), STEEL, r=0.03, kind='metal')
        rbox('bouillon', (0.82, 0.01, 0.42), (0, 1.0, 0), BROTH, r=0.004, seg=1)
        for x in (-0.14, 0.14):
            rbox('cloison', (0.012, 0.04, 0.42), (x, 0.99, 0), STEEL, r=0.004, seg=1)
        for k, x in enumerate((-0.28, 0, 0.28)):
            for j, z in enumerate((-0.1, 0.1)):
                ell('oden', (0.05, 0.035, 0.05), (x, 1.015, z), WHITE if (k + j) % 2 else TAI, seg=10)
        link('louche', (0.25, 0.98, 0), (0.42, 1.2, 0), 0.012, WOOD_P, seg=6)


for pos, ry, kind in STALLS:
    m = mark()
    rbox('comptoir', (1.5, 0.78, 0.8), (0, 0.39, 0), WOOD, r=0.04, kind='wood_v')
    for k in range(5):
        rbox('planche', (0.012, 0.7, 0.02), (-0.6 + k * 0.3, 0.4, 0.405), 0x4a2e22, r=0.004, seg=1)
    rbox('plateau', (1.58, 0.05, 0.88), (0, 0.8, 0), WOOD_P, r=0.02, kind='wood')
    for x in (-0.7, 0.7):
        for z in (-0.38, 0.38):
            cyl('montant', 0.025, 1.9, (x, 0.95, z), WOOD, seg=8, kind='wood_v')
    m2 = mark()
    for k in range(10):
        rbox('auvent', (0.17, 0.05, 1.0), (-0.765 + k * 0.17, 0, 0), RED if k % 2 == 0 else CREAM, r=0.02, kind='fabric')
    link('auvent-bord', (-0.85, -0.02, 0.5), (0.85, -0.02, 0.5), 0.03, RED, seg=10)
    group(m2, (0, 1.95, 0.02), Rx(0.12))
    for k, x in enumerate((-0.6, -0.2, 0.2, 0.6)):
        rbox('noren', (0.3, 0.32, 0.012), (x, 1.7, 0.5), RED if k % 2 else INDIGO, r=0.005, kind='fabric')
    rbox('enseigne-caisson', (0.96, 0.3, 0.03), (0, 1.37, 0.44), IRON, r=0.01)
    for x in (-0.7, 0.7):
        cyl('lanterne-corde', 0.004, 0.1, (x, 1.88, 0.42), IRON, seg=5)
        for y in (1.9, 1.66):
            cyl('lanterne-culot', 0.045, 0.016, (x, y, 0.42), IRON, seg=10)
    goods(kind)
    # un tabouret rouge devant
    cyl('tabouret', 0.15, 0.04, (0.45, 0.48, 0.7), STOOL, seg=16, bevel=0.012)
    for k in range(3):
        a = k / 3 * math.tau
        link('tabouret-pied', (0.45 + math.cos(a) * 0.1, 0.46, 0.7 + math.sin(a) * 0.1), (0.45 + math.cos(a) * 0.14, 0.0, 0.7 + math.sin(a) * 0.14), 0.015, STEEL, seg=6)
    group(m, pos, Ry(ry))
# le scooter menthe
m = mark()
for x in (-0.42, 0.42):
    m2 = mark()
    torus('pneu', 0.16, 0.07, (0, 0, 0), IRON, seg=24, minor=10)
    cyl('jante', 0.1, 0.15, (0, 0, 0), STEEL, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.02, kind='metal')
    group(m2, (x, 0.22, 0), Rx(0))
ell('coque', (0.38, 0.2, 0.2), (-0.22, 0.47, 0), MINT, seg=22)
place(ell('tablier', (0.1, 0.36, 0.18), (0, 0, 0), MINT, seg=18), (0.36, 0.58, 0), eul(0, 0, -0.25))
rbox('plancher', (0.5, 0.06, 0.26), (0.06, 0.3, 0), IRON, r=0.03)
m2 = mark()
torus('garde-boue', 0.2, 0.05, (0, 0, 0), MINT, seg=20, minor=8)
group(m2, (0.42, 0.24, 0), Rx(0), scale=(1, 1, 0.8))
rbox('selle', (0.4, 0.08, 0.2), (-0.24, 0.69, 0), IRON, r=0.04, kind='leather')
rbox('coffre', (0.24, 0.18, 0.26), (-0.56, 0.78, 0), MINT, r=0.06)
rbox('porte-bagage', (0.2, 0.02, 0.22), (-0.56, 0.68, 0), STEEL, r=0.01)
place(cyl('colonne', 0.025, 0.3, (0, 0, 0), STEEL, seg=8), (0.46, 0.84, 0), eul(0, 0, -0.25))
link('guidon', (0.5, 0.98, -0.25), (0.5, 0.98, 0.25), 0.02, STEEL, seg=8)
for s in (-1, 1):
    link('poignee', (0.5, 0.98, s * 0.21), (0.5, 0.98, s * 0.31), 0.03, IRON, seg=8)
    link('retro-tige', (0.48, 1.0, s * 0.17), (0.48, 1.14, s * 0.19), 0.008, STEEL, seg=5)
    ell('retro', (0.02, 0.04, 0.04), (0.48, 1.15, s * 0.19), STEEL, seg=10)
ell('phare', (0.04, 0.06, 0.06), (0.55, 0.9, 0), 0xfff4d0, seg=12)
link('bequille', (-0.05, 0.25, 0.04), (-0.05, 0.0, 0.14), 0.012, STEEL, seg=5)
group(m, (4.6, WALK, -3.7), Ry(0.2))
print('stalls', export(os.path.join(OUT, 'stalls.glb'), bake=BAKE), 'faces')

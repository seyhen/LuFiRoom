"""La maçonnerie de la terrasse (coordonnées de la pièce) : couronnement des parapets en pierres taillées une à une, cordon, solin, trois piliers
de brique à assises, chaîne d'angle et corniche de la cage d'escalier, modillons sous la corniche de l'immeuble."""
from _toy import *
reset()
rng = random.Random(7)
SH = dict(x0=-3.34, x1=-1.5, z0=-3.34, z1=-1.65, h=2.5)


def run(a, b, n, f):
    L = (b - a) / n
    return [f(a + L * (i + 0.5), L - 0.014, i) for i in range(n)]


tone = lambda i: mix((STONE, STONE_L, STONE_D)[(i * 5) % 3], STONE, 0.45)
# le couronnement : des pierres de 60 cm, un joint creux entre elles, une assise plus étroite dessous
st = run(-1.46, 3.26, 8, lambda c, L, i: ((L, 0.1, 0.44), (c, 0.985 + rng.uniform(-0.004, 0.004), -3.19), tone(i)))
st += run(-1.6, 3.26, 8, lambda c, L, i: ((0.44, 0.1, L), (-3.19, 0.985 + rng.uniform(-0.004, 0.004), c), tone(i + 1)))
boxes('couronnement', st, r=0.028, seg=2)
boxes('assise', [((4.7, 0.05, 0.36), (0.9, 0.925, -3.19), STONE_D), ((0.36, 0.05, 4.84), (-3.19, 0.925, 0.83), STONE_D),
                 # le cordon à mi-hauteur et le solin de zinc au pied
                 ((4.62, 0.06, 0.05), (0.84, 0.64, -3.02), STONE), ((0.05, 0.06, 4.8), (-3.02, 0.64, 0.78), STONE),
                 ((4.62, 0.1, 0.05), (0.84, 0.05, -3.012), 0x5c5660), ((0.05, 0.1, 4.8), (-3.012, 0.05, 0.78), 0x5c5660)], r=0.014)
# quelques briques qui ressortent du parapet, de vraies assises en relief
br = []
for k in range(34):
    j = rng.choice((1, 2, 3, 6))
    y = (j + 0.5) / 8 * 0.93 + 0.005
    if k % 2:
        i = rng.randrange(0, 15)
        br.append(((0.2, 0.09, 0.03), (-1.35 + (i + (j % 2) * 0.5) * 0.246 * 1.2, y, -3.028), mix(BRICK, (BRICK_L, BRICK_D)[k % 4 // 2], 0.8)))
    else:
        i = rng.randrange(0, 15)
        br.append(((0.03, 0.09, 0.2), (-3.028, y, -1.4 + (i + (j % 2) * 0.5) * 0.246 * 1.2), mix(BRICK, (BRICK_L, BRICK_D)[k % 4 // 2], 0.8)))
boxes('briques', br, r=0.012)


def pier(x, z, ball_top):
    its = [((0.34, 0.12, 0.34), (x, 0.06, z), STONE_D), ((0.3, 0.05, 0.3), (x, 0.14, z), STONE)]
    for j in range(7):
        y = 0.215 + j * 0.112
        c = lambda k: mix(BRICK, (BRICK_L, BRICK_D, BRICK)[(j * 2 + k) % 3], 0.75)
        if j % 2:
            its += [((0.255, 0.1, 0.122), (x, y, z - 0.067), c(0)), ((0.255, 0.1, 0.122), (x, y, z + 0.067), c(1))]
        else:
            its += [((0.122, 0.1, 0.255), (x - 0.067, y, z), c(0)), ((0.122, 0.1, 0.255), (x + 0.067, y, z), c(1))]
    boxes('assises', its, r=0.018, seg=1)
    boxes('joint', [((0.23, 0.8, 0.23), (x, 0.55, z), 0xcdb8a2)], r=0.01)
    boxes('chapeau', [((0.32, 0.05, 0.32), (x, 0.99, z), STONE_D), ((0.38, 0.08, 0.38), (x, 1.05, z), STONE_L), ((0.27, 0.05, 0.27), (x, 1.11, z), STONE)], r=0.022, seg=2)
    if ball_top:
        lathe('boule', [(0.001, 1.13), (0.07, 1.13), (0.05, 1.16), (0.045, 1.175), (0.085, 1.21), (0.1, 1.26), (0.085, 1.31), (0.045, 1.35), (0.001, 1.36)], (x, 0, z), STONE_L, seg=16)


pier(3.0, -2.9, False)
pier(-2.9, 1.72, True)
pier(-2.9, 3.0, False)

# la cage d'escalier : chaîne d'angle de pierre, soubassement, corniche à denticules, rebord du toit
q = []
for j in range(8):
    y, long = 0.2 + j * 0.29, j % 2 == 0
    a, b = (0.3, 0.17) if long else (0.17, 0.3)
    q.append(((a, 0.25, 0.05), (SH['x1'] - a / 2 + 0.022, y, SH['z1'] + 0.0), tone(j)))
    q.append(((0.05, 0.25, b), (SH['x1'] + 0.0, y, SH['z1'] - b / 2 + 0.022), tone(j)))
boxes('chaine', q, r=0.016)
cx, cz, w, d = -2.42, -2.495, 1.84, 1.69
den = [((0.07, 0.08, 0.07), (SH['x0'] + 0.1 + i * 0.149, 2.4, SH['z1'] + 0.035), STONE) for i in range(12)]
den += [((0.07, 0.08, 0.07), (SH['x1'] + 0.035, 2.4, SH['z0'] + 0.1 + i * 0.149), STONE) for i in range(11)]
boxes('denticules', den, r=0.014)
boxes('corniche', [((w + 0.1, 0.05, d + 0.1), (cx, 2.345, cz), STONE_D), ((w + 0.24, 0.1, d + 0.24), (cx, 2.5, cz), STONE_L),
                   ((w + 0.12, 0.06, 0.1), (cx, 2.575, SH['z1'] + 0.02), STONE), ((0.1, 0.06, d + 0.12), (SH['x1'] + 0.02, 2.575, cz), STONE)], r=0.03, seg=2)
boxes('toit', [((w - 0.05, 0.02, d - 0.05), (cx - 0.04, 2.552, cz - 0.04), 0x8d8288)], r=0.005)

# les modillons sous la corniche de l'immeuble (façades +z et +x)
m = []
for i in range(18):
    t = -3.2 + i * 0.3706
    m += [((0.13, 0.19, 0.1), (t, -0.36, 3.385), STONE), ((0.09, 0.07, 0.07), (t, -0.485, 3.375), STONE_D)]
    m += [((0.1, 0.19, 0.13), (3.385, -0.36, t), STONE), ((0.07, 0.07, 0.09), (3.375, -0.485, t), STONE_D)]
boxes('modillons', m, r=0.022, seg=1)
toy('masonry', ao=0.45, ao_dist=0.16, edge=0.35, vary=0.05)

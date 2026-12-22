"""Ce qui est accroché aux murs (dans le repère du monde) : les cadres de chêne des six gravures (le papier peint reste dans Fixtures.tsx),
le miroir soleil de rotin (anneaux, seize rayons tressés, ficelle et clou ; le verre reste dans Extras.tsx), le rail à crochets au-dessus
du robinet (brosse de dos, loofah, bouquet séché tête en bas) et les deux guirlandes de fanions de tissu sur leur cordelette."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
IN = -3.0
OAK, OAK_D, TRIM, BRASS, WICK, WICK_D = 0xdcb98c, 0x8f6644, 0xfbf4ea, 0xd9b25a, 0xe2c48e, 0xc9a66c
reset()
# les cadres des gravures : (centre, largeur, hauteur, mur)
PRINTS = [((-1.4, 2.75, -2.975), 0.32, 0.42, 'back'), ((-0.85, 2.95, -2.975), 0.24, 0.32, 'back'),
          ((-2.975, 2.7, 2.28), 0.34, 0.46, 'left'), ((-2.975, 2.5, 2.78), 0.24, 0.32, 'left'),
          ((-2.975, 2.95, -2.1), 0.38, 0.52, 'left'), ((-2.975, 3.0, -1.5), 0.22, 0.3, 'left')]
for (p, w, h, side) in PRINTS:
    ry = math.pi / 2 if side == 'left' else 0.0
    R = Matrix.Rotation(ry, 3, 'Y')
    def at(dx, dy, dz):
        v = R @ Vector((dx, dy, dz))
        return (p[0] + v.x, p[1] + v.y, p[2] + v.z)
    # quatre baguettes bombées et un filet crème dedans (le papier, à 3,35 cm devant le mur, reste dans le TSX)
    for (dx, dy, sx, sy) in ((0, (h + 0.035) / 2, w + 0.07, 0.035), (0, -(h + 0.035) / 2, w + 0.07, 0.035), ((w + 0.035) / 2, 0, 0.035, h), (-(w + 0.035) / 2, 0, 0.035, h)):
        place(rbox('baguette', (sx, sy, 0.044), (0, 0, 0), OAK, r=0.014, seg=3, kind='wood'), at(dx, dy, 0.002), R)
    for (dx, dy, sx, sy) in ((0, (h + 0.008) / 2, w + 0.016, 0.008), (0, -(h + 0.008) / 2, w + 0.016, 0.008), ((w + 0.008) / 2, 0, 0.008, h), (-(w + 0.008) / 2, 0, 0.008, h)):
        place(rbox('filet', (sx, sy, 0.05), (0, 0, 0), TRIM, r=0.003, seg=2), at(dx, dy, 0.006), R)
    place(rbox('fond', (w + 0.02, h + 0.02, 0.01), (0, 0, 0), 0xe8dccb, r=0.003, seg=2), at(0, 0, -0.012), R)
    ball('clou', 0.012, at(0, h / 2 + 0.11, -0.005), BRASS, seg=8)
    link('fil', at(-w * 0.35, h / 2 + 0.035, 0.0), at(0, h / 2 + 0.11, 0.0), 0.003, 0xf4ecdc, seg=4)
    link('fil', at(w * 0.35, h / 2 + 0.035, 0.0), at(0, h / 2 + 0.11, 0.0), 0.003, 0xf4ecdc, seg=4)

# le miroir soleil de rotin
MX, MY, MZ = 2.7, 2.7, -3.0
torus('jonc', 0.285, 0.028, (MX, MY, MZ + 0.02), WICK, rot=(math.pi / 2, 0, 0), seg=40, minor=8, kind='knit')
torus('anneau', 0.325, 0.015, (MX, MY, MZ + 0.026), OAK, rot=(math.pi / 2, 0, 0), seg=40, minor=6, kind='wood')
cyl('dos', 0.27, 0.012, (MX, MY, MZ + 0.008), WICK_D, rot=(math.pi / 2, 0, 0), seg=32)
for i in range(16):
    a = i / 16 * math.tau
    L = 0.1 if i % 2 else 0.15
    d = 0.35 + L / 2 - 0.03
    rbox('rayon', (0.036, L, 0.024), (MX - math.sin(a) * d, MY + math.cos(a) * d, MZ + 0.016), WICK if i % 2 else WICK_D, r=0.011, seg=3, rot=(0, 0, a), kind='knit')
    ball('perle', 0.02, (MX - math.sin(a) * (d + L / 2 + 0.01), MY + math.cos(a) * (d + L / 2 + 0.01), MZ + 0.016), 0xf2bcc6 if i % 2 else OAK, seg=10)
link('ficelle', (MX - 0.05, MY + 0.36, MZ + 0.012), (MX, MY + 0.58, MZ + 0.012), 0.003, 0xe9a9b4, seg=4)
link('ficelle', (MX + 0.05, MY + 0.36, MZ + 0.012), (MX, MY + 0.58, MZ + 0.012), 0.003, 0xe9a9b4, seg=4)
ball('clou', 0.014, (MX, MY + 0.58, MZ + 0.012), BRASS, seg=8)

# le rail à crochets au-dessus du robinet
HX, HY, HZ = -0.95, 2.1, -2.985
rbox('rail', (0.56, 0.05, 0.03), (HX, HY, HZ), OAK, r=0.012, seg=3, kind='wood')
for x in (-0.2, 0, 0.2):
    link('crochet', (HX + x, HY - 0.005, HZ), (HX + x, HY + 0.01, HZ + 0.05), 0.009, BRASS, seg=8)
    ball('bout', 0.016, (HX + x, HY + 0.012, HZ + 0.055), BRASS, seg=10)
# la brosse de dos : un long manche de chêne, une tête de fibres, un lien de cuir
link('ganse', (HX - 0.2, HY + 0.005, HZ + 0.045), (HX - 0.2, HY - 0.05, HZ + 0.05), 0.004, 0x8f6644, seg=5)
link('manche', (HX - 0.2, HY - 0.05, HZ + 0.05), (HX - 0.2, HY - 0.37, HZ + 0.05), 0.012, OAK, seg=8, kind='wood')
rbox('tete', (0.075, 0.12, 0.035), (HX - 0.2, HY - 0.43, HZ + 0.05), OAK_D, r=0.016, seg=4, kind='wood')
rbox('poils', (0.065, 0.11, 0.02), (HX - 0.2, HY - 0.43, HZ + 0.075), 0xe6c98f, r=0.008, seg=3, kind='knit')
# la loofah à sa ficelle
link('ficelle', (HX, HY + 0.005, HZ + 0.045), (HX, HY - 0.09, HZ + 0.05), 0.003, 0xf4ecdc, seg=4)
ell('loofah', (0.045, 0.11, 0.04), (HX, HY - 0.2, HZ + 0.05), 0xe8c36a, seg=16, kind='knit')
for y in (-0.15, -0.2, -0.25):
    torus('cote', 0.042 if y != -0.2 else 0.046, 0.005, (HX, HY + y, HZ + 0.05), 0xd4ad55, seg=16, minor=5)
# le bouquet séché, tête en bas : tiges, feuilles d'eucalyptus, fleurs de statice, ruban rose
BX = HX + 0.2
for i, dx in enumerate((-0.03, 0.0, 0.03)):
    link('tige', (BX, HY - 0.02, HZ + 0.05), (BX + dx, HY - 0.3 - i * 0.02, HZ + 0.05), 0.004, 0x2f7a50, seg=5)
for i, (dx, dy) in enumerate(((-0.05, -0.22), (0.05, -0.24), (-0.02, -0.28), (0.035, -0.18), (-0.045, -0.15))):
    ell('feuille', (0.024, 0.04, 0.008), (BX + dx, HY + dy, HZ + 0.058), 0x9cbba0, rot=(0, 0, dx * 4), seg=10)
for i, (dx, dy, c) in enumerate(((-0.04, -0.32, 0xf2bcc6), (0.0, -0.36, 0xe8c36a), (0.04, -0.33, 0x9ccbe0), (0.015, -0.29, 0xf6c6cf), (-0.015, -0.35, 0xc9b4ea))):
    ell('fleur', (0.022, 0.026, 0.02), (BX + dx, HY + dy, HZ + 0.062), c, seg=10, kind='knit')
rbox('ruban', (0.07, 0.02, 0.024), (BX, HY - 0.07, HZ + 0.055), 0xeeb0bd, r=0.008, seg=3)
ell('noeud', (0.025, 0.018, 0.01), (BX - 0.03, HY - 0.07, HZ + 0.07), 0xeeb0bd, seg=8)
ell('noeud', (0.025, 0.018, 0.01), (BX + 0.03, HY - 0.07, HZ + 0.07), 0xeeb0bd, seg=8)

# les guirlandes de fanions : une cordelette en chaînette, neuf fanions arrondis, deux clous
FLAGS = (0xeeb0bd, 0xbfe3d2, 0xfbf4ea, 0x9ccbe0, 0xf6c6cf)
def bunting(a, b, y, sag, axis):
    N = 18
    def pt(j):
        t = j / N
        u = a + (b - a) * t
        yy = y - sag * 4 * t * (1 - t)
        return (u, yy, IN + 0.03) if axis == 'x' else (IN + 0.03, yy, u)
    sweep('cordelette', [pt(j) for j in range(N + 1)], 0.0045, 0xe9a9b4, seg=5, sub=2)
    for j in (0, N):
        ball('clou', 0.014, pt(j), BRASS, seg=8)
    Ry = Matrix.Rotation(0 if axis == 'x' else math.pi / 2, 3, 'Y')
    for i in range(9):
        p = pt(1 + i * 2)
        R = Ry @ Matrix.Rotation(-math.pi / 2, 3, 'Z') @ Matrix.Rotation(math.pi / 2, 3, 'X')
        o = cyl('fanion', 0.075, 0.014, (0, 0, 0), FLAGS[i % len(FLAGS)], seg=3, bevel=0.012, kind='fabric')
        off = Ry @ Vector((0, 0, 0.012))
        place(o, (p[0] + off.x, p[1] - 0.04, p[2] + off.z), R)
        ball('pli', 0.009, (p[0] + off.x, p[1] - 0.002, p[2] + off.z), FLAGS[i % len(FLAGS)], seg=6)


bunting(-1.9, 0.05, 3.52, 0.2, 'x')
bunting(-1.2, 1.7, 3.5, 0.24, 'z')
n = export(os.path.join(OUT, 'walldeco.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.25)
print('walldeco', n, 'faces')

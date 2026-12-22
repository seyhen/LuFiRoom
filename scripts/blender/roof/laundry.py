"""Le linge : `linerack` (les deux poteaux en T, leurs semelles, les poulies, une corbeille d'osier pleine de linge et un sac d'épingles), dans le repère
de l'objet (origine au milieu du fil, au sol, fil le long de z de -1,925 à 1,925) ; `wash` (drap rayé, tee-shirt, serviette, jean, chaussettes, avec
leurs pinces), sur le même fil, que Laundry.tsx fait onduler sommet par sommet. Les pièces sont dans le plan x = 0."""
from _toy import *
H0, SAG = 1.925, 0.12
lineY = lambda z: 2.0 - SAG * math.sin(PI * (z + H0) / (2 * H0))
reset()
for s in (-1, 1):
    z = s * H0
    lathe('poteau', [(0.001, 0), (0.09, 0), (0.095, 0.03), (0.062, 0.07), (0.056, 1.0), (0.05, 2.08), (0.001, 2.08)], (0, 0, z), TEAK, seg=12)
    for y in (0.2, 1.1):
        cyl('bague', 0.064, 0.045, (0, y, z), STEEL, seg=12, bevel=0.01)
    rbox('bras', (0.34, 0.075, 0.085), (0, 2.02, z), TEAK_L, r=0.03, seg=2)
    ell('chapeau', (0.062, 0.04, 0.062), (0, 2.1, z), BRASS, seg=12)
    torus('poulie', 0.04, 0.014, (0, 2.0, z - s * 0.075), BRASS, rot=(0, PI2, 0), seg=14, minor=6)
    link('jambe', (-0.12, 2.0, z), (0, 1.84, z), 0.018, TEAK_D, seg=6)
    link('jambe', (0.12, 2.0, z), (0, 1.84, z), 0.018, TEAK_D, seg=6)
# le sac d'épingles, pendu au poteau de devant
ell('sac', (0.05, 0.09, 0.075), (0.09, 1.72, H0), 0x5b8fa0, seg=12)
torus('sac_b', 0.052, 0.012, (0.09, 1.79, H0), CREAM, seg=12, minor=6)
for k in range(4):
    rbox('pince', (0.016, 0.07, 0.024), (0.07 + 0.012 * k, 1.81, H0 - 0.03 + 0.02 * k), TEAK_L, r=0.006, seg=1, rot=(0.2 * k - 0.3, 0, 0.1))
# la corbeille d'osier : montants tressés en couronnes, deux anses, le linge plié qui dépasse
bz = 1.2
bx = -0.02
W = (0xd9b27c, 0xc89c64)
for j in range(6):
    torus('osier', 0.2 + j * 0.0105, 0.027, (bx, 0.03 + j * 0.045, bz), W[j % 2], seg=24, minor=7)
torus('ourlet', 0.262, 0.032, (bx, 0.3, bz), 0xb98a54, seg=24, minor=8)
cyl('fond', 0.2, 0.03, (bx, 0.02, bz), W[1], seg=20)
for s in (-1, 1):
    sweep('anse', [(bx - 0.08, 0.31, bz + s * 0.26), (bx - 0.06, 0.4, bz + s * 0.29), (bx + 0.06, 0.4, bz + s * 0.29), (bx + 0.08, 0.31, bz + s * 0.26)], 0.019, W[1], seg=7, sub=3)
for (x, y, z, r, c) in ((-0.06, 0.29, -0.08, 0.14, CREAM), (0.08, 0.3, 0.05, 0.13, BLUE), (-0.05, 0.31, 0.11, 0.115, PINK), (0.06, 0.33, -0.09, 0.1, MUST)):
    ell('linge', (r, r * 0.62, r * 0.9), (bx + x, y, bz + z), c, seg=12)
toy('linerack', ao=0.5, ao_dist=0.12, edge=0.35)

# --- le linge
reset()
WH, WHD = 0xfaf4e8, 0xe9dfcc


def hang(z0, z1, h, colfn, nu=9, nv=9, bow=0.0, th=0.014, name='drap', drop=0.0):
    f = lambda u, v: (0.0, lineY(z0 + (z1 - z0) * u) + 0.012 - drop - v * h, z0 + (z1 - z0) * (u + bow * (u - 0.5) * v))
    return slab(name, nu, nv, f, colfn, th)


def pegs(zs):
    boxes('pinces', [((0.034, 0.095, 0.022), (0, lineY(z) + 0.012, z), TEAK_L) for z in zs] + [((0.038, 0.014, 0.026), (0, lineY(z) + 0.01, z), STEEL) for z in zs], r=0.007)


# le drap : rayures bleu pâle, ourlet brodé
hang(-1.72, -0.86, 0.98, lambda u, v: (BLUE if v > 0.93 or v < 0.05 else (mix(BLUE, WH, 0.15) if int(u * 11) % 2 else WH)), nu=22, nv=16)
pegs((-1.66, -1.29, -0.92))
# le tee-shirt : corps, manches, col, un cœur
z0 = -0.38
RD = 0xd8604c
hang(z0 - 0.21, z0 + 0.21, 0.6, lambda u, v: (CREAM if v > 0.95 else (CREAM if 0.34 < v < 0.46 else RD)), nu=10, nv=20, name='corps')
for s in (-1, 1):
    y = lineY(z0)
    f = lambda u, v, s=s: (0.0, y + 0.005 - u * 0.17 - v * 0.17, z0 + s * (0.2 + u * 0.15 - v * 0.055))
    slab('manche', 5, 5, f, lambda u, v: CREAM if u > 0.8 else RD, 0.013)
hang(z0 - 0.085, z0 + 0.085, 0.055, lambda u, v: CREAM, nu=6, nv=2, th=0.022, name='col', drop=0.004)
pegs((z0 - 0.17, z0 + 0.17))
# la serviette de bain moutarde, bandes et glands
hang(0.18, 0.72, 0.72, lambda u, v: (CREAM if 0.72 < v < 0.77 or 0.83 < v < 0.88 or v > 0.965 else MUST), nu=10, nv=22, name='serviette', th=0.02)
for k in range(8):
    z = 0.18 + 0.54 * (k + 0.5) / 8
    ell('gland', (0.012, 0.03, 0.02), (0, lineY(z) + 0.012 - 0.74, z), CREAM, seg=6)
pegs((0.23, 0.67))
# le jean : ceinture, deux jambes, coutures ocre
JN, JL = 0x5676a4, 0x7894bc
hang(0.86, 1.2, 0.24, lambda u, v: (mix(JN, 0x202030, 0.2) if v < 0.16 else JN), nu=8, nv=6, name='bassin', th=0.026)
for s, a in ((-1, 0.86), (1, 1.045)):
    f = lambda u, v, a=a, s=s: (0.0, lineY(1.03) - 0.215 - v * 0.52, a + u * 0.155 + s * 0.02 * v)
    slab('jambe', 4, 11, f, lambda u, v: (JL if v > 0.92 or (0.35 < v < 0.55 and 0.2 < u < 0.8) else JN), 0.026)
boxes('poches', [((0.034, 0.09, 0.1), (0, lineY(1.03) - 0.11, 1.03 + s * 0.09), JL) for s in (-1, 1)], r=0.01)
pegs((0.9, 1.16))
# deux paires de chaussettes
for z, c in ((1.33, RED), (1.44, RED), (1.56, 0x6fae94), (1.67, 0x6fae94)):
    f = lambda u, v, z=z: (0.0, lineY(z) - 0.0 - v * 0.24, z - 0.034 + u * 0.068)
    slab('tige', 3, 8, f, lambda u, v: (CREAM if int(v * 8) % 3 == 1 else c), 0.024)
    ell('pied', (0.02, 0.036, 0.062), (0, lineY(z) - 0.25, z + 0.025), c, seg=10)
    ell('bout', (0.021, 0.028, 0.026), (0, lineY(z) - 0.257, z + 0.07), CREAM, seg=8)
pegs((1.33, 1.44, 1.56, 1.67))
toy('wash', ao=0.3, ao_dist=0.05, edge=0.2, weighted=False)

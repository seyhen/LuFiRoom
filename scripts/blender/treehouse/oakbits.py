"""Les détails du chêne dans la cabane (repère de la pièce) : le chicot coupé sur le tronc et sa tranche à cernes, les coussins de
mousse dans les fourches, les rameaux de feuilles de chêne lobées qui pendent au-dessus du hamac et du toit (glands et cupules), le
collier de mousse, la fougère et les feuilles là où la branche traverse le plancher, les tours de corde du hamac autour du tronc et de
la branche, et les feuilles tombées sur les planches. Le tronc et les branches (écorce peinte) restent dans le TSX."""
from _lib import *
reset()
TX, TZ, LX, LZ = -2.05, -2.2, -2.65, 1.9
BARK, BARK_D, CUT = 0x7a6656, 0x6e5a4c, 0xe8cf9c
OAK, OAK_L, DRY, CAP, ACORN = 0x6f9a46, 0x9cbf5a, 0xb7a466, 0x7a5a3a, 0xc99a52
r = rng(11)


def M3(rx, ry, rz):
    return Euler((rx, 0, 0), 'XYZ').to_matrix() @ Euler((0, ry, 0), 'XYZ').to_matrix() @ Euler((0, 0, rz), 'XYZ').to_matrix()


def oakleaf(name, p, d, w, l, color, up=(0, 1, 0)):
    return leaf(name, p, basis_euler(d, up), w, l, color, lobes=2, vein=0xb8c878 if color != DRY else 0x9a8a50)


def acorn(p, s=1.0):
    ell('gland', (0.035 * s, 0.05 * s, 0.035 * s), p, ACORN, seg=12)
    ell('cupule', (0.04 * s, 0.025 * s, 0.04 * s), (p[0], p[1] + 0.03 * s, p[2]), CAP, seg=12, kind='knit')
    ell('gland_bout', (0.007 * s, 0.008 * s, 0.007 * s), (p[0], p[1] - 0.05 * s, p[2]), 0x8a6a3a, seg=6)


# le chicot : un moignon de branche sciée, son bourrelet, sa tranche claire à cernes
o = Vector((TX + 0.32, 2.35, TZ + 0.22))
R = M3(0.5, 0.6, -1.0)
rot = R.to_euler('XYZ')
cyl('chicot', 0.11, 0.24, tuple(o + R @ Vector((0, -0.02, 0))), BARK, rot=tuple(rot), r_top=0.09, seg=20, bevel=0.01, kind='wood_v')
torus('bourrelet', 0.093, 0.014, tuple(o + R @ Vector((0, 0.09, 0))), BARK_D, rot=tuple(rot), seg=24, minor=6, kind='wood')
cyl('tranche', 0.085, 0.012, tuple(o + R @ Vector((0, 0.1, 0))), CUT, rot=tuple(rot), seg=24, kind='wood')
for k, rr in enumerate((0.025, 0.05, 0.072)):
    torus('cerne', rr, 0.003, tuple(o + R @ Vector((0, 0.107, 0))), PLANK_D if k % 2 else 0xc8a070, rot=tuple(rot), seg=24, minor=4)
ell('mousse_chicot', (0.06, 0.03, 0.05), tuple(o + R @ Vector((0.06, 0.02, 0.04))), MOSS, rot=tuple(rot), seg=10, kind='knit')

# la mousse dans les fourches : des coussins bosselés (plusieurs bosses), deux verts
for (p, s) in (((TX - 0.18, 3.72, TZ - 0.08), (0.32, 0.12, 0.3)), ((TX - 0.3, 1.0, TZ - 0.22), (0.2, 0.5, 0.16)), ((LX - 0.12, 0.6, LZ - 0.1), (0.14, 0.3, 0.12))):
    ell('mousse', s, p, MOSS, seg=16, kind='knit')
    for k in range(4):
        a = k * 1.7
        ell('mousse_bosse', (s[0] * 0.45, s[1] * 0.4, s[2] * 0.45), (p[0] + math.cos(a) * s[0] * 0.5, p[1] + (k - 1.5) * s[1] * 0.35, p[2] + math.sin(a) * s[2] * 0.5), 0x8fae5e if k % 2 else 0x6f8c45, seg=10, kind='knit')


# les rameaux : tige d'écorce qui pend, feuilles lobées en bouquet, glands
def sprig(p, ry, tilt, n=7, acorns=0, s=1.0):
    Rm = M3(0, ry, tilt)
    P = lambda v: tuple(Vector(p) + Rm @ (Vector(v) * s))
    tube('rameau', [P((0, 0, 0)), P((0.02, -0.2, 0.01)), P((0.0, -0.5, 0))], 0.016 * s, BARK_D, seg=6, kind='wood')
    for i in range(n):
        a = i * 2.4
        y = -0.08 - i * 0.06
        base = Vector(P((0.01, y, 0)))
        d = Rm @ Vector((math.cos(a) * 0.85, -0.45 - 0.1 * (i % 3), math.sin(a) * 0.85))
        oakleaf('feuille', tuple(base), tuple(d), 0.085 * s, 0.17 * s, OAK if i % 3 else OAK_L)
    for i in range(acorns):
        acorn(P((0.05 * (-1 if i else 1), -0.5, 0.02)), s)


sprig((LX - 0.2, 2.95, LZ + 0.3), -0.4, 0.5, acorns=2)
sprig((LX - 0.25, 2.5, LZ - 0.05), 0.6, 0.4, n=6)
sprig((1.9, 4.2, -2.6), 0.9, 0.3, n=8, acorns=1, s=1.2)
sprig((-3.0, 4.55, -0.9), 1.4, -0.3, n=7, s=1.1)

# là où la branche traverse le plancher : un collier de mousse, une fougère, des feuilles
for k in range(6):
    a = k * 1.05
    ell('collier', (0.13, 0.045, 0.09), (LX + math.cos(a) * 0.3, 0.022, LZ + math.sin(a) * 0.3), MOSS if k % 2 else 0x6f8c45, rot=(0, -a, 0), seg=12, kind='knit')
fx, fz = LX + 0.38, LZ + 0.12
for i in range(6):
    a = i / 6 * math.tau + 0.3
    pts = []
    for k in range(7):
        t = k / 6
        pts.append((fx + math.cos(a) * t * 0.32, 0.03 + math.sin(t * PI * 0.8) * 0.2 * (1 - t * 0.3), fz + math.sin(a) * t * 0.32))
    tube('fronde', pts, 0.004, 0x5a7a3a, seg=4)
    for k in range(1, 7):
        t = k / 6
        for side in (-1, 1):
            d = (math.cos(a + side * 1.2), -0.3, math.sin(a + side * 1.2))
            leaf('penne', pts[k], basis_euler(d), 0.03 * (1.1 - t * 0.7), 0.07 * (1.1 - t * 0.6), FERN if k % 2 else FERN_L, thick=0.004)
for i, a in enumerate((0, 1.2, 2.5)):
    oakleaf('feuille_sol', (LX + 0.22 + i * 0.04, 0.03, LZ - 0.25 + i * 0.05), (math.cos(a), -0.12, math.sin(a)), 0.06, 0.13, DRY if i == 0 else OAK)

# les tours de corde du hamac, autour du tronc et de la branche
for k in range(3):
    y = 1.42 + 0.03 - k * 0.035
    torus('corde_tronc', 0.42 + (0.3 - 0.42) * y / 5.2 + 0.012, 0.017, (TX, y, TZ), ROPE, seg=40, minor=6, kind='knit')
    torus('corde_branche', 0.2 + 0.004, 0.017, (LX, y, LZ), ROPE, seg=28, minor=6, kind='knit')
ell('noeud_tronc', (0.04, 0.05, 0.04), (TX + 0.0, 1.41, TZ + 0.41), ROPE, seg=10, kind='knit')
ell('noeud_branche', (0.035, 0.045, 0.035), (LX + 0.03, 1.41, LZ - 0.2), ROPE, seg=10, kind='knit')

# les feuilles tombées sur les planches, sèches ou encore vertes
for (x, z) in ((-2.6, 2.6), (-2.0, 2.75), (2.6, -2.8), (2.2, -1.5), (-1.5, -2.8), (0.6, 2.7), (1.8, 2.6), (-2.85, -0.6), (0.9, -0.6), (-0.6, 1.9)):
    a = r() * 6.3
    c = (DRY, OAK, CAP, 0xd8a050)[int(r() * 4)]
    oakleaf('feuille_tombee', (x + (r() - 0.5) * 0.2, 0.014, z + (r() - 0.5) * 0.2), (math.cos(a), 0.04, math.sin(a)), 0.07, 0.15, c)
finish('oakbits', 256)

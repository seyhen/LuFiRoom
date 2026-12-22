"""Le panier de pommes de pin près de l'échelle (repère de Props.tsx `ConeBasket`, avant l'échelle 1,35). Osier tressé : panse évasée,
vingt montants et quatre rangs de clayonnage en relief qui alternent, bord roulé, anse de rotin et son bandeau de ficelle ; dedans
cinq pommes de pin écailleuses et des glands ; deux glands et une pomme de pin qui ont roulé dehors."""
from _lib import *
reset()
WICK, WICK_D = 0xc9a066, 0x9c7048
R = lambda y: 0.13 + y * 0.35
lathe('panse', [(0.0001, 0.004), (0.13, 0.004), (0.15, 0.03), (0.17, 0.09), (0.19, 0.16), (0.2, 0.205), (0.188, 0.21), (0.178, 0.16), (0.158, 0.09), (0.14, 0.03), (0.0001, 0.014)], (0, 0, 0), WICK_D, seg=40, kind='knit')
# le clayonnage : des brins couchés qui ondulent entre les montants, deux teintes
for row in range(8):
    y = 0.025 + row * 0.022
    pts = []
    for i in range(61):
        a = i / 60 * math.tau
        r = R(y) + 0.008 + 0.004 * math.sin(a * 20 + row * PI)
        pts.append((math.cos(a) * r, y, math.sin(a) * r))
    tube('brin', pts, 0.0085, WICK if row % 2 else 0xb88a55, seg=6, kind='wood')
for i in range(20):
    a = i / 20 * math.tau
    rod('montant', (math.cos(a) * (R(0.02) + 0.006), 0.012, math.sin(a) * (R(0.02) + 0.006)), (math.cos(a) * (R(0.2) + 0.006), 0.2, math.sin(a) * (R(0.2) + 0.006)), 0.006, WICK_D, seg=5)
torus('bord', 0.2, 0.016, (0, 0.212, 0), WICK, seg=40, minor=8, kind='wood')
# l'anse de rotin, un bandeau de ficelle enroulé
pts = [(math.cos(t) * 0.2, 0.212 + math.sin(t) * 0.2, 0) for t in [i / 24 * PI for i in range(25)]]
tube('anse', pts, 0.015, WICK, seg=8, kind='wood')
for k in range(7):
    t = PI / 2 - 0.25 + k * 0.08
    torus('ficelle', 0.019, 0.005, (math.cos(t) * 0.2, 0.212 + math.sin(t) * 0.2, 0), TWINE, rot=(0, 0, t), seg=12, minor=4)


def pinecone(name, p, rot, s=1.0):
    M = Euler(rot, 'XYZ').to_matrix()
    q = lambda v: tuple(Vector(p) + M @ (Vector(v) * s))
    ell(name + '_coeur', (0.03 * s, 0.07 * s, 0.03 * s), q((0, 0, 0)), 0x6a4a2a, rot=rot, seg=10)
    for row in range(5):
        y = -0.05 + row * 0.025
        rr = 0.03 + 0.018 * math.sin(math.pi * (row + 0.7) / 5.5)
        for j in range(6):
            a = j / 6 * math.tau + row * 0.45
            ell(name + '_ecaille', (0.016 * s, 0.006 * s, 0.014 * s), q((math.cos(a) * rr, y, math.sin(a) * rr)), 0xa87c4e if (row + j) % 2 else 0x8a6038, rot=tuple((Euler(rot, 'XYZ').to_matrix() @ Euler((0, -a, -0.5), 'XYZ').to_matrix()).to_euler('XYZ')), seg=6)
    cyl(name + '_queue', 0.006 * s, 0.03 * s, q((0, 0.08, 0)), 0x5a3622, rot=rot, seg=5)


for p, r in (((0.05, 0.215, 0.03), (0.5, 0.2, 0.8)), ((-0.07, 0.205, -0.04), (1.7, 0.6, 0.3)), ((0.0, 0.235, -0.08), (0.2, 1.2, 1.1)), ((-0.04, 0.225, 0.08), (2.4, 0.4, 1.5)), ((0.09, 0.205, -0.06), (1.1, 2.0, 0.6))):
    pinecone('pomme', p, e3(*r))
# des glands sur le dessus et dehors
for (x, y, z, a) in ((0.08, 0.27, 0.06, 0.3), (-0.1, 0.26, 0.02, 1.4), (0.27, 0.024, 0.3, 0.0), (0.32, 0.024, 0.06, 2.0)):
    g = Grp((x, y, z), ry=a)
    ell('gland', (0.026, 0.024, 0.03), g.p((0, 0, 0.012)), 0xc99a52, rot=g.r(), seg=12)
    ell('cupule', (0.028, 0.016, 0.02), g.p((0, 0.006, -0.012)), 0x7a5a3a, rot=g.r((0.4, 0, 0)), seg=12, kind='knit')
pinecone('pomme_dehors', (-0.27, 0.035, 0.22), e3(PI2, 0.7, 0), 0.9)
finish('basket', 256)

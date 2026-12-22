"""L'escalier de fonte en colimaçon qui monte vers la lanterne : une platine boulonnée au sol, un fût central à bagues de laiton,
quatorze marches de tôle larmée (pastilles en relief, nez de laiton usé au milieu, console en équerre sous chaque marche), un
balustre tourné par marche, une rampe de chêne sombre en hélice qui finit par une boule de laiton. Origine : l'axe du fût au sol
(STAIRS de Staircase.tsx : r 0,8, 14 marches de 0,28, 0,49 rad entre deux, première à 0,28, angle de départ 0,5)."""
from _lib import *
reset()
R, N, RISE, TURN, Y0, A0 = 0.8, 14, 0.28, 0.49, 0.28, 0.5
# la platine et ses boulons
cyl('platine', 0.34, 0.06, (0, 0.03, 0), IRON, r_top=0.3, seg=32, bevel=0.02, kind='metal')
for i in range(8):
    a = i / 8 * TAU
    ell('boulon', (0.026, 0.02, 0.026), (math.cos(a) * 0.26, 0.065, math.sin(a) * 0.26), IRON_L, seg=8, kind='metal')
# le fût : un tube, un pied mouluré, des bagues de laiton tous les trois pas
lathe('pied_fut', [(0.0001, 0.05), (0.15, 0.05), (0.15, 0.09), (0.11, 0.13), (0.09, 0.2), (0.0001, 0.2)], (0, 0, 0), IRON, seg=24, bevel=0.01, kind='metal')
cyl('fut', 0.078, 4.3, (0, 2.2, 0), IRON, seg=20, kind='metal')
for k in range(1, 5):
    torus('bague', 0.082, 0.016, (0, Y0 + k * 3 * RISE + 0.12, 0), BRASS_D, seg=20, minor=6, kind='metal')
for i in range(N):
    a, y = A0 + i * TURN, Y0 + i * RISE
    with grp((0, y, 0), ry=-a):
        w = R - 0.06
        rbox('marche', (w, 0.07, 0.42), (w / 2 + 0.06, 0, 0), IRON_L, r=0.022, seg=3, kind='metal')
        # la tôle larmée : des pastilles en relief, en quinconce
        for u in range(5):
            for v in range(3):
                if (u + v) % 2:
                    continue
                ell('larme', (0.028, 0.008, 0.012), (0.18 + u * 0.12, 0.031, -0.12 + v * 0.12), 0x6a6a7a, rot=(0, 0.6, 0), seg=8, kind='metal')
        # le nez de laiton, plus clair (usé) au milieu
        rbox('nez', (w - 0.04, 0.035, 0.045), (w / 2 + 0.08, 0.012, -0.2), BRASS_D, r=0.016, seg=3, kind='metal')
        rbox('nez_use', (0.22, 0.037, 0.03), (0.5, 0.013, -0.205), BRASS, r=0.012, seg=2, kind='metal')
        # la console en équerre sous la marche
        rbox('console', (w * 0.75, 0.05, 0.035), (w * 0.42 + 0.06, -0.075, 0.0), IRON, r=0.014, seg=2, kind='metal')
        rbox('jambe', (0.035, 0.16, 0.035), (0.12, -0.1, 0.0), IRON, r=0.012, seg=2, kind='metal')
        # le balustre tourné
        lathe('balustre', [(0.0001, 0), (0.026, 0), (0.026, 0.04), (0.014, 0.08), (0.012, 0.36), (0.022, 0.42), (0.012, 0.48), (0.012, 0.8), (0.018, 0.84), (0.0001, 0.86)],
              (R - 0.04, 0.03, 0), IRON, seg=8, kind='metal')
# la rampe : une hélice continue de chêne, avec un tenon en spirale au départ et une boule de laiton
pts, rad = [], []
for i in range(N * 6 + 1):
    k = i / 6
    a, y = A0 + k * TURN, Y0 + k * RISE + 0.89
    pts.append((math.cos(a) * (R - 0.04), y, math.sin(a) * (R - 0.04)))
    rad.append(0.034)
tube('rampe', pts, rad, OAK_D, seg=10, kind='wood')
x0, y0, z0 = pts[0]
ell('pomme', (0.055, 0.055, 0.055), (x0, y0 + 0.01, z0), BRASS, seg=14, kind='metal')
lathe('poteau', [(0.0001, 0), (0.05, 0), (0.05, 0.05), (0.03, 0.1), (0.026, 0.8), (0.04, 0.86), (0.0001, 0.88)], (x0, y0 - 0.88 - 0.01, z0), IRON, seg=10, kind='metal')
save('staircase', bake=256, normal=0.4, pattern=0.2, bake_ao=0.45)

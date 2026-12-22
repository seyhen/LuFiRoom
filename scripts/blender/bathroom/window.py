"""La fenêtre en arche au-dessus de la baignoire (dans le repère du monde) : un cadre de bois peint en boudin arrondi (gros jonc dehors,
filet dedans), le meneau, deux traverses, l'arc intérieur, l'espagnolette de laiton, la tablette de chêne à nez arrondi et ses deux corbeaux,
un vase rose à long col et ses trois brins d'eucalyptus, un petit galet. La vitre embuée et les bougies restent dans Window.tsx."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
X0, X1, Y0, Y1 = 0.25, 2.05, 1.85, 3.55
CX, R = (X0 + X1) / 2, (X1 - X0) / 2
SP = Y1 - R
TRIM, TRIM_S, OAK, OAK_D, BRASS = 0xfbf4ea, 0xf0e4d8, 0xdcb98c, 0xc29866, 0xd9b25a
ROSE, EUCA, EUCA_D = 0xf2bcc6, 0x9cbba0, 0x2f7a50


def arch(g, z, r, color, n=28):
    pts = [(X0 - g, Y0 - g + 0.05, z), (X0 - g, SP, z)]
    pts += [(CX + math.cos(math.pi - math.pi * k / n) * (R + g), SP + math.sin(math.pi - math.pi * k / n) * (R + g), z) for k in range(1, n)]
    pts += [(X1 + g, SP, z), (X1 + g, Y0 - g + 0.05, z)]
    sweep('cadre', pts, r, color, seg=12, sub=3, kind='wood_v')


reset()
# le gros jonc couvre le biseau du mur (6 cm dans l'ouverture), le filet borde la vitre
arch(0.01, -2.965, 0.072, TRIM)
arch(-0.062, -2.93, 0.02, TRIM_S)
# le meneau, les traverses, l'arc intérieur
link('meneau', (CX, Y0 - 0.01, -2.965), (CX, SP, -2.965), 0.022, TRIM, seg=10, kind='wood_v')
for y in (Y0 + 0.56, SP):
    link('traverse', (X0 - 0.01, y, -2.965), (X1 + 0.01, y, -2.965), 0.02, TRIM, seg=10, kind='wood_v')
sweep('arc', [(CX + math.cos(math.pi * k / 14) * R * 0.5, SP + math.sin(math.pi * k / 14) * R * 0.5, -2.965) for k in range(15)], 0.018, TRIM, seg=10, sub=3)
for k in range(1, 4):
    a = math.pi * k / 4
    link('rayon', (CX + math.cos(a) * R * 0.5, SP + math.sin(a) * R * 0.5, -2.965), (CX + math.cos(a) * (R - 0.01), SP + math.sin(a) * (R - 0.01), -2.965), 0.014, TRIM, seg=8)
# l'espagnolette : une tige, une poignée olive et deux gâches
link('tige', (CX + 0.045, Y0 + 0.3, -2.94), (CX + 0.045, Y0 + 1.1, -2.94), 0.008, BRASS, seg=8)
ell('olive', (0.018, 0.055, 0.018), (CX + 0.045, Y0 + 0.8, -2.925), BRASS, seg=12, kind='metal')
for y in (Y0 + 0.3, Y0 + 1.1):
    rbox('gache', (0.03, 0.03, 0.02), (CX + 0.045, y, -2.94), 0xb98c3c, r=0.008, seg=3, kind='metal')
# la tablette : planche, nez arrondi, deux corbeaux sous le nez
rbox('tablette', (2.1, 0.05, 0.27), (CX, Y0 - 0.125, -2.865), OAK, r=0.02, seg=4, kind='wood')
cyl('nez', 0.034, 2.12, (CX, Y0 - 0.12, -2.725), OAK, rot=(0, 0, math.pi / 2), seg=14, bevel=0.012, kind='wood')
for x in (X0 + 0.05, X1 - 0.05):
    rbox('corbeau', (0.06, 0.14, 0.12), (x, Y0 - 0.22, -2.92), OAK_D, r=0.025, seg=4, kind='wood')
    ell('volute', (0.03, 0.05, 0.05), (x, Y0 - 0.27, -2.86), OAK_D, seg=12, kind='wood')
# le vase rose à long col, ses brins d'eucalyptus (tige et feuilles rondes), un galet
top = Y0 - 0.1
VX, VZ = X1 - 0.13, -2.88
lathe_p('vase', [(0.001, top), (0.035, top), (0.046, top + 0.04), (0.042, top + 0.09), (0.02, top + 0.12), (0.016, top + 0.15), (0.022, top + 0.165), (0.001, top + 0.16)], (VX, 0, VZ), ROSE, seg=20)
for i, (tilt, L) in enumerate(((0.32, 0.34), (0.02, 0.42), (-0.3, 0.36))):
    a = (VX, top + 0.15, VZ)
    b = (VX + math.sin(tilt) * L, top + 0.15 + math.cos(tilt) * L, VZ + 0.01 * (i - 1))
    link('brin', a, b, 0.004, EUCA_D, seg=5)
    for k in range(5):
        t = 0.25 + k * 0.17
        p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)
        side = 1 if k % 2 else -1
        ell('feuille', (0.024, 0.022, 0.006), (p[0] + side * 0.022 * math.cos(tilt), p[1] - side * 0.022 * math.sin(tilt), p[2] + 0.004), EUCA, rot=(0, 0, -tilt), seg=10)
ell('galet', (0.05, 0.022, 0.035), (X1 - 0.32, top + 0.02, -2.84), 0xc8d2cc, seg=14, kind='stone')
n = export(os.path.join(OUT, 'window.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.2)
print('window', n, 'faces')

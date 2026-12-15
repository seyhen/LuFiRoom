"""Le panier de bûches : coque d'osier (tiges et rangs en relief), cordon de bois, deux anses de corde, cinq bûches debout (écorce, une de bouleau, bouts clairs
à cernes) et un tisonnier de fer appuyé contre le panier. Pied au centre ; TSX à (-0,28, 0, -2,52)."""
from _lib import *
reset()
WICKER, WICKER_D, WICKER_L = 0xc98a52, 0x7a4a2a, 0xe8b070
shell = [(0.001, 0), (0.25, 0), (0.29, 0.03), (0.33, 0.14), (0.355, 0.28), (0.36, 0.37), (0.385, 0.4), (0.392, 0.425), (0.368, 0.44), (0.34, 0.425), (0.335, 0.36), (0.3, 0.1), (0.001, 0.06)]
lathe('coque', shell, (0, 0, 0), WICKER, seg=36, kind='knit')
lathe('toile', [(0.001, 0.07), (0.3, 0.1), (0.333, 0.36), (0.325, 0.36), (0.292, 0.11), (0.001, 0.078)], (0, 0, 0), 0xf4e6c0, seg=24)
for i in range(20):
    a = TAU * i / 20
    rbox('tige', (0.036, 0.2, 0.05), (0.372 * math.cos(a), 0.25, 0.372 * math.sin(a)), WICKER_L if i % 2 else WICKER_D, r=0.014, rot=(0, -a, 0), seg=1, kind='wood_v')
for y, r, c in ((0.1, 0.337, WICKER_D), (0.18, 0.352, WICKER_L), (0.37, 0.37, WICKER_D)):
    torus('rang', r + 0.004, 0.022, (0, y, 0), c, seg=34, minor=6, kind='knit')
torus('jonc', 0.375, 0.026, (0, 0.425, 0), 0x6a3c26, seg=34, minor=6, kind='leather')
for sd in (-1, 1):
    torus('anse', 0.068, 0.017, (sd * 0.4, 0.3, 0), 0xf0c897, rot=(PI2, 0, 0), seg=16, minor=6)
LOGS = [(-0.1, -0.06, 0.12, 0.18), (0.09, -0.1, -0.1, -0.15), (0, 0.1, 0.2, 0.05), (0.14, 0.08, 0.05, -0.28), (-0.16, 0.12, -0.1, 0.1)]
BARK = [0x6a3c26, 0x8a5232, 0x55301e, 0x7a4a2c]
HALF = 0.36
for i, (x, z, rx, rz) in enumerate(LOGS):
    birch = i == 2
    R = 0.075 if i < 4 else 0.062
    col = 0xf0e8d4 if birch else BARK[i % 4]
    cyl('buche', R, HALF * 2, (x, 0.42, z), col, rot=(rx, 0, rz), seg=14, kind='wood')
    ax = (-math.sin(rz), math.cos(rz) * math.cos(rx), math.cos(rz) * math.sin(rx))
    top = (x + ax[0] * HALF, 0.42 + ax[1] * HALF, z + ax[2] * HALF)
    cyl('bout', R * 0.93, 0.014, top, 0xf0c080, rot=(rx, 0, rz), seg=14, kind='wood')
    cyl('cerne', R * 0.55, 0.02, top, 0xc9803c, rot=(rx, 0, rz), seg=12)
    if birch:
        for t in (-0.12, 0.0, 0.1):
            cyl('marque', R * 1.01, 0.025, (x + ax[0] * t, 0.42 + ax[1] * t, z + ax[2] * t), 0x2a2020, rot=(rx, 0, rz), seg=12)
# le tisonnier, appuyé contre le flanc côté salle
tube('tisonnier', [(0.46, 0.02, 0.18), (0.4, 0.3, 0.2), (0.35, 0.62, 0.22)], 0.014, 0x4a3a3f, seg=8, kind='metal')
torus('tisonnier_anneau', 0.035, 0.011, (0.35, 0.66, 0.22), 0x4a3a3f, rot=(0, 0, 0.2), seg=14, minor=6)
save('logbasket', bake=256, normal=0.4, pattern=0.15, bake_ao=0.3)

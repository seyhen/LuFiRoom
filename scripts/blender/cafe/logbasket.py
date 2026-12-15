"""Le panier de bûches du café (pied au centre du fond, +z vers la salle). Deux modèles :
- logbasket : le panier d'osier épais et six grosses bûches, fondus en une seule peau lisse (blend) ;
- hatchet : la hachette appuyée contre le panier (pièce fine, sans blend)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from corner_lib import *

WICKER, WICKER_D, WICKER_L = 0xc98a52, 0x7a4a2a, 0xe8b070
BARK = [0x6a3c26, 0x8a5232, 0x55301e]
OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe/')


def wall_r(y):
    pts = [(0.0, 0.2), (0.1, 0.245), (0.2, 0.262), (0.3, 0.256), (0.336, 0.262)]
    for (y0, r0), (y1, r1) in zip(pts, pts[1:]):
        if y0 <= y <= y1:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return 0.262


def basket():
    reset()
    shell = [(0.001, 0), (0.18, 0), (0.215, 0.02), (0.25, 0.1), (0.268, 0.2), (0.262, 0.3), (0.268, 0.336), (0.292, 0.352), (0.296, 0.372), (0.272, 0.39), (0.236, 0.372), (0.232, 0.33), (0.214, 0.2), (0.19, 0.06), (0.001, 0.055)]
    lathe('coque', shell, (0, 0, 0), WICKER, seg=32)
    lathe('toile', [(0.001, 0.07), (0.185, 0.074), (0.205, 0.2), (0.222, 0.34), (0.212, 0.34), (0.195, 0.2), (0.17, 0.08), (0.001, 0.076)], (0, 0, 0), 0xf4e6c0, seg=24)
    # tiges épaisses en haut de la paroi, rangs en relief
    n = 18
    for i in range(n):
        a = math.tau * i / n
        R = 0.272
        rbox('tige', (0.03, 0.14, 0.05), (R * math.cos(a), 0.265, R * math.sin(a)), WICKER_L if i % 2 else WICKER_D, r=0.012, rot=(0, -a, 0), seg=1)
    for y, c in ((0.09, WICKER_D), (0.16, WICKER_L), (0.34, WICKER_D)):
        torus('rang', wall_r(y) + 0.006, 0.022, (0, y, 0), c, seg=28, minor=6)
    torus('jonc', 0.29, 0.028, (0, 0.35, 0), 0x6a3c26, seg=28, minor=6)
    # anses de cuir, grosses
    for s in (-1, 1):
        torus('anse', 0.075, 0.03, (s * 0.3, 0.26, 0), 0x6a3c26, rot=(math.pi / 2, 0, 0), seg=16, minor=6)
    # six grosses bûches
    LOGS = [(-0.105, 0.2, 0.0, 0.1), (0.0, 0.2, 0.0, 0.05), (0.105, 0.2, 0.0, -0.05), (-0.055, 0.315, 0.0, 0.55), (0.055, 0.315, 0.0, 0.45), (0.0, 0.44, 0.01, -0.85)]
    for i, (x, y, z, a) in enumerate(LOGS):
        birch = i == 1
        col = 0xf0e8d4 if birch else BARK[i % 3]
        rot = (math.pi / 2, -a, 0)
        cyl('buche', 0.056, 0.3, (x, y, z), col, rot=rot, seg=12, bevel=0.0)
        if birch:
            for t in (-0.08, 0.04, 0.1):
                cyl('marque', 0.058, 0.02, (x - math.sin(a) * t, y, z + math.cos(a) * t), 0x2a2020, rot=rot, seg=12)
        for sd in (-1, 1):
            ex, ez = -math.sin(a) * sd * 0.154, math.cos(a) * sd * 0.154
            cyl('bout', 0.048, 0.012, (x + ex, y, z + ez), 0xf0c080, rot=rot, seg=12)
            cyl('cerne', 0.03, 0.016, (x + ex, y, z + ez), 0xc9803c, rot=rot, seg=10)
    assign_kinds([('coque', 'knit'), ('rang', 'knit'), ('tige', 'wood_v'), ('jonc', 'leather'), ('anse', 'leather'), ('toile', 'fabric'), ('buche', 'wood'), ('bout', 'wood'), ('cerne', 'wood'), ('marque', 'wood')])
    return gummy.export(OUT + 'logbasket.glb', bake=BK(256), pattern=0.4)


def hatchet():
    reset()
    z0 = 0.0
    tube('manche', [(0.392, 0.02, z0), (0.352, 0.2, z0), (0.313, 0.44, z0)], 0.024, 0xe8b070, seg=10)
    ell('pommeau', (0.036, 0.04, 0.032), (0.393, 0.025, z0), 0xe8b070, seg=10)
    prism('tete', [(-0.09, -0.04), (-0.09, 0.04), (-0.02, 0.042), (0.03, 0.042), (0.1, 0.09), (0.112, 0.0), (0.1, -0.09), (0.03, -0.042), (-0.02, -0.042)], 0.045, 0x3a3440, pos=(0.325, 0.455, z0), rot=(0, 0, 0.2), r=0.012)
    prism('fil', [(0.098, 0.085), (0.12, 0.0), (0.098, -0.085), (0.082, -0.07), (0.082, 0.07)], 0.02, 0xe4ecf0, pos=(0.325, 0.455, z0), rot=(0, 0, 0.2), r=0.004)
    assign_kinds([('manche', 'wood'), ('pommeau', 'wood'), ('tete', 'metal'), ('fil', 'metal')])
    return gummy.export(OUT + 'hatchet.glb', bake=BK(128), pattern=0.4)


if __name__ == '__main__':
    print('logbasket', basket())
    print('hatchet', hatchet())

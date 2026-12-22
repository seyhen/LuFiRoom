"""La guirlande des phases de la lune (repère de MoonGarland.tsx : le crochet, elle pend vers le bas, face vers +z), en couleurs de
sommets : la pleine lune endormie au milieu, deux quartiers et deux croissants en feutrine bombée, des étoiles, des perles et un gland."""
from _lib import *
from mathutils import Matrix

reset()
Y_, YD = 0xf6d071, 0xe9bb52
tube('fil', [(0, 0.02, 0), (0, -1.22, 0)], 0.005, 0xfff3e6, seg=5)
ell('crochet', (0.022, 0.022, 0.022), (0, 0.015, 0), BUTTER_D, seg=10)
for k, (y, kind_, flip) in enumerate(((-0.13, 'c', 1), (-0.345, 'q', 1), (-0.60, 'f', 0), (-0.855, 'q', -1), (-1.07, 'c', -1))):
    g = Grp((0, y, 0.01))
    if kind_ == 'f':
        cyl('lune', 0.112, 0.03, g.p((0, 0, 0)), YD, rot=(PI2, 0, 0), seg=32, bevel=0.012)
        ell('lune_b', (0.103, 0.103, 0.034), g.p((0, 0, 0.004)), Y_, seg=26)
        for s in (-1, 1):
            tube('oeil', [g.p((s * 0.04 + 0.018 * math.cos(t), 0.006 + 0.013 * math.sin(t), 0.036)) for t in [PI + PI * i / 6 for i in range(7)]], 0.0045, PLUM, seg=5)
            ell('joue', (0.016, 0.011, 0.005), g.p((s * 0.062, -0.022, 0.031)), 0xf08fae, seg=8)
        tube('bouche', [g.p((0.012 * math.cos(t), -0.018 + 0.008 * math.sin(t), 0.038)) for t in [PI + PI * i / 5 for i in range(6)]], 0.0035, PLUM, seg=4)
    else:
        # un croissant dodu ; le quartier est plus large et moins creusé
        R = 0.105
        g = Grp((0.030 * flip, y, 0.01), 0 if flip > 0 else PI)
        if kind_ == 'c':
            crescent('croissant', g, R, Y_, fat=0.30, flat=0.95, seg=12, n=20)
        else:
            crescent('quartier', g, R * 0.92, Y_, a0=0.46 * PI, a1=1.54 * PI, fat=0.52, flat=0.62, open_=0.56, seg=12, n=20)
    # entre deux lunes : une étoile crème, des perles
for y, c in ((-0.235, 0xfff3e6), (-0.462, 0xcdbcf0), (-0.738, 0xf6aec6), (-0.965, 0x9fdcc8)):
    dome('etoile', star_pts(0.034, 0.018), 0.014, Grp((0, y, 0.008)), c, rings=2)
for i, (c, r) in enumerate(((0xd8ad85, 0.020), (0xf6aec6, 0.017), (0xd8ad85, 0.014))):
    ell('perle', (r, r, r), (0, -1.185 - i * 0.030, 0), c, seg=10)
cyl('gland', 0.026, 0.085, (0, -1.31, 0), 0xfff0df, r_top=0.012, seg=12, bevel=0.006)
finish_v('moons', ao=0.15)

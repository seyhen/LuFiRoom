"""La lampe champignon de la table de chevet, en deux modèles (repère de MushroomLamp.tsx : le pied) : lamp_base (socle de mousse, pied
ventru et sa jupe, petit champignon voisin) et lamp_cap (le chapeau et ses pois, qui s'allument la nuit)."""
from _lib import *

reset()
lathe('socle', [(0.001, 0), (0.17, 0), (0.188, 0.014), (0.185, 0.034), (0.15, 0.052), (0.001, 0.058)], (0, 0, 0), WOOD_LEG, seg=36)
torus('socle_jonc', 0.166, 0.010, (0, 0.047, 0), BUTTER_D, seg=36, minor=6)
lathe('pied', [(0.001, 0.045), (0.105, 0.05), (0.112, 0.085), (0.095, 0.14), (0.068, 0.20), (0.06, 0.26), (0.068, 0.315), (0.10, 0.345), (0.001, 0.35)], (0, 0, 0), 0xfff4e6, seg=32)
# la jupe du champignon
lathe('jupe', [(0.062, 0.275), (0.085, 0.262), (0.118, 0.232), (0.112, 0.226), (0.08, 0.248), (0.058, 0.262)], (0, 0, 0), 0xffe9d6, seg=28)
# un petit champignon rose qui pousse sur le socle, une goutte de mousse
g = Grp((0.125, 0.045, 0.085))
lathe('petit_pied', [(0.001, 0), (0.026, 0.0), (0.017, 0.035), (0.017, 0.07), (0.001, 0.072)], g.p((0, 0, 0)), 0xfff4e6, seg=14)
ell('petit_chapeau', (0.05, 0.036, 0.05), g.p((0, 0.078, 0)), 0xf08fae, seg=18)
for x, y, z in ((0.03, 0.095, 0.028), (-0.012, 0.106, 0.026), (0.034, 0.1, -0.012)):
    ell('petit_pois', (0.010, 0.006, 0.010), g.p((x, y, z)), 0xfff7ec, seg=8)
for x, z, r in ((0.05, 0.135, 0.035), (0.0, 0.15, 0.026), (0.15, 0.02, 0.028)):
    ell('mousse', (r, r * 0.62, r), (x, 0.05, z), 0x8fcfa2, seg=12)
# la chaînette et sa perle étoile
tube('chainette', [(0.13, 0.33, 0.13), (0.135, 0.26, 0.135), (0.132, 0.19, 0.138)], 0.004, BUTTER_D, seg=5)
dome('perle', star_pts(0.03, 0.015), 0.011, Grp((0.132, 0.168, 0.142), PI / 4), BUTTER, rings=3)
finish_v('lamp_base')

reset()
CAP, RIM = 0xffd08c, 0xffe2b4
lathe('chapeau', [(0.10, 0.338), (0.24, 0.326), (0.325, 0.318), (0.352, 0.332), (0.357, 0.352), (0.344, 0.39), (0.305, 0.46), (0.235, 0.525), (0.14, 0.567), (0.055, 0.582), (0.001, 0.585)], (0, 0, 0), CAP, seg=44)
paint(gummy._objs[-1], lambda x, y, z: mix(RIM, CAP, (y - 0.33) / 0.10))
P = [(0.352, 0.36), (0.344, 0.39), (0.305, 0.46), (0.235, 0.525), (0.14, 0.567), (0.055, 0.582)]
for n, off, i, s in ((8, 0.1, 1.45, 0.05), (6, 0.5, 2.75, 0.058), (3, 0.2, 4.0, 0.046)):
    k = int(i); f = i - k
    r, y = P[k][0] * (1 - f) + P[k + 1][0] * f, P[k][1] * (1 - f) + P[k + 1][1] * f
    dr, dy = P[k + 1][0] - P[k][0], P[k + 1][1] - P[k][1]
    for q in range(n):
        a = off + q * math.tau / n
        nx = (-dy, dr) if False else (dy, -dr)
        nrm = (nx[0] * math.cos(a), nx[1], nx[0] * math.sin(a))
        sz = s * (1 if q % 2 else 0.78)
        ell('pois', (sz, 0.014, sz), (r * math.cos(a), y, r * math.sin(a)), 0xfffaf0, rot=basis_euler(nrm), seg=14)
finish_v('lamp_cap', ao=0.12)

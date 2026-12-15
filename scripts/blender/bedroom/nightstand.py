"""La table de chevet rose (repère du monde, comme Nightstand.tsx : corps en (-2,5, -2,52), dessus à y = 0,77).
Quatre pieds ronds, corps laqué rose, plateau crème, deux tiroirs bombés à bouton, deux livres, le réveil à deux cloches, un chouchou.
Le verre d'eau (transparent), la lampe et son ombre restent dans le TSX."""
from _lib import *
import math

reset()
for x, z in ((-2.86, -2.86), (-2.14, -2.86), (-2.86, -2.18), (-2.14, -2.18)):
    ell('pied', (0.075, 0.06, 0.075), (x, 0.07, z), WOOD_LEG, seg=14, kind='wood')
rbox('corps', (0.95, 0.60, 0.90), (-2.5, 0.40, -2.52), BLUSH, r=0.12, seg=6, kind='wood')
rbox('plateau', (1.04, 0.07, 0.98), (-2.5, 0.735, -2.52), CREAM, r=0.035, seg=5, kind='wood')
# deux tiroirs bombés qui dépassent de la façade, boutons à collerette
for y in (0.55, 0.26):
    rbox('tiroir', (0.06, 0.22, 0.74), (-2.02, y - 0.05, -2.52), BLUSH_D, r=0.05, seg=5, kind='wood')
    torus('tiroir_col', 0.032, 0.01, (-1.985, y - 0.05, -2.52), BUTTER_D, rot=(0, PI2, 0), seg=18, minor=6)
    ell('tiroir_bouton', (0.03, 0.04, 0.04), (-1.985, y - 0.05, -2.52), BUTTER, seg=14)
# deux livres empilés, de travers, hors de l'ombre de la lampe
for y, w, d, r, c in ((0.80, 0.34, 0.25, 0.2, 0xf3afc6), (0.88, 0.30, 0.22, -0.15, 0x8fd8c6)):
    rbox('livre', (w, 0.08, d), (-2.25, y, -2.25), c, r=0.012, rot=(0, r, 0), seg=3, kind='leather')
    rbox('livre_pages', (w - 0.03, 0.06, d + 0.012), (-2.25, y, -2.25), 0xfff5e6, r=0.008, rot=(0, r, 0), seg=3)
rbox('livre_dos', (0.02, 0.07, 0.10), (-2.25 + 0.17 * math.cos(0.2), 0.80, -2.25 - 0.17 * math.sin(0.2)), 0xfff5e6, r=0.006, rot=(0, 0.2, 0), seg=2)
# le réveil rond à deux cloches : corps menthe, cadran crème, deux aiguilles, deux pieds
g = Grp((-2.4, 0.77, -2.76), 0.5)
ell('reveil', (0.1, 0.1, 0.045), g.p((0, 0.12, 0)), MINT_L, rot=g.r(), seg=24)
cyl('reveil_cadran', 0.075, 0.012, g.p((0, 0.12, 0.04)), 0xfff8ee, rot=g.r((PI2, 0, 0)), seg=24)
rbox('reveil_ai', (0.008, 0.05, 0.006), g.p((0, 0.14, 0.05)), PLUM, r=0.002, rot=g.r(), seg=2)
rbox('reveil_ai', (0.04, 0.008, 0.006), g.p((0.015, 0.12, 0.052)), PLUM, r=0.002, rot=g.r((0, 0, 0.5)), seg=2)
for s in (-1, 1):
    ell('reveil_cloche', (0.04, 0.025, 0.02), g.p((s * 0.065, 0.2, 0)), BUTTER, rot=g.r((0, 0, -s * 0.5)), seg=14)
    cyl('reveil_pied', 0.012, 0.05, g.p((s * 0.06, 0.035, 0)), BUTTER_D, rot=g.r((0, 0, s * 0.4)), seg=8)
cyl('reveil_marteau', 0.004, 0.06, g.p((0, 0.2, 0)), BUTTER_D, rot=g.r((0, 0, PI2)), seg=6)
# un chouchou lilas oublié sur le plateau
torus('chouchou', 0.04, 0.02, (-2.12, 0.79, -2.6), LILAC_D, seg=20, minor=8, kind='fabric')
finish('nightstand', 256)

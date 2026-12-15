"""Le coin du bain (repère : le point au sol entre le seau et le tabouret, x de -0.45 et -1.0 en monde → origine à (-0.72, 0, 1.05)) :
le seau de hinoki (oke) à douelles, deux cerclages de fer et deux oreilles, avec sa louche (hishaku) posée en travers ; le tabouret de bain
(sablier de hinoki au dessus creusé) ; un savon dans sa coupelle et une serviette pliée roulée sur le bord du seau. L'eau du seau et la
serviette du tabouret restent dans le TSX. Seau en (0.27, 0, -0.05), tabouret en (-0.28, 0, 0.05) tourné de 0,3."""
from _lib import *

reset()
# ----- le seau : paroi évasée, fond, intérieur creusé
bx, bz = 0.27, -0.05
lathe('oke', [(0.0001, 0.0), (0.17, 0.0), (0.2, 0.24), (0.186, 0.24), (0.158, 0.014), (0.0001, 0.014)], (bx, 0, bz), HINOKI, seg=40, bevel=0.004, kind='wood_v')
for i in range(14):
    a = i / 14 * TAU
    rbox('douelle', (0.008, 0.22, 0.014), (bx + math.cos(a) * 0.188, 0.12, bz + math.sin(a) * 0.188), DECK, r=0.003, seg=2,
         rot=(0, -a, -math.atan2(0.03, 0.24)))
for y, r in ((0.05, 0.176), (0.19, 0.194)):
    torus('cerclage', r, 0.011, (bx, y, bz), IRON, seg=40, minor=8, kind='metal')
# deux oreilles : les douelles qui dépassent, percées d'un anneau de corde
for s in (-1, 1):
    rbox('oreille', (0.03, 0.09, 0.02), (bx, 0.255, bz + s * 0.19), HINOKI_D, r=0.008, seg=3, kind='wood')
    torus('corde', 0.025, 0.006, (bx, 0.28, bz + s * 0.19), 0xb8a45c, rot=(0, PI2, 0), seg=14, minor=6)
# la louche posée en travers du seau : cuvette de bambou et long manche
g = Grp((bx, 0.262, bz), ry=0.5)
cyl('louche_cuvette', 0.04, 0.07, g.p((-0.14, 0, 0)), BAMBOO, rot=g.r((0, 0, PI2)), seg=14, bevel=0.01, kind='wood_v')
cyl('louche_manche', 0.011, 0.5, g.p((0.12, 0.004, 0)), BAMBOO, rot=g.r((0, 0, PI2)), seg=8, bevel=0.004, kind='wood_v')
cyl('louche_noeud', 0.013, 0.02, g.p((0.0, 0.004, 0)), HINOKI_D, rot=g.r((0, 0, PI2)), seg=8)
# ----- le tabouret : sablier à dessus creusé
sx, sz = -0.28, 0.05
lathe('tabouret', [(0.0001, 0), (0.17, 0), (0.18, 0.012), (0.16, 0.05), (0.125, 0.1), (0.118, 0.13), (0.128, 0.17), (0.16, 0.215), (0.18, 0.238), (0.18, 0.25), (0.17, 0.254), (0.12, 0.244), (0.0001, 0.24)],
      (sx, 0, sz), HINOKI, rot=(0, 0.3, 0), seg=32, bevel=0.006, kind='wood_v')
torus('tabouret_cercle', 0.13, 0.007, (sx, 0.135, sz), HINOKI_D, seg=28, minor=6, kind='wood')
# ----- le savon dans sa coupelle, au pied du tabouret
cyl('coupelle', 0.06, 0.02, (-0.08, 0.01, 0.34), CELADON, r_top=0.055, seg=16, bevel=0.005)
rbox('savon', (0.07, 0.035, 0.05), (-0.08, 0.037, 0.34), 0xf3c4cf, r=0.014, seg=4)
save('bathset', bake=256)

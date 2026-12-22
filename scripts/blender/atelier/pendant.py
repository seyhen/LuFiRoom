"""Le lustre de rotin : coupole tressée (jonc vertical, liens horizontaux), bord roulé, chapeau de laiton, cordon et rosace. L'ampoule reste
en TSX. Repère : le centre du bord de la coupole."""
from _lib import *

reset()
RA, RD, RL = 0xd6b27c, 0xa87c48, 0xe6c896
prof = [(0.05, 0.27), (0.12, 0.262), (0.2, 0.225), (0.265, 0.155), (0.3, 0.075), (0.31, 0.0)]
hollow('coque', [(0.3, 0.0), (0.29, 0.075), (0.255, 0.15), (0.193, 0.215), (0.115, 0.252), (0.03, 0.26), (0.03, 0.25), (0.112, 0.242), (0.186, 0.206), (0.246, 0.144), (0.281, 0.073), (0.291, 0.0), (0.3, 0.0)][::-1], (0, 0, 0), RD, seg=36)
for i in range(30):
    a = i / 30 * math.tau
    sweep('jonc', [(math.cos(a) * r, y, math.sin(a) * r) for r, y in prof], 0.0095, RA if i % 2 else RL, seg=5, sub=2)
for y, r in ((0.045, 0.312), (0.11, 0.29), (0.17, 0.258), (0.222, 0.207), (0.256, 0.138)):
    for d in (-0.009, 0.009):
        torus('lien', r + 0.004, 0.0085, (0, y + d, 0), RD if d > 0 else RA, seg=40, minor=5)
torus('bord', 0.306, 0.02, (0, -0.004, 0), RL, seg=40, minor=8)
for i in range(20):
    a = i / 20 * math.tau
    put(torus('ligature', 0.022, 0.006, (0, 0, 0), RD, seg=10, minor=4), (math.cos(a) * 0.306, -0.004, math.sin(a) * 0.306), PI / 2, 0, -a)
lathe('chapeau', [(0.001, 0), (0.06, 0), (0.05, 0.03), (0.025, 0.045), (0.018, 0.08), (0.001, 0.08)], (0, 0.262, 0), BRASS, seg=20)
cyl('cordon', 0.0095, 0.74, (0, 0.7, 0), INK, seg=8)
lathe('rosace', [(0.001, 0), (0.02, 0), (0.05, 0.02), (0.055, 0.035), (0.001, 0.036)], (0, 1.045, 0), BRASS, seg=20)
savev('pendant', ao_dist=0.06)

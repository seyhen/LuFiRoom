"""Le tapis de tartan, deuxième passe : une dalle de laine épaisse (5 cm) aux bords très ronds, un boudin de galon bordeaux sur les quatre côtés,
de grosses franges nouées par paquets (au lieu de 84 brins fins), une grosse pelote qui a roulé. Le tartan reste peint sur un plan à 5,8 cm."""
from deco import *

def tassel(pos, rot, col, head, k=1.0):
    """Un gland de laine : tête ronde de couleur, collier, jupe évasée. Pend le long de +y local (rot l'oriente)."""
    skirt = [(0.0001, 0.026), (0.018, 0.03), (0.03, 0.05), (0.04, 0.085), (0.042, 0.115), (0.034, 0.128), (0.0001, 0.12)]
    lathe('gland_jupe', [(r * k, y * k) for r, y in skirt], pos, col, rot=rot, seg=10)
    ell('gland_tete', (0.026 * k, 0.026 * k, 0.026 * k), pos, head, rot=rot, seg=10)
    torus('gland_collier', 0.02 * k, 0.006 * k, pos, head, rot=rot, seg=12, minor=5)

NAVY, WINE, WOOL, MUSTARD = 0x1d2f63, 0x9a2a3a, 0xfff1d8, 0xe0a52e
reset()
rbox('dalle', (1.75, 0.05, 2.6), (0, 0.025, 0), NAVY, r=0.024, seg=5)
for s in (-1, 1):
    rbox('galon', (0.05, 0.022, 2.57), (s * 0.85, 0.06, 0), WINE, r=0.01, seg=4)
    rbox('ourlet', (1.6, 0.022, 0.04), (0, 0.06, s * 1.28), WINE, r=0.01, seg=4)
    for g in range(9):
        x = -0.72 + g * 1.44 / 8
        tassel((x, 0.03, s * 1.31), (s * math.pi / 2, 0, 0), WOOL, WINE, 1.15)
ell('pelote', (0.085, 0.085, 0.085), (0.42, 0.145, 0.78), MUSTARD, seg=16)
tube('fil', [(0.42, 0.062, 0.86), (0.37, 0.062, 0.94), (0.28, 0.062, 0.98), (0.2, 0.062, 0.95), (0.1, 0.062, 1.04)], 0.011, MUSTARD, seg=6)
for a in (0.4, 1.4, 2.4):
    torus('tour', 0.082, 0.007, (0.42, 0.145 + (a - 1.4) * 0.03, 0.78), WINE, rot=(a * 0.9, a, 0.6), seg=24, minor=5)
kinds(dalle='knit', gland='knit', pelote='knit', fil='knit', tour='knit', galon='leather', ourlet='leather')
print(save('rug', bake=256))

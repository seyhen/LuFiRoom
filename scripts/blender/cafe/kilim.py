"""Le tapis rond, deuxième passe : galette épaisse (3 cm), jonc de bord gros, grosses franges. Dessus plat à 3,2 cm (UV calculés dans le TSX)."""
from deco import *

WHITE = 0xffffff

def tassel(pos, rot, col, head, k=1.0):
    """Un gland de laine : tête ronde de couleur, collier, jupe évasée. Pend le long de +y local (rot l'oriente)."""
    skirt = [(0.0001, 0.026), (0.018, 0.03), (0.03, 0.05), (0.04, 0.085), (0.042, 0.115), (0.034, 0.128), (0.0001, 0.12)]
    lathe('gland_jupe', [(r * k, y * k) for r, y in skirt], pos, col, rot=rot, seg=10)
    ell('gland_tete', (0.026 * k, 0.026 * k, 0.026 * k), pos, head, rot=rot, seg=10)
    torus('gland_collier', 0.02 * k, 0.006 * k, pos, head, rot=rot, seg=12, minor=5)

NAVY, WINE, WOOL, MUSTARD = 0x1d2f63, 0x9a2a3a, 0xfff1d8, 0xe0a52e
reset()
lathe('galette', [(0.0001, 0.002), (0.95, 0.002), (0.99, 0.012), (0.99, 0.024), (0.962, 0.032), (0.0001, 0.032)], (0, 0, 0), WHITE, seg=72)
torus('jonc', 0.983, 0.011, (0, 0.017, 0), WHITE, seg=72, minor=8)
for i in range(24):
    a = i / 24 * math.tau + 0.03
    tassel((math.cos(a) * 0.99, 0.018, math.sin(a) * 0.99), (0, -a, -math.pi / 2), 0xfff1d8, 0x9a2a3a, 1.2)
print(save('kilim'))

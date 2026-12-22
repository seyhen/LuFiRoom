"""Le cadre d'un hublot (repère du hublot : son centre à l'origine, le mur en z = 0, la cabine vers +z) : un gros boudin d'ivoire en
stade autour de l'ouverture (0,6 × 0,86), une lèvre intérieure plus sombre qui s'enfonce vers la vitre, la fente du store en haut et
quatre vis. La vitre, la vue peinte et le store restent dans Hublot.tsx."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

IVORY, IVORY_D, ALU_D, SLOT = 0xe9e4d8, 0xcfc8b8, 0x9aa1ad, 0x6e6a62
W, H = 0.6, 0.86


def stadium(w, h, r, z, n=10):
    """un rectangle très arrondi (coins de rayon r), parcouru en sens direct, en points (x, y, z)"""
    pts = []
    cs = [(w / 2 - r, h / 2 - r, 0), (-(w / 2 - r), h / 2 - r, PI2), (-(w / 2 - r), -(h / 2 - r), PI), (w / 2 - r, -(h / 2 - r), 1.5 * PI)]
    for cx, cy, a0 in cs:
        for i in range(n):
            a = a0 + PI2 * i / (n - 1)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
    return pts


reset()
tube('cadre', stadium(W + 0.11, H + 0.11, W / 2 + 0.03, 0.045), 0.06, IVORY, seg=14, closed=True, steps=2)
tube('levre', stadium(W + 0.01, H + 0.01, W / 2 - 0.015, -0.03), 0.028, IVORY_D, seg=10, closed=True, steps=2)
# le fond entre les deux : une bande qui relie le boudin à la lèvre
tube('gorge', stadium(W + 0.05, H + 0.05, W / 2 + 0.005, 0.005), 0.04, IVORY, seg=10, closed=True, steps=2)
rbox('fente', (0.3, 0.02, 0.02), (0, H / 2 + 0.06, 0.1), SLOT, r=0.009, seg=2)
for sx in (-1, 1):
    for sy in (-1, 1):
        cyl('vis', 0.011, 0.01, (sx * (W / 2 + 0.045), sy * 0.2, 0.104), ALU_D, rot=(PI2, 0, 0), seg=10)
save('port', bake=256, normal=0.3, pattern=0.2)

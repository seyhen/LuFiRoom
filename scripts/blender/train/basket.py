"""Le panier d'osier du chat roux : paroi tressée épaisse, bourrelet, deux anses, plaid de laine au fond dont un coin dépasse du bord.
Le chat reste un composant. Repère : le pied du panier au centre."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
WICK, WICK_D, WICK_L, WICK_IN = 0xc89a62, 0x9a7444, 0xdeb47c, 0xb28a54
PLAID, PLAID_D, ROSE = 0xd9c9a8, 0xb8a47c, 0xd9536a
PI2 = math.pi / 2
reset()
lathe('coque', [(0.001, 0), (0.3, 0), (0.335, 0.02), (0.36, 0.1), (0.395, 0.185), (0.41, 0.2), (0.4, 0.22), (0.37, 0.215), (0.352, 0.19), (0.325, 0.1), (0.3, 0.05), (0.001, 0.045)], (0, 0, 0), WICK, seg=36, kind='knit')
for y, c in ((0.055, WICK_D), (0.11, WICK_L), (0.16, WICK_D)):
    r = 0.3 + (y - 0.02) * 0.5
    torus('rang', r + 0.012, 0.018, (0, y, 0), c, seg=36, minor=6, kind='knit')
torus('bourrelet', 0.396, 0.03, (0, 0.205, 0), WICK_L, seg=36, minor=8, kind='knit')
for i in range(20):
    a = math.tau * i / 20
    r = 0.37
    rbox('tige', (0.03, 0.15, 0.03), (r * math.cos(a), 0.12, r * math.sin(a)), WICK_D if i % 2 else WICK_L, r=0.012, rot=(0, -a, 0), seg=2, kind='wood_v') if False else None
for s in (-1, 1):
    torus('anse', 0.075, 0.02, (s * 0.405, 0.155, 0), WICK_D, rot=(PI2, 0, s * PI2 if False else 0), seg=14, minor=6, kind='knit')
# le plaid au fond, bord plié, un coin qui retombe sur le rebord
cyl('plaid', 0.34, 0.05, (0, 0.07, 0), PLAID, seg=28, kind='knit')
torus('plaid_pli', 0.33, 0.028, (0, 0.1, 0), PLAID_D, seg=28, minor=6, kind='knit')
rbox('coin', (0.2, 0.025, 0.14), (0.33, 0.24, 0.16), PLAID, r=0.012, rot=(0.35, 0.5, -0.3), seg=3, kind='knit')
rbox('coin_raye', (0.2, 0.027, 0.03), (0.33, 0.242, 0.1), ROSE, r=0.01, rot=(0.35, 0.5, -0.3), seg=2, kind='knit')
print('basket', export(OUT + 'basket.glb', bake=BK(256), normal=0.5, pattern=0.35))

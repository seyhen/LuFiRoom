"""La palissade de bambou au fond de la cour (repère du monde de la pièce, z -3,12) : des chaumes serrés à nœuds en bourrelet, coupés
au-dessus d'un nœud (le creux sombre se voit), verts et blonds mêlés, trois lisses horizontales en demi-bambou et les ligatures de corde
noire nouées en croix (yotsume-gaki)."""
from _lib import *

reset()
GREEN, DRY, DRY_D, NODE_G = 0x9fb45e, 0xcdb27a, 0xb8995e, 0x86a04c
xs = [x for x in (-1.92 + i * 0.1 for i in range(52)) if x < 3.18]
for i, x in enumerate(xs):
    h = 2.05 + (i % 3) * 0.04
    y0 = 1.02 + (i % 3) * 0.02 - h / 2
    r = 0.044 + (i % 5) * 0.002
    green = i % 4 == 0
    # un chaume : profil tourné avec un bourrelet à chaque nœud (tous les 0,34 environ, décalés d'un chaume à l'autre)
    prof = [(0.0001, 0), (r, 0)]
    k = 0.12 + (i * 0.07) % 0.2
    while k < h - 0.12:
        prof += [(r, k - 0.03), (r * 1.13, k - 0.006), (r * 1.13, k + 0.006), (r, k + 0.025)]
        k += 0.34
    # coupé en biais au-dessus du dernier nœud : le bord, puis le creux
    prof += [(r, h), (r * 0.72, h + 0.004), (r * 0.72, h - 0.03), (0.0001, h - 0.03)]
    lathe('chaume', prof, (x, y0, -3.12), GREEN if green else (DRY if i % 3 else DRY_D), seg=8, kind='wood_v')
# les trois lisses et leurs ligatures en croix
for y in (0.45, 1.15, 1.85):
    cyl('lisse', 0.032, 5.12, (0.62, y, -3.04), DRY_D, rot=(0, 0, PI2), seg=10, bevel=0.01, kind='wood_v')
    for x in (-1.4, -0.4, 0.6, 1.6, 2.6):
        for a in (0.7, -0.7):
            rbox('ligature', (0.016, 0.11, 0.012), (x, y, -2.998), INK, r=0.005, rot=(0, 0, a), seg=1, kind='fabric')
        ell('noeud', (0.018, 0.018, 0.014), (x, y, -2.99), INK, seg=8)
save('fence', bake=256)

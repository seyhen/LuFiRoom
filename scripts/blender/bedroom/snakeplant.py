"""La sansevière (repère de SnakePlant.tsx : le pied du pot à l'origine, groupe posé en (3, 0, -1,7)).
Pot menthe à lèvre crème, terre et galets, sept lames épaisses barrées de vagues claires et bordées d'un liseré beurre."""
from _lib import *
import math

reset()
# le pot : un gobelet évasé à lèvre roulée crème, bande lilas ; la terre est un peu sous le bord
prof = [(0.001, 0), (0.15, 0), (0.158, 0.012), (0.18, 0.2), (0.19, 0.31), (0.19, 0.32), (0.174, 0.32), (0.172, 0.3), (0.16, 0.2), (0.001, 0.2)]
lathe('pot', prof, (0, 0, 0), MINT_L, seg=40, bevel=0.0)
torus('pot_levre', 0.182, 0.016, (0, 0.318, 0), CREAM, seg=40, minor=8)
torus('pot_bande', 0.175, 0.012, (0, 0.1, 0), LILAC, seg=40, minor=6)
cyl('terre', 0.165, 0.03, (0, 0.265, 0), 0x5a4046, seg=28, kind='stone')
for x, z, r in ((0.09, 0.07, 0), (-0.1, 0.06, 1.0), (0.05, -0.11, 2.0)):
    ell('galet', (0.028, 0.016, 0.022), (x, 0.285, z), CREAM, rot=(0, r, 0), seg=10)

def blade_outline(w, h):
    def bez(p0, p1, p2, p3, n=8):
        return [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)) for t in [i / n for i in range(n)]]
    pts = [(-w * 0.32, 0)]
    pts += bez((-w * 0.32, 0), (-w * 0.62, h * 0.32), (-w * 0.5, h * 0.72), (-w * 0.14, h * 0.95))[1:]
    pts += [(-w * 0.07, h * 1.0), (0, h * 1.015), (w * 0.07, h * 1.0)]
    pts += bez((w * 0.14, h * 0.95), (w * 0.5, h * 0.72), (w * 0.62, h * 0.32), (w * 0.32, 0))
    pts += [(w * 0.32, 0)]
    # on retire les doublons éventuels
    out = []
    for p in pts:
        if not out or math.hypot(p[0] - out[-1][0], p[1] - out[-1][1]) > 1e-4:
            out.append(p)
    return out

# [hauteur, largeur, azimut, inclinaison vers l'extérieur, décalage du pied]
BLADES = [(0.92, 0.15, 0.4, 0.06, 0.0), (0.8, 0.14, 2.3, 0.12, 0.05), (0.74, 0.13, 4.4, 0.14, 0.06), (0.66, 0.13, 1.2, 0.2, 0.08), (0.6, 0.12, 3.3, 0.22, 0.08), (0.55, 0.12, 5.4, 0.24, 0.09), (0.42, 0.11, 0.1, 0.3, 0.1)]
T = 0.034
for i, (h, w, a, tilt, r) in enumerate(BLADES):
    lean = 0.05 + tilt * 0.2
    g = Grp((math.cos(a) * r, 0.24, math.sin(a) * r), -a + PI2)
    # la lame, tournée vers l'extérieur (le groupe tourne de -a + 90°) puis inclinée de `tilt` autour de x
    rot = g.r((tilt, 0, 0))
    bend = lambda x, y, h=h, lean=lean: lean * (y / h) ** 2
    def paint(x, y, z, h=h, i=i):
        wave = math.sin(x / 0.03 + y / 0.045 * 2 + i) * 0.5 + 0.5
        band = (y / 0.28 + 0.35 * math.sin(x / 0.05 + i)) % 1.0
        return 0x2f7d5c if band < 0.55 else (0x78be90 if wave > 0.5 else 0x5fae80)
    flat_shape('lame', blade_outline(w, h), [], T, 0x2f7d5c, pos=g.p((0, 0, 0)), rot=rot, bevel=0.008, kind='leather', cuts=1, bend=bend, paint=paint)
    flat_shape('lame_liseré', blade_outline(w + 0.018, h + 0.014), [], T * 0.55, 0xe9d27a, pos=g.p((0, -0.006, 0)), rot=rot, bevel=0.004, kind='leather', cuts=1, bend=bend)
finish('snakeplant', 256)

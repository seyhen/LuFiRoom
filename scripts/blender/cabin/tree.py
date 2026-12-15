"""Le sapin de Noël : quatre étages en jupe lobée (même profil que les lobes du TSX : la guirlande et les ampoules suivent la surface : un flanc lisse), tronc, jupe de feutre à pompons. Origine : le pied du tronc, au centre du sapin. Étoile, boules, guirlande, ampoules, halos : ChristmasTree.tsx."""
from _lib import *
reset()
TIERS = [(0.52, 0.98, 0.8, 0.3), (0.86, 0.8, 0.74, 0.24), (1.28, 0.62, 0.66, 0.18), (1.66, 0.44, 0.66, 0.0)]
LIP, LOBES, DROP = 0.09, 7, 0.14
COLS = [0x38866a, 0x419473, 0x4aa07f, 0x58ad8c]
bez = lambda a, b, c, d, u: (1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c + u ** 3 * d
flank = lambda r, h, top, u: (bez(r, r * 0.92, top + (r - top) * 0.35, top, u), bez(LIP, LIP + (h - LIP) * 0.35, h * 0.85, h, u))
for k, (y0, r, h, top) in enumerate(TIERS):
    pts = [(0.001, 0), (r * 0.7, 0.005)]
    for i in range(1, 6):
        a = -PI2 + i / 5 * PI2
        pts.append((r - LIP + math.cos(a) * LIP, LIP + math.sin(a) * LIP))
    for i in range(1, 15):
        x, y = flank(r, h, top, i / 14)
        pts.append((max(x, 0.001), y))
    if top > 0:
        pts.append((0.001, h))
    o = lathe('etage', pts, (0, y0, 0), COLS[k], seg=56)
    ph = k * 0.55
    for v in o.data.vertices:
        x, y, z = v.co.x, v.co.z, -v.co.y  # repère three
        if math.hypot(x, z) < r * 0.8:
            continue
        l = 0.5 + 0.5 * math.cos(math.atan2(z, x) * LOBES + ph)
        f = max(0, 1 - y / (h * 0.5))
        kk = 1 + 0.1 * l * f
        x, y, z = x * kk, y - DROP * l * l * f, z * kk
        v.co = Vector((x, -z, y))
cyl('tronc', 0.13, 0.62, (0, 0.31, 0), 0x6f4b38, r_top=0.11, seg=16, kind='wood')
# la jupe de feutre : crème bordée, canneberge au centre, un galon doré, des pompons
lathe('jupe', [(0.001, 0.0), (0.84, 0.0), (0.96, 0.0), (0.97, 0.018), (0.93, 0.03), (0.84, 0.04), (0.001, 0.045)], (0, 0, 0), WOOL, seg=56, kind='fabric')
lathe('jupe_c', [(0.001, 0.047), (0.8, 0.047), (0.84, 0.05), (0.001, 0.056)], (0, 0, 0), 0xd25c72, seg=56, kind='fabric')
torus('galon', 0.82, 0.012, (0, 0.056, 0), GOLD, seg=56, minor=6)
for i in range(16):
    a = i / 16 * TAU
    ell('pompon', (0.04, 0.035, 0.04), (math.cos(a) * 0.95, 0.04, math.sin(a) * 0.95), 0xd25c72 if i % 2 else WOOL, seg=10)
save('tree', bake=512, normal=0.4, pattern=0.1, bake_ao=0.3)

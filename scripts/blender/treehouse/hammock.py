"""Le hamac de la cabane (repère de Hammock.tsx : l'attache du tronc à l'origine, l'axe du hamac le long de +x, portée 3,534).
Toile de coton écru rayée (terracotta, moutarde, vert mousse), ourlets roulés, deux barres d'écartement à franges, un gros coussin
moutarde et sa taie de lin, un plaid terracotta plié à franges, un livre ouvert retourné. Les cordes et les anneaux restent dans le TSX."""
from _lib import *

SPAN = math.hypot(0.49, 3.5)
F0, F1, END_Y, LOW, HALF = 0.62, SPAN - 0.62, -0.4, -0.88, 0.4
reset()


def yAt(x):
    u = (x - F0) / (F1 - F0)
    return END_Y + (LOW - END_Y) * (1 - (2 * u - 1) ** 2)


def slope(x):
    return (yAt(x + 0.01) - yAt(x - 0.01)) / 0.02


def cloth(u, v, lift=0.0, vv=None):
    """u le long (0..1), v en travers (0..1) -> point du dessus de la toile."""
    x = F0 + (F1 - F0) * u
    s = math.sin(math.pi * u)
    t = v * 2 - 1
    w = HALF * (0.72 + 0.28 * s)
    # de petits plis en long, qui suivent les rayures
    ripple = 0.006 * math.sin(t * 9 + u * 3) * s
    return (x, yAt(x) + 0.26 * s * t * t + 0.02 * (1 - s) * t * t + lift + ripple, t * w * (1 - 0.12 * s * t * t))


CREAM = 0xf4e9d2
ribbon('toile', lambda u, v: cloth(u, v), 44, 16, 0.014, CREAM, kind='fabric')
# les rayures, en relief léger : (début, largeur, couleur) comme la toile peinte d'avant
BANDS = [(0.08, 0.05, 0xc9643f), (0.16, 0.025, 0xe2a93e), (0.30, 0.06, 0x6f8f4a), (0.46, 0.03, 0xc9643f), (0.54, 0.03, 0xc9643f), (0.64, 0.06, 0x6f8f4a), (0.78, 0.025, 0xe2a93e), (0.86, 0.05, 0xc9643f)]
for v0, w, c in BANDS:
    ribbon('rayure', lambda u, v, v0=v0, w=w: cloth(u, v0 + w * v, 0.006), 44, 3, 0.008, c, kind='fabric')

# l'ourlet roulé de chaque bord long, et les coutures des bouts
for v in (0.0, 1.0):
    tube('ourlet', [cloth(i / 40, v, 0.004) for i in range(41)], 0.017, 0xe6d7b4, seg=8, kind='fabric')

# les deux barres d'écartement (bois sombre, bouts arrondis) et leurs franges de coton
for x in (F0 - 0.02, F1 + 0.02):
    y = yAt(x) + 0.02
    cyl('barre', 0.024, HALF * 2 + 0.12, (x, y, 0), PLANK_D, rot=(PI2, 0, 0), seg=14, bevel=0.01, kind='wood')
    for k in range(-5, 6):
        z = k * 0.07
        sx = -1 if x < SPAN / 2 else 1
        cyl('frange', 0.011, 0.11, (x + sx * 0.015, y - 0.07, z), 0xeadcb8, r_top=0.004, seg=6, kind='knit')
        ell('noeud', (0.014, 0.012, 0.014), (x + sx * 0.015, y - 0.015, z), 0xd9c9a3, seg=8)

# le gros coussin moutarde côté branche (la tête), couché dans la pente
xc = F1 - 0.45
g = Grp((xc, yAt(xc) + 0.075, 0), rz=math.atan(slope(xc)))
rbox('coussin', (0.34, 0.14, 0.42), g.p((0, 0, 0)), MUSTARD, r=0.06, seg=6, rot=g.r(), kind='fabric')
rbox('taie', (0.27, 0.02, 0.33), g.p((0, 0.066, 0)), LINEN, r=0.01, seg=3, rot=g.r(), kind='fabric')
ell('bouton', (0.018, 0.01, 0.018), g.p((0, 0.082, 0)), MUSTARD_D, rot=g.r(), seg=10)
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('gland', (0.014, 0.014, 0.014), g.p((sx * 0.175, 0.0, sz * 0.215)), TERRA, seg=8)
# une trace d'usage : un pli sombre au coin
rbox('pli', (0.2, 0.012, 0.012), g.p((0, 0.075, 0.1)), MUSTARD_D, r=0.005, seg=2, rot=g.r(), kind='fabric')

# le plaid terracotta plié en deux, jeté en travers du fond : il épouse la toile (une toile épaisse qui suit sa courbe), rayures
# moutarde et crème sur les bords, franges aux deux bouts
xm = (F0 + F1) / 2 - 0.3
ua, ub = (xm - 0.25 - F0) / (F1 - F0), (xm + 0.25 - F0) / (F1 - F0)
va, vb = 0.13, 0.87
pl = lambda u, v, l: cloth(ua + (ub - ua) * u, va + (vb - va) * v, l)
ribbon('plaid', lambda u, v: pl(u, v, 0.046), 14, 14, 0.04, BLANKET, kind='knit', bevel=0.012)
ribbon('plaid_haut', lambda u, v: pl(0.04 + 0.9 * u, 0.05 + 0.9 * v, 0.074), 12, 12, 0.025, 0xd0714e, kind='knit', bevel=0.008)
for u0, w, c in ((0.62, 0.07, MUSTARD), (0.76, 0.045, LINEN)):
    ribbon('plaid_bande', lambda u, v, u0=u0, w=w: pl(u0 + w * u, 0.06 + 0.88 * v, 0.086), 3, 12, 0.008, c, kind='knit')
for sx in (0.0, 1.0):
    for k in range(0, 15):
        p = pl(sx, k / 14, 0.03)
        cyl('plaid_frange', 0.007, 0.07, (p[0] + (0.035 if sx else -0.035), p[1] - 0.005, p[2]), 0xe6d7b4, r_top=0.003, seg=5, rot=(0, 0, PI2), kind='knit')

# le livre ouvert, retourné sur le plaid : deux plats en toit, les pages dessous, un ruban
xb = (F0 + F1) / 2 + 0.32
g = Grp((xb, yAt(xb) + 0.06, -0.08), ry=0.4, rz=math.atan(slope(xb)))
for k in (-1, 1):
    rbox('livre_couv', (0.17, 0.014, 0.13), g.p((0, 0.02, k * 0.06)), COVER, r=0.005, seg=3, rot=g.r((k * 0.28, 0, 0)), kind='leather')
rbox('livre_pages', (0.14, 0.035, 0.02), g.p((0, -0.005, 0)), PAPER, r=0.008, seg=3, rot=g.r())
rbox('livre_dos', (0.17, 0.02, 0.014), g.p((0, 0.045, 0)), 0x3b5530, r=0.006, seg=3, rot=g.r(), kind='leather')

finish('hammock', 512)

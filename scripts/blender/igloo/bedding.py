"""Le couchage de la banquette, dans le repère du groupe de `Bedding` (Props.tsx : centre du tapis, x le long de la banquette, +z côté
pièce) : le tapis de mousse à côtes, le sac de couchage momie rouille (neuf boudins gonflés, coutures sombres, fermeture éclair et sa
tirette sur le flanc, un écusson cousu), le pied arrondi, la capuche doublée de flanelle à carreaux et son cordon à deux arrêts, l'oreiller
de laine, la couverture de laine rayée jetée sur les pieds (bord à pompons), et posés dessus le livre ouvert retourné et la frontale.
La peau de mouton dessous est un autre modèle (hide.py)."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
PAD, PAD_D, RUBBER = 0x3f8a8a, 0x2f7070, 0x2a2a2e
BAG_C, SEAM, ZIP = 0xc4552e, 0x8a3018, 0x3a3434
RED, CREAM, TEAL = 0xb83a32, 0xeee4d0, 0x2f5a6a
BOOK, PAGES = 0x2f5a6a, 0xf6efe0
reset()

# le tapis de mousse, ses côtes en travers, ses coins un peu relevés
rbox('tapis', (1.42, 0.03, 0.6), (0, 0.015, 0), PAD, r=0.012, seg=3, kind='fabric')
for k in range(11):
    rbox('cote', (0.07, 0.018, 0.58), (-0.62 + k * 0.124, 0.034, 0), PAD_D if k % 2 else PAD, r=0.008, seg=3, kind='fabric')

# le sac : un boudin qui s'élargit des pieds aux épaules, chaque boudin gonflé entre deux coutures
X0, X1, Y = -0.6, 0.5, 0.08
UP, DOWN = 0.62, 0.3
def bag_r(u):
    return (0.13 + 0.07 * min(1, u / 0.75) ** 0.8 - 0.012 * max(0, (u - 0.85) / 0.15)) * (1 + 0.07 * math.sin(math.pi * 9 * u) ** 2)
def bag_top(x, z=0.0):
    r = bag_r((x - X0) / (X1 - X0))
    return Y + UP * r * math.sqrt(max(0.0, 1 - (z / r) ** 2))
pts = [(X0 + (X1 - X0) * t, Y, 0) for t in (0, 0.25, 0.5, 0.75, 1)]
sac = puff('sac', pts, bag_r, BAG_C, up=UP, down=DOWN, n=108, radial=28, kind='fabric')
def paint_bag(p, c):
    u = (p.x - X0) / (X1 - X0)
    seam = abs(math.sin(math.pi * 9 * u))
    if seam < 0.45 and 0.02 < u < 0.98:
        return mix(BAG_C, SEAM, 0.85 * (1 - seam / 0.45))
    # la fermeture éclair : un ruban sombre sur le flanc côté pièce, à mi-hauteur
    if p.z > 0 and abs(p.y - Y) < 0.014 and u > 0.12:
        return ZIP
    # le nylon plus clair sur le dessus (la lumière l'a passé)
    if p.y > Y + 0.08:
        return mix(BAG_C, 0xd86a3e, min(1, (p.y - Y - 0.08) / 0.05))
    return None
repaint(sac, paint_bag)
# le pied arrondi
ell('pied', (0.085, 0.08, 0.13), (X0 - 0.005, Y + 0.008, 0), BAG_C, seg=20, kind='fabric')
# la tirette de la fermeture, au bout de la glissière côté caméra
z_side = bag_r(0.8) + 0.004
rbox('tirette', (0.05, 0.024, 0.01), (0.36, Y + 0.004, z_side + 0.005), STEEL_D, r=0.004, seg=2, rot=(-0.4, 0, 0), kind='metal')
# un écusson cousu sur le dessus, près des épaules : un rond crème brodé d'un flocon bleu (l'expédition)
ell('ecusson', (0.05, 0.012, 0.05), (0.28, bag_top(0.28) - 0.004, 0.0), CREAM, seg=20, kind='fabric')
for k in range(3):
    a = k * math.pi / 3
    rbox('flocon', (0.06, 0.006, 0.008), (0.28, bag_top(0.28) + 0.008, 0.0), TEAL, r=0.003, seg=1, rot=(0, a, 0))

# la capuche : un dôme arrondi au bout, son ouverture doublée de flanelle, le cordon et ses deux arrêts, l'oreiller de laine
ell('capuche', (0.17, 0.16, 0.215), (0.56, Y + 0.075, 0), BAG_C, seg=28, kind='fabric')
torus_r = ell('bourrelet', (0.06, 0.07, 0.17), (0.5, Y + 0.17, 0), mix(BAG_C, SEAM, 0.3), rot=(0, 0, 0.5), seg=20, kind='fabric')
flan = ell('flanelle', (0.11, 0.05, 0.15), (0.565, Y + 0.2, 0), CREAM, rot=(0, 0, 0.3), seg=24, kind='fabric')
def paint_plaid(p, c):
    a = (p.x * 60) % 2 < 0.55
    b = (p.z * 60) % 2 < 0.55
    if a and b:
        return mix(CREAM, RED, 0.85)
    if a or b:
        return mix(CREAM, RED, 0.5)
    return None
repaint(flan, paint_plaid)
ell('oreiller', (0.085, 0.045, 0.115), (0.585, Y + 0.225, 0), 0xe9e2d2, rot=(0, 0, 0.3), seg=20, kind='knit')
for s in (-1, 1):
    cyl('arret', 0.016, 0.034, (0.425, Y + 0.11, s * 0.205), RUBBER, rot=(s * 0.6, 0, 0.3), seg=12, bevel=0.005)

# la couverture de laine rouge rayée, jetée sur les pieds : une demi-coque qui retombe jusqu'au tapis
U1 = 0.4
cx0, cx1 = X0 - 0.05, X0 + (X1 - X0) * U1
def drape_r(u):
    return bag_r(u * U1) + 0.035
dpts = [(cx0 + (cx1 - cx0) * t, Y, 0) for t in (0, 0.25, 0.5, 0.75, 1)]
cov = puff('couverture', dpts, drape_r, RED, up=UP * 1.05, down=1.0, n=36, radial=26, phi0=-0.5, phi1=math.pi + 0.5, thick=0.012, kind='knit')
def paint_drape(p, c):
    u = (p.x - cx0) / (cx1 - cx0)
    for a, b in ((0.18, 0.3), (0.62, 0.74)):
        if a <= u <= b:
            m = (a + b) / 2
            return TEAL if abs(u - m) < (b - a) * 0.13 else CREAM
    return None
repaint(cov, paint_drape)
# les pompons du bord (côté pièce et côté mur), épais et de la couleur du tissu
for k in range(5):
    x = cx0 + 0.04 + k * (cx1 - cx0 - 0.08) / 4
    r = drape_r((x - cx0) / (cx1 - cx0))
    for s in (-1, 1):
        ell('pompon', (0.024, 0.022, 0.024), (x, 0.045, s * (r + 0.012)), CREAM if k % 2 else RED, seg=10, kind='knit')

# le livre ouvert, retourné sur le sac (le dos en l'air, les pages en tente)
BX = 0.04
by = bag_top(BX) + 0.014
R = eul(0, 0.4, 0)
C = Vector((BX, by, 0.0))
for sd in (-1, 1):
    Rs = R @ eul(0, 0, sd * -0.2)
    place(rbox('couv', (0.165, 0.014, 0.23), (0, 0, 0), BOOK, r=0.006, seg=2, kind='leather'), tuple(C + R @ Vector((sd * 0.08, 0.012, 0))), Rs)
    place(rbox('pages', (0.15, 0.02, 0.21), (0, 0, 0), PAGES, r=0.005, seg=2), tuple(C + R @ Vector((sd * 0.075, -0.003, 0))), Rs)
place(cyl('dos', 0.016, 0.234, (0, 0, 0), BOOK, seg=12, kind='leather'), tuple(C + R @ Vector((0, 0.026, 0))), R @ eul(math.pi / 2, 0, 0))
# le signet de tissu qui pend
place(rbox('signet', (0.012, 0.004, 0.08), (0, 0, 0), RED, r=0.002, seg=1), tuple(C + R @ Vector((0.01, 0.0, 0.14))), R @ eul(0.5, 0, 0))

# la frontale posée à plat : son bandeau élastique, le boîtier orange, la lentille (vers la pièce)
HX, HZ = 0.24, -0.07
hy = bag_top(HX, HZ) + 0.004
RH = eul(0, -0.5, 0)
H = Vector((HX, hy, HZ))
place(torus('bandeau', 0.065, 0.014, (0, 0, 0), 0x2a2a2e, seg=28, minor=8, kind='fabric'), tuple(H), RH @ eul(0, 0, 0))
place(rbox('boitier', (0.08, 0.05, 0.055), (0, 0, 0), ORANGE, r=0.016, seg=3), tuple(H + RH @ Vector((0.075, 0.02, 0))), RH)
place(cyl('lentille', 0.019, 0.012, (0, 0, 0), 0xfff4dc, seg=16, bevel=0.003), tuple(H + RH @ Vector((0.118, 0.022, 0))), RH @ eul(0, 0, math.pi / 2))
place(torus('bague', 0.02, 0.004, (0, 0, 0), STEEL_D, seg=16, minor=6), tuple(H + RH @ Vector((0.122, 0.022, 0))), RH @ eul(0, 0, math.pi / 2))

n = export(os.path.join(OUT, 'bedding.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.35)
print('bedding', n)

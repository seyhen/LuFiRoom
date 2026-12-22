"""La charpente de la cabane (repère de la pièce, d'après Deck.tsx et layout.ts) : solives et poutres maîtresses sous le plancher
(boulons, équerres), garde-corps de planches du fond et de droite (clous, bouts arrondis, teintes qui alternent), garde-corps de
gauche (poteaux, lisses), poteaux et chapeaux, mains courantes de corde du devant avec leurs ligatures et les fanions de laine,
poteaux et pannes du toit, chevrons, planches de rive du toit, collier de mousse du tronc sur le toit, nœud de l'échelle.
Le plancher (planches peintes), la rive peinte et les bardeaux du toit restent dans le TSX."""
from _lib import *
reset()
X0, X1, Z0, Z1 = -3.1, 3.0, -3.1, 3.0
TX, TZ, TR = -2.05, -2.2, 0.42
BZ0, BZ1, LZ0, LZ1 = -1.95, -1.15, 0.55, 1.55
RX0, RX1, RZ0, RZ1, YB, YF = -3.35, 1.6, -3.35, -1.3, 3.45, 3.0
roofY = lambda z: YB + (z - RZ0) / (RZ1 - RZ0) * (YF - YB)
RIDGE = 0xb4603e
r = rng(3)


def plank(name, size, pos, color, kind='wood_v', rot=(0, 0, 0)):
    return rbox(name, size, pos, color, r=min(0.02, min(size) * 0.35), seg=2, rot=rot, kind=kind)


def nails(x, y, z, axis, n=2, gap=0.08):
    for k in range(n):
        o = (k - (n - 1) / 2) * gap
        p = (x + (o if axis == 'x' else 0), y, z + (o if axis == 'z' else 0))
        ell('clou', (0.009, 0.009, 0.009), p, IRON, seg=6)


def post(x, z, h=0.95):
    rbox('poteau', (0.12, h, 0.12), (x, h / 2, z), BEAM, r=0.03, seg=3, kind='wood_v')
    rbox('chapeau', (0.16, 0.045, 0.16), (x, h + 0.012, z), PLANK_D, r=0.018, seg=3, kind='wood')
    ell('chapeau_bosse', (0.05, 0.022, 0.05), (x, h + 0.035, z), PLANK_D, seg=10)
    # une ligature de corde au pied du chapeau
    for k in range(2):
        torus('ligature', 0.082, 0.01, (x, h - 0.06 - k * 0.022, z), ROPE, seg=16, minor=5, kind='knit')


# sous le plancher : solives (leurs bouts dépassent devant), poutres maîtresses, boulons
for x in (-2.3, -0.8, 0.7, 2.2):
    rbox('solive', (0.14, 0.2, Z1 - Z0 + 0.3), (x, -0.3, (Z0 + Z1) / 2 + 0.1), BEAM, r=0.035, seg=3, kind='wood')
    ell('bout_solive', (0.05, 0.07, 0.01), (x, -0.3, Z1 + 0.25 + 0.002), 0xc8a070, seg=10)
for z in (-1.6, 1.4):
    rbox('poutre', (X1 - X0 + 0.3, 0.24, 0.18), ((X0 + X1) / 2 + 0.1, -0.52, z), BEAM, r=0.045, seg=3, kind='wood')
    for x in (-2.3, -0.8, 0.7, 2.2):
        cyl('boulon', 0.022, 0.2, (x, -0.42, z), IRON, rot=(PI2, 0, 0), seg=8, bevel=0.006)
        rbox('equerre', (0.16, 0.12, 0.012), (x, -0.4, z + 0.098), IRON, r=0.005, seg=2, kind='metal')

# le garde-corps du fond : planches debout, chacune son bout arrondi et ses deux clous ; lisse et main courante
for i in range(22):
    x = X0 + 0.2 + i * 0.27
    if abs(x - TX) < TR + 0.12:
        continue
    h = 0.82 + ((i * 7) % 3) * 0.02
    c = PLANK if i % 3 else PLANK_D
    plank('planche_fond', (0.22, h, 0.04), (x, 0.42 - 0.41 + h / 2, Z0 + 0.08), c)
    ell('bout', (0.11, 0.03, 0.02), (x, 0.01 + h, Z0 + 0.08), c, seg=10)
    nails(x, 0.3, Z0 + 0.105, 'x', 2, 0.1)
    nails(x, 0.7, Z0 + 0.105, 'x', 2, 0.1)
rbox('lisse_fond', (X1 - X0 - 0.2, 0.06, 0.05), ((X0 + X1) / 2, 0.22, Z0 + 0.13), PLANK_D, r=0.02, seg=2, kind='wood')
rbox('main_fond', (X1 - X0 - 0.2, 0.08, 0.14), ((X0 + X1) / 2, 0.9, Z0 + 0.08), BEAM, r=0.035, seg=3, kind='wood')

# le garde-corps de gauche
for z in (-1.3, 0.35, 2.0):
    post(X0 + 0.08, z)
rbox('main_gauche', (0.14, 0.08, Z1 - Z0 - 1.6), (X0 + 0.08, 0.97, (Z1 + Z0) / 2 + 0.55), BEAM, r=0.035, seg=3, kind='wood')
for y in (0.32, 0.62):
    rbox('lisse_gauche', (0.05, 0.07, Z1 - Z0 - 1.6), (X0 + 0.11, y, (Z1 + Z0) / 2 + 0.55), PLANK, r=0.02, seg=2, kind='wood')
# des croisillons entre les lisses (croix de Saint-André), entre les poteaux
for za, zb in ((-1.25, 0.3), (0.4, 1.95)):
    rod('croisillon', (X0 + 0.12, 0.34, za), (X0 + 0.12, 0.6, zb), 0.022, PLANK_D, seg=6, kind='wood')
    rod('croisillon', (X0 + 0.125, 0.6, za), (X0 + 0.125, 0.34, zb), 0.022, PLANK_D, seg=6, kind='wood')

# le garde-corps de droite, ouvert sur le pont de corde et sur l'échelle
for z in (Z0 + 0.1, BZ0, BZ1, LZ0 - 0.05, LZ1 + 0.05):
    post(X1 - 0.1, z)
for a, b in ((Z0 + 0.1, BZ0), (BZ1, LZ0 - 0.05)):
    rbox('main_droite', (0.14, 0.08, b - a + 0.1), (X1 - 0.1, 0.97, (a + b) / 2), BEAM, r=0.035, seg=3, kind='wood')
    rbox('lisse_droite', (0.05, 0.06, b - a), (X1 - 0.13, 0.2, (a + b) / 2), PLANK_D, r=0.02, seg=2, kind='wood')
for i in range(11):
    z = Z0 + 0.32 + i * 0.315
    if z + 0.1 > BZ0 - 0.06 and z - 0.1 < BZ1 + 0.06:
        continue
    c = PLANK if i % 4 else PLANK_D
    plank('planche_droite', (0.04, 0.78, 0.2), (X1 - 0.1, 0.44, z), c)
    ell('bout', (0.02, 0.03, 0.1), (X1 - 0.1, 0.83, z), c, seg=10)
    nails(X1 - 0.075, 0.3, z, 'z', 2, 0.09)
    nails(X1 - 0.075, 0.7, z, 'z', 2, 0.09)

# le devant : trois poteaux, deux mains courantes de corde qui pendent, leurs ligatures aux poteaux, et les fanions de laine
for x in (-0.05, X0 + 0.08, X1 - 0.1):
    post(x, Z1 - 0.1, 0.92)
runs = [((-3.0, 2.9), (-0.05, 2.9)), ((-0.05, 2.9), (2.9, 2.9)), ((2.9, 2.9), (2.9, LZ1 + 0.05))]
for y in (0.48, 0.86):
    for (a, b) in runs:
        tube('corde', sag((a[0], y, a[1]), (b[0], y, b[1]), 0.09, 20), 0.016, ROPE, seg=7, kind='knit')
    for (x, z) in ((-3.0, 2.9), (-0.05, 2.9), (2.9, 2.9)):
        torus('noeud_corde', 0.075, 0.016, (x, y, z), ROPE, seg=16, minor=6, kind='knit')
COLS = [TERRA, MUSTARD, GREEN, LINEN, BLANKET]
k = 0
for (a, b, n, skip) in (((-3.0, 2.9), (-0.05, 2.9), 11, (-0.05,)), ((-0.05, 2.9), (2.9, 2.9), 11, (-0.05, 2.9))):
    for i in range(n):
        u = (i + 0.5) / n
        x = a[0] + (b[0] - a[0]) * u
        if any(abs(x - s) < 0.2 for s in skip):
            continue
        y = 0.86 - 0.09 * 4 * u * (1 - u) - 0.012
        c = COLS[(k * 3) % 5]
        tilt = math.sin(k * 2.1) * 0.05
        flat_shape('fanion', [(-0.075, 0), (0.075, 0), (0.03, -0.12), (0.0, -0.19), (-0.03, -0.12)], [], 0.012, c, pos=(x, y, 2.9 - 0.035), rot=(0, 0, tilt), bevel=0, cuts=1, kind='fabric')
        # l'ourlet replié sur la corde
        rbox('ourlet', (0.15, 0.03, 0.035), (x, y, 2.9 - 0.012), c, r=0.012, seg=2, rot=(0, 0, tilt), kind='fabric')
        k += 1

# le toit : poteaux, pannes, chevrons, rives, et le collier de mousse du tronc
for (x, z) in ((1.4, -3.0), (1.4, -1.42), (-0.8, -3.0), (-0.8, -1.42)):
    h = roofY(z) - 0.12
    rbox('poteau_toit', (0.13, h, 0.13), (x, h / 2, z), BEAM, r=0.035, seg=3, kind='wood_v')
    rbox('socle', (0.2, 0.05, 0.2), (x, 0.028, z), PLANK_D, r=0.02, seg=2, kind='wood')
    # les jambes de force, de biais, sous la panne
    for sx in (-1, 1):
        if x + sx * 0.4 > RX1 or x + sx * 0.4 < RX0:
            continue
        rod('jambe', (x + sx * 0.05, h - 0.35, z), (x + sx * 0.38, h - 0.02, z), 0.035, BEAM, seg=8, kind='wood')
for z in (-1.42, -3.0):
    rbox('panne', (RX1 - RX0 - 0.1, 0.14, 0.12), ((RX0 + RX1) / 2, roofY(z) - 0.08, z), BEAM, r=0.04, seg=3, kind='wood')
slope = math.atan2(YB - YF, RZ1 - RZ0)
along = (RZ1 - RZ0) / math.cos(slope)
for x in (-0.8, 1.4):
    rbox('chevron', (0.1, 0.1, along - 0.2), (x, (YB + YF) / 2 - 0.08, (RZ0 + RZ1) / 2), BEAM, r=0.03, seg=2, rot=(slope, 0, 0), kind='wood')
rbox('rive_toit', (RX1 - RX0 + 0.06, 0.16, 0.05), ((RX0 + RX1) / 2, YF + 0.05, RZ1 + 0.02), RIDGE, r=0.022, seg=3, kind='wood')
rbox('rive_cote', (0.05, 0.16, along + 0.06), (RX1 + 0.02, (YB + YF) / 2 + 0.05, (RZ0 + RZ1) / 2), RIDGE, r=0.022, seg=3, rot=(slope, 0, 0), kind='wood')
# une gouttière de zinc le long de la rive de devant, et sa chaîne de pluie au coin
cyl('gouttiere', 0.045, RX1 - RX0, ((RX0 + RX1) / 2, YF - 0.04, RZ1 + 0.08), 0x8f9894, rot=(0, 0, PI2), seg=12, kind='metal')
for k in range(14):
    torus('chaine', 0.02, 0.005, (RX1 - 0.1, YF - 0.1 - k * 0.035, RZ1 + 0.08), 0xb8883a, rot=(0, (k % 2) * PI2, PI2), seg=10, minor=4)
ty = roofY(TZ) + 0.06
for kk in range(9):
    a = kk / 9 * math.tau
    ell('mousse_toit', (0.12, 0.05, 0.09), (TX + math.cos(a) * 0.37, ty + 0.01, TZ + math.sin(a) * 0.37), MOSS if kk % 2 else 0x6f8c45, rot=(slope, -a, 0), seg=10, kind='knit')
# le nœud de corde au poteau de l'échelle
ell('noeud_echelle', (0.075, 0.055, 0.075), (X1 - 0.1, 0.7, LZ1 + 0.05), ROPE, seg=12, kind='knit')
torus('noeud_echelle_tour', 0.075, 0.014, (X1 - 0.1, 0.66, LZ1 + 0.05), ROPE, seg=16, minor=5, kind='knit')
finish('frame', 512)

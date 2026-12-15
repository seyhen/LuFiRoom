"""Le château d'eau de bois de Brooklyn : pieds d'acier croisés, plancher, cuve de vraies douelles (une latte par douelle) cerclée de fer,
toit conique de bardeaux étagés, girouette-boule, échelle à crinoline, tuyau de vidange avec sa vanne. Le pied est à y = 0 (le dessus de la cage).
La cuve est centrée à l'origine ; l'échelle est sur le côté +x (côté ville)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))

STEEL, STEEL_L = 0x2e2c34, 0x45424e
W1, W2, W3 = 0xb98a58, 0xa67a4c, 0xc89c68
SHING, SHING_D = 0x7a5a4a, 0x654a3e
reset()
PI2 = math.pi / 2

# les quatre pieds en X : montants légèrement inclinés, croisillons, semelles
legs = []
for i in range(4):
    a = math.pi / 4 + i * PI2
    legs.append((math.cos(a), math.sin(a)))
for (cx, cz) in legs:
    link('pied', (cx * 0.52, 0.0, cz * 0.52), (cx * 0.46, 0.76, cz * 0.46), 0.04, STEEL, seg=10)
    rbox('semelle', (0.16, 0.03, 0.16), (cx * 0.52, 0.015, cz * 0.52), STEEL_L, r=0.012, seg=3, kind='metal')
for i in range(4):
    (ax, az), (bx, bz) = legs[i], legs[(i + 1) % 4]
    link('croix', (ax * 0.5, 0.1, az * 0.5), (bx * 0.46, 0.7, bz * 0.46), 0.014, STEEL_L, seg=6)
    link('croix', (bx * 0.5, 0.1, bz * 0.5), (ax * 0.46, 0.7, az * 0.46), 0.014, STEEL_L, seg=6)
    link('lisse', (ax * 0.49, 0.38, az * 0.49), (bx * 0.49, 0.38, bz * 0.49), 0.016, STEEL, seg=6)
# le plancher : un disque épais et son rebord
cyl('plancher', 0.66, 0.06, (0, 0.78, 0), STEEL, seg=36, bevel=0.02, kind='metal')
cyl('plancher_b', 0.58, 0.05, (0, 0.82, 0), W3, seg=36, bevel=0.015, kind='wood')

# la cuve : trente-deux douelles verticales arrondies, trois tons de bois
N = 32
for k in range(N):
    a = k / N * math.tau
    c = (W1, W2, W3, W2)[k % 4]
    rbox('douelle', (0.075, 1.2, 0.128), (math.cos(a) * 0.588, 1.43, math.sin(a) * 0.588), c, r=0.026, seg=3, rot=(0, -a, 0), kind='wood_v')
# le fond et le couvercle
cyl('fond', 0.6, 0.05, (0, 0.82, 0), W2, seg=32, bevel=0.02, kind='wood')
cyl('couvercle', 0.6, 0.06, (0, 2.05, 0), W3, seg=32, bevel=0.025, kind='wood')
# les cerceaux de fer, avec leurs tendeurs (une patte et un boulon)
for y in (0.98, 1.42, 1.9):
    torus('cerceau', 0.633, 0.024, (0, y, 0), STEEL, seg=48, minor=10, kind='metal')
    for a in (0.5, 2.9):
        rbox('tendeur', (0.05, 0.075, 0.1), (math.cos(a) * 0.655, y, math.sin(a) * 0.655), STEEL_L, r=0.015, seg=3, rot=(0, -a, 0), kind='metal')
        ell('boulon', (0.022, 0.022, 0.022), (math.cos(a) * 0.685, y, math.sin(a) * 0.685), STEEL, seg=8)

# le toit : bardeaux en couronnes étagées, chaque couronne déborde sur la suivante
NR = 7
for k in range(NR):
    y0, y1 = 2.05 + k * 0.085, 2.05 + (k + 1) * 0.085
    r0, r1 = 0.74 * (1 - k / NR) ** 0.85, 0.74 * (1 - (k + 1) / NR) ** 0.85
    lathe('bardeau', [(0.001, y0), (r0 + 0.014, y0), (r0 + 0.014, y0 + 0.014), (r1 + 0.004, y1 + 0.006), (0.001, y1 + 0.006)], (0, 0, 0), SHING if k % 2 == 0 else SHING_D, seg=36, bevel=0.006, kind='wood')
ell('boule', (0.05, 0.05, 0.05), (0, 2.68, 0), STEEL_L, seg=12)
cyl('mat', 0.012, 0.18, (0, 2.76, 0), STEEL, seg=6)
ell('pointe', (0.02, 0.02, 0.02), (0, 2.86, 0), STEEL_L, seg=8)

# l'échelle côté ville : deux montants fixés à la cuve par des pattes, des barreaux, une crinoline en haut
lz = 0.25
LX = 0.74
for s in (-1, 1):
    z = lz + s * 0.11
    cyl('montant', 0.018, 1.7, (LX, 1.1, z), STEEL, seg=8)
    for y in (0.95, 1.45, 1.9):
        link('patte', (0.56, y, z * 0.9), (LX, y, z), 0.011, STEEL_L, seg=6)
for k in range(9):
    cyl('barreau', 0.011, 0.22, (LX, 0.42 + k * 0.17, lz), STEEL, rot=(PI2, 0, 0), seg=6)
for y in (1.65, 1.85):
    torus('crinoline', 0.18, 0.009, (LX + 0.06, y, lz), STEEL_L, rot=(PI2, 0, PI2), seg=24, minor=6, kind='metal')

# le tuyau de vidange côté fond (-x), coudé, et sa vanne à volant
cyl('tuyau', 0.034, 0.5, (-0.7, 0.55, 0.12), STEEL_L, seg=10, kind='metal')
link('coude', (-0.7, 0.3, 0.12), (-0.78, 0.12, 0.12), 0.034, STEEL_L, seg=10)
link('col', (-0.5, 0.86, 0.12), (-0.7, 0.8, 0.12), 0.034, STEEL_L, seg=10)
torus('volant', 0.05, 0.01, (-0.7, 0.55, 0.19), STEEL, rot=(PI2, 0, 0), seg=18, minor=6)
cyl('axe', 0.012, 0.08, (-0.7, 0.55, 0.16), STEEL, rot=(PI2, 0, 0), seg=6)
# une traînée d'humidité sombre sous le tuyau et une plaque de laiton à l'avant
rbox('plaque', (0.012, 0.07, 0.12), (math.cos(1.2) * 0.627, 1.18, math.sin(1.2) * 0.627), 0xd9b25a, r=0.006, seg=2, rot=(0, -1.2, 0))

n = export(os.path.join(OUT, 'watertower.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4)
print('watertower', n, 'faces')

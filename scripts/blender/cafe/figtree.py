"""Le figuier lyre du café, sans ses feuilles (figleaf.glb, instanciées par Plants.tsx) : un vrai pot de terre cuite à collerette crème et soucoupe,
bandeau de laiton, terre en dôme avec mousse et cailloux, tronc évasé à racines, cicatrices de feuilles, trois branches, tuteur et son étiquette.
Repère : le pied de la soucoupe à l'origine ; le dessus du pot et le tronc comme avant (terre à 0,45)."""
from deco import *

TERRA, TERRA_D, CREAM, BRASS = 0xd9763f, 0xb85a2c, 0xfff1d8, 0xe0a93c
BARK, SCAR, SOIL, MOSS, STONE, STONE2 = 0x7a4228, 0x3a2015, 0x3f2f26, 0x4d9a52, 0x9a949c, 0xc4bcc0
TAU = math.tau
reset()
# la soucoupe, puis le pot : ventre rond, épaule, collerette épaisse
lathe('soucoupe', [(0.0001, 0.0), (0.2, 0.0), (0.29, 0.012), (0.325, 0.04), (0.33, 0.06), (0.31, 0.062), (0.28, 0.035), (0.0001, 0.03)], (0, 0, 0), TERRA_D, seg=40)
lathe('pot', [(0.0001, 0.04), (0.17, 0.04), (0.2, 0.07), (0.25, 0.2), (0.27, 0.32), (0.26, 0.385), (0.3, 0.392), (0.31, 0.43), (0.3, 0.495), (0.27, 0.5),
              (0.255, 0.49), (0.25, 0.46), (0.0001, 0.45)], (0, 0, 0), TERRA, seg=40)
lathe('collerette', [(0.285, 0.385), (0.315, 0.39), (0.318, 0.44), (0.312, 0.496), (0.285, 0.5)], (0, 0, 0), CREAM, seg=40)
torus('bandeau', 0.265, 0.024, (0, 0.285, 0), BRASS, seg=40, minor=10)
for i in range(10):
    a = i / 10 * TAU
    ell('cabochon', (0.034, 0.034, 0.02), (math.cos(a) * 0.272, 0.2, math.sin(a) * 0.272), CREAM, rot=(0, -a + math.pi / 2, 0), seg=10)
# la terre : un dôme (0,45 → 0,47), de la mousse, des cailloux
lathe('terre', [(0.0001, 0.44), (0.25, 0.44), (0.25, 0.455), (0.2, 0.468), (0.1, 0.474), (0.0001, 0.477)], (0, 0, 0), SOIL, seg=32)
for x, z, rx, rz in ((-0.14, 0.1, 0.09, 0.07), (0.1, -0.15, 0.08, 0.06), (0.15, 0.12, 0.06, 0.05)):
    ell('mousse', (rx, 0.014, rz), (x, 0.468, z), MOSS, seg=10)
for i, (x, z, r) in enumerate(((0.18, -0.03, 0.03), (-0.05, -0.18, 0.025), (-0.18, -0.07, 0.034), (0.0, 0.19, 0.025), (0.08, 0.09, 0.02))):
    ell('caillou', (r * 1.5, r, r * 1.3), (x, 0.468, z), STONE if i % 2 else STONE2, rot=(0, i, 0), seg=8)
# le tronc : racines qui s'étalent, puis il s'affine
lathe('tronc', [(0.0001, 0.44), (0.13, 0.44), (0.1, 0.5), (0.07, 0.58), (0.058, 0.72), (0.05, 1.2), (0.042, 1.6), (0.034, 2.0), (0.022, 2.06), (0.0001, 2.08)], (0, 0, 0), BARK, seg=16)
for i in range(30):
    y = 0.72 + i * 0.043
    a = (i * 2.4) % TAU
    rr = 0.058 - (y - 0.72) * 0.0125
    ell('cicatrice', (0.02, 0.011, 0.02), (math.sin(a) * rr, y + 0.005, math.cos(a) * rr), SCAR, rot=(0, a, 0), seg=6)
for y0, a, ln, up in ((1.15, 0.3, 0.36, 0.75), (1.45, -0.9, 0.3, 0.7), (1.75, -0.3, 0.3, 0.7)):
    pts = []
    for k in range(5):
        t = k / 4
        pts.append(rot_y((0, y0 + math.cos(up) * ln * t + 0.025 * math.sin(math.pi * t), math.sin(up) * ln * t), a))
    tube('branche', pts, 0.036, BARK, seg=8, r_end=0.02)
    ell('noeud', (0.055, 0.05, 0.055), (0, y0, 0), BARK, seg=8)
tube('tuteur', [(0.13, 0.46, -0.1), (0.133, 0.7, -0.102), (0.135, 0.95, -0.105)], 0.011, 0xd8b573, seg=5)
rbox('etiquette', (0.07, 0.045, 0.008), (0.137, 0.55, -0.088), CREAM, r=0.003, seg=2, rot=(0, 0.3, 0.05))
kinds(soucoupe='stone', pot='stone', terre='stone', caillou='stone', tronc='wood_v', branche='wood_v', cicatrice='wood_v', noeud='wood_v')
print(save('figtree', bake=128))

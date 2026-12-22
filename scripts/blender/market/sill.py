"""L'appui de la baie, en repère du monde (le dessus de l'appui à y = 2,035, z = −2,88) : un cactus cannelé fleuri dans un pot bleu, un pot de grès
plein de baguettes, un aloès en rosette dans un pot de terre, une pile de serviettes pliées, un jade au tronc tordu, une boîte de thé rouge et deux
tasses empilées, et un petit arrosoir de fer-blanc. Espacés de 0,15 au moins."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
GLAZE, RUST, TEAL, BOWL, INDIGO, RED, RED_D, CREAM, BRASS, WOOD_D, WOOD_P, GREEN, GREEN_D, PINK, STEEL = 0x2f6f8a, 0x9a5a3a, 0x2f9a98, 0xf6f0e4, 0x27358c, 0xd6334f, 0x8a2036, 0xf0e6d0, 0xf2b93a, 0x4e3128, 0xd8a878, 0x6fcf6a, 0x3f9a5a, 0xff8aa0, 0xa5b0c2
Y, Z, CX = 2.035, -2.88, 1.4
reset()
POT = [(0.0001, 0), (0.07, 0), (0.09, 0.02), (0.115, 0.14), (0.125, 0.16), (0.12, 0.175), (0.105, 0.17), (0.098, 0.04), (0.0001, 0.04)]


def at(x, ry):
    return (CX + x, Y, Z), Ry(ry)


# le cactus fleuri
m = mark()
lathe('pot', POT, (0, 0, 0), GLAZE, seg=24)
cyl('terre', 0.1, 0.012, (0, 0.165, 0), WOOD_D, seg=16)
lathe('cactus', [(0.0001, 0.16), (0.05, 0.17), (0.058, 0.3), (0.052, 0.4), (0.03, 0.45), (0.0001, 0.46)], (0, 0, 0), GREEN, seg=12, kind='knit')
for i in range(8):
    a = i / 8 * math.tau
    link('cote', (math.cos(a) * 0.056, 0.19, math.sin(a) * 0.056), (math.cos(a) * 0.046, 0.42, math.sin(a) * 0.046), 0.007, 0x8ad88a, seg=5)
for s in (-1, 1):
    sweep('bras', [(s * 0.05, 0.27 + (0.03 if s > 0 else 0), 0), (s * 0.1, 0.27 + (0.03 if s > 0 else 0), 0), (s * 0.11, 0.38 + (0.03 if s > 0 else 0), 0)], 0.026, GREEN, seg=10, sub=4, kind='knit')
    ell('bras-bout', (0.026, 0.026, 0.026), (s * 0.11, 0.385 + (0.03 if s > 0 else 0), 0), GREEN, seg=10)
for i in range(5):
    a = i / 5 * math.tau
    ell('petale', (0.018, 0.01, 0.01), (math.cos(a) * 0.016, 0.465, math.sin(a) * 0.016), PINK, rot=(0, -a, 0), seg=8)
ell('fleur-coeur', (0.012, 0.01, 0.012), (0, 0.47, 0), BRASS, seg=8)
group(m, *at(-1.3, 0.4))
# le pot de baguettes
m = mark()
lathe('jarre', [(0.0001, 0), (0.062, 0), (0.07, 0.08), (0.068, 0.15), (0.06, 0.16), (0.055, 0.15), (0.0001, 0.15)], (0, 0, 0), BOWL, seg=22)
band('jarre-lisere', 0.071, 0.008, 0.12, INDIGO, seg=22, minor=5)
band('jarre-lisere2', 0.069, 0.005, 0.03, INDIGO, seg=22, minor=5)
for i in range(11):
    a = i * 1.9
    d = 0.012 + (i % 4) * 0.01
    link('baguette', (math.cos(a) * d, 0.1, math.sin(a) * d), (math.cos(a) * (d + 0.03), 0.38, math.sin(a) * (d + 0.03)), 0.0045, WOOD_P if i % 3 else RED, seg=5)
group(m, *at(-0.8, 0.5))
# l'aloès
m = mark()
lathe('pot-terre', [(0.0001, 0), (0.09, 0), (0.12, 0.03), (0.14, 0.1), (0.145, 0.115), (0.14, 0.125), (0.125, 0.12), (0.12, 0.04), (0.0001, 0.04)], (0, 0, 0), RUST, seg=24, kind='stone')
cyl('terre', 0.12, 0.01, (0, 0.118, 0), WOOD_D, seg=16)
for i in range(10):
    a = i * 2.4
    lean = 0.45 + (i % 3) * 0.22
    ln = 0.26 - (i % 3) * 0.035
    d = Vector((math.cos(a) * math.sin(lean), math.cos(lean), math.sin(a) * math.sin(lean)))
    b = Vector((0, 0.13, 0))
    sweep('feuille', [tuple(b), tuple(b + d * ln * 0.5 + Vector((0, 0.02, 0))), tuple(b + d * ln)], 0.024, GREEN if i % 2 else GREEN_D, r1=0.004, seg=6, sub=4, kind='knit')
group(m, *at(-0.25, -0.4))
# la pile de serviettes
m = mark()
for i, (c, ry) in enumerate(((CREAM, 0), (INDIGO, 0.12), (CREAM, -0.08))):
    rbox('serviette', (0.26, 0.036, 0.17), (0, 0.02 + i * 0.036, 0), c, r=0.016, rot=(0, ry, 0), kind='fabric')
rbox('serviette-bande', (0.02, 0.04, 0.172), (0.11, 0.056, 0), RED, r=0.008, rot=(0, 0.12, 0), kind='fabric')
group(m, *at(0.3, 0.15))
# le jade
m = mark()
lathe('pot', POT, (0, 0, 0), TEAL, seg=24)
cyl('terre', 0.1, 0.012, (0, 0.165, 0), WOOD_D, seg=16)
sweep('tronc', [(0, 0.16, 0), (0.02, 0.25, 0), (-0.01, 0.33, 0.01)], 0.022, WOOD_D, r1=0.012, seg=8, sub=4, kind='wood_v')
for (x, y, z, r) in ((0, 0.4, 0, 0.1), (-0.08, 0.34, 0.03, 0.07), (0.08, 0.35, -0.02, 0.07), (0.02, 0.3, 0.07, 0.06)):
    for k in range(6):
        a = k * 1.05
        ell('feuille-ronde', (r * 0.35, r * 0.18, r * 0.35), (x + math.cos(a) * r * 0.55, y + (k % 2) * 0.015, z + math.sin(a) * r * 0.55), GREEN if k % 2 else GREEN_D, seg=8)
group(m, *at(0.75, 0))
# la boîte de thé et les deux tasses empilées
m = mark()
cyl('boite', 0.07, 0.17, (0, 0.085, 0), RED, seg=22, bevel=0.01)
cyl('boite-couvercle', 0.074, 0.03, (0, 0.175, 0), RED_D, seg=22, bevel=0.008)
band('boite-bande', 0.071, 0.01, 0.09, CREAM, seg=22, minor=5)
ell('boite-bouton', (0.014, 0.014, 0.014), (0, 0.198, 0), BRASS, seg=8)
for i in range(2):
    vessel('tasse', 0.026, 0.04, 0.05, 0.005, (0.17, i * 0.045, 0.03), BOWL, seg=18)
group(m, *at(1.25, 0.2))
print('sill', export(os.path.join(OUT, 'sill.glb'), bake=BAKE), 'faces')

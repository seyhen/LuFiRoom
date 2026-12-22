"""L'établi de couture près de l'entrée, dans le repère de `Mitten` (Mitten.tsx) : le billot de bois (écorce en bourrelets, un éclat
d'écorce arraché, une entaille de hache), la peau de mouton bouclée qui le couvre et retombe en mèches sur le bord, la moufle de cuir fauve
couchée (paume bombée, pouce, poignet, bande de laine rouge, manchette de fourrure grise, fleur brodée, couture sombre sur la tranche,
quatre points de fil bleu déjà faits), la paire de ciseaux, la bobine de fil, une boîte de cire. L'aiguille et son fil restent en TSX.
Pied au sol."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
FLEECE, FLEECE_D, FUR, LEATHER, SEAM = 0xe8dccb, 0xc9b9a2, 0x9a9690, 0xa8683c, 0x6e4228
RED, BLUE, BARK, CREAM, MARSH = 0xb83a32, 0x2f5f9a, 0x5a3e2e, 0xe9e2d2, 0xfff4f6
SEAT = 0.4
reset()
# le billot, ses cernes, l'écorce en bourrelets, un éclat d'écorce arraché, l'entaille de hache
cyl('billot', 0.255, SEAT - 0.06, (0, (SEAT - 0.06) / 2, 0), WOOD, seg=32, bevel=0.015, r_top=0.245, kind='wood_v')
for y in (0.05, 0.14, 0.24):
    torus('ecorce', 0.258, 0.016, (0, y, 0), BARK, seg=32, minor=6, kind='wood')
ell('eclat', (0.06, 0.08, 0.015), (0.16, 0.18, 0.2), 0xc89a62, rot=(0, 0.66, 0), seg=12, kind='wood')
rbox('entaille', (0.1, 0.03, 0.03), (-0.17, 0.3, 0.17), 0x6a4128, r=0.01, seg=2, rot=(0, -0.8, 0.3), kind='wood')
# la peau de mouton : un coussin bombé, des boucles sur le dessus, des mèches qui retombent sur le bord du billot
ell('peau', (0.33, 0.07, 0.31), (0, SEAT - 0.04, 0), FLEECE, seg=32, kind='knit')
# le bord de la peau : un bourrelet ondulé qui retombe sur le billot (de larges mèches plates qui se chevauchent, pas des dents)
torus('ourlet', 0.29, 0.04, (0, SEAT - 0.06, 0), FLEECE, seg=40, minor=10, kind='knit')
for k in range(18):
    a = k / 18 * math.tau
    ell('meche', (0.07, 0.05, 0.045), (math.cos(a) * 0.29, SEAT - 0.085 - 0.012 * (k % 2), math.sin(a) * 0.28), FLEECE if k % 3 else FLEECE_D, rot=(0, -a + math.pi / 2, 0), seg=12, kind='knit')
import random
rnd = random.Random(5)
for k in range(26):
    a, d = rnd.random() * math.tau, 0.08 + rnd.random() * 0.2
    x, z = math.cos(a) * d, math.sin(a) * d * 0.94
    y = SEAT - 0.04 + 0.07 * math.sqrt(max(0, 1 - (x / 0.33) ** 2 - (z / 0.31) ** 2))
    ell('boucle', (0.03, 0.016, 0.03), (x, y - 0.006, z), FLEECE if k % 4 else 0xf6eedf, seg=10, kind='knit')

# la moufle, couchée (repère GLOVE du TSX : position, rotation y, échelle 1,5)
GP = Vector((0, SEAT + 0.005, -0.02)); GR = eul(0, 0.35, 0); GS = 1.5
def g(o, loc, R=None):
    return place(o, tuple(GP + GR @ (Vector(loc) * GS)), GR @ (R if R is not None else eul()))
PALM = (0.05, 0.03, 0.15, 0.042, 0.095)
palm = g(ell('paume', (PALM[2] * GS, PALM[3] * GS, PALM[4] * GS), (0, 0, 0), LEATHER, seg=32, kind='leather'), (PALM[0], PALM[1], 0))
def seam(p, c):
    # la couture sombre fait le tour, sur la tranche (p est dans le repère propre de la paume, avant placement)
    return SEAM if abs(p.y) < 0.006 and p.x > -0.165 else None
g(ell('pouce', (0.036 * GS, 0.03 * GS, 0.06 * GS), (0, 0, 0), LEATHER, seg=18, kind='leather'), (0.005, 0.029, 0.1), eul(0, -0.85, 0))
g(ell('pouce_bout', (0.034 * GS, 0.03 * GS, 0.03 * GS), (0, 0, 0), LEATHER, seg=14, kind='leather'), (0.04, 0.028, 0.14))
g(cyl('poignet', 0.064 * GS, 0.06 * GS, (0, 0, 0), LEATHER, seg=24, kind='leather'), (-0.075, 0.036, 0), eul(0, 0, math.pi / 2))
g(cyl('bande', 0.071 * GS, 0.025 * GS, (0, 0, 0), RED, seg=24, bevel=0.006, kind='knit'), (-0.092, 0.037, 0), eul(0, 0, math.pi / 2))
g(cyl('manchette', 0.078 * GS, 0.1 * GS, (0, 0, 0), FUR, seg=24, bevel=0.02, kind='knit'), (-0.15, 0.04, 0), eul(0, 0, math.pi / 2))
# le bout de la manchette : un bourrelet de fourrure plus claire, roulé
g(torus('poil', 0.07 * GS, 0.018 * GS, (0, 0, 0), 0xc8c2b8, seg=28, minor=8, kind='knit'), (-0.2, 0.04, 0), eul(0, 0, math.pi / 2))
# la fleur brodée sur le dos, son cœur, et les quatre points de couture déjà faits (bleus)
for k in range(5):
    a = k / 5 * math.tau
    g(ell('petale', (0.016 * GS, 0.006 * GS, 0.011 * GS), (0, 0, 0), RED, seg=10), (0.06 + math.cos(a) * 0.02, 0.071, math.sin(a) * 0.02), eul(0, -a, 0))
g(ell('coeur', (0.009 * GS, 0.006 * GS, 0.009 * GS), (0, 0, 0), 0xf4c040, seg=8), (0.06, 0.075, 0))
for k, th in enumerate((1.0, 0.75, 0.5, 0.25)):
    p = (PALM[0] + PALM[2] * 0.9 * math.cos(th), PALM[1] + PALM[3] * 0.44 + 0.001, PALM[4] * 0.9 * math.sin(th))
    g(ell('point', (0.008 * GS, 0.006 * GS, 0.012 * GS), (0, 0, 0), BLUE, seg=8), p, eul(0, th, 0))
# les ciseaux posés sur la peau, devant la moufle : deux lames croisées, deux anneaux rouges, la vis
SC = Vector((-0.05, 0.412, 0.235))
for sd in (-1, 1):
    R = eul(0, -0.3 + sd * 0.18, 0)
    place(rbox('lame', (0.115, 0.007, 0.016), (0, 0, 0), STEEL, r=0.003, seg=2, kind='metal'), tuple(SC + R @ Vector((0.05, 0, 0))), R)
    place(torus('anneau', 0.019, 0.0065, (0, 0, 0), RED, seg=16, minor=6), tuple(SC + R @ Vector((-0.025, 0, sd * 0.02))), R)
ell('vis', (0.007, 0.006, 0.007), tuple(SC + Vector((0, 0.006, 0))), STEEL_D, seg=8)
# la bobine de fil bleu, debout à droite de la moufle, et la boîte de cire d'abeille ouverte
cyl('bobine', 0.028, 0.06, (0.25, 0.394 + 0.035, 0.12), BLUE, seg=18, kind='knit')
for y in (0.004, 0.066):
    cyl('joue', 0.039, 0.01, (0.25, 0.394 + y, 0.12), WOOD, seg=18, bevel=0.003, kind='wood')
cyl('cire', 0.04, 0.025, (0.2, 0.405, -0.2), STEEL, seg=18, bevel=0.004, kind='metal')
cyl('cire_pain', 0.034, 0.006, (0.2, 0.416, -0.2), 0xe8b84a, seg=16)
for p in (palm,):
    repaint(p, seam)
n = export(os.path.join(OUT, 'mitten.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.4)
print('mitten', n)

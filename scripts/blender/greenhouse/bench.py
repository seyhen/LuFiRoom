"""La paillasse de rempotage (1,7 x 0,62, plateau à y = 0,86, devant vers +z) et son étagère haute : plateau de planches à chants
ronds, quatre pieds de bois à entretoises, tablette basse, piles de pots, pot en cours de rempotage (la fougère reste en TSX), plateau
de semis, pelle et plantoir, arrosoir de laiton, pot de graines ; au mur l'étagère sur consoles. Origine : milieu du pied au sol."""
import os
from _lib import *
reset()
top = 0.86
# le plateau : cinq planches à joints, deux traverses dessous
for i in range(5):
    z = -0.25 + i * 0.125
    rbox('planche', (1.7, 0.06, 0.12), (0, top, z), WOOD if i % 2 == 0 else WOOD_L, r=0.02, seg=3, kind='wood')
for x in (-0.55, 0.55):
    rbox('traverse', (0.06, 0.05, 0.54), (x, top - 0.05, 0), WOOD_D, r=0.015, seg=3, kind='wood')
for z in (0.25, -0.25):
    rbox('ceinture', (1.62, 0.07, 0.04), (0, top - 0.065, z), WOOD_D, r=0.015, seg=3, kind='wood')
# les pieds, leurs entretoises, les sabots, la tablette basse
for x in (-0.78, 0.78):
    for z in (0.25, -0.25):
        rbox('pied', (0.075, top - 0.03, 0.075), (x, (top - 0.03) / 2 + 0.02, z), WOOD_D, r=0.025, seg=3, kind='wood')
        rbox('sabot', (0.1, 0.02, 0.1), (x, 0.01, z), IRON_D, r=0.008, seg=2, kind='metal')
    rbox('entretoise', (0.05, 0.05, 0.56), (x, 0.2, 0), WOOD_D, r=0.015, seg=3, kind='wood')
for i in range(4):
    rbox('tablette', (1.6, 0.04, 0.125), (0, 0.22, -0.19 + i * 0.127), WOOD_L if i % 2 else WOOD, r=0.015, seg=3, kind='wood')
# sous la paillasse : trois piles de pots
for i, x in enumerate((-0.55, -0.3, 0.2)):
    for k in range(3):
        pot(x, 0.24 + k * 0.055, -0.05, 0.11, 0.13, TERRA if k % 2 == 0 else TERRA_D, soil=False, seg=16)
# sur le plateau : un pot de rempotage, la terre renversée, la pelle, le plantoir
pot(-0.55, top + 0.03, -0.05, 0.12, 0.18)
ell('terre', (0.1, 0.012, 0.06), (-0.2, top + 0.036, 0.05), SOIL, seg=12)
link('manche', (-0.3, top + 0.05, 0.2), (-0.06, top + 0.05, 0.14), 0.011, WOOD_D, seg=8)
rbox('lame', (0.09, 0.012, 0.06), (-0.34, top + 0.04, 0.215), STEEL, r=0.005, seg=2, rot=(0, 0.25, 0), kind='metal')
link('plantoir', (-0.05, top + 0.04, 0.29), (0.12, top + 0.04, 0.24), 0.01, WOOD_L, r1=0.006, seg=8)
# le plateau de semis : cadre, alvéoles de terre, étiquettes plantées
rbox('semis', (0.42, 0.03, 0.28), (0.15, top + 0.045, -0.08), WOOD_D, r=0.01, seg=3, kind='wood')
for i in range(12):
    x = 0.15 + (i % 4) * 0.095 - 0.14
    z = -0.08 + (i // 4 - 1) * 0.08
    cyl('alveole', 0.034, 0.012, (x + 0.01, top + 0.063, z), SOIL, seg=10, r_top=0.035)
for x in (0.32, 0.06):
    rbox('etiquette', (0.035, 0.045, 0.004), (x, top + 0.1, 0.06), 0xf3e6c8, r=0.002, seg=2)
# l'arrosoir de laiton (corps tourné, bec en S, pomme, anse), posé devant à droite
ox, oz = 0.62, 0.1
lathe('arrosoir', [(0.001, 0), (0.068, 0), (0.078, 0.012), (0.082, 0.06), (0.078, 0.125), (0.084, 0.136), (0.082, 0.146), (0.07, 0.146), (0.066, 0.13), (0.066, 0.11)], (ox, top + 0.03, oz), BRASS, seg=22, kind='metal')
c, s = math.cos(-0.5), math.sin(-0.5)
def loc(x, y, z):
    return (ox + x * c + z * s, top + 0.03 + y, oz - x * s + z * c)
tube('bec', [loc(0.06, 0.03, 0), loc(0.12, 0.05, 0), loc(0.17, 0.11, 0), loc(0.215, 0.2, 0)], 0.014, BRASS, seg=8, kind='metal')
link('pomme', loc(0.215, 0.2, 0), loc(0.25, 0.22, 0), 0.016, BRASS, r1=0.036, seg=14, kind='metal')
tube('anse', [loc(-0.062, 0.14, 0), loc(-0.12, 0.17, 0), loc(-0.14, 0.09, 0), loc(-0.082, 0.03, 0)], 0.009, BRASS, seg=8, kind='metal')
# la grande étagère haute au mur : planche épaisse, deux consoles, un liseré avant
rbox('etagere', (1.5, 0.04, 0.22), (0, 1.7, -0.2), WOOD, r=0.015, seg=3, kind='wood')
rbox('lisere', (1.5, 0.05, 0.02), (0, 1.69, -0.095), WOOD_D, r=0.008, seg=2, kind='wood')
for x in (-0.55, 0.55):
    rbox('console', (0.04, 0.2, 0.2), (x, 1.6, -0.2), WOOD_D, r=0.012, seg=3, kind='wood')
print('bench', export(os.path.join(OUT, 'bench.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

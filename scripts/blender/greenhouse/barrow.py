"""La brouette de jardinier (origine : le milieu du pied, au sol ; longueur le long de z, la roue à l'avant +z) : une cuve de tôle
verte à flancs évasés et bord roulé, la roue à pneu gonflé, moyeu et rayons de laiton, une fourche, deux brancards de bois qui finissent en
poignées, deux pieds, un tas de terreau dans la cuve, trois pots de terre cuite et une truelle. Un peu écaillée : des plaques de rouille."""
import os
from _lib import *
reset()
GREEN, GREEN_L = 0x3f7a5e, 0x4f9a78
y0 = 0.32           # le fond de la cuve
# la cuve : fond et quatre parois évasées, bord roulé
rbox('fond', (0.46, 0.03, 0.62), (0, y0, 0.0), GREEN, r=0.012, seg=3, kind='metal')
for s in (-1, 1):
    rbox('flanc', (0.03, 0.22, 0.66), (s * 0.27, y0 + 0.1, 0.0), GREEN, r=0.012, seg=3, rot=(0, 0, -s * 0.38), kind='metal')
    rbox('bord', (0.04, 0.035, 0.7), (s * 0.325, y0 + 0.2, 0.0), GREEN_L, r=0.016, seg=3, rot=(0, 0, -s * 0.38), kind='metal')
rbox('avant', (0.58, 0.22, 0.03), (0, y0 + 0.1, 0.35), GREEN, r=0.012, seg=3, rot=(0.38, 0, 0), kind='metal')
rbox('bord_av', (0.62, 0.035, 0.04), (0, y0 + 0.2, 0.4), GREEN_L, r=0.016, seg=3, rot=(0.38, 0, 0), kind='metal')
rbox('arriere', (0.6, 0.2, 0.03), (0, y0 + 0.09, -0.34), GREEN, r=0.012, seg=3, rot=(-0.3, 0, 0), kind='metal')
rbox('bord_ar', (0.62, 0.035, 0.04), (0, y0 + 0.18, -0.375), GREEN_L, r=0.016, seg=3, rot=(-0.3, 0, 0), kind='metal')
# un cerclage de tôle sous la cuve et des rivets
for z in (-0.18, 0.18):
    rbox('bande', (0.5, 0.02, 0.05), (0, y0 - 0.02, z), IRON_D, r=0.008, seg=2, kind='metal')
for s in (-1, 1):
    for z in (-0.2, 0.0, 0.2):
        ell('rivet', (0.012, 0.012, 0.012), (s * 0.3, y0 + 0.14, z), BRASS, seg=8)
# la roue : pneu, jante, moyeu, rayons
wy, wz = 0.18, 0.5
torus('pneu', 0.15, 0.04, (0, wy, wz), 0x2c2a30, rot=(0, 0, PI / 2), seg=24, minor=10)
torus('jante', 0.118, 0.012, (0, wy, wz), STEEL, rot=(0, 0, PI / 2), seg=24, minor=6, kind='metal')
cyl('moyeu', 0.032, 0.09, (0, wy, wz), BRASS, rot=(0, 0, PI / 2), seg=12, kind='metal')
for a in range(0, 180, 45):
    r = math.radians(a)
    link('rayon', (0, wy + math.sin(r) * 0.115, wz + math.cos(r) * 0.115), (0, wy - math.sin(r) * 0.115, wz - math.cos(r) * 0.115), 0.007, STEEL, seg=6, kind='metal')
# la fourche qui tient l'axe, de chaque côté de la roue
for s in (-1, 1):
    link('fourche', (s * 0.07, wy, wz), (s * 0.15, y0 - 0.02, 0.28), 0.014, IRON_D, seg=8, kind='metal')
    ell('ecrou', (0.012, 0.02, 0.02), (s * 0.075, wy, wz), BRASS, seg=8)
# les brancards de bois : de la fourche vers l'arrière, puis relevés en poignées
for s in (-1, 1):
    tube('brancard', [(s * 0.15, y0 - 0.02, 0.28), (s * 0.18, y0 - 0.02, -0.1), (s * 0.2, y0 + 0.0, -0.45), (s * 0.22, y0 + 0.1, -0.75), (s * 0.23, y0 + 0.2, -0.88)], 0.022, WOOD, seg=8, steps=4, kind='wood')
    tube('poignee', [(s * 0.22, y0 + 0.1, -0.75), (s * 0.23, y0 + 0.2, -0.88)], 0.03, WOOD_L, seg=8, steps=2, r_end=0.034, kind='wood')
    # le pied arrière
    link('pied', (s * 0.2, y0, -0.4), (s * 0.23, 0.0, -0.46), 0.022, WOOD_D, r1=0.028, seg=8, kind='wood')
    rbox('sabot', (0.07, 0.02, 0.07), (s * 0.23, 0.01, -0.46), IRON_D, r=0.008, seg=2, kind='metal')
rbox('traverse', (0.44, 0.035, 0.04), (0, y0 - 0.03, -0.42), WOOD_D, r=0.012, seg=3, kind='wood')
# un tas de terreau en bosse, trois pots empilés et une truelle
ell('tas', (0.17, 0.06, 0.2), (0.0, y0 + 0.07, 0.1), SOIL, seg=16)
ell('motte', (0.06, 0.04, 0.05), (0.08, y0 + 0.12, 0.12), 0x5e4636, seg=10)
for k, (px, pz) in enumerate(((-0.1, -0.2), (0.12, -0.22))):
    pot(px, y0 + 0.015, pz, 0.08, 0.1, TERRA if k else TERRA_D, soil=False, seg=16)
pot(-0.1, y0 + 0.07, -0.2, 0.075, 0.09, TERRA, soil=False, seg=16)
link('truelle_m', (-0.1, y0 + 0.2, 0.12), (-0.02, y0 + 0.17, 0.0), 0.011, WOOD_D, seg=8)
rbox('truelle_l', (0.05, 0.012, 0.09), (-0.14, y0 + 0.2, 0.19), STEEL, r=0.005, seg=2, rot=(0.0, -0.5, 0), kind='metal')
# des plaques de rouille aux angles
for s in (-1, 1):
    ell('rouille', (0.012, 0.04, 0.05), (s * 0.355, y0 + 0.05, 0.12), 0xa65a3a, seg=8)
print('barrow', export(os.path.join(OUT, 'barrow.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

"""La volière, sans la porte ni les oiseaux (en TSX) : origine au pied. Un socle de pierre, un pied tourné vert-de-gris (bulbe, fût,
collerette, bague de laiton), un plateau ; dans la cage de fer forgé blanc : le papier du fond, des graines et une plume tombées, deux
perchoirs de bois aux bouts de laiton, une mangeoire de graines et une coupelle (l'eau en TSX), une clochette ; huit barreaux, trois
anneaux, un dôme de huit nervures et sa couronne, des perles de laiton, un toit de pagode et son fleuron ; dehors, un pot de lierre au
bord du plateau dont une tige grimpe le long d'un barreau."""
import os
from _plants import *
reset()
R, FLOOR = 0.46, 0.52
BAR0, H = FLOOR + 0.03, 0.95
Y0 = BAR0 + H
DOME = 0.42
LITTER = FLOOR + 0.012
PA, PB, PERCH = 0.83, 1.18, 0.016
BARS = [math.radians(22.5 + i * 45) for i in range(8)]
CAGE, VERDI, STONE = 0xe6e4d6, 0x6fa596, 0xb9b4a6
# le pied
cyl('socle', 0.6, 0.07, (0, 0.035, 0), STONE, r_top=0.6, seg=40, bevel=0.015, kind='stone')
torus('tore', 0.56, 0.024, (0, 0.082, 0), VERDI, seg=40, minor=8, kind='metal')
lathe('fut', [(0.001, 0.08), (0.12, 0.09), (0.155, 0.15), (0.13, 0.22), (0.075, 0.24), (0.06, 0.3), (0.055, 0.38), (0.1, 0.41), (0.125, 0.44), (0.11, 0.47), (0.001, 0.47)], (0, 0, 0), VERDI, seg=28, kind='metal')
torus('bague', 0.07, 0.014, (0, 0.235, 0), BRASS, seg=24, minor=6, kind='metal')
lathe('plateau', [(0.001, FLOOR - 0.06), (0.6, FLOOR - 0.06), (0.625, FLOOR - 0.045), (0.625, FLOOR - 0.012), (0.61, FLOOR), (0.001, FLOOR)], (0, 0, 0), VERDI, seg=48, kind='metal')
torus('jonc', 0.618, 0.011, (0, FLOOR - 0.03, 0), BRASS, seg=48, minor=6, kind='metal')
# le fond : papier, graines, une plume
cyl('papier', R, 0.012, (0, FLOOR + 0.006, 0), CREAM, seg=36, kind='fabric')
bag = Bag()
for k, (x, z) in enumerate(((0.22, 0.2), (0.06, 0.14), (0.12, 0.17), (0.03, 0.23), (0.26, 0.12))):
    ellipsoid_bm(bag(0xe2b84a), (x, LITTER + 0.004, z), (0.02, 0.012, 0.006), d=(math.cos(k), 0, math.sin(k)), up=(0, 1, 0), seg=6)
leaf(bag(0x62d2ea), (-0.28, LITTER + 0.003, -0.2), (1, 0, 0.6), 0.08, 0.016, 'lance', arch=-0.05, fold=0.1, n=4, th=0.0025)
# la cage : anneaux, barreaux, perles au sommet des barreaux
for y, r in ((BAR0, 0.026), (BAR0 + 0.4, 0.017), (Y0, 0.024)):
    torus('anneau', R, r, (0, y, 0), CAGE, seg=56, minor=8, kind='metal')
for a in BARS:
    cyl('barreau', 0.02, H, (math.cos(a) * R, BAR0 + H / 2, math.sin(a) * R), CAGE, seg=10, kind='metal')
    ell('perle', (0.032, 0.032, 0.032), (math.cos(a) * R, Y0 + 0.03, math.sin(a) * R), BRASS, seg=12, kind='metal')
    # une volute de fer à mi-hauteur entre deux barreaux
    am = a + math.pi / 8
    torus('volute', 0.05, 0.008, (math.cos(am) * R, BAR0 + 0.2, math.sin(am) * R), CAGE, rot=(0, -am + PI / 2, 0), seg=16, minor=5, kind='metal')
    # le dôme : une nervure en quart d'ellipse jusqu'au sommet
    pts = [(math.cos(a) * R * math.cos(t), Y0 + DOME * math.sin(t), math.sin(a) * R * math.cos(t)) for t in [PI / 2 * j / 8 for j in range(9)]]
    tube('nervure', pts, 0.02, CAGE, seg=8, steps=3, kind='metal')
yc = Y0 + DOME * 0.62
torus('couronne', R * math.sqrt(1 - 0.62 ** 2), 0.013, (0, yc, 0), BRASS, seg=40, minor=6, kind='metal')
# le toit de pagode et le fleuron
lathe('toit', [(0.001, Y0 + DOME - 0.01), (0.19, Y0 + DOME - 0.01), (0.2, Y0 + DOME + 0.005), (0.15, Y0 + DOME + 0.04), (0.06, Y0 + DOME + 0.08), (0.03, Y0 + DOME + 0.1), (0.001, Y0 + DOME + 0.1)], (0, 0, 0), VERDI, seg=32, kind='metal')
torus('toit_b', 0.195, 0.01, (0, Y0 + DOME, 0), BRASS, seg=32, minor=6, kind='metal')
cyl('col', 0.025, 0.07, (0, Y0 + DOME + 0.13, 0), VERDI, r_top=0.012, seg=14, kind='metal')
ell('fleuron', (0.04, 0.04, 0.04), (0, Y0 + DOME + 0.19, 0), BRASS, seg=14, kind='metal')
cyl('pointe', 0.012, 0.08, (0, Y0 + DOME + 0.26, 0), BRASS, r_top=0.005, seg=8, kind='metal')
# les perchoirs et leurs bagues de laiton
link('perchoir', (-0.43, PA, 0.176), (0.43, PA, 0.176), PERCH, 0xb08a5a, seg=10, kind='wood')
link('perchoir', (-0.176, PB, -0.43), (-0.176, PB, 0.43), PERCH, 0xb08a5a, seg=10, kind='wood')
for (x, y, z, ax) in ((-0.4, PA, 0.176, 'x'), (0.4, PA, 0.176, 'x'), (-0.176, PB, -0.4, 'z'), (-0.176, PB, 0.4, 'z')):
    cyl('bague', 0.024, 0.02, (x, y, z), BRASS, rot=(PI / 2, 0, 0) if ax == 'z' else (0, 0, PI / 2), seg=12, kind='metal')
# la mangeoire de graines et la coupelle d'eau : des coupes ouvertes
for (x, z, rt, rb, h, col) in ((0.2, -0.12, 0.09, 0.07, 0.055, VERDI), (-0.12, 0.06, 0.1, 0.08, 0.06, CREAM)):
    lathe('coupe', [(0.001, 0), (rb, 0), (rt, h), (rt + 0.006, h + 0.006), (rt - 0.01, h + 0.004), (rb - 0.01, 0.012), (0.001, 0.012)], (x, LITTER, z), col, seg=28, kind='metal' if col == VERDI else None)
    torus('bord', rt + 0.002, 0.006, (x, LITTER + h + 0.004, z), BRASS, seg=28, minor=5, kind='metal')
ell('graines', (0.07, 0.03, 0.07), (0.2, LITTER + 0.035, -0.12), 0xe2b84a, seg=16)
# la clochette
link('cordon', (0.12, Y0, -0.02), (0.12, Y0 - 0.2, -0.02), 0.004, 0xb08a5a, seg=5)
lathe('cloche', [(0.001, 0.05), (0.012, 0.048), (0.02, 0.035), (0.028, 0.01), (0.034, 0.0), (0.03, -0.004), (0.001, 0.004)], (0.12, Y0 - 0.26, -0.02), BRASS, seg=16, kind='metal')
ell('battant', (0.009, 0.009, 0.009), (0.12, Y0 - 0.265, -0.02), 0xb88a36, seg=8)
# le pot de lierre au bord du plateau et la tige qui grimpe
pa = BARS[7]
px, pz = math.cos(pa) * 0.555, math.sin(pa) * 0.555
pot(px, FLOOR, pz, 0.065, 0.08)
for i in range(3):
    a = pa + 0.6 * (i - 1)
    ivy_strand(bag, (px + math.cos(a) * 0.05, FLOOR + 0.075, pz + math.sin(a) * 0.05), 0.3 + 0.1 * i, [G_LEAF, G_DARK, 0x5aa266], size=0.06, seed=i + 7, dx=math.cos(a) * 0.1, dz=math.sin(a) * 0.1, wave=0.03)
rc = R + 0.026
for j in range(7):
    y = BAR0 + 0.06 + j * 0.11
    side = 1 if j % 2 else -1
    tang = Vector((-math.sin(pa), 0, math.cos(pa)))
    p = Vector((math.cos(pa) * rc, y, math.sin(pa) * rc))
    d = (tang * side + Vector((math.cos(pa), 0.3, math.sin(pa)))).normalized()
    leaf(bag(G_LEAF if j % 2 else G_DARK), p, d, 0.07, 0.035, 'heart', arch=0.2, fold=0.25, n=4, th=0.003)
tube_bm(bag(G_STEM), [(math.cos(pa) * rc + math.sin(y * 9) * 0.01, y, math.sin(pa) * rc) for y in [FLOOR + 0.07 + 0.1 * j for j in range(9)]], 0.006, 0.004, seg=5)
bag.flush('lierre')
print('aviary', export(os.path.join(OUT, 'aviary.glb'), bake=512, bake_ao=0.3, normal=0.5, pattern=0.3), 'faces')

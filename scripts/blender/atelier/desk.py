"""Le coin bureau : plateau de chêne épais sur un caisson à trois tiroirs sauge et deux pieds fuselés, l'écran gummy (son image est un plan
dans Desk.tsx), le tapis de cuir, la souris sur son tapis rond, le carnet et son stylo, la tasse, le cactus en fleur, le pot à crayons, le
casque, la corbeille à papier ; et la chaise de bois courbé, son coussin et son tricot ocre. Le clavier (touches) et la lampe sont à part.
Repère : le centre du bureau au sol (X, 0, Z de Desk.tsx), le mur côté -x, la chaise côté +x ; dessus du plateau à 0,76."""
from _lib import *

reset()
rnd = random.Random(4)
TOP = 0.76
# le plateau, son chant plus sombre, une ceinture en retrait
rbox('plateau', (0.76, 0.06, 1.74), (0, TOP - 0.03, 0), OAK, r=0.026, seg=4, kind='wood_v')
rbox('ceinture', (0.62, 0.07, 1.56), (0, TOP - 0.09, 0), OAK_D, r=0.02, seg=3, kind='wood')
# le caisson à tiroirs, côté lumière (+z)
rbox('caisson', (0.58, 0.58, 0.44), (-0.02, 0.37, 0.56), OAK_L, r=0.03, seg=4, kind='wood')
for k, y in enumerate((0.565, 0.385, 0.2)):
    rbox('tiroir', (0.03, 0.155 if k else 0.15, 0.37), (0.283, y, 0.56), SAGE, r=0.014, seg=3, kind='wood')
    link('poignee', (0.318, y, 0.5), (0.318, y, 0.62), 0.011, BRASS, seg=10)
    for z in (0.5, 0.62):
        ell('patte', (0.018, 0.013, 0.013), (0.305, y, z), BRASS, seg=8, kind='metal')
for x in (-0.24, 0.2):
    for z in (0.4, 0.72):
        lathe('boule', [(0.001, 0), (0.026, 0.004), (0.034, 0.03), (0.026, 0.07), (0.001, 0.09)], (x, 0, z), OAK_D, seg=12, kind='wood')
rbox('etiquette', (0.006, 0.035, 0.075), (0.301, 0.6, 0.56), CREAM, r=0.003, seg=1)
# deux pieds fuselés de l'autre côté, à bague de laiton
for x in (-0.28, 0.28):
    link('pied', (x * 1.06, 0, -0.76), (x, TOP - 0.1, -0.72), 0.022, OAK_D, r1=0.04, seg=14, bevel=0.004)
    link('bague', (x * 1.055, 0.05, -0.757), (x * 1.05, 0.085, -0.755), 0.0275, BRASS, seg=14)
link('traverse', (-0.29, 0.3, -0.744), (0.29, 0.3, -0.744), 0.015, OAK_D, seg=8)
# l'écran : coque blanche bombée, menton, cou courbé, socle rond, un mot collé sur le bord
rbox('coque', (0.055, 0.46, 0.7), (-0.18, TOP + 0.37, 0), WHITE, r=0.026, seg=5)
rbox('cadre', (0.012, 0.392, 0.636), (-0.1545, TOP + 0.39, 0), 0x34303c, r=0.005, seg=2)
ell('bosse', (0.05, 0.14, 0.2), (-0.2, TOP + 0.36, 0), CREAM, seg=18)
ell('point', (0.004, 0.011, 0.011), (-0.153, TOP + 0.165, 0), SAGE, seg=8)
sweep('cou', [(-0.2, TOP + 0.02, 0), (-0.235, TOP + 0.1, 0), (-0.21, TOP + 0.24, 0)], 0.036, WHITE, r1=0.03, seg=12)
lathe('socle', [(0.001, 0), (0.115, 0), (0.12, 0.01), (0.105, 0.022), (0.001, 0.026)], (-0.2, TOP, 0), WHITE, seg=28)
rbox('postit', (0.004, 0.07, 0.07), (-0.147, TOP + 0.545, 0.29), 0xf6d071, r=0.0015, seg=1)
rbox('postit2', (0.004, 0.06, 0.06), (-0.146, TOP + 0.53, 0.235), BLUSH, r=0.0015, seg=1)
# le sous-main de cuir sous le clavier (dessus à TOP + 0,008)
rbox('sousmain', (0.34, 0.012, 0.74), (0.18, TOP + 0.002, 0), 0x7a4c3a, r=0.005, seg=2, kind='leather')
# la souris sur son tapis rond
cyl('tapis_s', 0.075, 0.006, (0.22, TOP + 0.003, 0.47), TERRA, seg=22, bevel=0.002)
ell('souris', (0.042, 0.024, 0.029), (0.22, TOP + 0.022, 0.47), WHITE, seg=16)
ell('molette', (0.01, 0.006, 0.005), (0.195, TOP + 0.043, 0.47), PRUSS, seg=8)
# le carnet à élastique et son stylo, deux feuilles dessous
put(rbox('feuille_a', (0.2, 0.004, 0.27), (0, 0, 0), CREAM, r=0.001, seg=1), (0.12, TOP + 0.003, -0.56), 0, -0.25)
book(0.13, TOP + 0.006, -0.56, 0.17, 0.026, 0.23, PRUSS, 0.2)
put(rbox('elastique', (0.008, 0.031, 0.234), (0, 0, 0), OCHRE, r=0.002, seg=1), (0.18, TOP + 0.019, -0.57), 0, 0.2)
link('stylo', (0.08, TOP + 0.042, -0.62), (0.15, TOP + 0.042, -0.49), 0.007, TERRA, seg=8)
link('stylo_b', (0.15, TOP + 0.042, -0.49), (0.16, TOP + 0.042, -0.471), 0.006, BRASS, r1=0.002, seg=8)
# la tasse sur son dessous de verre
cyl('dessous', 0.055, 0.008, (0.21, TOP + 0.004, 0.68), OAK_D, seg=18, bevel=0.002)
mug(0.21, TOP + 0.008, 0.68, TERRA, -0.7, r=0.044, h=0.088)
# le pot à crayons
cup_open(-0.2, TOP, -0.48, 0.05, 0.11, BLUSH)
pencils(-0.2, TOP, -0.48, 0.045, 0.11, rnd, n=7, L=0.18)
# le cactus : colonne à côtes, un bras, une fleur rose
cx, cz = -0.2, 0.6
potv(cx, TOP, cz, 0.062, 0.1, CREAM)
def cactus(x, y, z, r, h, n=8):
    o = lathe('cactus', [(0.001, 0), (r * 0.8, 0.0), (r, h * 0.2), (r, h * 0.7), (r * 0.75, h * 0.9), (r * 0.35, h * 0.98), (0.001, h)], (0, 0, 0), LEAF, seg=n * 4)
    warp(o, lambda a, b, c: (a * (1 + 0.16 * math.cos(n * math.atan2(c, a))), b, c * (1 + 0.16 * math.cos(n * math.atan2(c, a)))))
    recolor(o, lambda a, b, c, i: LEAF_L if math.cos(n * math.atan2(c, a)) > 0.3 else LEAF)
    return place(o, (x, y, z))
cactus(cx, TOP + 0.085, cz, 0.045, 0.21)
sweep('coude', [(cx, TOP + 0.15, cz + 0.03), (cx, TOP + 0.15, cz + 0.07), (cx, TOP + 0.18, cz + 0.085)], 0.018, LEAF, seg=10)
cactus(cx, TOP + 0.165, cz + 0.085, 0.025, 0.09, 6)
for i in range(6):
    a = i * math.tau / 6
    ell('petale', (0.016, 0.008, 0.01), (cx + math.cos(a) * 0.017, TOP + 0.3, cz + math.sin(a) * 0.017), 0xe98aa0, rot=(0, -a, 0), seg=8)
ell('coeur', (0.01, 0.009, 0.01), (cx, TOP + 0.306, cz), OCHRE, seg=8)
# le casque posé à plat devant le caisson de l'écran
hx, hz = -0.02, 0.72
put(torus('arceau', 0.075, 0.011, (0, 0, 0), PRUSS, seg=26, minor=8), (hx, TOP + 0.03, hz))
for s in (-1, 1):
    put(cyl('oreillette', 0.036, 0.03, (0, 0, 0), CREAM, seg=16, bevel=0.01), (hx + 0.055, TOP + 0.034, hz + s * 0.052), PI / 2, 0, 0)
    put(cyl('mousse', 0.03, 0.016, (0, 0, 0), TERRA, seg=16, bevel=0.006), (hx + 0.055, TOP + 0.034, hz + s * 0.033), PI / 2, 0, 0)
# la corbeille de rotin sous le bureau et ses boules de papier
wx, wz = 0.02, -0.4
lathe('corbeille', [(0.001, 0), (0.1, 0), (0.115, 0.02), (0.145, 0.29), (0.15, 0.3), (0.14, 0.3), (0.105, 0.03), (0.001, 0.03)], (wx, 0, wz), 0xc9a26a, seg=24, kind='fabric')
for y, r in ((0.03, 0.118), (0.12, 0.128), (0.21, 0.138), (0.3, 0.148)):
    band('tresse', r, 0.009, y, OAK_D, (wx, 0, wz), seg=24, minor=6)
for dx, dy, dz in ((0.02, 0.27, 0.03), (-0.06, 0.26, -0.03), (0.05, 0.25, -0.06), (0.0, 0.32, -0.01)):
    ell('papier', (0.05, 0.045, 0.048), (wx + dx, dy, wz + dz), CREAM, seg=8)
# la chaise de bois courbé, dos à +x, l'assise ronde, le cercle des pieds
c = 0.75
for sx in (-1, 1):
    for sz in (-1, 1):
        sweep('pied_c', [(c + sx * 0.225, 0, sz * 0.225), (c + sx * 0.18, 0.24, sz * 0.18), (c + sx * 0.155, 0.47, sz * 0.155)], 0.018, OAK_D, r1=0.026, seg=10, kind='wood_v')
band('cercle', 0.235, 0.012, 0.22, OAK_D, (c, 0, 0), seg=30)
lathe('assise', [(0.001, 0), (0.2, 0), (0.235, 0.012), (0.24, 0.035), (0.225, 0.055), (0.001, 0.055)], (c, 0.445, 0), OAK_D, seg=30, kind='wood')
lathe('coussin', [(0.001, 0), (0.17, 0), (0.205, 0.018), (0.21, 0.035), (0.19, 0.055), (0.1, 0.068), (0.001, 0.062)], (c, 0.497, 0), SAGE, seg=28, kind='fabric')
band('passepoil', 0.209, 0.007, 0.528, CREAM, (c, 0, 0), seg=30, minor=6)
for i in range(4):
    a = i * PI / 2 + 0.6
    ell('bouton', (0.014, 0.008, 0.014), (c + math.cos(a) * 0.09, 0.563, math.sin(a) * 0.09), OCHRE, seg=8)
sweep('dossier', [(c + 0.15, 0.48, -0.19), (c + 0.215, 0.72, -0.21), (c + 0.24, 0.9, -0.14), (c + 0.25, 0.97, 0), (c + 0.24, 0.9, 0.14), (c + 0.215, 0.72, 0.21), (c + 0.15, 0.48, 0.19)], 0.021, OAK_D, seg=10, sub=5, kind='wood_v')
sweep('dossier_i', [(c + 0.185, 0.49, -0.1), (c + 0.215, 0.7, -0.115), (c + 0.23, 0.83, 0), (c + 0.215, 0.7, 0.115), (c + 0.185, 0.49, 0.1)], 0.014, OAK_D, seg=8, sub=5, kind='wood_v')
# le tricot ocre jeté sur le dossier : deux pans épais et une manche qui pend
o = rbox('tricot', (0.075, 0.36, 0.3), (0, 0, 0), OCHRE, r=0.036, seg=5, kind='knit')
put(o, (c + 0.272, 0.79, 0.0), 0, 0, -0.1)
o = rbox('tricot_av', (0.07, 0.24, 0.28), (0, 0, 0), OCHRE, r=0.034, seg=5, kind='knit')
put(o, (c + 0.185, 0.86, 0.0), 0, 0, -0.1)
ell('tricot_haut', (0.09, 0.045, 0.15), (c + 0.235, 0.96, 0), OCHRE, seg=18, kind='knit')
sweep('manche', [(c + 0.26, 0.94, 0.14), (c + 0.29, 0.8, 0.185), (c + 0.27, 0.62, 0.19)], 0.04, OCHRE, r1=0.034, seg=10, kind='knit')
ell('poignet', (0.04, 0.026, 0.04), (c + 0.268, 0.61, 0.19), OCHRE_D, seg=12, kind='knit')
put(rbox('cotes', (0.084, 0.04, 0.306), (0, 0, 0), OCHRE_D, r=0.018, seg=3, kind='knit'), (c + 0.287, 0.64, 0), 0, 0, -0.1)
save('desk', bake=512, bake_ao=0.4)

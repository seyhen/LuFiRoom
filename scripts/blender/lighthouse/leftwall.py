"""Le mur de gauche, en un seul modèle (repère de la pièce) : la corniche, les corbeaux, la traverse du lambris, le pilastre de l'angle
(fût, base, chapiteau, bagues de laiton), la patère de chêne avec le ciré jaune du gardien (manches, col relevé, boutons de laiton,
poches à rabat, une tache de sel) et son suroît, le cadre du tableau de navire (la toile peinte reste dans le TSX), la potence et la
cage de la lanterne de tempête (son verre reste dans le TSX), la guirlande de fanions de signaux et ses deux pitons. La corne de brume
a son propre modèle."""
from _lib import *
reset()
OIL, OIL_D = 0xf2c24c, 0xd49a2a
# ——— corniche, corbeaux, traverse
rbox('cavet', (0.12, 0.13, 6.5), (-2.94, 4.17, -0.07), CREAM, r=0.04, seg=3)
rbox('filet_c', (0.19, 0.05, 6.5), (-2.9, 4.26, -0.07), CREAM, r=0.02, seg=2)
rbox('bandeau', (0.16, 0.04, 6.4), (-2.93, 4.11, -0.07), OAK_P, r=0.015, seg=2, kind='wood')
rbox('traverse', (0.04, 0.05, 6.4), (-2.935, 0.72, -0.07), NAVY_D, r=0.015, seg=2)
for z in (-2.6, -1.4, -0.25, 1.0):
    prism('corbeau', [(-0.05, 0.0), (0.06, 0.0), (0.06, -0.06), (0.0, -0.24), (-0.05, -0.24)], 0.1, (-2.93, 4.06, z), OAK_D, r=0.02, kind='wood')
    ell('goutte', (0.035, 0.035, 0.035), (-2.88, 3.83, z), OAK, seg=10, kind='wood')
# ——— le pilastre de l'angle
with grp((-2.9, 0, -2.9)):
    rbox('fut', (0.2, 3.7, 0.2), (0, 2.1, 0), CREAM, r=0.035, seg=3)
    for k in range(3):
        rbox('cannelure', (0.03, 3.0, 0.212), (-0.06 + k * 0.06, 2.1, 0), 0xe6dfcf, r=0.012, seg=2)
        rbox('cannelure2', (0.212, 3.0, 0.03), (0, 2.1, -0.06 + k * 0.06), 0xe6dfcf, r=0.012, seg=2)
    rbox('base', (0.27, 0.22, 0.27), (0, 0.11, 0), OAK_D, r=0.04, seg=3, kind='wood')
    rbox('tore', (0.25, 0.1, 0.25), (0, 0.27, 0), OAK, r=0.035, seg=3, kind='wood')
    rbox('chapiteau', (0.29, 0.14, 0.29), (0, 3.98, 0), OAK, r=0.045, seg=3, kind='wood')
    rbox('astragale', (0.24, 0.05, 0.24), (0, 3.88, 0), OAK_D, r=0.02, seg=2, kind='wood')
    for y in (1.6, 2.6):
        rbox('bague', (0.23, 0.04, 0.23), (0, y, 0), BRASS, r=0.012, seg=2, kind='metal')
# ——— le ciré et le suroît, pendus à une patère (dessinés face +z, tournés vers +x)
with grp((-2.93, 0, -1.0), ry=PI2):
    rbox('patere', (0.5, 0.05, 0.05), (0, 2.78, 0), OAK_D, r=0.015, seg=2, kind='wood')
    for x in (-0.15, 0.22):
        tube('cheville', [(x, 2.78, 0.0), (x, 2.8, 0.09), (x, 2.84, 0.12)], 0.016, OAK, seg=6, kind='wood')
    with grp((0, 2.78, 0.1), s=1.35):
        # le corps : un trapèze épais aux bords ronds, plus large en bas
        prism('cire', [(-0.17, -0.05), (0.17, -0.05), (0.24, -0.75), (-0.24, -0.75)], 0.12, (0, 0, 0), OIL, r=0.05, seg=4, kind='leather')
        prism('rabat_av', [(0.0, -0.08), (0.04, -0.08), (0.04, -0.74), (0.0, -0.74)], 0.02, (0, 0, 0.062), OIL_D, r=0.008, kind='leather')
        for y in (-0.2, -0.36, -0.52):
            cyl('bouton', 0.018, 0.012, (0.02, y, 0.078), BRASS, rot=(PI2, 0, 0), seg=10, bevel=0.003, kind='metal')
        for sx in (-1, 1):
            rbox('poche', (0.12, 0.13, 0.02), (sx * 0.12, -0.56, 0.06), OIL_D, r=0.012, seg=2, kind='leather')
            rbox('rabat', (0.13, 0.04, 0.025), (sx * 0.12, -0.49, 0.066), OIL, r=0.012, seg=2, kind='leather')
            # les manches qui pendent le long du corps
            tube('manche', [(sx * 0.17, -0.08, 0.0), (sx * 0.23, -0.3, 0.01), (sx * 0.235, -0.58, 0.02)], [0.065, 0.058, 0.055], OIL, seg=10, kind='leather')
            torus('poignet', 0.05, 0.012, (sx * 0.235, -0.6, 0.02), OIL_D, seg=12, minor=5, kind='leather')
        # le col relevé et la capuche roulée
        ell('col', (0.17, 0.06, 0.09), (0, -0.04, 0.0), OIL_D, seg=16, kind='leather')
        ell('sel', (0.05, 0.03, 0.006), (-0.1, -0.66, 0.062), 0xf6e6b0, seg=10)
    # le suroît sur la seconde cheville
    with grp((0.22, 2.95, 0.22), rx=-0.5):
        ell('calotte', (0.14, 0.085, 0.14), (0, 0.0, 0), OIL, seg=18, kind='leather')
        lathe('bord', [(0.0001, -0.01), (0.15, -0.012), (0.2, -0.03), (0.205, -0.02), (0.15, 0.0), (0.0001, 0.0)], (0, 0, 0), OIL_D, seg=24, kind='leather')
        tube('jugulaire', [(-0.12, -0.02, 0.0), (0.0, -0.12, 0.04), (0.12, -0.02, 0.0)], 0.007, 0x4a3a30, seg=6, kind='leather')
# ——— le cadre du tableau (la toile peinte est dans le TSX, à 0,028 devant)
with grp((-2.96, 3.35, -0.05), ry=PI2):
    rbox('fond_t', (0.86, 0.58, 0.02), (0, 0, -0.012), OAK_D, r=0.006, seg=2, kind='wood')
    for x, y, w, h in ((0, 0.3, 0.97, 0.07), (0, -0.3, 0.97, 0.07), (0.45, 0, 0.07, 0.6), (-0.45, 0, 0.07, 0.6)):
        rbox('cadre', (w, h, 0.07), (x, y, 0.0), OAK, r=0.025, seg=3, kind='wood')
    for sx in (-1, 1):
        for sy in (-1, 1):
            ell('coin', (0.03, 0.03, 0.02), (sx * 0.45, sy * 0.3, 0.035), BRASS_D, seg=8, kind='metal')
    rbox('cartel', (0.14, 0.035, 0.012), (0, -0.3, 0.04), BRASS, r=0.004, seg=1, kind='metal')
# ——— la lanterne de tempête au mur (son verre est dans le TSX)
with grp((-2.97, 2.45, 2.8)):
    rbox('platine', (0.04, 0.22, 0.13), (0, 0, 0), IRON, r=0.014, seg=2, kind='metal')
    tube('potence', [(0.0, -0.06, 0), (0.12, 0.02, 0), (0.24, 0.07, 0), (0.31, 0.04, 0)], 0.016, IRON, seg=6, kind='metal')
    torus('crochet', 0.035, 0.01, (0.3, 0.01, 0), IRON, rot=(PI2, 0, 0), seg=12, minor=5, kind='metal')
    with grp((0.3, -0.3, 0)):
        lathe('socle', [(0.0001, 0), (0.08, 0), (0.09, 0.015), (0.08, 0.035), (0.06, 0.04), (0.0001, 0.04)], (0, 0, 0), IRON, seg=16, kind='metal')
        for i in range(4):
            a = i / 4 * TAU + PI / 4
            cyl('montant', 0.008, 0.2, (math.cos(a) * 0.075, 0.13, math.sin(a) * 0.075), IRON, seg=6, kind='metal')
        ell('meche', (0.026, 0.05, 0.026), (0, 0.07, 0), BRASS, seg=10, kind='metal')
        lathe('chapeau', [(0.0001, 0.22), (0.09, 0.22), (0.095, 0.235), (0.06, 0.27), (0.03, 0.3), (0.0001, 0.305)], (0, 0, 0), BRASS, seg=16, kind='metal')
        torus('anneau', 0.04, 0.008, (0, 0.33, 0), IRON, rot=(PI2, 0, 0), seg=12, minor=5, kind='metal')
# ——— la guirlande de fanions
A, B, SAG = (-2.93, 4.02, 0.7), (-2.93, 4.02, 3.0), 0.12
def at(t):
    return (A[0], A[1] - 4 * SAG * t * (1 - t), A[2] + (B[2] - A[2]) * t)
tube('drisse', [at(k / 12) for k in range(13)], 0.007, ROPE_D, seg=5, kind='knit')
COLS = (RED, CREAM, NAVY, 0xf2c24c, 0x3a6a9c)
SHAPES = ([(-0.075, 0), (0.075, 0), (0, -0.19)], [(-0.075, 0), (0.075, 0), (0.075, -0.15), (-0.075, -0.15)], [(-0.075, 0), (0.075, 0), (0.075, -0.17), (0, -0.1), (-0.075, -0.17)])
for i in range(12):
    t = (i + 0.7) / 12.4
    x, y, z = at(t)
    with grp((x + 0.014, y - 0.006, z), ry=PI2, rz=(0.07 if i % 2 else -0.05)):
        prism('fanion', SHAPES[i % 3], 0.012, (0, 0, 0), COLS[(i * 2) % 5], r=0.004, kind='fabric')
for z in (0.7, 3.0):
    ell('piton', (0.03, 0.03, 0.03), (-2.95, 4.03, z), BRASS_D, seg=8, kind='metal')
save('leftwall', bake=512, normal=0.4, pattern=0.25, bake_ao=0.45)

"""Ce qui traîne par terre, en un seul modèle (repère de la pièce) : les bottes de marin qui sèchent devant le poêle (tige creuse à
revers rouge, pied rond, talon, semelle crantée), le sac de marin de toile et ses ganses, la feuille de chants et l'harmonica devant
le coffre, la nasse à homards en lattes et sa bouée de liège, la caisse à claire-voie pleine de filets et de flotteurs de verre, le seau
de zinc et sa serpillière, la longue-vue sur trépied braquée vers le hublot, la cage de la lanterne de tempête posée sur le tonneau
(son verre reste dans le TSX)."""
from _lib import *
reset()
BOOT, SOLE, CANVAS, ZINC = 0x2e3a4a, 0xc9a35a, 0xd8c49a, 0x9aa6b0
GLASS_F = (0x7cc4a8, 0x6fb0c8, 0x9cc88a)


def boot(pos, ry, lean=0.0):
    with grp(pos, ry=ry, rz=lean):
        # la tige, creuse : on voit dedans
        lathe('tige', [(0.0001, 0.06), (0.085, 0.06), (0.09, 0.2), (0.1, 0.4), (0.088, 0.405), (0.078, 0.2), (0.07, 0.12), (0.0001, 0.12)], (0, 0, -0.05), BOOT, seg=20, kind='leather')
        torus('revers', 0.095, 0.022, (0, 0.39, -0.05), RED, seg=20, minor=6, kind='leather')
        ell('cou', (0.085, 0.07, 0.15), (0, 0.075, 0.07), BOOT, seg=18, kind='leather')
        ell('bout', (0.075, 0.058, 0.08), (0, 0.062, 0.19), BOOT, seg=16, kind='leather')
        ell('talon', (0.075, 0.05, 0.07), (0, 0.05, -0.08), BOOT, seg=14, kind='leather')
        rbox('semelle', (0.16, 0.035, 0.42), (0, 0.018, 0.05), SOLE, r=0.016, seg=3, kind='leather')
        for k in range(6):
            rbox('cran', (0.15, 0.01, 0.016), (0, 0.004, -0.12 + k * 0.06), 0x9c7c40, r=0.004, seg=1)
        rbox('tirant', (0.03, 0.09, 0.014), (0, 0.38, -0.155), RED, r=0.006, seg=2, rot=(0.1, 0, 0), kind='leather')


boot((-1.5, 0, -1.68), 0.5)
boot((-1.12, 0, -1.42), 0.9, lean=0.0)
# ——— le sac de marin
with grp((-1.5, 0.15, 2.88), ry=0.5):
    cyl('sac', 0.15, 0.42, (0, 0, 0), CANVAS, rot=(0, 0, PI2), seg=22, bevel=0.06, kind='fabric')
    for s in (-1, 1):
        ell('fond_s', (0.06, 0.14, 0.14), (s * 0.21, 0, 0), CANVAS, seg=16, kind='fabric')
    for x in (-0.1, 0.1):
        torus('ganse', 0.152, 0.012, (x, 0, 0), NAVY_D, rot=(0, 0, PI2), seg=22, minor=6, kind='fabric')
    torus('cordon', 0.07, 0.012, (0, 0.15, 0), RED, rot=(PI2, 0, 0), seg=14, minor=5, kind='knit')
    ell('fronce', (0.05, 0.04, 0.05), (0.26, 0.0, 0), 0xc4ae82, seg=10, kind='fabric')
    rbox('etiquette', (0.08, 0.1, 0.01), (0.04, 0.02, 0.152), CREAM, r=0.004, seg=1, rot=(-0.1, 0, 0))
    ell('reprise', (0.05, 0.04, 0.008), (-0.08, -0.04, 0.146), 0xb8a47c, seg=8, kind='fabric')
# ——— la feuille de chants et l'harmonica
with grp((2.4, 0.004, 1.0), s=1.55):
    with grp(ry=0.3):
        rbox('feuille', (0.13, 0.006, 0.17), (0, 0.003, 0), 0xf4ecd6, r=0.002, seg=1, kind='fabric')
        for z in (-0.05, -0.025, 0, 0.025, 0.05):
            rbox('portee', (0.1, 0.0016, 0.003), (0, 0.0068, z), NAVY_D, r=0.0007, seg=1)
    with grp((0.015, 0.012, 0.02), ry=-0.5):
        rbox('peigne', (0.13, 0.03, 0.038), (0, 0.015, 0), IRON_L, r=0.008, seg=2, kind='metal')
        for y in (0.031, -0.001):
            rbox('capot', (0.136, 0.006, 0.042), (0, y, 0), BRASS_D, r=0.003, seg=1, kind='metal')
        for x in (-0.045, -0.027, -0.009, 0.009, 0.027, 0.045):
            rbox('trou', (0.008, 0.014, 0.004), (x, 0.015, 0.0195), NAVY_D, r=0.002, seg=1)
# ——— la nasse à homards
with grp((2.5, 0.02, 1.5), ry=0.35):
    rbox('fond_n', (0.62, 0.04, 0.4), (0, 0.02, 0), OAK_D, r=0.014, seg=2, kind='wood')
    for i in range(9):
        a = i / 8 * PI
        cyl('latte', 0.011, 0.6, (0, 0.04 + math.sin(a) * 0.17, math.cos(a) * 0.19), OAK, rot=(0, 0, PI2), seg=6, kind='wood_v')
    for x in (-0.28, 0, 0.28):
        tube('arceau', [(x, 0.04 + math.sin(k / 10 * PI) * 0.18, math.cos(k / 10 * PI) * 0.2) for k in range(11)], 0.014, OAK_D, seg=6, kind='wood')
    lathe('entonnoir', [(0.075, -0.05), (0.12, 0.05), (0.11, 0.055), (0.065, -0.045)], (0.31, 0.13, 0), ROPE_D, rot=(0, 0, -PI2), seg=12, kind='knit')
    ell('liege', (0.08, 0.06, 0.06), (-0.14, 0.28, 0.0), RED, seg=14)
    torus('liege_c', 0.06, 0.008, (-0.14, 0.28, 0.0), CREAM, rot=(0, 0, PI2), seg=14, minor=4)
    tube('orin', [(-0.08, 0.27, 0), (0.0, 0.25, 0.05), (0.1, 0.22, 0.12), (0.25, 0.08, 0.2)], 0.007, ROPE, seg=5, kind='knit')
# ——— la caisse à claire-voie, ses filets et ses flotteurs
with grp((1.85, 0, 2.75), ry=-0.15):
    rbox('fond_c', (0.4, 0.03, 0.32), (0, 0.02, 0), OAK_D, r=0.01, seg=2, kind='wood')
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('coin', (0.045, 0.3, 0.045), (sx * 0.205, 0.15, sz * 0.165), OAK, r=0.012, seg=2, kind='wood')
    for y in (0.06, 0.15, 0.24):
        for sz in (-1, 1):
            rbox('latte_l', (0.38, 0.05, 0.02), (0, y, sz * 0.18), OAK_P, r=0.008, seg=2, kind='wood')
        for sx in (-1, 1):
            rbox('latte_c', (0.02, 0.05, 0.31), (sx * 0.22, y, 0), OAK_P, r=0.008, seg=2, kind='wood')
    ell('filet', (0.19, 0.07, 0.15), (0, 0.26, 0), ROPE, seg=16, kind='knit')
    tube('filet_p', [(0.15, 0.28, 0.1), (0.25, 0.2, 0.2), (0.26, 0.04, 0.26)], 0.025, ROPE_D, seg=8, kind='knit')
    for i, (x, z) in enumerate(((-0.1, 0.07), (0.08, -0.06), (0.1, 0.1))):
        ell('flotteur', (0.065, 0.065, 0.065), (x, 0.34, z), GLASS_F[i], seg=16)
        ell('reflet', (0.018, 0.012, 0.01), (x + 0.025, 0.375, z + 0.05), 0xe8f6f0, seg=8)
        torus('resille', 0.066, 0.006, (x, 0.34, z), ROPE_D, seg=16, minor=4, kind='knit')
        torus('resille2', 0.066, 0.006, (x, 0.34, z), ROPE_D, rot=(PI2, 0, 0), seg=16, minor=4, kind='knit')
# ——— le seau de zinc et la serpillière
with grp((2.72, 0, 2.55)):
    lathe('seau', [(0.0001, 0), (0.125, 0), (0.16, 0.27), (0.168, 0.275), (0.16, 0.282), (0.152, 0.27), (0.118, 0.012), (0.0001, 0.012)], (0, 0, 0), ZINC, seg=24, kind='metal')
    for y in (0.06, 0.2):
        torus('cercle', 0.13 + y * 0.125, 0.007, (0, y, 0), 0x8a96a0, seg=24, minor=4, kind='metal')
    cyl('eau', 0.143, 0.01, (0, 0.2, 0), 0x6f8a96, seg=20)
    tube('anse', [(-0.165, 0.25, 0), (-0.12, 0.38, 0.04), (0, 0.43, 0.06), (0.12, 0.38, 0.04), (0.165, 0.25, 0)], 0.007, IRON, seg=5, kind='metal')
    with grp((0.02, 0.06, 0), rz=0.14):
        cyl('manche', 0.014, 0.62, (0, 0.47, 0), OAK_P, seg=8, kind='wood')
        for k in range(9):
            a = k / 9 * TAU
            tube('frange', [(0, 0.16, 0), (math.cos(a) * 0.06, 0.12, math.sin(a) * 0.06), (math.cos(a) * 0.08, 0.16, math.sin(a) * 0.08)], 0.02, CREAM if k % 2 else 0xe6dcc4, seg=6, kind='knit')
# ——— la longue-vue sur trépied
with grp((1.0, 0, -2.4)):
    Rr, H = 0.3, 1.12
    for k in range(3):
        a = 0.5 + k * TAU / 3
        tube('jambe', [(math.cos(a) * Rr, 0.0, math.sin(a) * Rr), (math.cos(a) * 0.04, H, math.sin(a) * 0.04)], [0.022, 0.016], OAK_D, seg=8, kind='wood')
        ell('patin', (0.03, 0.018, 0.03), (math.cos(a) * Rr, 0.012, math.sin(a) * Rr), BRASS_D, seg=8, kind='metal')
    cyl('tete', 0.055, 0.06, (0, H + 0.02, 0), BRASS, seg=16, bevel=0.012, kind='metal')
    cyl('col', 0.014, 0.18, (0, H + 0.09, 0), BRASS_D, seg=8, kind='metal')
    with grp((0, H + 0.2, 0), rx=-0.95):
        cyl('tube1', 0.042, 0.34, (0, 0.05, 0), BRASS, seg=18, bevel=0.008, kind='metal')
        cyl('manchon', 0.054, 0.2, (0, 0.0, 0), LEATHER, seg=18, bevel=0.015, kind='leather')
        cyl('tube2', 0.035, 0.3, (0, 0.3, 0), BRASS_D, seg=16, bevel=0.006, kind='metal')
        lathe('bonnette', [(0.03, 0.45), (0.06, 0.48), (0.062, 0.55), (0.054, 0.556), (0.05, 0.5), (0.03, 0.47)], (0, 0, 0), BRASS, seg=18, kind='metal')
        cyl('objectif', 0.05, 0.012, (0, 0.545, 0), 0x6a8aa8, seg=16)
        cyl('oculaire', 0.024, 0.1, (0, -0.18, 0), IRON, r_top=0.022, seg=12, bevel=0.005, kind='metal')
        cyl('oeilleton', 0.032, 0.025, (0, -0.24, 0), BRASS, seg=12, bevel=0.008, kind='metal')
# ——— la cage de la lanterne de tempête sur le tonneau (dessus à 0,92)
with grp((2.55, 0.92, -2.35)):
    lathe('socle_l', [(0.0001, 0), (0.1, 0), (0.11, 0.015), (0.1, 0.035), (0.08, 0.04), (0.0001, 0.04)], (0, 0, 0), IRON, seg=16, kind='metal')
    for i in range(4):
        a = i / 4 * TAU + 0.4
        cyl('montant_l', 0.008, 0.24, (math.cos(a) * 0.085, 0.15, math.sin(a) * 0.085), IRON, seg=6, kind='metal')
    ell('meche_l', (0.022, 0.04, 0.022), (0, 0.08, 0), BRASS, seg=10, kind='metal')
    lathe('chapeau_l', [(0.0001, 0.255), (0.1, 0.255), (0.105, 0.27), (0.06, 0.3), (0.03, 0.32), (0.0001, 0.325)], (0, 0, 0), IRON, seg=16, kind='metal')
    tube('anse_l', [(-0.07, 0.3, 0), (-0.05, 0.37, 0), (0.0, 0.39, 0), (0.05, 0.37, 0), (0.07, 0.3, 0)], 0.009, IRON, seg=5, kind='metal')
save('floor', bake=512, normal=0.4, pattern=0.25, bake_ao=0.45)

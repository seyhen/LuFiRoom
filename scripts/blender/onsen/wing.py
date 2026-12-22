"""L'aile du ryokan (repère du monde de la pièce) : le mur de cèdre, les poteaux et les traverses, le seuil et le linteau des shōji, les
cadres et petits bois (kumiko) devant le papier, la frise et ses barreaux, l'entrait, les ex-voto (ema) au mur du fond ; l'engawa : un
plancher de lames, son soubassement, les pieds sur leurs pierres, deux grilles d'aération, trois poteaux d'avant-toit sur leurs socles
de pierre (soseki). Les panneaux de papier des shōji et de la frise (qui s'allument le soir) restent des plans dans le TSX, à x -2,995."""
from _lib import *

reset()
CED, CED_L, DK = 0x4a3428, 0x5d4334, 0x8a5e3e
X0, X1, Z0, Z1, TOP = -3.0, -1.95, -2.7, 3.05, 0.42
FACE = -2.995  # le plan du papier
# ----- le mur
rbox('mur', (0.34, 3.3, 6.54), (-3.17, 1.65, -0.07), CED, r=0.05, seg=4, kind='wood_v')
# le seuil (rail des shōji) et le linteau, l'entrait, la traverse
rbox('seuil', (0.12, 0.06, 6.3), (-2.95, 0.5, 0), HINOKI, r=0.02, seg=3, kind='wood')
rbox('linteau', (0.1, 0.08, 6.3), (-2.95, 2.6, 0), CED_L, r=0.02, seg=3, kind='wood')
rbox('entrait', (0.14, 0.14, 6.3), (-2.95, 3.28, 0), CED_L, r=0.035, seg=4, kind='wood')
# les poteaux entre les shōji
for z in (-2.0, -1.0, 0.0, 1.0, 2.0):
    rbox('poteau', (0.1, 2.16, 0.1), (-2.955, 1.55, z), CED_L, r=0.025, seg=3, kind='wood_v')
# devant chaque shōji : le cadre de hinoki, le panneau bas plein (koshi-ita), les petits bois (3 montants, 5 traverses)
for z in (-1.5, -0.5, 0.5, 1.5):
    for dz in (-0.455, 0.455):
        rbox('cadre_m', (0.03, 2.0, 0.05), (FACE + 0.02, 1.55, z + dz), HINOKI, r=0.008, seg=2, kind='wood_v')
    for y in (0.57, 2.53):
        rbox('cadre_t', (0.03, 0.045, 0.92), (FACE + 0.02, y, z), HINOKI, r=0.008, seg=2, kind='wood')
    rbox('koshi', (0.026, 0.24, 0.88), (FACE + 0.016, 0.7, z), HINOKI_D, r=0.01, seg=2, kind='wood')
    rbox('koshi_t', (0.03, 0.03, 0.9), (FACE + 0.02, 0.835, z), HINOKI, r=0.008, seg=2, kind='wood')
    for dz in (-0.225, 0.0, 0.225):
        rbox('kumiko_m', (0.016, 1.68, 0.016), (FACE + 0.012, 1.69, z + dz), HINOKI, r=0.004, seg=1, kind='wood')
    for y in (1.13, 1.41, 1.69, 1.97, 2.25):
        rbox('kumiko_t', (0.016, 0.016, 0.9), (FACE + 0.012, y, z), HINOKI, r=0.004, seg=1, kind='wood')
    # une poignée creuse (hikite) en laque noire sur le montant
    cyl('hikite', 0.022, 0.012, (FACE + 0.036, 1.5, z + 0.38), INK, rot=(0, 0, PI2), seg=12, bevel=0.004)
# la frise : la tringle et les barreaux devant le papier
rbox('frise_t', (0.03, 0.03, 6.3), (FACE + 0.012, 2.95, 0), CED_L, r=0.008, seg=2, kind='wood')
for z in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
    rbox('frise_b', (0.03, 0.62, 0.03), (FACE + 0.012, 2.95, z), CED_L, r=0.008, seg=2, kind='wood_v')
# ----- les ema au mur plein du fond : tringle de bambou, quatre plaquettes à toit, cordon, dessin rouge, indigo, céladon
g0 = (-3.0, 2.05, -2.95)
cyl('ema_tringle', 0.013, 0.72, (g0[0] + 0.02, g0[1], g0[2]), 0xcdb27a, rot=(PI2, 0, 0), seg=8, bevel=0.004, kind='wood_v')
for i, (z, c) in enumerate(((-0.26, RED), (-0.09, INDIGO), (0.09, CELADON), (0.26, RED))):
    y = g0[1] - 0.15 - (i % 2) * 0.03
    x = g0[0] + 0.03
    rbox('ema_cordon', (0.006, 0.1, 0.006), (x, y + 0.09, g0[2] + z), RED, r=0.002, seg=1)
    # la plaquette à cinq pans : un corps et un petit toit
    rbox('ema', (0.018, 0.13, 0.14), (x + 0.004, y - 0.01, g0[2] + z), HINOKI, r=0.008, seg=2, kind='wood')
    rbox('ema_toit', (0.024, 0.03, 0.16), (x + 0.004, y + 0.065, g0[2] + z), CED_L, r=0.01, seg=2, kind='wood')
    ell('ema_dessin', (0.006, 0.035, 0.035), (x + 0.014, y - 0.015, g0[2] + z), c, seg=12)
# ----- l'engawa
cz = (Z0 + Z1) / 2
rbox('soubassement', (X1 - X0 - 0.14, TOP - 0.1, Z1 - Z0 - 0.14), ((X0 + X1) / 2 - 0.02, (TOP - 0.1) / 2, cz), 0x3a2820, r=0.02, seg=2, kind='wood_v')
# les lames du plancher, dans le sens de la longueur, un léger jeu entre elles
xs = [X0 + 0.02 + i * 0.175 for i in range(6)]
for i, x in enumerate(xs):
    rbox('lame', (0.168, 0.06, Z1 - Z0), (x + 0.084, TOP - 0.03, cz), (DK, 0x93664a, 0x845a3a)[i % 3], r=0.018, seg=3, kind='wood')
# le chant de devant (l'engawa-gamachi) et les pieds sur leurs pierres
rbox('chant', (0.07, 0.11, Z1 - Z0 + 0.02), (X1 - 0.02, TOP - 0.1, cz), CED_L, r=0.02, seg=3, kind='wood')
for z in (-2.35, -1.2, 0.0, 1.2, 2.4):
    rbox('pied', (0.09, TOP - 0.16, 0.09), (X1 - 0.1, (TOP - 0.16) / 2 + 0.06, z), CED, r=0.02, seg=2, kind='wood_v')
    rock('pierre_pied', (X1 - 0.1, -0.01, z), (0.1, 0.08, 0.09), 0x9c968c, ry=z, seed=6, flat=True, sub=1)
# deux grilles d'aération (yukadashi) dans le soubassement
for z in (-1.15, 1.55):
    rbox('grille_cadre', (0.03, 0.24, 0.56), (X1 - 0.025, 0.2, z), HINOKI, r=0.01, seg=2, kind='wood')
    rbox('grille_fond', (0.03, 0.19, 0.5), (X1 - 0.018, 0.2, z), INK, r=0.006, seg=1)
    for y in (-0.066, -0.022, 0.022, 0.066):
        rbox('latte', (0.03, 0.018, 0.5), (X1 - 0.012, 0.2 + y, z), HINOKI, r=0.006, seg=2, kind='wood')
# les poteaux d'avant-toit sur leurs socles de pierre
for z in (-2.6, 0.15, 2.95):
    rbox('poteau_auvent', (0.13, 3.02, 0.13), (X1 + 0.02, 1.51 + TOP / 2, z), CED_L, r=0.03, seg=3, kind='wood_v')
    lathe('soseki', [(0.0001, 0), (0.12, 0), (0.13, 0.03), (0.11, 0.07), (0.08, 0.08), (0.0001, 0.08)], (X1 + 0.02, 0.0, z), 0x868b92, seg=16, kind='stone')
    # le gousset sous l'avant-toit
    rbox('gousset', (0.09, 0.08, 0.32), (X1 + 0.02, 3.05, z), CED_L, r=0.025, seg=2, kind='wood')
# la marche de pierre (kutsunugi-ishi) où l'on laisse ses sandales
rock('kutsunugi', (-1.6, 0, -0.15), (0.34, 0.18, 0.28), 0x9a8676, ry=0.3, seed=7, flat=True, sub=3)
save('wing', bake=512)

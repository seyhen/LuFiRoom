"""Les bagages de l'allée et de la zone de la porte, en un seul modèle dans le repère du monde (origine de la pièce) :
la valise cabine corail (coque à nervures, deux coques et leur fermeture, poignée télescopique à moitié sortie, poignée de portage,
quatre roulettes doubles, coins de caoutchouc, deux autocollants de voyage, une étiquette au bout de son cordon), le sac de sport bleu
couché (un boudin à calottes passepoilées, anses, fermeture et tirette, poche, bandoulière qui traîne, étiquette), la valise menthe
(nervures, poignée, roulettes, autocollant), le sac du duty free (papier rouge à étiquette crème, anses de cordon, une bouteille et une
boîte de chocolat triangulaire qui dépassent), le magazine de bord tombé dans l'allée."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

CORAL, CORAL_D, CORAL_L, MINT, MINT_D, RUBBER, ALU, STEEL = 0xf09a86, 0xe0826e, 0xf6a894, 0x8fd9c6, 0x6cbba6, 0x2b2d36, 0xcbd1da, 0xdde2e8
BLUE, BLUE_D, BLUE_L, STRAP, CREAM, NAVY, LILAC, YELLOW = 0x6f8fd0, 0x4f6fb0, 0x7d9be0, 0x6a74a0, 0xf4efe0, 0x31407c, 0x7a63c0, 0xf4d27c
TOMATO, BOTTLE, BRASS, PAGES = 0xe8604a, 0x4a8f86, 0xd4a64a, 0xf4ecdc
PI2 = math.pi / 2

reset()


def case(col, col_d, col_l, w, h, d, ribs, stickers, handle_up=0.36):
    """une valise à coque rigide, debout, la face avant vers +z ; le sol à l'origine"""
    y = 0.12 + h / 2
    for sz in (-1, 1):
        rbox('coque', (w, h, d / 2 - 0.01), (0, y, sz * (d / 4 + 0.005)), col, r=0.08, seg=6)
    rbox('joint', (w - 0.02, h - 0.02, 0.03), (0, y, 0), RUBBER, r=0.06, seg=5)
    ell('bombe', (w / 2 - 0.04, h / 2 - 0.05, 0.03), (0, y, d / 2 - 0.005), col_l, seg=24)
    for x in ribs:
        rbox('nervure', (0.034, h - 0.14, 0.02), (x, y, d / 2 + 0.02), col_d, r=0.01, seg=3)
    # les coins de caoutchouc
    for sx in (-1, 1):
        for sy in (-1, 1):
            ell('coin', (0.05, 0.05, d / 2 - 0.02), (sx * (w / 2 - 0.035), y + sy * (h / 2 - 0.035), 0), RUBBER, seg=14)
    # la poignée de portage sur le dessus, la poignée télescopique (deux tiges, une poignée) derrière
    rbox('portage_b', (0.22, 0.02, 0.06), (0, y + h / 2 + 0.004, 0.02), RUBBER, r=0.008, seg=2)
    tube('portage', [(-0.09, y + h / 2, 0.02), (-0.07, y + h / 2 + 0.05, 0.02), (0.07, y + h / 2 + 0.05, 0.02), (0.09, y + h / 2, 0.02)], 0.016, RUBBER, seg=8)
    rbox('tele_b', (w - 0.1, 0.025, 0.07), (0, y + h / 2 + 0.005, -d / 2 + 0.06), RUBBER, r=0.01, seg=2)
    for x in (-0.11, 0.11):
        cyl('tige', 0.012, handle_up, (x, y + h / 2 + handle_up / 2, -d / 2 + 0.06), ALU, seg=10, kind='metal')
    rbox('tele_poignee', (0.3, 0.04, 0.055), (0, y + h / 2 + handle_up, -d / 2 + 0.06), RUBBER, r=0.018, seg=3)
    # quatre roulettes doubles pivotantes
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('chape', (0.06, 0.05, 0.06), (sx * (w / 2 - 0.05), 0.1, sz * (d / 2 - 0.05)), RUBBER, r=0.016, seg=3)
            for dz in (-0.017, 0.017):
                cyl('roue', 0.035, 0.02, (sx * (w / 2 - 0.05), 0.04, sz * (d / 2 - 0.05) + dz), 0x3a3d48, rot=(PI2, 0, 0), seg=16)
    # les autocollants de voyage : des disques et un rectangle posés sur la face
    for (x, yy, r, c) in stickers:
        cyl('autocollant', r, 0.006, (x, y + yy, d / 2 + 0.008), c, rot=(PI2, 0, 0), seg=20)
        cyl('autocollant_c', r * 0.55, 0.008, (x, y + yy, d / 2 + 0.009), CREAM, rot=(PI2, 0, 0), seg=16)


# la valise corail, dans l'allée
k = mark()
case(CORAL, CORAL_D, CORAL_L, 0.5, 0.74, 0.3, [-0.17, -0.085, 0.0, 0.085, 0.17], [(0.1, 0.2, 0.05, NAVY), (-0.12, -0.18, 0.04, MINT)], 0.32)
# l'étiquette au bout d'un cordon, accrochée à la poignée de portage
tube('cordon', [(0.09, 0.86, 0.04), (0.16, 0.8, 0.14), (0.2, 0.74, 0.16)], 0.004, STRAP, seg=5)
rbox('etiquette', (0.1, 0.06, 0.012), (0.21, 0.7, 0.168), CREAM, r=0.008, rot=(0, 0, -0.2), seg=2)
rbox('etiquette_b', (0.1, 0.018, 0.014), (0.21, 0.72, 0.169), NAVY, r=0.006, rot=(0, 0, -0.2), seg=2)
group(k, T(2.55, 0, 0.6) @ Ry(math.pi / 4))

# la valise menthe, contre le flanc devant la porte
k = mark()
case(MINT, MINT_D, 0x9fe2d0, 0.4, 0.56, 0.26, [-0.1, -0.03, 0.04, 0.11], [(0.08, 0.12, 0.045, CORAL), (-0.09, -0.12, 0.032, YELLOW)], 0.26)
group(k, T(2.15, 0, -0.65) @ Ry(0.35 + PI2))

# le sac de sport bleu, couché, les bouts passepoilés
k = mark()
cyl('corps', 0.15, 0.44, (0, 0.15, 0), BLUE, rot=(0, 0, PI2), seg=28, kind='fabric')
ell('affaisse', (0.22, 0.05, 0.13), (0, 0.27, 0), BLUE_L, seg=20, kind='fabric')
for sx in (-1, 1):
    ell('calotte', (0.06, 0.15, 0.15), (sx * 0.22, 0.15, 0), BLUE_D, seg=24, kind='fabric')
    torus('passepoil', 0.148, 0.012, (sx * 0.24, 0.15, 0), STRAP, rot=(0, 0, PI2), seg=28, minor=6)
bar('fermeture', (-0.22, 0.298, 0), (0.22, 0.298, 0), 0.008, 0x2a3354, seg=6)
rbox('tirette', (0.03, 0.012, 0.022), (0.12, 0.305, 0.0), STEEL, r=0.005, seg=2, kind='metal')
for x in (-0.1, 0.1):
    tube('anse', [(x, 0.28, -0.08), (x, 0.38, -0.05), (x, 0.4, 0.0), (x, 0.38, 0.05), (x, 0.28, 0.08)], 0.013, STRAP, seg=8, kind='fabric')
rbox('poche', (0.26, 0.12, 0.03), (0, 0.13, 0.145), BLUE_D, r=0.014, seg=3, kind='fabric')
bar('poche_z', (-0.11, 0.18, 0.162), (0.11, 0.18, 0.162), 0.005, 0x2a3354, seg=6)
ell('poche_t', (0.012, 0.012, 0.006), (0.1, 0.17, 0.167), STEEL, seg=8)
# la bandoulière qui traîne sur la moquette, sa boucle
tube('bandouliere', [(-0.24, 0.2, 0.1), (-0.3, 0.06, 0.22), (-0.2, 0.012, 0.36), (0.05, 0.012, 0.4), (0.2, 0.012, 0.32)], 0.011, STRAP, seg=6, kind='fabric')
rbox('mousqueton', (0.04, 0.016, 0.028), (0.2, 0.014, 0.32), STEEL, r=0.007, seg=2, kind='metal')
rbox('etiq', (0.07, 0.045, 0.008), (0.1, 0.31, 0.1), CORAL, r=0.006, rot=(1.1, 0, 0), seg=2)
group(k, T(2.3, 0, 2.4) @ Ry(0.4))

# le sac du duty free
k = mark()
rbox('sac', (0.17, 0.36, 0.28), (0, 0.18, 0), TOMATO, r=0.025, seg=4, kind='fabric')
rbox('sac_pli', (0.172, 0.02, 0.282), (0, 0.34, 0), 0xd4503c, r=0.008, seg=2)
rbox('label', (0.006, 0.14, 0.2), (0.087, 0.17, 0), CREAM, r=0.003, seg=1)
rbox('label_b', (0.008, 0.034, 0.17), (0.088, 0.17, 0), NAVY, r=0.003, seg=1)
for sx in (-1, 1):
    tube('anse', [(sx * 0.07, 0.35, -0.07), (sx * 0.075, 0.45, -0.03), (sx * 0.075, 0.45, 0.03), (sx * 0.07, 0.35, 0.07)], 0.007, CREAM, seg=6)
lathe('bouteille', [(0.0001, 0.2), (0.034, 0.2), (0.034, 0.42), (0.022, 0.47), (0.013, 0.5), (0.013, 0.55), (0.0001, 0.55)], (0.01, 0, 0.07), BOTTLE, seg=20)
cyl('bouchon', 0.016, 0.03, (0.01, 0.565, 0.07), BRASS, seg=14, kind='metal')
rbox('bt_etiq', (0.004, 0.06, 0.05), (0.045, 0.38, 0.07), CREAM, r=0.002, seg=1)
# la boîte de chocolat : un long prisme triangulaire arrondi
extrude('choco', [(-0.045, 0.0), (0.045, 0.0), (0.0, 0.07)], 0.32, (-0.02, 0.43, -0.06), YELLOW, r=0.012, seg=3, rot=(PI2 - 0.15, 0.3, 0))
group(k, T(1.6, 0, 1.95) @ Ry(0.5))

# le magazine de bord, ouvert à plat, tombé dans l'allée
k = mark()
rbox('pages', (0.195, 0.01, 0.265), (0, 0.006, 0), PAGES, r=0.004, seg=2)
rbox('couv', (0.2, 0.006, 0.27), (0, 0.013, 0), LILAC, r=0.003, seg=2)
rbox('titre', (0.15, 0.004, 0.04), (0, 0.017, -0.08), CREAM, r=0.002, seg=1)
cyl('pastille', 0.034, 0.004, (0.03, 0.017, 0.04), TOMATO, seg=18)
rbox('coin', (0.06, 0.004, 0.08), (0.07, 0.02, 0.11), PAGES, r=0.002, rot=(0.25, 0.6, 0), seg=1)
group(k, T(1.4, 0.005, 0.75) @ Ry(0.4))

save('luggage', bake=512, normal=0.4, pattern=0.3)

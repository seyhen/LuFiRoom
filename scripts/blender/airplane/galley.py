"""L'office de la cloison arrière et le chariot de service, en un seul modèle dans le repère du monde (origine de la pièce).

Le poste de l'office (contre la cloison x = -3, de z = -2,85 à -0,4) : un meuble d'ivoire à deux baies de chariot d'aluminium (porte à
évents, poignée creuse, loquets tournants rouges), une poubelle à trappe, un socle de caoutchouc en retrait ; le plan de travail d'acier à
rebord ; dessus, la cafetière (corps d'acier, verseuse ambrée, plaque chauffante, voyant), trois piles de gobelets, un panier d'osier à
sachets de biscuits, un thermos d'acier, une pile de plateaux, un torchon plié.

Le chariot (le sol sous son centre en (-1,3 ; 0 ; 0,55), porte vers +z) : un corps d'aluminium aux coins de caoutchouc, sa porte à évents
et poignée, un bandeau corail, quatre roulettes pivotantes, la pédale de frein rouge, la poignée en U au bout ; dessus, deux verseuses
d'acier (bandeau rouge pour le café, menthe pour le thé), une pile de gobelets, un panier de sachets, une boîte de thés.
La vapeur reste dans Galley.tsx."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

IVORY, IVORY_D, ALU, ALU_D, ALU_L, STEEL, RUBBER = 0xe6e1d6, 0xcfc9bc, 0xc3c9d2, 0x9aa1ad, 0xd4d9e0, 0xdde2e8, 0x2b2d36
TOMATO, NAPKIN, WICKER, WICKER_D, CORAL, MINT, TEA, NAVY, BLUE = 0xe8604a, 0xf6f2e6, 0xd7a15a, 0xb07c3c, 0xf08a78, 0x9fdcc6, 0xb86a2c, 0x31407c, 0x4d6ad0
COFFEE, AMBER = 0x5a3424, 0x8a5a3a

reset()


def cups(x, y, z, h):
    """une pile de gobelets de papier : des bords roulés qui dépassent tous les 1,5 cm"""
    n = max(3, int(h / 0.016))
    for i in range(n):
        cyl('gob', 0.044, 0.016, (x, y + 0.008 + i * 0.016, z), NAPKIN, r_top=0.046, seg=18)
        torus('gob_b', 0.045, 0.004, (x, y + 0.016 + i * 0.016, z), 0xece6d6, seg=18, minor=4)
    cyl('gob_fond', 0.034, 0.02, (x, y + 0.004, z), 0xece6d6, seg=16)


def basket(x, y, z, w, d, ry=0.0):
    """un panier d'osier tressé et trois sachets de biscuits"""
    k = mark()
    rbox('panier', (w, 0.085, d), (0, 0.045, 0), WICKER, r=0.035, seg=4, kind='knit')
    rbox('panier_in', (w - 0.03, 0.02, d - 0.03), (0, 0.08, 0), WICKER_D, r=0.008, seg=2, kind='knit')
    hw, hd = w / 2 - 0.012, d / 2 - 0.012
    tube('panier_bord', [(-hw, 0.088, -hd), (hw, 0.088, -hd), (hw, 0.088, hd), (-hw, 0.088, hd)], 0.013, WICKER_D, seg=8, closed=True, steps=8, kind='knit')
    for i, (sx, sz, r, col) in enumerate([(-0.06, 0.02, 0.5, CORAL), (0.04, -0.02, -0.3, MINT), (0.0, 0.03, 0.1, 0xf4d27c)]):
        rbox('sachet', (0.1, 0.022, 0.065), (sx, 0.1 + i * 0.012, sz), col, r=0.01, rot=(0, r, 0.12 * (i - 1)), seg=3, kind='fabric')
        rbox('sachet_s', (0.012, 0.024, 0.066), (sx + 0.045 * math.cos(r), 0.1 + i * 0.012, sz - 0.045 * math.sin(r)), 0xfaf6ee, r=0.004, rot=(0, r, 0), seg=2)
    group(k, T(x, y, z) @ Ry(ry))


def pot(x, y, z, band, ry=0.0):
    """une verseuse d'acier : corps, bandeau de couleur, épaule, couvercle noir et son bouton, bec, anse"""
    k = mark()
    lathe('verseuse', [(0.0001, 0), (0.062, 0), (0.07, 0.02), (0.07, 0.16), (0.064, 0.2), (0.05, 0.235), (0.044, 0.25), (0.0001, 0.25)], (0, 0, 0), STEEL, seg=24, kind='metal')
    cyl('bandeau', 0.0715, 0.035, (0, 0.1, 0), band, seg=24)
    cyl('couv', 0.05, 0.035, (0, 0.265, 0), RUBBER, r_top=0.04, seg=20)
    ell('bouton', (0.018, 0.016, 0.018), (0, 0.29, 0), RUBBER, seg=12)
    bar('bec', (0.05, 0.21, 0), (0.1, 0.25, 0), 0.016, STEEL, seg=10, r_end=0.011)
    tube('anse', [(-0.065, 0.22, 0), (-0.11, 0.2, 0), (-0.115, 0.12, 0), (-0.066, 0.07, 0)], 0.012, RUBBER, seg=8)
    group(k, T(x, y, z) @ Ry(ry))


# ------------------------------------------------------------------------------------------------- l'office
CX, Z0, LEN = -3.0 + 0.28, -1.62, 2.45
FX = CX + 0.275  # la façade
rbox('meuble', (0.55, 0.92, LEN), (CX, 0.54, Z0), IVORY, r=0.05, seg=5)
rbox('socle', (0.44, 0.1, LEN - 0.06), (CX + 0.0, 0.05, Z0), RUBBER, r=0.02, seg=3)
rbox('plan', (0.6, 0.04, LEN + 0.05), (CX + 0.01, 1.02, Z0), STEEL, r=0.016, seg=3, kind='metal')
rbox('dosseret', (0.04, 0.08, LEN + 0.04), (CX - 0.27, 1.08, Z0), STEEL, r=0.015, seg=3, kind='metal')
cyl('nez', 0.022, LEN + 0.05, (CX + 0.305, 1.02, Z0), ALU_L, rot=(math.pi / 2, 0, 0), seg=12, kind='metal')
# les deux baies de chariot (portes d'aluminium à évents, poignée creuse, loquets) et la poubelle au milieu
for zc in (Z0 - 0.75, Z0 + 0.75):
    rbox('baie', (0.03, 0.8, 0.86), (FX + 0.004, 0.52, zc), ALU_D, r=0.02, seg=3, kind='metal')
    rbox('porte', (0.03, 0.74, 0.8), (FX + 0.022, 0.52, zc), ALU, r=0.025, seg=4, kind='metal')
    for i in range(3):
        rbox('event', (0.012, 0.018, 0.34), (FX + 0.04, 0.8 - i * 0.04, zc - 0.12), ALU_D, r=0.008, seg=2)
    rbox('poignee', (0.02, 0.05, 0.24), (FX + 0.04, 0.6, zc), 0x6a7280, r=0.02, seg=3)
    rbox('poignee_c', (0.01, 0.026, 0.2), (FX + 0.048, 0.6, zc), 0x4a5260, r=0.012, seg=2)
    rbox('etiquette', (0.006, 0.07, 0.2), (FX + 0.04, 0.3, zc), NAVY, r=0.004, seg=2)
    for dy in (0.84, 0.2):
        cyl('loquet', 0.03, 0.03, (FX + 0.04, dy, zc + 0.36), TOMATO, rot=(0, 0, math.pi / 2), seg=16)
        rbox('loquet_b', (0.02, 0.05, 0.014), (FX + 0.06, dy, zc + 0.36), 0xf4f0e8, r=0.006, seg=2)
rbox('poubelle', (0.03, 0.5, 0.42), (FX + 0.02, 0.42, Z0), IVORY_D, r=0.03, seg=4)
rbox('trappe', (0.02, 0.12, 0.3), (FX + 0.038, 0.6, Z0), ALU, r=0.02, seg=3, kind='metal')
rbox('trappe_c', (0.01, 0.03, 0.18), (FX + 0.05, 0.62, Z0), 0x6a7280, r=0.01, seg=2)
# la cafetière : corps d'acier, tête, verseuse ambrée sur sa plaque, voyant bleu, interrupteur
k = mark()
rbox('caf_corps', (0.3, 0.44, 0.26), (-0.02, 0.22, 0), STEEL, r=0.05, seg=5, kind='metal')
rbox('caf_tete', (0.36, 0.08, 0.28), (0.01, 0.44, 0), STEEL, r=0.035, seg=4, kind='metal')
rbox('caf_niche', (0.04, 0.22, 0.2), (0.12, 0.17, 0), 0x6a7280, r=0.02, seg=3)
cyl('caf_plaque', 0.08, 0.016, (0.08, 0.012, 0), RUBBER, seg=20)
lathe('caf_verseuse', [(0.0001, 0.02), (0.06, 0.02), (0.075, 0.06), (0.07, 0.12), (0.05, 0.15), (0.048, 0.17), (0.0001, 0.17)], (0.08, 0, 0), AMBER, seg=22)
cyl('caf_cafe', 0.071, 0.05, (0.08, 0.06, 0), COFFEE, seg=22)
cyl('caf_col', 0.052, 0.025, (0.08, 0.175, 0), RUBBER, seg=20)
tube('caf_anse', [(0.13, 0.16, 0), (0.18, 0.15, 0), (0.18, 0.06, 0), (0.14, 0.05, 0)], 0.012, RUBBER, seg=8)
cyl('caf_voyant', 0.016, 0.01, (0.135, 0.36, -0.07), BLUE, rot=(0, 0, math.pi / 2), seg=12)
rbox('caf_inter', (0.015, 0.03, 0.05), (0.135, 0.36, 0.06), TOMATO, r=0.006, seg=2)
group(k, T(CX, 1.04, Z0 - 0.85))
# les gobelets, le panier, le thermos, la pile de plateaux, le torchon
for i, dz in enumerate((-0.16, 0, 0.16)):
    cups(CX - 0.05, 1.04, Z0 - 0.28 + dz * 1.0, 0.18 - i * 0.03)
basket(CX, 1.04, Z0 + 0.3, 0.3, 0.22, 0.1)
k = mark()
lathe('thermos', [(0.0001, 0), (0.07, 0), (0.078, 0.02), (0.078, 0.2), (0.06, 0.24), (0.04, 0.26), (0.0001, 0.26)], (0, 0, 0), STEEL, seg=24, kind='metal')
cyl('thermos_b', 0.0795, 0.03, (0, 0.07, 0), NAVY, seg=24)
cyl('thermos_c', 0.046, 0.06, (0, 0.28, 0), RUBBER, seg=20)
rbox('thermos_poussoir', (0.05, 0.02, 0.03), (0.03, 0.315, 0), TOMATO, r=0.008, seg=2)
tube('thermos_anse', [(-0.07, 0.22, 0), (-0.13, 0.19, 0), (-0.13, 0.09, 0), (-0.075, 0.06, 0)], 0.014, RUBBER, seg=8)
group(k, T(CX, 1.04, Z0 + 0.78))
for i in range(5):
    rbox('plateau', (0.3, 0.018, 0.38), (CX - 0.08, 1.05 + i * 0.022, Z0 + 1.06), 0xdad6cc if i % 2 else 0xd2cdc2, r=0.009, rot=(0, 0.04 * (i % 3 - 1), 0), seg=2)
rbox('torchon', (0.16, 0.03, 0.22), (CX + 0.14, 1.055, Z0 + 0.98), 0x8fa0d8, r=0.014, rot=(0, -0.3, 0), seg=4, kind='fabric')
rbox('torchon_r', (0.165, 0.006, 0.03), (CX + 0.14, 1.072, Z0 + 0.94), 0xf4efe6, r=0.003, rot=(0, -0.3, 0), seg=2)

# ------------------------------------------------------------------------------------------------- le chariot
k = mark()
TOP = 1.0
rbox('ch_corps', (1.0, 0.86, 0.42), (0, 0.54, 0), ALU, r=0.045, seg=5, kind='metal')
for sx in (-1, 1):
    for sy in (0.15, 0.93):
        ell('ch_coin', (0.04, 0.05, 0.04), (sx * 0.49, sy, 0.2), RUBBER, seg=12)
        ell('ch_coin2', (0.04, 0.05, 0.04), (sx * 0.49, sy, -0.2), RUBBER, seg=12)
# la porte : un cadre en creux, un panneau, trois évents, la poignée creuse, le loquet rouge, le bandeau corail
rbox('ch_cadre', (0.94, 0.74, 0.02), (0, 0.54, 0.205), ALU_D, r=0.02, seg=3, kind='metal')
rbox('ch_porte', (0.9, 0.7, 0.02), (0, 0.54, 0.218), ALU_L, r=0.025, seg=4, kind='metal')
for i in range(3):
    rbox('ch_event', (0.24, 0.016, 0.012), (-0.28, 0.82 - i * 0.034, 0.232), 0x7e8693, r=0.008, seg=2)
rbox('ch_poignee', (0.26, 0.07, 0.02), (0, 0.6, 0.232), 0x8a92a0, r=0.03, seg=3)
rbox('ch_poignee_c', (0.22, 0.03, 0.012), (0, 0.6, 0.24), 0x5a6270, r=0.014, seg=2)
rbox('ch_loquet', (0.08, 0.04, 0.02), (0.36, 0.6, 0.235), TOMATO, r=0.016, seg=3)
rbox('ch_bande', (0.9, 0.06, 0.012), (0, 0.3, 0.232), CORAL, r=0.006, seg=2)
rbox('ch_bande2', (0.9, 0.016, 0.012), (0, 0.25, 0.232), NAVY, r=0.006, seg=2)
# le dessus : un plateau d'acier à rebord
rbox('ch_plateau', (1.04, 0.047, 0.46), (0, TOP - 0.0065, 0), STEEL, r=0.016, seg=3, kind='metal')
for sz in (-1, 1):
    cyl('ch_rebord', 0.012, 1.02, (0, TOP + 0.022, sz * 0.225), STEEL, rot=(0, 0, math.pi / 2), seg=10)
# les roulettes : une chape, la roue, le moyeu ; la pédale de frein rouge
for x, z in ((-0.4, 0.15), (0.4, 0.15), (-0.4, -0.15), (0.4, -0.15)):
    rbox('ch_chape', (0.06, 0.07, 0.07), (x, 0.09, z), ALU_D, r=0.015, seg=3, kind='metal')
    cyl('ch_roue', 0.05, 0.04, (x, 0.05, z), RUBBER, rot=(math.pi / 2, 0, 0), seg=18)
    cyl('ch_moyeu', 0.02, 0.046, (x, 0.05, z), ALU, rot=(math.pi / 2, 0, 0), seg=10)
rbox('ch_frein', (0.12, 0.02, 0.06), (0.4, 0.14, 0.24), TOMATO, r=0.008, seg=3)
# la poignée en U, côté cloison
for z in (-0.14, 0.14):
    bar('ch_montant', (-0.52, 0.95, z), (-0.56, 1.28, z), 0.015, ALU, seg=10, kind='metal')
bar('ch_barre', (-0.56, 1.29, -0.16), (-0.56, 1.29, 0.16), 0.022, RUBBER, seg=12)
# dessus : deux verseuses, des gobelets, un panier, une boîte de thés
pot(-0.36, TOP + 0.0175, -0.04, TOMATO, 0.3)
pot(-0.12, TOP + 0.0175, -0.01, MINT, -0.2)
cups(0.12, TOP + 0.018, -0.1, 0.2)
basket(0.32, TOP + 0.018, 0.0, 0.26, 0.2, -0.2)
rbox('the_boite', (0.14, 0.07, 0.1), (-0.02, TOP + 0.0525, 0.12), 0xf0ecdf, r=0.014, rot=(0, 0.2, 0), seg=3)
rbox('the_couv', (0.145, 0.02, 0.105), (-0.02, TOP + 0.092, 0.12), BLUE, r=0.008, rot=(0, 0.2, 0), seg=2)
for i in range(3):
    rbox('the_sachet', (0.03, 0.04, 0.01), (-0.06 + i * 0.035, TOP + 0.1, 0.12 + 0.007 * i), (TEA, 0x8fcf8a, CORAL)[i], r=0.004, rot=(0, 0.2, 0), seg=2)
group(k, T(-1.3, 0, 0.55))

save('galley', bake=512, normal=0.4, pattern=0.3)

"""Le coin du miroir, sur la paroi de gauche entre les couchettes et la commode (une seule texture) : le cadre ovale doré du miroir et sa
couronne (la glace reste dans le TSX), deux appliques à bras en col de cygne et abat-jour plissé, la console d'acajou à ceinture et
pieds tournés, sa tablette basse et son panier de couvertures roulées, le plateau de laiton (la carafe et les verres de cristal restent
dans le TSX), une pile de livres et le carnet de voyage, une coupelle de monnaie.
Repère : le pied de la console (x = -2,795, z = 0,27 dans la pièce) ; la paroi est en x = -0,2, tout regarde +x."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

SHADE_C = 0xf3e6cf
reset()
# --- le cadre ovale du miroir (dans le plan yz, à x = -0.18), deux joncs et sa couronne ---
mx, my = -0.175, 2.0
oval = lambda ry, rz, dx: [(mx + dx, my + math.sin(k * math.tau / 48) * ry, math.cos(k * math.tau / 48) * rz) for k in range(49)]
tube('cadre', oval(0.385, 0.265, 0.0), 0.036, GOLD, seg=10, cap=False, kind='metal')
tube('cadre_int', oval(0.352, 0.236, 0.016), 0.014, 0xb8893a, seg=8, cap=False, kind='metal')
for k in range(12):
    a = k * math.tau / 12 + 0.26
    ell('perle_cadre', (0.016, 0.02, 0.02), (mx + 0.03, my + math.sin(a) * 0.385, math.cos(a) * 0.265), 0xf0c870, seg=8, kind='metal')
ell('noeud', (0.03, 0.04, 0.06), (mx + 0.01, my + 0.43, 0), GOLD, seg=12, kind='metal')
for s in (-1, 1):
    ell('ruban', (0.02, 0.06, 0.03), (mx + 0.005, my + 0.41, s * 0.07), GOLD, rot=(s * 0.7, 0, 0), seg=10, kind='metal')
    ell('perle', (0.02, 0.02, 0.02), (mx + 0.01, my + 0.37, s * 0.13), GOLD, seg=8, kind='metal')
ell('pampille', (0.025, 0.045, 0.03), (mx + 0.01, my - 0.42, 0), GOLD, seg=10, kind='metal')

# --- deux appliques en col de cygne, abat-jour plissé crème ---
for z in (-0.52, 0.52):
    y = 2.1
    rbox('platine', (0.025, 0.16, 0.1), (-0.19, y, z), BR, r=0.01, seg=3, kind='metal')
    tube('bras', [(-0.18, y - 0.01, z), (-0.1, y - 0.02, z), (-0.03, y + 0.02, z), (-0.0, y + 0.07, z), (0.01, y + 0.03, z)], 0.011, BR, seg=6)
    cyl('douille', 0.022, 0.035, (0.01, y + 0.04, z), BR, seg=10, kind='metal')
    # l'abat-jour plissé : douze plis en côtes, plus large en bas
    lathe('abat_jour', [(0.07, 0.0), (0.082, 0.006), (0.062, 0.12), (0.045, 0.13), (0.04, 0.125), (0.055, 0.115), (0.074, 0.006)], (0.01, y + 0.03, z), SHADE_C, seg=24, kind='fabric')
    lathe('abat_jour_haut', [(0.001, 0.0), (0.05, 0.0), (0.046, 0.012), (0.001, 0.016)], (0.01, y + 0.155, z), 0xe8d6b8, seg=20, kind='fabric')
    for k in range(12):
        a = k * math.tau / 12
        cyl('pli', 0.006, 0.12, (0.01 + math.cos(a) * 0.066, y + 0.09, z + math.sin(a) * 0.066), 0xe8d6b8, rot=(math.sin(a) * 0.15, 0, -math.cos(a) * 0.15), seg=5, kind='fabric')
    ell('ampoule', (0.022, 0.03, 0.022), (0.01, y + 0.085, z), 0xffe2a8, seg=10, kind='stone')
    for k in range(10):
        a = k * math.tau / 10
        ell('gland', (0.01, 0.018, 0.01), (0.01 + math.cos(a) * 0.08, y + 0.015, z + math.sin(a) * 0.08), VEL, seg=6, kind='knit')

# --- la console : plateau, ceinture à frise dorée, quatre pieds tournés, tablette basse ---
rbox('plateau', (0.37, 0.045, 0.84), (0, 0.85, 0), MAHO, r=0.018, seg=4, kind='wood')
rbox('ceinture', (0.32, 0.08, 0.76), (-0.005, 0.785, 0), MAHO_D, r=0.02, seg=3, kind='wood')
rbox('frise', (0.008, 0.025, 0.66), (0.157, 0.785, 0), GOLD, r=0.004, seg=2, kind='metal')
ell('cartouche', (0.012, 0.035, 0.07), (0.158, 0.785, 0), GOLD, seg=10, kind='metal')
rbox('tablette', (0.3, 0.03, 0.74), (0, 0.3, 0), MAHO_D, r=0.012, seg=3, kind='wood')
for z in (-0.34, 0.34):
    for x in (-0.12, 0.12):
        lathe('pied', [(0.001, 0), (0.03, 0), (0.034, 0.03), (0.022, 0.08), (0.03, 0.22), (0.02, 0.38), (0.028, 0.5), (0.035, 0.53), (0.03, 0.56), (0.001, 0.56)],
              (x, 0.17, z), MAHO, seg=12, kind='wood_v')
        ell('sabot', (0.035, 0.04, 0.035), (x, 0.17, z), MAHO_D, seg=10, kind='wood')
        cyl('jambe', 0.025, 0.14, (x, 0.08, z), MAHO, seg=10, kind='wood_v')
        ell('roulette', (0.026, 0.02, 0.026), (x, 0.018, z), BR, seg=8, kind='metal')
# --- sur la tablette : le panier de couvertures roulées ---
lathe('panier', [(0.001, 0), (0.08, 0), (0.092, 0.06), (0.098, 0.13), (0.088, 0.13), (0.082, 0.02), (0.001, 0.02)], (0, 0.315, 0.2), 0xc89a62, seg=20, kind='knit')
torus('panier_bord', 0.095, 0.01, (0, 0.445, 0.2), 0xa87a44, seg=20, minor=6, kind='knit')
for k, c in enumerate((VEL_D, CREAM_W, TEAL_V)):
    cyl('couverture', 0.035, 0.16, (0, 0.46 + k * 0.015, 0.2 - 0.05 + k * 0.05), c, rot=(0, 0, PI2), seg=14, kind='knit')
cyl('livres_bas', 0.0, 0.0, (0, 0, 0), 0, seg=3) if False else None
for k, (w, c) in enumerate(((0.22, NAVY_B), (0.2, VEL))):
    rbox('livre_bas', (0.04, 0.22 - k * 0.02, 0.16), (0.0, 0.43 - k * 0.01, -0.2 + k * 0.05), c, r=0.01, rot=(0.12 * (k - 0.5), 0, 0), seg=3, kind='leather')
# --- le plateau de laiton et sa galerie (carafe et verres : TSX) ---
ty = 0.874
lathe('plateau_laiton', [(0.001, 0), (0.17, 0), (0.19, 0.012), (0.195, 0.022), (0.182, 0.018), (0.001, 0.012)], (0, ty, -0.02), BR, seg=28, kind='metal')
for s in (-1, 1):
    torus('anse', 0.03, 0.007, (0, ty + 0.02, -0.02 + s * 0.2), BR, rot=(0, 0, 0), seg=12, minor=5, kind='metal')
# --- la pile de livres et le carnet de voyage, la coupelle de monnaie ---
y = ty - 0.0015
for i, (w, h, c) in enumerate(((0.2, 0.03, NAVY_B), (0.18, 0.026, MUST), (0.16, 0.024, VEL))):
    a = 0.35 + (i - 1) * 0.12
    rbox('livre', (w, h, w * 0.72), (0.02, y + h / 2, 0.28), c, r=0.008, rot=(0, a, 0), seg=3, kind='leather')
    rbox('livre_pages', (w - 0.016, h * 0.62, w * 0.72 + 0.004), (0.02 + 0.006, y + h / 2, 0.28), 0xf6efe0, r=0.004, rot=(0, a, 0), seg=2, kind='fabric')
    y += h
rbox('carnet', (0.1, 0.014, 0.14), (0.02, y + 0.007, 0.28), LEATH, r=0.006, rot=(0, 0.6, 0), seg=2, kind='leather')
rbox('carnet_elastique', (0.104, 0.016, 0.006), (0.02, y + 0.008, 0.28), INK, r=0.002, rot=(0, 0.6, 0), seg=1)
lathe('coupelle', [(0.001, 0), (0.03, 0), (0.05, 0.016), (0.054, 0.022), (0.046, 0.02), (0.026, 0.008), (0.001, 0.008)], (0.02, ty, -0.34), PORC, seg=18, kind='stone')
torus('coupelle_lis', 0.051, 0.003, (0.02, ty + 0.022, -0.34), RIM_B, seg=18, minor=4, kind='stone')
for k, (x, z) in enumerate(((-0.015, 0.01), (0.012, -0.01), (0.0, 0.016))):
    cyl('piece', 0.013, 0.004, (0.02 + x, ty + 0.012 + k * 0.004, -0.34 + z), GOLD, rot=(0.15 * k, 0, 0), seg=12, kind='metal')
save('console', 256, decimate=0.55)

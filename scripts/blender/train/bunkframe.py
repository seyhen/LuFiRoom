"""Ce qui entoure les deux couchettes (une seule texture ; les couchettes elles-mêmes sont berth.py) : le coffre d'acajou sous la couchette
du bas et ses deux tiroirs, les montants à chapiteau, l'échelle de laiton et ses crochets, les deux appliques de lecture (leurs abat-jour
s'allument dans le TSX), le livre ouvert sur le plaid et ses lunettes, les pantoufles de velours au pied de l'échelle et la pile de livres.
Repère : le milieu des couchettes au sol (x = -2,5, z = -1,65 dans la pièce) ; la paroi en x = -0,5, la tête vers -z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

LEN = 2.4
Z0, Z1 = -1.2, 1.2
reset()
# --- le coffre sous la couchette du bas, deux tiroirs à poignées coquille ---
rbox('coffre', (0.94, 0.38, LEN - 0.02), (0, 0.2, 0), MAHO_D, r=0.04, seg=5, kind='wood')
rbox('coffre_socle', (0.96, 0.06, LEN), (0.0, 0.03, 0), MAHO_D, r=0.02, seg=3, kind='wood')
for z in (-0.58, 0.58):
    panel('tiroir', 1.0, 0.26, (0.47, 0.22, z), MAHO, face='x', frame=MAHO_L)
    lathe('poignee', [(0.03, 0), (0.034, 0.012), (0.02, 0.03), (0.001, 0.032)], (0.505, 0.24, z), BR, rot=(0, 0, -PI2), seg=14, kind='metal')
    rbox('porte_etiquette', (0.008, 0.04, 0.09), (0.503, 0.3, z), BR, r=0.004, seg=2, kind='metal')
    rbox('etiquette', (0.004, 0.028, 0.075), (0.508, 0.3, z), CREAM_W, r=0.002, seg=1, kind='fabric')
# --- les montants qui portent la couchette du haut : chapiteau et base tournés, pommeau de laiton ---
for z in (Z0 + 0.03, Z1 - 0.03):
    rbox('montant', (0.07, 2.3, 0.07), (0.45, 1.17, z), MAHO, r=0.025, seg=4, kind='wood_v')
    for y in (0.42, 2.02):
        rbox('bague', (0.1, 0.05, 0.1), (0.45, y, z), MAHO_D, r=0.02, seg=3, kind='wood')
    ell('pommeau', (0.045, 0.05, 0.045), (0.45, 2.37, z), BR, seg=14, kind='metal')
# --- l'échelle de laiton, appuyée au bord de la couchette du haut, son pied écarté vers la pièce ---
A = 0.145
lx, lz = 0.95, Z1 - 0.12


def rot_xy(x, y):
    return (lx + x * math.cos(A) - y * math.sin(A), x * math.sin(A) + y * math.cos(A))


for dz in (-0.15, 0.15):
    cx, cy = rot_xy(0, 1.17)
    cyl('limon', 0.02, 2.35, (cx, cy, lz + dz), BR, rot=(0, 0, A), seg=10, kind='metal')
    fx, fy = rot_xy(0, 0.02)
    ell('sabot', (0.034, 0.03, 0.034), (fx, fy, lz + dz), IRON, seg=10, kind='leather')
    # le crochet du haut, qui prend le bord de la couchette
    hx, hy = rot_xy(0, 2.34)
    tube('crochet', [(hx, hy, lz + dz), (hx - 0.05, hy + 0.04, lz + dz), (hx - 0.1, hy + 0.01, lz + dz)], 0.016, BR, seg=8)
for y in (0.4, 0.85, 1.3, 1.75):
    rx, ry = rot_xy(0, y)
    cyl('barreau', 0.016, 0.32, (rx, ry, lz), BR, rot=(PI2, 0, 0), seg=10, kind='metal')
    for dz in (-0.15, 0.15):
        torus('bague_barreau', 0.022, 0.006, (rx, ry, lz + dz * 0.86), GOLD, rot=(PI2, 0, 0), seg=12, minor=5, kind='metal')
# --- les deux appliques de lecture (platine, bras en col de cygne) : l'abat-jour est dans le TSX ---
for y in (1.2, 2.9):
    bx, bz = -0.42, -0.6
    rbox('applique_platine', (0.02, 0.14, 0.09), (bx, y, bz), BR, r=0.01, seg=2, kind='metal')
    tube('applique_bras', [(bx, y, bz), (bx + 0.05, y + 0.01, bz), (bx + 0.1, y + 0.06, bz), (bx + 0.14, y + 0.09, bz)], 0.01, BR, seg=6)
    cyl('applique_douille', 0.022, 0.03, (bx + 0.15, y + 0.105, bz), BR, seg=10, kind='metal')
# --- le livre ouvert sur le plaid de la couchette du bas (dessus à 0,68) et ses lunettes ---
bkx, bky, bkz, ry = 0.08, 0.705, -0.03, 0.25
for s in (-1, 1):
    # la couverture et le bloc de pages de chaque moitié, qui remontent vers l'extérieur (le dos est au creux)
    cov = [(0.0, 0.0), (s * 0.3, 0.02), (s * 0.3, 0.032), (0.0, 0.012)]
    if s < 0:
        cov = cov[::-1]
    prism('livre_couv', cov, 0.42, VEL, pos=(bkx, bky, bkz), rot=(0, ry, 0), r=0.006, seg=2, kind='leather')
    pg = [(s * 0.01, 0.014), (s * 0.28, 0.032), (s * 0.28, 0.056), (s * 0.15, 0.06), (s * 0.02, 0.046)]
    if s < 0:
        pg = pg[::-1]
    prism('livre_pages', pg, 0.38, CREAM_W, pos=(bkx, bky, bkz), rot=(0, ry, 0), r=0.004, seg=2, kind='fabric')
    # quelques lignes de texte en relief très léger
    for k in range(9):
        t = 0.05 + k * 0.025
        lx2 = s * (0.04 + 0.2 * 0.5)
        x0, z0 = s * 0.15, -0.15 + k * 0.035
        X = bkx + x0 * math.cos(ry) + z0 * math.sin(ry)
        Z = bkz - x0 * math.sin(ry) + z0 * math.cos(ry)
        rbox('ligne', (0.2, 0.003, 0.008), (X, bky + 0.058 + (0.0 if s > 0 else 0.0) - 0.004, Z), 0x8a7a6a, r=0.001, rot=(0, ry, 0), seg=1)
cyl('livre_dos', 0.02, 0.42, (bkx, bky + 0.006, bkz), VEL_D, rot=(PI2, 0, 0), seg=10, kind='leather')
rbox('signet', (0.012, 0.003, 0.14), (bkx + 0.02, bky + 0.03, bkz + 0.26), 0xe2b25a, r=0.001, rot=(0, ry, 0), seg=1, kind='fabric')
gx, gz = bkx + 0.12, bkz + 0.42
for s in (-1, 1):
    torus('lunettes_verre', 0.044, 0.008, (gx + s * 0.062, bky - 0.005, gz), GOLD, seg=20, minor=6, kind='metal')
    cyl('lunettes_branche', 0.0045, 0.13, (gx + s * 0.11, bky - 0.007, gz - 0.06), GOLD, rot=(PI2, 0, 0), seg=6, kind='metal')
    cyl('lunettes_vitre', 0.038, 0.002, (gx + s * 0.062, bky - 0.006, gz), 0xdfe6ee, seg=18, kind='stone')
cyl('lunettes_pont', 0.005, 0.032, (gx, bky - 0.002, gz), GOLD, rot=(0, 0, PI2), seg=6, kind='metal')
# --- les pantoufles de velours au pied de l'échelle : semelle, empeigne fourrée, pompon ---
for (x, z, a) in ((0.78, 0.45, 0.3), (0.92, 0.63, 0.1)):
    def P(dx, dz):
        return (x + dx * math.cos(a) + dz * math.sin(a), z - dx * math.sin(a) + dz * math.cos(a))
    sx, sz = P(0, 0)
    rbox('semelle', (0.13, 0.03, 0.28), (sx, 0.015, sz), LEATH_D, r=0.014, rot=(0, a, 0), seg=4, kind='leather')
    ex, ez = P(0, 0.06)
    ell('empeigne', (0.072, 0.045, 0.1), (ex, 0.04, ez), VEL, rot=(0, a, 0), seg=16, kind='fabric')
    fx, fz = P(0, -0.02)
    ell('fourrure', (0.066, 0.02, 0.03), (fx, 0.07, fz), WOOL_W, rot=(0, a, 0), seg=12, kind='knit')
    px, pz = P(0, 0.11)
    ell('pompon', (0.024, 0.022, 0.024), (px, 0.08, pz), GOLD, seg=10, kind='knit')
    hx2, hz2 = P(0, -0.1)
    rbox('talon', (0.12, 0.035, 0.07), (hx2, 0.045, hz2), VEL_D, r=0.016, rot=(0, a, 0), seg=3, kind='fabric')
# --- la pile de livres au pied des couchettes, un livre ouvert retourné dessus ---
px, pz = 0.65, 1.5
y = 0.0
for i, (w, h, c) in enumerate(((0.32, 0.055, TEAL_V), (0.28, 0.05, VEL), (0.26, 0.055, CREAM_W), (0.22, 0.045, MUST))):
    a = i * 0.35
    ca, sa = math.cos(a), math.sin(a)
    for yy in (y + 0.007, y + h - 0.007):
        rbox('pile_couv', (w, 0.014, 0.21), (px, yy, pz), c, r=0.006, rot=(0, a, 0), seg=2, kind='leather')
    rbox('pile_dos', (0.02, h, 0.21), (px - (w / 2 - 0.01) * ca, y + h / 2, pz + (w / 2 - 0.01) * sa), c, r=0.009, rot=(0, a, 0), seg=3, kind='leather')
    rbox('pile_pages', (w - 0.03, h - 0.02, 0.19), (px + 0.005 * ca, y + h / 2, pz - 0.005 * sa), 0xf6efe0, r=0.005, rot=(0, a, 0), seg=2, kind='fabric')
    y += h
save('bunkframe', 512, decimate=0.6)

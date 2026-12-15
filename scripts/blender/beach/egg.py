"""Le fauteuil-œuf de la plage : coque de rotin ouverte vers +z (nervures et cordon de bord tressés), suspendue au bout d'un grand arc de bois
qui part d'un socle bombé ; coussin d'assise creusé, dossier rayé marine et crème, petit coussin beurre, plaid de verre de mer à glands.
Origine : le centre du socle, face à +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

RAT, RAT_L, CANE, CANE_L, WOOD, WOOD_L = 0xd6ae78, 0xe6c590, 0xd9b27c, 0xf0cf9c, 0xb98a5e, 0xd2a678
LINEN, CREAM, NAVY, BUTTER, SEAG, CORAL = 0xf7f1e6, 0xf6efe4, 0x2f4a6b, 0xf6d071, 0xa8dccb, 0xf08a76
reset()
CY = 1.05
# socle bombé de bois, avec son liseré, et le mât penché qui monte vers l'arrière
lathe('socle', [(0.0001, 0), (0.4, 0), (0.46, 0.015), (0.47, 0.04), (0.44, 0.07), (0.2, 0.09), (0.07, 0.12), (0.05, 0.2), (0.0001, 0.2)], (0, 0, -0.1), WOOD, seg=40, kind='wood')
torus('lisere', 0.45, 0.014, (0, 0.045, -0.1), WOOD_L, rot=(0, 0, 0), seg=40, minor=8, kind='wood')
bar('mat', (0, 0.15, -0.58), (0, 1.9, -0.76), 0.04, WOOD, seg=14, kind='wood')
cyl('bague', 0.055, 0.1, (0, 0.24, -0.585), CANE, rot=(-0.1, 0, 0), seg=14, kind='wood')
# l'arc : il part du haut du mât, passe au-dessus de la coque et redescend vers l'avant
tube('arc', [(0, 1.88, -0.76), (0, 2.05, -0.62), (0, 2.12, -0.38), (0, 2.09, -0.12), (0, 2.0, 0.0)], 0.036, WOOD, seg=14, steps=8, kind='wood')
ell('gland', (0.05, 0.05, 0.05), (0, 2.0, 0.0), CANE, seg=12, kind='wood')
# les deux cordes de suspension, du gland au haut de la coque
for dz in (-0.03, 0.03):
    bar('corde', (0, 2.0, dz * 0.5), (0, CY + 0.66, dz), 0.012, 0xd8c49c, seg=6)
# la coque : demi-sphère épaissie ouverte devant, nervures et cordon de bord
shell_sphere('coque', (0.55, 0.69, 0.55), (0, CY, 0), RAT, open_half=1.0, open_dir=(0, 0, 1), cut_below=None, thick=0.045, seg=48, kind='wood_v')
# nervures : méridiens en arrière de la coque (côté -z), de l'équateur vers le haut et vers le bas
for az in (-1.15, -0.75, -0.38, 0.0, 0.38, 0.75, 1.15):
    pts = []
    for i in range(12):
        el = -1.2 + i * (2.65 / 11)
        sx, sy, sz = 0.575 * math.cos(el) * math.sin(az), 0.72 * math.sin(el), -0.575 * math.cos(el) * math.cos(az)
        pts.append((sx, CY + sy, sz))
    tube('nervure', pts, 0.016, CANE, seg=6, steps=2, kind='wood_v')
for el in (-0.5, 0.45):
    R = 0.575 * math.cos(el)
    pts = [(R * math.sin(az), CY + 0.72 * math.sin(el), -R * math.cos(az)) for az in [(-1.9 + k * 3.8 / 14) for k in range(15)]]
    tube('cercle', pts, 0.014, CANE_L, seg=6, steps=2, kind='wood_v')
# le cordon du bord de l'ouverture (un grand ovale, torsadé en deux)
pts = []
for k in range(33):
    th = k / 32 * math.tau
    x = 0.585 * math.sin(1.0) * math.cos(th)
    y = 0.725 * math.sin(1.0) * math.sin(th)
    z = 0.585 * math.cos(1.0)
    pts.append((x, CY + y, z))
tube('bord', pts, 0.026, CANE_L, seg=10, closed=True, steps=2, kind='wood_v')
tube('bord2', [(p[0] * 1.0, CY + (p[1] - CY) * 1.0, p[2] + 0.012) for p in pts], 0.012, CANE, seg=6, closed=True, steps=2, kind='wood_v')
# l'assise : un gros coussin rond de lin, creusé, avec son passepoil
pillow('assise', (0.84, 0.2, 0.8), (0, CY - 0.4, 0.02), LINEN, p=2.6, seg=40, dimple=0.04)
torus('pp_assise', 0.34, 0.012, (0, CY - 0.375, 0.02), CREAM, seg=36, minor=6, kind='fabric')
# le dossier rayé marine et crème, légèrement incliné
pillow('dos', (0.5, 0.45, 0.17), (0, CY - 0.12, -0.3), CREAM, rot=(-0.2, 0, 0), stripe=(NAVY, CREAM, 7), seg=72, dimple=0.012)
# le petit coussin beurre, avec son bouton
pillow('petit', (0.26, 0.26, 0.13), (0.2, CY - 0.24, -0.12), BUTTER, rot=(0.1, -0.5, 0.2), dimple=0.012)
ell('bouton', (0.015, 0.015, 0.012), (0.2 - 0.0, CY - 0.24 + 0.0, -0.12 + 0.07), CORAL, rot=(0.1, -0.5, 0.2), seg=8)
# le plaid vert d'eau qui retombe de l'assise, avec ses glands corail
rbox('plaid', (0.2, 0.024, 0.3), (-0.12, CY - 0.255, 0.12), SEAG, r=0.01, seg=3, rot=(0.08, 0.4, -0.1), kind='knit')
rbox('plaid_lis', (0.02, 0.006, 0.3), (-0.04, CY - 0.241, 0.1), 0xfff4e6, r=0.002, seg=1, rot=(0.08, 0.4, -0.1))
rbox('pan', (0.024, 0.14, 0.26), (-0.22, CY - 0.33, 0.14), SEAG, r=0.01, seg=3, rot=(0.08, 0.4, -0.1), kind='knit')
for z in (-0.12, -0.04, 0.04, 0.12, 0.2):
    ell('gland', (0.014, 0.034, 0.014), (-0.27 + z * 0.0, CY - 0.43, 0.12 + z * 0.9), CORAL, seg=8)
save('egg', bake=256, normal=0.5, pattern=0.25, bake_ao=0.45)

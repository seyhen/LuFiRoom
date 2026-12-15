"""Le banc de la laverie : trois coques de plastique moulé jaune moutarde sur une poutre d'acier et deux pieds en T. Repère de Props.tsx
(Bench) : le centre du banc est à x = 0 ; les sièges à x = -1,0 / -0,38 / 0,24, face vers +z. Les magazines, le gobelet, le sac de linge
et le client assoupi restent dans le TSX."""
import math, os
from _lib import *

SHELL, SHELL_D, SHELL_L, STEEL, STEEL_D, CHROME = 0xe9b54a, 0xe3ab3c, 0xf6d27a, 0x6f7d85, 0x56626a, 0xeef3f6
reset()
# la poutre et les deux pieds en T, leurs patins
rbox('poutre', (1.86, 0.06, 0.08), (-0.38, 0.33, -0.05), STEEL, r=0.025, seg=4, kind='metal')
for x in (-1.2, 0.44):
    rbox('pied', (0.06, 0.33, 0.06), (x, 0.165, -0.05), STEEL, r=0.02, seg=4, kind='metal')
    rbox('patin', (0.08, 0.03, 0.46), (x, 0.015, -0.05), STEEL_D, r=0.012, seg=3, kind='metal')
    for z in (-0.2, 0.1):
        ell('embout', (0.034, 0.012, 0.03), (x, 0.004, z), 0x2b3237, seg=10)
for x in (-1.0, -0.38, 0.24):
    # l'assise : une plaque épaisse, deux bourrelets de côté qui font la cuvette, le bord avant roulé, usé et plus clair
    rbox('assise', (0.54, 0.03, 0.44), (x, 0.4285, 0.02), SHELL, r=0.014, seg=4)
    for s in (-1, 1):
        rbox('bord', (0.03, 0.03, 0.4), (x + s * 0.255, 0.452, 0.02), SHELL, r=0.014, seg=4)
    cyl('rouleau', 0.022, 0.5, (x, 0.446, 0.238), SHELL_L, rot=(0, 0, math.pi / 2), seg=14)
    # le pli entre l'assise et le dossier
    cyl('pli', 0.026, 0.54, (x, 0.452, -0.2), SHELL_D, rot=(0, 0, math.pi / 2), seg=14)
    # le dossier renversé, ses deux gouttières verticales, son chant du haut
    rbox('dos', (0.54, 0.4, 0.052), (x, 0.64, -0.24), SHELL, r=0.022, seg=4, rot=(-0.18, 0, 0))
    for dx in (-0.13, 0.13):
        rbox('gouttiere', (0.05, 0.24, 0.01), (x + dx, 0.66, -0.206), SHELL_D, r=0.004, seg=2, rot=(-0.18, 0, 0))
    cyl('chant', 0.026, 0.52, (x, 0.832, -0.287), SHELL_L, rot=(0, 0, math.pi / 2), seg=14)
    # le dessous, plus sombre, et les nervures de renfort
    rbox('dessous', (0.46, 0.02, 0.34), (x, 0.405, 0.0), SHELL_D, r=0.008, seg=2)
    # les plaques de fixation et leurs vis
    for dx in (-0.18, 0.18):
        rbox('fixation', (0.04, 0.07, 0.1), (x + dx, 0.37, -0.05), STEEL_D, r=0.012, seg=3, kind='metal')
        ell('vis', (0.014, 0.012, 0.014), (x + dx, 0.4, -0.05), CHROME, seg=10)
# traces d'usage : une éraflure sombre sur le dos de la coque de droite, un chewing-gum séché sous le bord de la coque du milieu
rbox('eraflure', (0.12, 0.02, 0.005), (0.28, 0.58, -0.205), 0xb98a32, r=0.002, seg=2, rot=(-0.18, 0, 0.35))
ell('gomme', (0.018, 0.006, 0.016), (-0.38 + 0.2, 0.458, 0.25), 0xf0a0b8, seg=10)
n = export(os.path.join(OUT, 'bench.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('bench', n)

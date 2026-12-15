"""Le boombox des années 80 : coque moutarde à gros congés, deux haut-parleurs (cadre, grille, anneau crème), fenêtre de cassette, réglette,
touches, boutons, poignée, antenne télescopique, pieds de caoutchouc, un autocollant. Les cônes qui battent et les bobines restent en TSX.
Pied au sol, face avant +z. Les haut-parleurs sont en x = ±0,31, y = 0,22, leur face à z = 0,17."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
MUST, MUST_D, STEEL, STEEL_L, CREAM, RUST, TEAL = 0xd9a441, 0xc48f30, 0x2e2c34, 0x45424e, 0xefe4cf, 0xb4573a, 0x2f6b6b
PI2 = math.pi / 2
reset()
rbox('coque', (1.0, 0.46, 0.3), (0, 0.23, 0), MUST, r=0.07, seg=6)
rbox('face', (0.96, 0.4, 0.02), (0, 0.23, 0.145), MUST_D, r=0.04, seg=4)
for x in (-0.4, 0.4):
    rbox('pied', (0.12, 0.03, 0.2), (x, 0.012, 0), STEEL, r=0.012, seg=3)
for x in (-0.31, 0.31):
    cyl('cadre', 0.15, 0.03, (x, 0.22, 0.155), STEEL, rot=(PI2, 0, 0), seg=28, bevel=0.006)
    torus('anneau', 0.15, 0.014, (x, 0.22, 0.167), CREAM, rot=(PI2, 0, 0), seg=28, minor=8)
    torus('anneau2', 0.115, 0.008, (x, 0.22, 0.165), STEEL_L, rot=(PI2, 0, 0), seg=24, minor=6)
    # quatre vis de coin sur la face
    for dx, dy in ((-0.18, 0.18), (0.18, 0.18), (-0.18, -0.18), (0.18, -0.18)):
        ell('vis', (0.014, 0.014, 0.008), (x + dx * 0.9, 0.22 + dy * 0.9 * 0.75, 0.158), STEEL, seg=8)
# le centre : cadre, vitre sombre de la cassette, réglette, touches
rbox('centre', (0.3, 0.3, 0.03), (0, 0.25, 0.155), STEEL, r=0.015, seg=3)
rbox('vitre', (0.24, 0.12, 0.02), (0, 0.3, 0.17), 0x3a3a4c, r=0.01, seg=3)
rbox('regle', (0.2, 0.025, 0.012), (0, 0.2, 0.172), CREAM, r=0.006, seg=2)
rbox('aiguille', (0.006, 0.03, 0.006), (0.04, 0.2, 0.18), RUST, r=0.002, seg=1)
for x, c in ((-0.07, RUST), (0, TEAL), (0.07, CREAM)):
    rbox('touche', (0.05, 0.03, 0.02), (x, 0.14, 0.17), c, r=0.008, seg=3)
# sur le dessus : deux boutons et un curseur, la poignée, l'antenne
for x in (-0.12, 0.12):
    cyl('bouton', 0.028, 0.03, (x, 0.475, 0.06), STEEL, seg=14, bevel=0.008)
    rbox('repere', (0.006, 0.004, 0.025), (x, 0.492, 0.06), CREAM, r=0.002, seg=1)
rbox('curseur', (0.14, 0.012, 0.03), (0.0, 0.466, -0.07), STEEL_L, r=0.005, seg=2)
sweep('poignee', [(-0.3, 0.45, 0), (-0.29, 0.6, 0), (-0.14, 0.72, 0), (0.14, 0.72, 0), (0.29, 0.6, 0), (0.3, 0.45, 0)], 0.022, STEEL, seg=8, sub=5)
for x in (-0.3, 0.3):
    ell('attache', (0.04, 0.025, 0.045), (x, 0.46, 0), STEEL_L, seg=10)
link('antenne', (0.4, 0.46, -0.08), (0.32, 0.92, -0.08), 0.009, STEEL_L, r1=0.005, seg=6)
ell('antenne_b', (0.014, 0.014, 0.014), (0.32, 0.93, -0.08), STEEL_L, seg=8)
# un autocollant et une éraflure sur le flanc
rbox('sticker', (0.012, 0.09, 0.09), (0.505, 0.22, 0.0), 0xe9c9a0, r=0.006, seg=2)
rbox('sticker2', (0.014, 0.04, 0.04), (0.506, 0.22, 0.0), RUST, r=0.006, seg=2)
rbox('eraflure', (0.01, 0.03, 0.12), (-0.503, 0.12, 0.02), MUST_D, r=0.004, seg=2)
n = export(os.path.join(OUT, 'boombox.glb'), bake=BAKE, bake_ao=0.35, normal=0.3, pattern=0.2)
print('boombox', n, 'faces')

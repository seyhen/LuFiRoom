"""La souche-table du coin du hamac (repère d'Extras.tsx `StumpTable` : le pied de la souche à l'origine, dessus à 0,352).
Écorce, racines, dessus scié aux cernes, mousse ; un mug de grès jaune, deux livres empilés, un bocal de marguerites."""
from _lib import *
reset()
TOP = 0.352
lathe('souche', [(0.001, 0), (0.245, 0), (0.265, 0.025), (0.22, 0.1), (0.205, 0.24), (0.21, 0.32), (0.198, 0.345), (0.001, 0.345)], (0, 0, 0), 0x6e5a4c, seg=32, kind='wood_v')
for i, a in enumerate((0.4, 2.3, 4.2)):
    ell('racine', (0.1, 0.035, 0.05), (math.cos(a) * 0.245, 0.02, math.sin(a) * 0.245), 0x6e5a4c, rot=(0, -a + (i - 1) * 0.1, 0), seg=12, kind='wood_v')
# les cernes du dessus scié : un disque clair, des anneaux en creux et en relief
cyl('scie', 0.19, 0.012, (0, TOP - 0.002, 0), 0xe8cf9c, seg=36, kind='wood')
for i, r in enumerate((0.05, 0.095, 0.14, 0.175)):
    torus('cerne', r, 0.0028, (0, TOP + 0.005, 0), PLANK if i % 2 else PLANK_D, seg=40, minor=4)
ell('mousse', (0.07, 0.012, 0.05), (-0.12, TOP + 0.004, 0.09), MOSS, seg=12, kind='knit')
# le mug de grès jaune
g = Grp((0.05, TOP + 0.004, 0.07), ry=-0.6)
cyl('mug', 0.044, 0.09, g.p((0, 0.045, 0)), MUSTARD, r_top=0.04, seg=24, bevel=0.005)
cyl('mug_the', 0.036, 0.004, g.p((0, 0.093, 0)), WALNUT, seg=20)
torus('mug_bord', 0.04, 0.005, g.p((0, 0.09, 0)), MUSTARD, seg=24, minor=6)
torus('mug_anse', 0.024, 0.0075, g.p((0.043, 0.047, 0)), MUSTARD, rot=g.r((PI2, 0, 0)), seg=14, minor=6)
# deux livres empilés
for (w, d, h, c, ry, p) in ((0.2, 0.14, 0.034, COVER, 0.5, (-0.07, TOP + 0.006, -0.05)), (0.17, 0.12, 0.026, BLANKET, 0.1, (-0.07, TOP + 0.04, -0.05))):
    g = Grp((p[0], p[1], p[2]), ry=ry)
    rbox('livre_pages', (w - 0.012, h - 0.012, d - 0.01), g.p((0.006, h / 2, 0)), PAPER, r=0.004, seg=2)
    rbox('livre', (w, h, d), g.p((0, h / 2 - 0.001, 0)), c, r=0.008, seg=3, rot=g.r(), kind='leather') if False else None
    rbox('couv_bas', (w, 0.008, d), g.p((0, 0.004, 0)), c, r=0.003, seg=2, rot=g.r(), kind='leather')
    rbox('couv_haut', (w, 0.008, d), g.p((0, h - 0.004, 0)), c, r=0.003, seg=2, rot=g.r(), kind='leather')
    rbox('dos', (0.012, h, d), g.p((-w / 2 + 0.006, h / 2, 0)), c, r=0.004, seg=2, rot=g.r(), kind='leather')
# le bocal de marguerites : le verre n'est pas dans le modèle (matériau transparent côté TSX) ; ici le fond de laiton, l'eau, les tiges, les fleurs
g = Grp((0.07, TOP + 0.004, -0.09))
S = 1.15
cyl('bocal_fond', 0.046, 0.009, g.p((0, 0.004 * S, 0)), 0xc89a52, seg=20, kind='metal')
cyl('bocal_eau', 0.041, 0.056, g.p((0, 0.034 * S, 0)), 0xf3e18a, seg=18)
for (x, y, z, tilt) in ((0.0, 0.13, 0.0, 0.0), (0.045, 0.1, 0.02, 0.3), (-0.04, 0.11, 0.025, -0.3), (0.02, 0.09, -0.045, 0.25), (-0.03, 0.095, -0.03, -0.25)):
    tube('tige', [g.p((0, 0.02 * S, 0)), g.p((x * S, (y + 0.02) * S, z * S))], 0.003, 0x8a9a5a, seg=5)
    p = g.p((x * S, (y + 0.02) * S, z * S))
    cyl('fleur', 0.027 * S, 0.004, p, LINEN, seg=12, rot=(tilt, 0, tilt * 0.5))
    ell('coeur', (0.012, 0.008, 0.012), (p[0], p[1] + 0.003, p[2]), MUSTARD, seg=8)
finish('stump', 256)

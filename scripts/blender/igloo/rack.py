"""Le séchoir pliant de bois près du réchaud (le cadre seul : le linge qui se balance reste en TSX, pendu à la barre du haut, y = 0,86) :
deux cadres en A aux pieds évasés et patins, leurs traverses, les boulons de charnière, la barre du haut et celle du bas, une ficelle
nouée qui bloque l'écartement. Dessous, une paire de bottes de feutre qui sèchent, la tige retombée de l'une. Pied au sol, la barre le long
de x, face avant +z."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD_L, FELT, FELT_D, SOLE = 0xa8744a, 0x8a8478, 0x6a655c, 0x3a3434
reset()
for x in (-0.42, 0.42):
    for s in (-1, 1):
        top = (x, 0.885, 0.0)
        foot = (x, 0.0, s * 0.24)
        sweep('pied', [top, ((top[0] + foot[0]) / 2, 0.44, s * 0.12), foot], 0.019, WOOD, r1=0.016, seg=10, sub=3, kind='wood_v')
        ell('patin', (0.03, 0.014, 0.04), (x, 0.01, s * 0.24), 0x5a3e2e, seg=12)
    # la traverse entre les deux pieds, et le boulon de la charnière
    link('traverse', (x, 0.42, -0.116), (x, 0.42, 0.116), 0.012, WOOD_L, seg=8)
    cyl('boulon', 0.02, 0.06, (x, 0.86, 0), STEEL_D, rot=(0, 0, math.pi / 2), seg=14, bevel=0.005, kind='metal')
# les barres : en haut (le linge y pend) et en bas
link('barre', (-0.47, 0.86, 0), (0.47, 0.86, 0), 0.015, WOOD_L, seg=12)
link('barre_bas', (-0.42, 0.42, 0), (0.42, 0.42, 0), 0.012, WOOD_L, seg=10)
for x in (-0.47, 0.47):
    ell('bout', (0.018, 0.018, 0.018), (x, 0.86, 0), WOOD, seg=10)
# la ficelle nouée entre les deux pieds de gauche, un nœud et un bout qui pend
sweep('ficelle', [(-0.42, 0.16, -0.2), (-0.42, 0.15, 0), (-0.42, 0.16, 0.2)], 0.005, ROPE, seg=6, sub=4)
ell('noeud', (0.012, 0.012, 0.012), (-0.42, 0.15, 0.0), ROPE, seg=8)
sweep('bout', [(-0.42, 0.15, 0.0), (-0.41, 0.1, 0.01), (-0.405, 0.07, 0.02)], 0.004, ROPE, seg=6, sub=3)
# les bottes de feutre (valenki) qui sèchent dessous : tige, pied, semelle de caoutchouc, un revers ; l'une a la tige retombée
def boot(x, z, ry, slump):
    R = eul(0, ry, 0)
    O = Vector((x, 0, z))
    def at_(o, loc, R2=None):
        return place(o, tuple(O + R @ Vector(loc)), R @ (R2 if R2 is not None else eul()))
    at_(rbox('semelle', (0.1, 0.03, 0.22), (0, 0, 0), SOLE, r=0.014, seg=3), (0, 0.015, 0.03))
    at_(ell('pied', (0.055, 0.06, 0.115), (0, 0, 0), FELT, seg=18, kind='knit'), (0, 0.065, 0.04))
    if slump:
        at_(ell('tige', (0.055, 0.09, 0.06), (0, 0, 0), FELT, seg=18, kind='knit'), (0, 0.12, -0.08), eul(-0.9, 0, 0))
        at_(ell('revers', (0.06, 0.03, 0.058), (0, 0, 0), FELT_D, seg=14, kind='knit'), (0, 0.13, -0.17), eul(-0.9, 0, 0))
    else:
        at_(cyl('tige', 0.056, 0.26, (0, 0, 0), FELT, seg=20, bevel=0.02, kind='knit'), (0, 0.2, -0.035))
        at_(torus('revers', 0.055, 0.016, (0, 0, 0), FELT_D, seg=20, minor=8, kind='knit'), (0, 0.325, -0.035))
    # le nez de la botte, plus sombre (usé)
    at_(ell('usure', (0.04, 0.03, 0.03), (0, 0, 0), FELT_D, seg=12), (0, 0.06, 0.13))
boot(-0.12, 0.05, 0.25, False)
boot(0.14, 0.06, -0.15, True)
n = export(os.path.join(OUT, 'rack.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.4)
print('rack', n)

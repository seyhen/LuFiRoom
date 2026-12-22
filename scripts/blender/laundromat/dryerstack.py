"""La colonne de deux sèche-linge du coin (Machines.tsx, DryerStack) : le socle d'acier, les deux caisses et leurs hublots fixes, la traverse
entre elles ; sur le dessus, trois cintres de fil en vrac et un sac de linge en filet. Repère du composant : le pied, façade vers +x. Le
verre, les tambours (celui du haut tourne), le linge et les bandeaux peints restent dans le TSX."""
import os
from _machine import *
from gummy import _objs
from _kit import Frame, hanger, R, STEEL, STEEL_D, CHROME, WHITE, LILAC, MINT_C

DRY_H, DRY_R, DRY_Y = 0.82, 0.22, 0.37
reset()
rbox('socle', (D, 0.06, W), (0, 0.03, 0), STEEL_D, r=0.02, seg=3, kind='metal')
k = len(_objs)
machine(DRY_H, port=(DRY_R, 0.04, DRY_Y), fresh=False)
shift(k, 0.06)
k = len(_objs)
machine(DRY_H, port=(DRY_R, 0.04, DRY_Y), fresh=False)
shift(k, 0.06 + DRY_H + 0.06)
rbox('traverse', (D + 0.01, 0.06, W + 0.01), (0, 0.06 + DRY_H + 0.03, 0), STEEL, r=0.02, seg=3, kind='metal')
TOP = 0.06 + DRY_H * 2 + 0.06
F = Frame((0, TOP, 0))
# trois cintres de fil posés en vrac, à plat
for i in range(3):
    H = Frame((0.05 - i * 0.06, 0.012 + i * 0.014, -0.12 + i * 0.07), 0.3 * i - 0.2, F)
    H.sweep('cintre', [(-0.17, 0, 0.0), (-0.08, 0, -0.05), (0, 0, -0.1), (0.08, 0, -0.05), (0.17, 0, 0.0)], 0.007, CHROME, seg=6)
    H.tube('barre', (-0.17, 0, 0.005), (0.17, 0, 0.005), 0.006, CHROME, seg=6)
    H.sweep('crochet', [(0, 0, -0.1), (0, 0, -0.15), (0.03, 0, -0.18), (0.05, 0, -0.15)], 0.006, CHROME, seg=6)
# le sac de linge en filet : le ventre blanc, une serviette lilas qui dépasse, le cordon serré et ses deux glands
F.ell('sac', (0.17, 0.11, 0.15), (-0.1, 0.1, 0.22), WHITE, seg=20, kind='knit')
F.ell('linge', (0.1, 0.06, 0.09), (-0.06, 0.18, 0.22), LILAC, seg=16, kind='fabric')
F.ell('linge2', (0.07, 0.04, 0.06), (-0.16, 0.17, 0.27), MINT_C, seg=14, kind='fabric')
F.torus('cordon', 0.07, 0.01, (-0.09, 0.19, 0.22), WHITE, seg=20, minor=6)
for s in (-1, 1):
    F.ell('gland', (0.016, 0.022, 0.016), (-0.09 + s * 0.03, 0.17, 0.3), WHITE, seg=10)
n = export(os.path.join(OUT, 'dryerstack.glb'), bake=int(os.environ.get('BAKE', '512')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('dryerstack', n)

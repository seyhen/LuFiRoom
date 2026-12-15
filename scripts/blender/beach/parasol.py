"""Le coin du baigneur : parasol rayé corail et crème (huit fuseaux, bord festonné, baleines, pommeau corail) planté dans un monticule de sable,
sa serviette rayée turquoise avec son coussin et un livre, des tongs, une noix de coco à paille. Un seul modèle, origine = le pied du parasol,
parasol légèrement penché (0,05 / -0,1), repère de Props.tsx (serviette à (0,55 ; 0,55), tongs à (1,3 ; 1,15), noix de coco à (-0,6 ; 0,7))."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *
from mathutils import Euler

CORAL, CREAM, TRIM, TURQ, BUTTER, NAVY, LINEN, SAND, SAND_W, COCO = 0xf08a76, 0xfbf1e2, 0xfaf6ef, 0x3fb8b0, 0xf6d071, 0x2f4a6b, 0xf7f1e6, 0xead2a6, 0xd9be8a, 0x6a5238
reset()
TILT = (0.05, 0, -0.1)
E = Euler(TILT, 'XYZ')
def tl(p):
    v = Vector(p)
    v.rotate(E)
    return tuple(v)
# le monticule de sable à la base, aplati, et le pied du mât
lathe('monticule', [(0.0001, 0), (0.2, 0), (0.15, 0.04), (0.08, 0.07), (0.0001, 0.075)], (0, 0.0, 0), SAND_W, seg=24, kind='stone')
for a, d in ((0.5, 0.13), (2.4, 0.16), (4.0, 0.12)):
    ell('motte', (0.05, 0.025, 0.05), (math.cos(a) * d, 0.03, math.sin(a) * d), SAND, seg=10, kind='stone')
# le mât : pied de sable, mât blanc, manchon, baleines, coupole
bar('mat', (0, 0.0, 0), tl((0, 2.4, 0)), 0.03, TRIM, seg=12, r_end=0.026)
cyl('manchon', 0.055, 0.12, tl((0, 1.92, 0)), 0x8a8a92, rot=TILT, seg=14, kind='metal')
dome('toile', 1.25, 0.42, tl((0, 2.05, 0)), CREAM, gores=8, seg=6, rings=10, scallop=0.07, thick=0.016, rot=TILT)
toile = mark() - 1
import gummy as _gg
obj = _gg._objs[toile]
recolor_faces(obj, lambda c: CORAL if int(((math.atan2(c[2], c[0]) % math.tau) / math.tau) * 8) % 2 else CREAM)
# les baleines sous la toile : huit rayons du manchon au bord
for i in range(8):
    th = i / 8 * math.tau + math.tau / 16
    bar('baleine', tl((0, 1.99, 0)), tl((math.cos(th) * 1.0, 2.12, math.sin(th) * 1.0)), 0.009, 0xc9b49a, seg=5)
# pommeau corail au sommet, avec sa collerette
ell('pommeau', (0.06, 0.06, 0.06), tl((0, 2.5, 0)), CORAL, seg=14)
cyl('collerette', 0.045, 0.03, tl((0, 2.45, 0)), TRIM, rot=TILT, seg=12)
# un volant de franges sous le feston ? (non : gardé simple), trois fanions de ficelle plus bas
# la serviette : un grand rectangle, bandes turquoise en relief, franges aux deux bouts
s0 = mark()
rbox('serviette', (0.85, 0.02, 1.6), (0, 0.012, 0), CREAM, r=0.008, seg=2, kind='fabric')
for i in range(7):
    z = -0.7 + i * 0.233
    rbox('bande', (0.852, 0.024, 0.115), (0, 0.0125, z), TURQ, r=0.008, seg=2, kind='fabric')
for sz in (-1, 1):
    for i in range(14):
        cyl('frange', 0.005, 0.05, (-0.38 + i * 0.058, 0.01, sz * 0.82), CREAM, rot=(PI2, 0, 0), seg=5)
# coussin de lin et livre ouvert sur la serviette
pillow('oreiller', (0.5, 0.07, 0.2), (0, 0.055, -0.62), LINEN, p=3.2, seg=28, dimple=0.012)
rbox('livre', (0.24, 0.045, 0.32), (0.12, 0.04, 0.2), NAVY, r=0.012, seg=3, rot=(0, 0.3, 0))
rbox('pages', (0.2, 0.014, 0.28), (0.12, 0.068, 0.2), 0xfff4e6, r=0.005, seg=2, rot=(0, 0.3, 0))
rbox('marque', (0.014, 0.003, 0.1), (0.2, 0.077, 0.18), CORAL, r=0.001, seg=1, rot=(0, 0.3, 0))
place_group(s0, (0.55, 0, 0.55), -0.5)
# les tongs : semelle turquoise, lanière corail en V
for o in (-0.1, 0.1):
    s1 = mark()
    rbox('semelle', (0.11, 0.03, 0.26), (0, 0.015, 0), TURQ, r=0.012, seg=3)
    tube('lanière', [(-0.035, 0.03, 0.04), (-0.01, 0.06, 0.0), (0.0, 0.065, -0.02), (0.01, 0.06, 0.0), (0.035, 0.03, 0.04)], 0.009, CORAL, seg=6, steps=3)
    tube('lanière2', [(0.0, 0.065, -0.02), (0.0, 0.04, -0.07)], 0.009, CORAL, seg=6, steps=3)
    place_group(s1, (1.3 + o, 0.0, 1.15 - o), 0.5 + o)
# la noix de coco : coquille brune, trois yeux, une paille et un petit parasol de papier
ell('noix', (0.11, 0.1, 0.11), (-0.6, 0.12, 0.7), COCO, seg=18)
for a in (0.0, 0.45, -0.45):
    ell('oeil', (0.012, 0.012, 0.01), (-0.6 + 0.04 * math.sin(a), 0.19 + 0.0, 0.7 + 0.09 * math.cos(a)), 0x3a2a1e, seg=6)
bar('paille', (-0.58, 0.2, 0.7), (-0.52, 0.42, 0.7), 0.008, CORAL, seg=6)
cone('ombrelle', 0.07, 0.045, (-0.5, 0.435, 0.7), BUTTER, seg=14)
ell('pompon', (0.012, 0.012, 0.012), (-0.5, 0.465, 0.7), CORAL, seg=6)
save('parasol', bake=256, normal=0.4, pattern=0.25, bake_ao=0.45)

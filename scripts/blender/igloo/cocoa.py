"""La caisse du thermos et ce qui est posé dessus : le quart émaillé (bord bleu, anse, éclats, ouvert : le cacao qui monte reste en TSX),
la boîte de cacao à couvercle, le bouchon-gobelet à l'envers, la cuillère en travers. Le thermos qui bouge, le cacao, la fumée restent en TSX.
Pied de la caisse au sol, face avant +z. Dessus de caisse à y = 0,32, le quart en (0,12 ; 0,04)."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
ENAMEL, ENAMEL_IN, BLUE, TIN, TIN_B = 0xf6f4ee, 0xe2ddd2, 0x2f5f9a, 0xd8a24a, 0x7a4630
reset()
TOP = 0.32
slat_crate(0.62, 0.44, TOP)
# le quart : un corps conique ouvert (parois, fond intérieur), le bord bleu, l'anse, deux éclats d'émail
MX, MZ = 0.12, 0.04
lathe('quart', [(0.0001, 0.0), (0.06, 0.0), (0.065, 0.13), (0.058, 0.13), (0.054, 0.012), (0.0001, 0.012)], (MX, TOP, MZ), ENAMEL, seg=28, bevel=0.004)
torus('bord', 0.0615, 0.008, (MX, TOP + 0.13, MZ), BLUE, seg=28, minor=8)
sweep('anse', [(MX + 0.062, TOP + 0.1, MZ), (MX + 0.1, TOP + 0.1, MZ), (MX + 0.112, TOP + 0.07, MZ), (MX + 0.1, TOP + 0.04, MZ), (MX + 0.06, TOP + 0.035, MZ)], 0.009, ENAMEL, seg=8, sub=5)
ell('eclat', (0.016, 0.011, 0.004), (MX + 0.05, TOP + 0.118, MZ + 0.044), STEEL_D, rot=(0, -0.7, 0), seg=8)
ell('eclat2', (0.01, 0.007, 0.004), (MX - 0.045, TOP + 0.018, MZ + 0.046), STEEL_D, rot=(0, 0.7, 0), seg=8)
# la boîte de cacao (couvercle d'acier, étiquette), la cuillère qui traîne, le bouchon-gobelet à l'envers
cyl('boite', 0.05, 0.11, (-0.21, TOP + 0.055, 0.12), TIN, seg=24, bevel=0.006, kind='metal')
cyl('boite_b', 0.052, 0.03, (-0.21, TOP + 0.055, 0.12), TIN_B, seg=24, bevel=0.004, kind='metal')
cyl('couvercle', 0.052, 0.016, (-0.21, TOP + 0.118, 0.12), STEEL_D, seg=24, bevel=0.005, kind='metal')
rbox('cuillere', (0.11, 0.008, 0.018), (0.07, TOP + 0.008, 0.18), STEEL, r=0.004, seg=2, rot=(0, 0.4, 0), kind='metal')
ell('cuilleron', (0.026, 0.008, 0.018), (0.07 + 0.07 * math.cos(0.4), TOP + 0.01, 0.18 - 0.07 * math.sin(0.4)), STEEL, seg=10, rot=(0, 0.4, 0), kind='metal')
lathe('bouchon', [(0.0001, 0.0), (0.05, 0.0), (0.045, 0.06), (0.04, 0.06), (0.044, 0.005), (0.0001, 0.005)], (-0.05, TOP, 0.15), STEEL, seg=24, bevel=0.003, kind='metal')
# une tache de cacao séchée sur le couvercle, sous le quart
ell('tache', (0.04, 0.002, 0.03), (0.17, TOP + 0.004, 0.09), 0x6a3a22, seg=12)
n = export(os.path.join(OUT, 'cocoa.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.4)
print('cocoa', n)

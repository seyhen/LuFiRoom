"""Le panier du chat : cuve de plastique ajouré (parois hautes derrière et à gauche, basses devant et à droite), anses, serviettes chaudes
roulées en nid. Le chat reste dans le TSX. Repère de Props.tsx (CatBasket) : centre du panier, rotation de 0,25 faite dans le TSX."""
import math, os
from _lib import *

BAS, BAS_D, FRAME = 0x7fc6e8, 0x5aa6cc, 0xf2f5f3
reset()
rbox('fond', (0.62, 0.03, 0.46), (0, 0.015, 0), BAS, r=0.015, seg=3)
rbox('dos', (0.62, 0.26, 0.025), (0, 0.13, -0.22), BAS, r=0.012, seg=3)
rbox('gauche', (0.025, 0.26, 0.46), (-0.3, 0.13, 0), BAS, r=0.012, seg=3)
rbox('devant', (0.62, 0.16, 0.025), (0, 0.08, 0.22), BAS, r=0.012, seg=3)
rbox('droite', (0.025, 0.16, 0.46), (0.3, 0.08, 0), BAS, r=0.012, seg=3)
# un bourrelet sur chaque bord haut
cyl('b_dos', 0.015, 0.62, (0, 0.265, -0.22), 0x9fd6f0, rot=(0, 0, math.pi / 2), seg=10)
cyl('b_dev', 0.015, 0.62, (0, 0.165, 0.22), 0x9fd6f0, rot=(0, 0, math.pi / 2), seg=10)
cyl('b_g', 0.015, 0.46, (-0.3, 0.265, 0), 0x9fd6f0, rot=(math.pi / 2, 0, 0), seg=10)
cyl('b_d', 0.015, 0.46, (0.3, 0.165, 0), 0x9fd6f0, rot=(math.pi / 2, 0, 0), seg=10)
for s in (-1, 1):
    rbox('anse', (0.02, 0.04, 0.16), (s * 0.31, 0.13 if s > 0 else 0.22, 0), FRAME, r=0.01, seg=3)
# les ajours : des fentes sombres devant et à droite
for x in (-0.2, -0.1, 0, 0.1, 0.2):
    rbox('fente', (0.05, 0.05, 0.008), (x, 0.08, 0.2345), BAS_D, r=0.004, seg=2)
for z in (-0.13, 0, 0.13):
    rbox('fente', (0.008, 0.05, 0.05), (0.3135, 0.08, z), BAS_D, r=0.004, seg=2)
# les serviettes : une base, puis un anneau de boudins roulés qui forme le nid où le chat se couche
ell('base', (0.27, 0.07, 0.19), (0, 0.13, 0), 0xf7f7f2, seg=22, kind='fabric')
ring = [(0xf28a78, 0.0), (0x8cc6ee, 1.1), (0xf6d77a, 2.2), (0xf7f7f2, 3.3), (0xf28a78, 4.2), (0x8cc6ee, 5.2)]
for c, a in ring:
    ell('boudin', (0.1, 0.055, 0.075), (math.cos(a) * 0.16, 0.2, math.sin(a) * 0.115), c, rot=(0, -a + math.pi / 2, 0), seg=16, kind='fabric')
ell('fond_nid', (0.13, 0.05, 0.1), (0.0, 0.17, 0.0), 0xfbf4e8, seg=16, kind='fabric')
# une serviette qui déborde par-dessus la paroi basse de droite
ell('deborde', (0.08, 0.035, 0.07), (0.29, 0.2, 0.02), 0xf6d77a, rot=(0, 0, -0.3), seg=14, kind='fabric')
ell('pend', (0.025, 0.08, 0.065), (0.335, 0.12, 0.03), 0xf6d77a, seg=12, kind='fabric')
n = export(os.path.join(OUT, 'catbasket.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('catbasket', n)

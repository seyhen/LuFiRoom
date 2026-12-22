"""Le panier à linge en plastique bleu, posé au sol devant la table : cuve ronde ajourée (fentes), bord roulé, deux poignées, le linge qui
déborde (serviette corail, chemise bleue, drap blanc, chaussettes roulées). Pied du panier à l'origine (Details.tsx, LaundryBasket)."""
import math, os
from _lib import *

BAS, BAS_D, BAS_L = 0x7fc6e8, 0x5aa6cc, 0x9fd6f0
PI2 = math.pi / 2
reset()
# la cuve : paroi épaisse (un tronc de cône plein dont on voit l'intérieur par le dessus : le linge le cache), bord roulé
lathe('cuve', [(0.001, 0.0), (0.25, 0.0), (0.26, 0.02), (0.3, 0.32), (0.285, 0.325), (0.25, 0.3), (0.235, 0.05), (0.001, 0.045)], (0, 0.02, 0), BAS, seg=40)
torus('bord', 0.3, 0.017, (0, 0.34, 0), BAS_L, seg=40, minor=10)
# les fentes d'aération, deux rangées
for row, (y, r) in enumerate(((0.12, 0.2735), (0.23, 0.29))):
    k = 12
    for i in range(k):
        a = (i + 0.5 * row) / k * math.tau
        o = rbox('fente', (0.012, 0.075, 0.032), (0, 0, 0), BAS_D, r=0.005, seg=2)
        place(o, (math.cos(a) * (r + 0.003), y + 0.02, math.sin(a) * (r + 0.003)), eul(0, -a, 0))
# les poignées moulées, de chaque côté (z)
for s in (-1, 1):
    rbox('poignee', (0.16, 0.05, 0.05), (0, 0.29, s * 0.32), BAS_L, r=0.02, seg=4)
    rbox('trou', (0.1, 0.02, 0.054), (0, 0.29, s * 0.32), BAS_D, r=0.008, seg=2)
# le linge
ell('corail', (0.24, 0.085, 0.18), (-0.02, 0.28, 0.0), 0xf28a78, seg=20, kind='fabric')
ell('bleu', (0.17, 0.06, 0.13), (0.07, 0.33, 0.05), 0x8cc6ee, rot=(0, 0.6, 0), seg=18, kind='fabric')
ell('blanc', (0.12, 0.05, 0.1), (-0.1, 0.34, -0.06), 0xf7f7f2, rot=(0, -0.4, 0), seg=16, kind='fabric')
# la serviette qui pend sur le bord, côté +x
ell('pend', (0.03, 0.1, 0.12), (0.3, 0.3, -0.04), 0xf6d77a, rot=(0, 0, 0.15), seg=14, kind='fabric')
# la paire de chaussettes roulées au pied du panier
for dz, c in ((0.0, 0xf4a6c6), (0.07, 0x9fe0c4)):
    ell('chaussette', (0.04, 0.03, 0.03), (0.36, 0.03, 0.3 + dz * 0.5), c, rot=(0, 0.4, 0), seg=12, kind='fabric')
n = export(os.path.join(OUT, 'basket.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('basket', n)

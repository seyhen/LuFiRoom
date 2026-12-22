"""La bordure du tapis persan (couleurs de sommets) : un ourlet roulé tout autour et, aux deux bouts, des glands tressés épais (une
frange fine se lisait comme les dents d'un peigne). Le dessin du tapis reste un plan peint dans le TSX.
Repère : le centre du tapis au sol, sa longueur (3,4) le long de z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

W, L = 2.3, 3.4
EDGE, TASSEL, TIE = 0x7a2a30, 0xe8dcc6, 0xc9a06a
reset()
hw, hl = W / 2, L / 2
tube('ourlet', [(-hw, 0.012, -hl), (hw, 0.012, -hl), (hw, 0.012, hl), (-hw, 0.012, hl), (-hw, 0.012, -hl)], 0.016, EDGE, seg=8, cap=False)
for s in (-1, 1):
    for i in range(13):
        x = -hw + 0.08 + i * (W - 0.16) / 12
        z = s * (hl + 0.02)
        tube('brin', [(x, 0.01, s * hl), (x, 0.012, z + s * 0.04)], 0.012, TASSEL, seg=6)
        cyl('noeud', 0.016, 0.02, (x, 0.014, z + s * 0.045), TIE, rot=(PI2, 0, 0), seg=8)
        ell('gland', (0.022, 0.016, 0.04), (x, 0.016, z + s * 0.09), TASSEL, seg=8)
save('rug', 0)

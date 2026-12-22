"""Le sac de transport du chaton (repère de PetCarrier.tsx : le dessous du sac à l'origine, sur l'assise ; 0,66 × 0,42 × 0,24) : un fond
rembourré, quatre parois de toile bleu pétrole aux bords roulés, le flanc de devant plus bas (on voit le chaton), des panneaux de filet
sombre sur les côtés, le rabat ouvert qui pend derrière le dos avec sa fermeture éclair et la tirette, deux poignées de sangle, une bandoulière
roulée, la polaire crème au fond et la souris de feutre lilas dans un coin. Le chaton (le `Cat` partagé) reste dans le TSX."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

TEAL, TEAL_D, TEAL_L, NET, ZIP, FLEECE, MOUSE, MOUSE_D = 0x3f8a92, 0x2c6168, 0x4f9aa2, 0x22323a, 0xdfe4ea, 0xf4e6d4, 0xb4a4dc, 0x9484c4
L, W, H = 0.66, 0.42, 0.24
reset()
rbox('fond', (L, 0.06, W), (0, 0.03, 0), TEAL_D, r=0.03, seg=4, kind='fabric')
# les parois : arrière et bouts pleine hauteur, devant plus bas ; un boudin roulé tout le long du haut
HF = H * 0.6
rbox('dos', (L - 0.04, H, 0.04), (0, H / 2, -W / 2 + 0.02), TEAL, r=0.02, seg=3, kind='fabric')
rbox('devant', (L - 0.04, HF, 0.04), (0, HF / 2, W / 2 - 0.02), TEAL, r=0.02, seg=3, kind='fabric')
for sx in (-1, 1):
    rbox('bout', (0.04, H, W - 0.04), (sx * (L / 2 - 0.02), H / 2, 0), TEAL, r=0.02, seg=3, kind='fabric')
    rbox('filet', (0.012, H - 0.1, W - 0.14), (sx * (L / 2 + 0.002), H / 2 + 0.01, 0), NET, r=0.006, seg=2, kind='knit')
rbox('filet_av', (L - 0.16, HF - 0.07, 0.012), (0, HF / 2 + 0.01, W / 2 + 0.002), NET, r=0.006, seg=2, kind='knit')
hl, hw = L / 2 - 0.02, W / 2 - 0.02
tube('bord_ar', [(-hl, H, -hw), (hl, H, -hw)], 0.022, TEAL_L, seg=10, kind='fabric')
tube('bord_av', [(-hl, HF, hw), (hl, HF, hw)], 0.022, TEAL_L, seg=10, kind='fabric')
for sx in (-1, 1):
    tube('bord_c', [(sx * hl, H, -hw), (sx * hl, H, 0.0), (sx * hl, HF + 0.04, hw - 0.04), (sx * hl, HF, hw)], 0.022, TEAL_L, seg=10, kind='fabric')
# la polaire au fond, froissée
rbox('polaire', (L - 0.1, 0.035, W - 0.1), (0, 0.075, 0), FLEECE, r=0.016, seg=3, kind='knit')
for x, z in ((-0.15, 0.06), (0.12, -0.08), (0.2, 0.09)):
    ell('pli', (0.07, 0.016, 0.04), (x, 0.094, z), FLEECE, seg=12, kind='knit')
# le rabat ouvert, qui pend derrière le dos (relevé, il faisait un grand panneau debout) : un panneau, sa fermeture, la tirette
k = mark()
rbox('rabat', (L - 0.04, 0.025, W * 0.48), (0, 0, -W * 0.24), TEAL, r=0.012, seg=3, kind='fabric')
rbox('rabat_z', (L - 0.06, 0.03, 0.014), (0, 0.003, -W * 0.46), ZIP, r=0.005, seg=2, kind='metal')
group(k, T(0, H, -W / 2 - 0.012) @ Rx(-1.42))
rbox('tirette', (0.03, 0.06, 0.014), (L / 2 - 0.08, HF - 0.035, W / 2 + 0.016), ZIP, r=0.006, seg=2, kind='metal')
# les poignées de sangle et la bandoulière roulée sur le dos
for sx in (-1, 1):
    pts = [(sx * (L / 2 - 0.015), H, -0.1), (sx * (L / 2 - 0.015), H + 0.09, -0.05), (sx * (L / 2 - 0.015), H + 0.1, 0.0), (sx * (L / 2 - 0.015), H + 0.09, 0.05), (sx * (L / 2 - 0.015), H, 0.1)]
    tube('poignee', pts, 0.015, TEAL_D, seg=8, kind='fabric')
# la souris de feutre lilas, dans un coin, sa queue de ficelle
k = mark()
ell('souris', (0.06, 0.035, 0.04), (0, 0.035, 0), MOUSE, seg=18, kind='knit')
ell('oreille', (0.018, 0.018, 0.008), (0.035, 0.065, 0.02), MOUSE_D, seg=10)
ell('oreille', (0.018, 0.018, 0.008), (0.035, 0.065, -0.02), MOUSE_D, seg=10)
ell('nez', (0.008, 0.008, 0.008), (0.062, 0.035, 0), 0xf09a86, seg=8)
tube('queue', [(-0.06, 0.02, 0), (-0.1, 0.01, 0.03), (-0.14, 0.01, 0.0)], 0.004, NET, seg=5)
group(k, T(L / 2 - 0.1, 0.07, W / 2 - 0.11) @ Ry(2.4))
save('carrier', bake=256, normal=0.35, pattern=0.3)

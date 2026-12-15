"""Le macaque japonais qui prend son bain (repère de Macaque.tsx : le point de l'eau sous lui, il regarde vers +z). D'une seule peau
(volumes fondus) : dos et épaules fourrés, grosse tête, face rouge modelée, collier de poils, oreilles rondes, bras posés devant, quelques
mèches sur le crâne. Les yeux fermés, le sourire, les narines et la serviette restent dans le TSX."""
from _lib import *

FUR, FUR_D, FUR_L = 0x8f7b68, 0x6a584a, 0xcdbba2
SKIN, SKIN_L, EAR = 0xd9604f, 0xeb8e7c, 0xe49a8c
reset()
K = 'fabric'
ell('dos', (0.34, 0.27, 0.26), (0, 0.06, -0.1), FUR, seg=24, kind=K)
ell('dos_haut', (0.27, 0.15, 0.2), (0, 0.2, -0.16), FUR_D, seg=24, kind=K)
ell('poitrail', (0.2, 0.12, 0.12), (0, 0.13, 0.1), FUR_L, seg=20, kind=K)
for s in (-1, 1):
    # le bras : de l'épaule au poing, posé sur l'eau
    limb = ell('bras', (0.085, 0.065, 0.2), (s * 0.285, 0.14, 0.14), FUR, rot=(0.0, s * -0.12, 0), seg=18, kind=K)
    ell('poing', (0.062, 0.045, 0.065), (s * 0.3, 0.115, 0.34), SKIN_L, seg=14)
    for dx in (-0.025, 0.0, 0.025):
        ell('doigt', (0.016, 0.014, 0.02), (s * 0.3 + dx, 0.112, 0.395), SKIN_L, seg=8)
    # le collier de poils : joue large, barbe
    ell('joue_poil', (0.115, 0.115, 0.12), (s * 0.2, 0.31, 0.09), FUR_L, seg=18, kind=K)
    ell('barbe', (0.1, 0.07, 0.09), (s * 0.12, 0.215, 0.14), FUR_L, seg=16, kind=K)
    ell('oreille', (0.07, 0.075, 0.05), (s * 0.255, 0.38, 0.02), FUR, rot=(0, s * 0.2, 0), seg=16, kind=K)
    ell('oreille_i', (0.045, 0.052, 0.03), (s * 0.285, 0.38, 0.04), EAR, rot=(0, s * 0.2, 0), seg=14)
    ell('pommette', (0.07, 0.065, 0.06), (s * 0.085, 0.3, 0.225), SKIN, seg=14)
    ell('sourcil', (0.075, 0.024, 0.04), (s * 0.075, 0.435, 0.22), FUR_D, seg=12, kind=K)
ell('tete', (0.255, 0.23, 0.23), (0, 0.37, 0.03), FUR, seg=26, kind=K)
ell('crane', (0.2, 0.1, 0.16), (0, 0.47, -0.05), FUR_D, seg=20, kind=K)
ell('menton_poil', (0.19, 0.075, 0.12), (0, 0.2, 0.1), FUR_L, seg=18, kind=K)
ell('masque', (0.16, 0.13, 0.1), (0, 0.35, 0.19), SKIN, seg=20)
ell('masque_bas', (0.14, 0.12, 0.1), (0, 0.3, 0.2), SKIN, seg=20)
ell('museau', (0.075, 0.058, 0.058), (0, 0.285, 0.272), SKIN_L, seg=16)
ell('houppe', (0.12, 0.05, 0.1), (0, 0.54, -0.08), FUR_D, seg=14, kind=K)
save('macaque', bake=256, blend=0.014, polish=True, ao=0.25, edge=0.25, vary=0.05, disp=0.004, disp_freq=14.0, maxlen=0.05, cap=14000)

"""La plume d'oie du journal (elle bouge : c'est un modèle à part, posé dans le groupe animé de LogDesk.tsx). Repère : la pointe à
l'origine, le tuyau monte en y, les barbes s'étalent dans le plan xy (face +z) : le bec taillé noirci d'encre, le tuyau corné, le
rachis, deux étendards de barbes crème bombés et barrés de brun au bout, le duvet gris en bas."""
from _lib import *
reset()
cyl('bec', 0.0015, 0.04, (0, 0.02, 0), NAVY_D, r_top=0.007, seg=8)
cyl('tuyau', 0.0075, 0.12, (0, 0.1, 0), 0xf0e6cc, r_top=0.007, seg=8)
cyl('rachis', 0.005, 0.3, (0, 0.3, 0), CREAM, r_top=0.0025, seg=6)
ell('barbe_g', (0.05, 0.17, 0.012), (0.034, 0.3, 0), CREAM, rot=(0, 0, -0.1), seg=16)
ell('barbe_p', (0.028, 0.14, 0.011), (-0.02, 0.32, 0), 0xe9e2d2, rot=(0, 0, 0.1), seg=14)
for i, y in enumerate((0.36, 0.4, 0.43)):
    ell('barre', (0.04 - i * 0.008, 0.011, 0.014), (0.03 - i * 0.004, y, 0), OAK_D, rot=(0, 0, -0.25), seg=10)
ell('duvet', (0.032, 0.03, 0.016), (0.012, 0.16, 0), 0xc8c4bc, seg=10)
ell('duvet2', (0.02, 0.022, 0.014), (-0.012, 0.17, 0), 0xd8d4cc, seg=8)
save('quill', bake=128, normal=0.3, pattern=0.15, bake_ao=0.3)

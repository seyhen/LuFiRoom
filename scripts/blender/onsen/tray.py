"""Le plateau de thé de l'engawa (repère de TeaTray : le groupe du plateau, y = 0 sur le bois ; le groupe au-dessus ajoute DECK).
Plateau laqué à lèvres rouges, bouilloire de fonte (panse, épaule, couvercle à bouton, bec, anse de bambou, rangs de clous), deux bols
de thé (celadon, ivoire) avec le thé dedans, assiette de gâteaux. La vapeur reste dans le TSX."""
from _lib import *

LACQ = 0x4a2a22
reset()
rbox('plateau', (0.64, 0.03, 0.46), (0, 0.015, 0), LACQ, r=0.012, seg=4)
for x, z, w, d in ((0, 0.225, 0.62, 0.02), (0, -0.225, 0.62, 0.02), (0.315, 0, 0.02, 0.46), (-0.315, 0, 0.02, 0.46)):
    rbox('levre', (w, 0.022, d), (x, 0.038, z), RED, r=0.008, seg=3)
# la bouilloire de fonte
kx, ky = -0.14, 0.03
lathe('panse', [(0.0001, 0), (0.1, 0.012), (0.132, 0.045), (0.14, 0.085), (0.122, 0.12), (0.088, 0.142), (0.07, 0.15), (0.068, 0.158)], (kx, ky, 0), IRON, seg=26, bevel=0.006, kind='metal')
lathe('couvercle', [(0.07, 0.15), (0.074, 0.158), (0.056, 0.176), (0.028, 0.186), (0.012, 0.19), (0.016, 0.2), (0.0001, 0.208)], (kx, ky, 0), IRON, seg=20, bevel=0.004, kind='metal')
# le bec : trois cylindres épais qui montent vers l'extérieur
pts = [(0.1, 0.07), (0.15, 0.09), (0.19, 0.13), (0.21, 0.185)]
for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
    a = math.atan2(x1 - x0, y1 - y0)
    cyl('bec', 0.02, math.hypot(x1 - x0, y1 - y0) + 0.02, (kx + (x0 + x1) / 2, ky + (y0 + y1) / 2, 0), IRON, rot=(0, 0, -a), seg=10, bevel=0.004, kind='metal')
ell('bec_bout', (0.021, 0.021, 0.021), (kx + 0.21, ky + 0.188, 0), IRON, seg=10, kind='metal')
torus('anse', 0.12, 0.009, (kx, ky + 0.15, 0), BAMBOO, rot=(0, 0, PI2), seg=28, minor=8, kind='wood')
for k, (y, r) in enumerate(((0.05, 0.137), (0.095, 0.142))):
    for i in range(10):
        a = i / 10 * TAU + k * 0.3
        ell('clou', (0.0065, 0.0065, 0.0065), (kx + math.cos(a) * r, ky + y, math.sin(a) * r), 0x3a3836, seg=8, kind='metal')
# les deux bols de thé : paroi, fond, thé dedans
for (x, z, c) in ((0.16, -0.1, CELADON), (0.22, 0.08, CERAMIC)):
    lathe('bol', [(0.0001, 0.0), (0.028, 0.0), (0.034, 0.012), (0.05, 0.072), (0.045, 0.072), (0.03, 0.02), (0.0001, 0.014)], (x, 0.03, z), c, seg=22, bevel=0.003)
    cyl('the', 0.044, 0.004, (x, 0.03 + 0.056, z), 0x8aa84a, seg=18)
# l'assiette et ses trois gâteaux
cyl('assiette', 0.085, 0.014, (0.03, 0.037, 0.14), CERAMIC, r_top=0.07, seg=22, bevel=0.004)
for x, z, c in ((-0.01, 0.13, RED), (0.05, 0.16, PAPER), (0.06, 0.1, CELADON)):
    ell('gateau', (0.03, 0.022, 0.03), (x, 0.062, z), c, seg=14)
save('tray', bake=256)

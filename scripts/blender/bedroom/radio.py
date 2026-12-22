"""La radio du bureau (repère de Radio.tsx : pied à l'origine, façade vers +z) : une coque menthe rebondie sur un berceau de bois clair,
la façade crème, le haut-parleur en soleil à trous, la collerette du cadran, les boutons, la poignée rembourrée, quatre pieds.
Le cadran lumineux, l'aiguille et l'antenne restent dans le TSX : ils bougent. Couleurs de sommets, posée avec B.vinyl."""
from _lib import *

reset()
MT, DEEP, CR = 0x8fd8c6, 0x58b3a3, 0xfff3e2
# la coque et ses joues de bois
rbox('coque', (0.80, 0.44, 0.32), (0, 0.275, -0.01), MT, r=0.14, seg=8)
rbox('berceau', (0.70, 0.07, 0.30), (0, 0.055, 0), WOOD_LEG, r=0.034, seg=4)
for x in (-0.27, 0.27):
    for z in (-0.09, 0.09):
        ell('pied', (0.05, 0.03, 0.05), (x, 0.022, z), PLUM, seg=12)
# la façade bombée, son jonc
rbox('jonc', (0.735, 0.375, 0.05), (0, 0.275, 0.138), DEEP, r=0.024, seg=4)
rbox('facade', (0.70, 0.34, 0.07), (0, 0.275, 0.142), CR, r=0.034, seg=5)
# le haut-parleur : collerette rose, cuvette, grille en pétales, cœur bombé
torus('hp_col', 0.137, 0.024, (-0.18, 0.275, 0.178), 0xf6aec6, rot=(PI2, 0, 0), seg=36, minor=10)
cyl('hp', 0.13, 0.02, (-0.18, 0.275, 0.176), DEEP, rot=(PI2, 0, 0), seg=32)
for i in range(8):
    a = i * PI / 4
    ell('hp_petale', (0.042, 0.019, 0.013), (-0.18 + 0.077 * math.cos(a), 0.275 + 0.077 * math.sin(a), 0.188), MT, rot=(0, 0, a), seg=10)
ell('hp_coeur', (0.032, 0.032, 0.022), (-0.18, 0.275, 0.190), BUTTER, seg=14)
# la collerette du cadran (le cadran lumineux du TSX s'y loge : 0,30 x 0,12, centré en (0,18, 0,335))
rbox('cadran_col', (0.335, 0.155, 0.03), (0.175, 0.345, 0.177), 0xe7bd83, r=0.014, seg=3)
# deux boutons ronds crantés et trois touches de piano
for x in (0.075, 0.275):
    cyl('bouton', 0.044, 0.05, (x, 0.185, 0.198), PLUM, rot=(PI2, 0, 0), seg=20, bevel=0.010)
    cyl('bouton_c', 0.032, 0.012, (x, 0.185, 0.225), BUTTER, rot=(PI2, 0, 0), seg=18, bevel=0.004)
    rbox('bouton_t', (0.008, 0.026, 0.006), (x + 0.006, 0.196, 0.233), PLUM, r=0.002, rot=(0, 0, -0.5), seg=1)
for k, c in enumerate((0xf6aec6, 0xcdbcf0, 0xf6d071)):
    rbox('touche', (0.034, 0.05, 0.03), (0.138 + k * 0.038, 0.186, 0.182), c, r=0.012, seg=3)
# la poignée : un boudin rembourré prune, deux rotules de laiton
pts = [(0.27 * math.cos(t), 0.46 + 0.17 * math.sin(t), 0) for t in [PI * i / 16 for i in range(17)]]
tube('poignee', pts, 0.024, 0x5d4a70, seg=10)
tube('poignee_g', pts[4:13], 0.038, 0xf6aec6, seg=12)
for s in (-1, 1):
    ell('rotule', (0.05, 0.05, 0.05), (s * 0.27, 0.47, 0), BUTTER, seg=16)
# un autocollant : une étoile sur la joue droite (+x)
g = Grp((0.401, 0.30, -0.01)); g.M = g.M @ __import__('mathutils').Matrix.Rotation(PI2, 3, 'Y')
dome('etoile', star_pts(0.062, 0.031), 0.012, g, BUTTER, back=False, rings=2)
finish_v('radio')

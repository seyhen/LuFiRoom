"""Le bureau en bois clair (repère du monde, comme Desk.tsx : plateau à y = 1,35, centré en (1,6, -2,5)).
Plateau au chant rond, ceinture, deux tiroirs à bouton (celui de droite et un faux à gauche), quatre pieds fuselés chaussés de laiton et de
patins prune, traverses basses, sous-main lilas, un crayon posé. Le pot à crayons, le mug qui fume, le cahier peint, le portable, le ventilo
et la radio restent dans le TSX."""
from _lib import *

reset()
rbox('plateau', (2.6, 0.12, 1.0), (1.6, 1.29, -2.5), WOOD_L, r=0.06, seg=6, kind='wood')
rbox('ceinture', (2.3, 0.12, 0.84), (1.6, 1.17, -2.5), WOOD_LEG, r=0.04, seg=5, kind='wood')
# les tiroirs de façade (ils dépassent de la ceinture de 0,02), leurs boutons à collerette
for x in (2.3, 0.9):
    rbox('tiroir', (0.74, 0.15, 0.06), (x, 1.16, -2.065), WOOD_L, r=0.035, seg=4, kind='wood')
    torus('tiroir_col', 0.036, 0.01, (x, 1.16, -2.026), BUTTER_D, rot=(PI2, 0, 0), seg=18, minor=6)
    ell('tiroir_bouton', (0.04, 0.04, 0.025), (x, 1.16, -1.998), BUTTER, seg=14)
for x, z in ((0.42, -2.9), (0.42, -2.1), (2.78, -2.9), (2.78, -2.1)):
    cyl('pied', 0.032, 1.12, (x, 0.62, z), WOOD_LEG, r_top=0.055, seg=18, bevel=0.012, kind='wood')
    torus('pied_bague', 0.04, 0.011, (x, 0.2, z), BUTTER_D, seg=16, minor=6, kind='metal')
    ell('patin', (0.04, 0.03, 0.04), (x, 0.03, z), PLUM, seg=12)
# les traverses basses
for z in (-2.9, -2.1):
    rbox('traverse', (2.18, 0.04, 0.04), (1.6, 0.34, z), WOOD_LEG, r=0.015, seg=3, kind='wood')
for x in (0.42, 2.78):
    rbox('traverse', (0.04, 0.04, 0.84), (x, 0.34, -2.5), WOOD_LEG, r=0.015, seg=3, kind='wood')
# sous-main lilas, une pièce cousue
rbox('sousmain', (1.15, 0.014, 0.52), (1.3, 1.357, -2.3), LILAC, r=0.006, seg=3, kind='fabric')
rbox('sousmain_bord', (1.15, 0.014, 0.03), (1.3, 1.364, -2.06), LILAC_D, r=0.006, seg=3, kind='fabric')
# un crayon posé en travers (le pot en tient trois autres)
cyl('crayon', 0.011, 0.3, (1.58, 1.4, -2.08), BUTTER, rot=(0, 0.5, PI2), seg=8)
cyl('crayon_mine', 0.011, 0.02, (1.58 + 0.147 * math.cos(0.5), 1.4, -2.08 - 0.147 * math.sin(0.5)), 0xf3afc6, rot=(0, 0.5, PI2), seg=8)
finish('desk', 256)

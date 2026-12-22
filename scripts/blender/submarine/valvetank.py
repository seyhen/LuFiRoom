"""Le tube de ballast (repère de ValveTank.tsx : pied au sol, contre le mur du fond, la vanne vers +z) : socle de fonte à boulons,
chapeaux de laiton du bas et du haut avec leurs brides, quatre tirants à écrous, la soupape et sa bague, une plaque de jauge graduée,
le tuyau de cuivre, le coude et le corps de vanne, l'axe du volant. L'eau, la vitre, les bulles et le volant (il tourne) restent dans le TSX."""
from _lib import *

reset()
H = 2.55
cyl('socle', 0.5, 0.12, (0, 0.06, 0), HULL_D, r_top=0.46, seg=40, bevel=0.03, kind='metal')
for k in range(8):
    a = k / 8 * PI * 2 + 0.2
    cyl('boulon', 0.024, 0.04, (math.cos(a) * 0.43, 0.14, math.sin(a) * 0.43), BRASS_D, seg=6, kind='metal')
cyl('bride_b', 0.4, 0.07, (0, 0.155, 0), BAND, seg=40, bevel=0.02, kind='metal')
lathe('chapeau_b', [(0.0, 0.17), (0.36, 0.17), (0.37, 0.2), (0.35, 0.3), (0.3, 0.36), (0.3, 0.375), (0.0, 0.375)], (0, 0, 0), BRASS, seg=40, kind='metal')
lathe('chapeau_h', [(0.0, H - 0.2), (0.3, H - 0.2), (0.3, H - 0.185), (0.35, H - 0.13), (0.37, H - 0.03), (0.36, H), (0.0, H)], (0, 0, 0), BRASS, seg=40, kind='metal')
cyl('bride_h', 0.4, 0.07, (0, H + 0.035, 0), BAND, seg=40, bevel=0.02, kind='metal')
lathe('soupape', [(0.0, 0), (0.09, 0), (0.09, 0.03), (0.06, 0.05), (0.06, 0.16), (0.08, 0.18), (0.08, 0.21), (0.0, 0.22)], (0, H + 0.07, 0), COPPER, seg=24, kind='metal')
torus('soupape_anneau', 0.05, 0.012, (0, H + 0.33, 0), BRASS, rot=(PI2, 0, 0), seg=18, minor=6, kind='metal')
cyl('soupape_tige', 0.012, 0.06, (0, H + 0.29, 0), BRASS_D, seg=8, kind='metal')
# les quatre tirants et leurs écrous
for i in range(4):
    a = i / 4 * PI * 2 + PI / 4
    x, z = math.cos(a) * 0.37, math.sin(a) * 0.37
    cyl('tirant', 0.016, H - 0.1, (x, (H - 0.1) / 2 + 0.1, z), STEEL, seg=10, kind='metal')
    for y in (0.21, H + 0.09):
        cyl('ecrou', 0.03, 0.04, (x, y, z), BRASS_D, seg=6, kind='metal')
# la plaque de jauge graduée, vissée sur deux tirants derrière la vitre (côté gauche, vue de la pièce)
rbox('jauge', (0.06, 1.5, 0.02), (-0.33, 1.2, 0.2), CREAM, r=0.012, seg=2, rot=(0, -0.6, 0))
for k in range(11):
    w = 0.04 if k % 5 == 0 else 0.022
    rbox('trait', (w, 0.008, 0.006), (-0.33 + 0.004, 0.5 + k * 0.14, 0.212), IRON, r=0.002, seg=1, rot=(0, -0.6, 0))
for y in (0.47, 1.93):
    rbox('jauge_patte', (0.12, 0.03, 0.02), (-0.3, y, 0.23), BRASS_D, r=0.008, seg=2, rot=(0, -0.2, 0), kind='metal')
rbox('jauge_rouge', (0.045, 0.06, 0.006), (-0.326, 1.98, 0.213), RED, r=0.003, seg=1, rot=(0, -0.6, 0))
# le tuyau vers l'avant, le coude, la montée, le corps de vanne et l'axe du volant
cyl('tuyau', 0.05, 0.55, (0, 0.27, 0.46), COPPER, rot=(PI2, 0, 0), seg=16, kind='metal')
for z in (0.3, 0.62):
    cyl('tuyau_bague', 0.062, 0.04, (0, 0.27, z), BRASS_D, rot=(PI2, 0, 0), seg=16, kind='metal')
ell('coude', (0.075, 0.075, 0.075), (0, 0.27, 0.74), COPPER, seg=20, kind='metal')
cyl('montee', 0.05, 0.3, (0, 0.45, 0.74), COPPER, seg=16, kind='metal')
lathe('vanne', [(0.0, 0.58), (0.07, 0.58), (0.095, 0.62), (0.1, 0.66), (0.09, 0.7), (0.06, 0.72), (0.04, 0.75), (0.0, 0.75)], (0, 0, 0), BRASS, seg=24, kind='metal')
for s in (-1, 1):
    cyl('vanne_ecrou', 0.03, 0.04, (s * 0.1, 0.65, 0.74), BRASS_D, rot=(0, 0, PI2), seg=6, kind='metal')
cyl('axe', 0.014, 0.12, (0, 0.8, 0.74), STEEL, seg=8, kind='metal')
# une flaque de condensation sous le coude (trace d'usage) : posée au sol, à peine au-dessus
ell('flaque', (0.16, 0.004, 0.11), (0.05, 0.004, 0.8), 0x5a8a94, seg=20)
finish('valvetank', 256)

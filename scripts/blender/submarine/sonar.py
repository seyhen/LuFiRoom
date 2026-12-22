"""La console du sonar (repère de Sonar.tsx : pied au sol, contre le mur du fond, la façade vers +z) : coffre d'acier sombre à
plinthe d'acajou et bandeau de laiton, porte de visite à poignée, grille d'aération, pupitre incliné riveté, lunette de laiton de
l'écran, deux petits cadrans, quatre boutons moletés à index, trois interrupteurs à levier et leurs bagues, les cuvettes des voyants,
un casque d'écoute posé sur le coffre. L'écran, le balayage, les échos, la vitre et la lumière des voyants restent dans le TSX."""
from _lib import *

reset()
rbox('coffre', (1.8, 0.86, 0.85), (0, 0.5, 0), HULL_D, r=0.07, seg=4, kind='metal')
rbox('plinthe', (1.88, 0.11, 0.9), (0, 0.07, 0), WOOD_D, r=0.04, seg=3, kind='wood')
rbox('bandeau', (1.86, 0.05, 0.89), (0, 0.93, 0), BAND, r=0.02, seg=3, kind='metal')
# la porte de visite (acajou), sa poignée et deux vis
rbox('porte', (0.8, 0.5, 0.04), (0, 0.5, 0.435), WOOD_L, r=0.02, seg=3, kind='wood_v')
rbox('porte_cadre', (0.86, 0.56, 0.03), (0, 0.5, 0.425), WOOD_D, r=0.015, seg=2, kind='wood')
cyl('poignee_tige', 0.012, 0.04, (0.3, 0.5, 0.47), BRASS_D, rot=(PI2, 0, 0), seg=8, kind='metal')
ell('poignee', (0.03, 0.03, 0.022), (0.3, 0.5, 0.495), BRASS, seg=14, kind='metal')
for x in (-0.33, 0.33):
    for y in (0.3, 0.7):
        ell('vis', (0.014, 0.014, 0.008), (x, y, 0.46), BRASS_D, seg=8, kind='metal')
# la grille d'aération des côtés de la porte : des fentes en relief
for s in (-1, 1):
    for k in range(5):
        rbox('fente', (0.26, 0.024, 0.02), (s * 0.66, 0.34 + k * 0.08, 0.428), IRON, r=0.01, seg=2, kind='metal')
# le pupitre incliné
TILT = 0.6
g = Grp((0, 1.3, 0.04), rx=-TILT)
rbox('pupitre', (1.7, 1.05, 0.1), g.p((0, 0, 0)), IRON, r=0.045, seg=4, rot=g.r(), kind='metal')
rbox('pupitre_cadre', (1.74, 1.09, 0.06), g.p((0, 0, -0.035)), BAND, r=0.03, seg=3, rot=g.r(), kind='metal')
# les rivets du bord du pupitre
for k in range(9):
    x = -0.78 + k * 0.195
    for y in (-0.49, 0.49):
        ell('rivet', (0.016, 0.016, 0.01), g.p((x, y, 0.052)), BRASS_D, rot=g.r(), seg=8, kind='metal')
# la lunette de l'écran : un bourrelet de laiton et sa bague de vis (le verre et l'écran sont dans le TSX)
torus('lunette', 0.33, 0.045, g.p((0, 0.13, 0.05)), BRASS, rot=g.r((PI2, 0, 0)), seg=40, minor=12, kind='metal')
torus('lunette_bague', 0.39, 0.012, g.p((0, 0.13, 0.055)), BRASS_D, rot=g.r((PI2, 0, 0)), seg=40, minor=6, kind='metal')
for k in range(8):
    a = k / 8 * PI * 2 + 0.2
    ell('lunette_vis', (0.014, 0.014, 0.01), g.p((math.cos(a) * 0.39, 0.13 + math.sin(a) * 0.39, 0.066)), BRASS_D, rot=g.r(), seg=8, kind='metal')
# deux petits cadrans de chaque côté de l'écran (fond crème et aiguille rouge)
for x, a in ((-0.62, -0.6), (0.62, 0.8)):
    cyl('cadran', 0.1, 0.03, g.p((x, 0.1, 0.06)), BRASS_D, rot=g.r((PI2, 0, 0)), seg=24, kind='metal')
    cyl('cadran_fond', 0.082, 0.012, g.p((x, 0.1, 0.078)), CREAM, rot=g.r((PI2, 0, 0)), seg=24)
    for k in range(7):
        b = 0.6 + k * 0.32
        rbox('graduation', (0.005, 0.016, 0.004), g.p((x + math.cos(b) * 0.066, 0.1 + math.sin(b) * 0.066, 0.086)), IRON, r=0.002, seg=1, rot=g.r((0, 0, b - PI2)))
    rbox('aiguille', (0.008, 0.07, 0.006), g.p((x + math.sin(-a) * 0.02, 0.1 + math.cos(a) * 0.02, 0.09)), RED, r=0.003, seg=1, rot=g.r((0, 0, a)))
    ell('cadran_axe', (0.01, 0.01, 0.006), g.p((x, 0.1, 0.094)), BRASS, rot=g.r(), seg=8, kind='metal')
# les quatre boutons moletés du bas, chacun avec son index
for i, x in enumerate((-0.62, -0.42, 0.42, 0.62)):
    cyl('bouton_base', 0.062, 0.016, g.p((x, -0.34, 0.058)), BRASS_D, rot=g.r((PI2, 0, 0)), seg=20, kind='metal')
    cyl('bouton', 0.05, 0.05, g.p((x, -0.34, 0.085)), BRASS, rot=g.r((PI2, 0, 0)), seg=16, kind='metal')
    for k in range(10):
        b = k / 10 * PI * 2
        ell('molette', (0.008, 0.008, 0.022), g.p((x + math.cos(b) * 0.05, -0.34 + math.sin(b) * 0.05, 0.085)), BRASS_D, rot=g.r(), seg=6, kind='metal')
    rbox('index', (0.012, 0.045, 0.012), g.p((x, -0.34, 0.112)), IRON, r=0.005, seg=2, rot=g.r((0, 0, i * 0.9 - 0.8)))
# les trois interrupteurs à levier
for i, x in enumerate((-0.12, 0.04, 0.2)):
    cyl('inter_bague', 0.03, 0.02, g.p((x, -0.36, 0.06)), STEEL, rot=g.r((PI2, 0, 0)), seg=14, kind='metal')
    limb('levier', g.p((x, -0.36, 0.06)), g.p((x, -0.36 + 0.06 * math.sin(0.35 + i * 0.2), 0.06 + 0.09)), 0.011, STEEL, seg=8, kind='metal')
    ell('levier_tete', (0.022, 0.022, 0.022), g.p((x, -0.36 + 0.07 * math.sin(0.35 + i * 0.2), 0.165)), RED, seg=12)
# les cuvettes des trois voyants (les lumières sont dans le TSX)
for x in (-0.7, -0.62, -0.54):
    torus('voyant_bague', 0.03, 0.008, g.p((x, 0.38, 0.052)), BRASS_D, rot=g.r((PI2, 0, 0)), seg=14, minor=6, kind='metal')
# une plaque gravée sous l'écran
rbox('plaque', (0.34, 0.06, 0.012), g.p((0, -0.27, 0.055)), BAND, r=0.008, seg=2, rot=g.r(), kind='metal')
rbox('plaque_txt', (0.26, 0.016, 0.004), g.p((0, -0.27, 0.062)), HULL_D, r=0.003, seg=1, rot=g.r())
# le casque d'écoute accroché à un piton sur le flanc droit du coffre : arceau de cuir, deux écouteurs, le fil qui pend
ell('piton', (0.02, 0.02, 0.02), (0.915, 0.86, 0.1), BRASS, seg=10, kind='metal')
torus('casque_arceau', 0.11, 0.014, (0.925, 0.76, 0.1), WINE_D, rot=(0, 0, PI2), seg=24, minor=8, kind='leather')
for s_ in (-1, 1):
    cyl('ecouteur', 0.05, 0.035, (0.935, 0.68, 0.1 + s_ * 0.1), IRON, rot=(0, 0, PI2), seg=16, kind='leather')
    cyl('ecouteur_coussin', 0.044, 0.02, (0.91, 0.68, 0.1 + s_ * 0.1), WINE, rot=(0, 0, PI2), seg=16, kind='leather')
tube('fil', [(0.94, 0.64, 0.2), (0.945, 0.5, 0.24), (0.94, 0.36, 0.2), (0.93, 0.25, 0.12)], 0.008, IRON, seg=6)
finish('sonar', 256)

"""Au bord de la terrasse (coordonnées de la pièce) : le cadre de l'enseigne au néon du diner et sa charpente (les tubes peints restent en TSX), la
souche d'aération à chapeau, le balcon de fer du voisin de gauche avec ses pots, une antenne râteau."""
from _toy import *
reset()
# l'enseigne : groupe d'origine à (2,3 ; 3,55 ; -3,45), échelle 1,5 ; le panneau est à z = -0,025
s0 = mark()
rbox('panneau', (1.5, 0.52, 0.05), (0, 0.48, -0.035), 0x2e2a3a, r=0.02, seg=2)
f = []
for s in (-1, 1):
    f += [((1.6, 0.055, 0.09), (0, 0.48 + s * 0.27, -0.03), RED), ((0.055, 0.595, 0.09), (s * 0.775, 0.48, -0.03), RED), ((1.52, 0.018, 0.1), (0, 0.48 + s * 0.243, -0.022), MUST)]
f += [((0.05, 0.36, 0.05), (x, 0.06, -0.08), STEEL) for x in (-0.55, 0, 0.55)]
f += [bar((x, 0.0, -0.36), (x, 0.42, -0.07), 0.018, STEEL_L) for x in (-0.55, 0.55)] + [bar((-0.55, -0.08, -0.08), (0, 0.2, -0.08), 0.013, STEEL_L), bar((0.55, -0.08, -0.08), (0, 0.2, -0.08), 0.013, STEEL_L)]
boxes('cadre', f, r=0.014)
for k in range(13):  # des ampoules de fête foraine tout autour, éteintes, crème
    for y in (0.752, 0.208):
        ell('ampoule', (0.018, 0.018, 0.018), (-0.72 + k * 0.12, y, 0.022), 0xffe9b0, seg=6)
# une grande flèche qui montre l'entrée, en bout de panneau
place(rbox('fleche', (0.09, 0.3, 0.05), (0, 0, 0), MUST, r=0.02, seg=2), (0.86, 0.66, -0.03), eul(0, 0, 0.7))
place(rbox('fleche', (0.09, 0.3, 0.05), (0, 0, 0), MUST, r=0.02, seg=2), (0.86, 0.47, -0.03), eul(0, 0, -0.7))
move(s0, (2.3, 3.55, -3.45), 0, 1.5)
# la souche d'aération sur la tour du milieu
lathe('souche', [(0.001, 2.5), (0.12, 2.5), (0.12, 2.55), (0.085, 2.58), (0.08, 2.76), (0.001, 2.76)], (-0.7, 0, -3.72), MET if False else 0xb8bec8, seg=14)
lathe('chapeau', [(0.001, 2.8), (0.13, 2.79), (0.14, 2.82), (0.06, 2.9), (0.001, 2.92)], (-0.7, 0, -3.72), RUST, seg=14)
boxes('pattes', [((0.014, 0.08, 0.014), (-0.7 + x, 2.78, -3.72 + z), STEEL) for x, z in ((0.07, 0), (-0.07, 0), (0, 0.07), (0, -0.07))], r=0)
# le balcon de fer de la tour de gauche (face +x à x = -3,55), deux paliers, l'échelle, des pots
X = -3.52
it = []
for y in (1.12, 1.62):
    it += [((0.2, 0.02, 0.022), (X + 0.1, y, 0.55 + i * 0.1), STEEL_L) for i in range(9)] + [((0.03, 0.035, 0.9), (X + 0.2, y, 0.95), STEEL)]
    it += [bar((X + 0.2, y + 0.24, 0.5), (X + 0.2, y + 0.24, 1.4), 0.013, STEEL)] + [bar((X + 0.2, y, 0.5 + i * 0.15), (X + 0.2, y + 0.24, 0.5 + i * 0.15), 0.008, STEEL) for i in range(7)]
    it += [bar((X, y + 0.24, z), (X + 0.2, y + 0.24, z), 0.012, STEEL) for z in (0.5, 1.4)]
it += [bar((X + 0.1, 1.12, 0.62 + q), (X + 0.1, 1.62, 1.08 + q), 0.012, STEEL) for q in (0, 0.07)]
boxes('balcon', it, r=0.004)
# l'antenne râteau sur le cabanon de la première tour
link('mat', (-2.92, 3.1, -3.95), (-2.92, 3.75, -3.95), 0.018, STEEL, seg=6)
boxes('rateau', [((0.5, 0.018, 0.018), (-2.92, 3.68, -3.95), STEEL_L)] + [((0.012, 0.012, 0.36 - 0.05 * k), (-3.12 + k * 0.1, 3.695, -3.95), STEEL_L) for k in range(5)], r=0)
toy('roofside', ao=0.35, ao_dist=0.1, edge=0.35)

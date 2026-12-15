"""La chaise de bistrot en bois courbé : quatre pieds tournés évasés, assise moulurée, jonc d'entretoise qui touche les pieds, deux montants,
dossier en arceau bombé avec son anneau et sa traverse. Le coussin (matière de la pièce) reste dans le TSX. Repère : le pied de la chaise."""
from deco import *

WALNUT = 0x7a4228
reset()
LEG = [(0.0001, 0), (0.02, 0), (0.028, 0.02), (0.02, 0.05), (0.022, 0.1), (0.032, 0.14), (0.021, 0.18), (0.02, 0.3), (0.032, 0.34), (0.025, 0.4), (0.036, 0.44), (0.032, 0.48)]
for x, z in ((-0.15, -0.15), (0.15, -0.15), (-0.15, 0.15), (0.15, 0.15)):
    lathe('pied', LEG, (x * 1.2, 0, z * 1.2), WALNUT, rot=(-z * 0.45, 0, x * 0.45), seg=14, kind='wood')
torus('jonc', 0.236, 0.016, (0, 0.17, 0), WALNUT, seg=32, minor=8, kind='wood')
lathe('assise', [(0.0001, 0.435), (0.2, 0.435), (0.225, 0.448), (0.232, 0.466), (0.224, 0.485), (0.2, 0.495), (0.0001, 0.495)], (0, 0, 0), WALNUT, seg=36, kind='wood')
for x in (-0.13, 0.13):
    tube('montant', [(x, 0.48, -0.19), (x, 0.7, -0.19), (x, 0.98, -0.19)], 0.026, WALNUT, seg=10, kind='wood')
arc_pts = [(0.13 * math.cos(t), 0.98, -0.19 + 0.13 * math.sin(t)) for t in [i * math.pi / 10 for i in range(11)]]
tube('arceau', arc_pts, 0.032, WALNUT, seg=10, kind='wood')
tube('anneau', arc(( 0, 0.84, -0.19), 0.07, 0, math.tau, 'xy', 20)[:-1], 0.018, WALNUT, seg=8, closed=True, kind='wood')
tube('traverse', [(-0.13, 0.58, -0.19), (0, 0.58, -0.19), (0.13, 0.58, -0.19)], 0.02, WALNUT, seg=8, kind='wood')
for x in (-0.13, 0.13):
    ell('chapeau', (0.04, 0.035, 0.04), (x, 1.0, -0.19), WALNUT, seg=10, kind='wood')
print('chaise', save('chair', bake=128))

"""Le fauteuil d'osier à haut dossier en coquille (face à +z, sol à y = 0) : une coque de jonc cerclée de brins (anneaux horizontaux
et côtes verticales), quatre pieds évasés, deux accoudoirs à volute, une assise tressée, un coussin crème, un coussin rouille dans
le dos et un plaid vert rayé plié sur l'accoudoir. Les pièces à tresse prennent la matière « knit », les tissus « fabric »."""
import os
from _lib import *
reset()

def shell_r(y):
    """Demi-largeur de la coque à la hauteur y : bombée vers 0,75, rentrée vers le haut en dôme."""
    u = (y - 0.76) / 0.5
    return max(0.1, 0.4 * math.sqrt(max(0.0, 1 - u * u)))

ys = [0.46 + i * 0.043 for i in range(18)]
# les anneaux : des demi-ellipses qui enveloppent le dos et reviennent un peu vers l'avant
for i, y in enumerate(ys):
    r = shell_r(y)
    tube('anneau', arc_pts((0, y, -0.02), r, r * 0.78, PI - 0.25, 2 * PI + 0.25, 12), 0.022, HONEY if i % 2 == 0 else HONEY_D, seg=8, steps=2, kind='knit')
# les côtes verticales qui tiennent les anneaux, dehors
for a in (PI + 0.35, PI + 0.9, 1.5 * PI, 2 * PI - 0.9, 2 * PI - 0.35):
    pts = []
    for k in range(9):
        y = 0.46 + k * 0.083
        r = shell_r(y) + 0.02
        pts.append((r * math.cos(a), y, -0.02 + r * 0.78 * math.sin(a)))
    tube('cote', pts, 0.013, HONEY_D, seg=6, steps=2, kind='knit')
# les deux bords avant de la coque : un jonc épais qui monte
for s in (-1, 1):
    pts = []
    for k in range(10):
        y = 0.44 + k * 0.08
        r = shell_r(y)
        a = PI - 0.25 if s < 0 else 2 * PI + 0.25
        pts.append((r * math.cos(a), y, -0.02 + r * 0.78 * math.sin(a)))
    tube('bord', pts, 0.03, HONEY_D, seg=8, steps=3, kind='knit', r_end=0.022)
# le fond de la coque, plein derrière l'assise (pour ne pas voir le sol à travers)
ell('fond', (0.36, 0.03, 0.3), (0, 0.45, -0.04), HONEY_D, seg=16, kind='knit')
# l'assise : un cadre épais, des brins dessus
rbox('assise', (0.62, 0.05, 0.58), (0, 0.405, 0), HONEY_D, r=0.022, seg=3, kind='knit')
for i in range(7):
    rbox('brin', (0.58, 0.022, 0.058), (0, 0.44, -0.24 + i * 0.08), HONEY if i % 2 == 0 else HONEY_D, r=0.01, seg=2, kind='knit')
rbox('ceinture', (0.6, 0.05, 0.54), (0, 0.345, 0), HONEY_D, r=0.02, seg=3, kind='knit')
# les pieds, évasés vers l'extérieur ; un cerclage de jonc à mi-hauteur
for sx, sz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    link('pied', (sx * 0.26, 0.4, sz * 0.23), (sx * 0.31, 0.012, sz * 0.28), 0.038, HONEY_D, r1=0.024, seg=10, kind='knit')
    ell('sabot', (0.03, 0.012, 0.03), (sx * 0.31, 0.012, sz * 0.28), HONEY, seg=8)
# les accoudoirs : de la coque à la volute, puis au montant avant
for s in (-1, 1):
    tube('accoudoir', [(s * 0.34, 0.64, -0.14), (s * 0.325, 0.68, 0.0), (s * 0.31, 0.69, 0.12)], 0.034, HONEY_D, seg=8, steps=4, kind='knit')
    tube('montant', [(s * 0.31, 0.69, 0.12), (s * 0.3, 0.62, 0.23), (s * 0.28, 0.4, 0.26)], 0.03, HONEY_D, seg=8, steps=4, kind='knit', r_end=0.026)
    ell('volute', (0.048, 0.042, 0.048), (s * 0.31, 0.7, 0.13), HONEY, seg=12, kind='knit')
    torus('bague', 0.03, 0.01, (s * 0.31, 0.7, 0.13), HONEY_D, rot=(PI / 2, 0, 0), seg=14, minor=6, kind='knit')
# le coussin d'assise : crème, un peu bombé, un liseré, un bouton
rbox('coussin', (0.52, 0.09, 0.48), (0, 0.5, 0.02), CREAM, r=0.04, seg=4, kind='fabric')
ell('bombe', (0.23, 0.045, 0.21), (0, 0.54, 0.02), 0xefe6d0, seg=16, kind='fabric')
ell('bouton', (0.02, 0.012, 0.02), (0, 0.585, 0.02), 0xc8b88e, seg=8)
# le coussin de dos, rouille, penché
rbox('dos', (0.34, 0.32, 0.08), (0, 0.8, -0.12), RUST, r=0.05, seg=4, rot=(-0.22, 0, 0), kind='fabric')
ell('dos_b', (0.15, 0.14, 0.03), (0, 0.8, -0.085), 0xd0634a, rot=(-0.22, 0, 0), seg=16, kind='fabric')
# le plaid vert rayé plié sur l'accoudoir gauche… droit (+x), qui retombe côté jardin
for i in range(5):
    rbox('plaid', (0.026, 0.026, 0.46), (0.3 + (i - 2) * 0.026, 0.745, 0.0), PLAID if i % 2 == 0 else CREAM, r=0.01, seg=2, rot=(0, 0, 0.1), kind='fabric')
rbox('plaid_p', (0.026, 0.2, 0.32), (0.372, 0.64, 0.02), PLAID, r=0.012, seg=3, rot=(0, 0, -0.06), kind='fabric')
rbox('plaid_b', (0.03, 0.2, 0.05), (0.374, 0.64, -0.12), CREAM, r=0.012, seg=3, rot=(0, 0, -0.06), kind='fabric')
rbox('plaid_b', (0.03, 0.2, 0.05), (0.374, 0.64, 0.1), CREAM, r=0.012, seg=3, rot=(0, 0, -0.06), kind='fabric')
print('chair', export(os.path.join(OUT, 'chair.glb'), bake=BAKE, bake_ao=0.4, normal=0.8, pattern=0.5), 'faces')

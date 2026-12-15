"""Le fauteuil canneberge de la cabane, capitonné. Repère du TSX : le pied au sol, l'assise regarde vers -z (côté cheminée), le dossier est en +z
(c'est lui que la caméra voit). Les pieds (toupies de toffee), le coussin tricoté et le plaid restent dans Armchair.tsx."""
from _lib import *

reset()
PIPE = 0x7d2238
# la caisse, avec son passepoil de bas
rbox('caisse', (1.0, 0.3, 0.94), (0, 0.34, 0), CRAN, r=0.11, seg=6, kind='fabric')
# l'assise : un coussin gonflé, son passepoil avant
rbox('coussin', (0.76, 0.2, 0.72), (0, 0.57, -0.07), CRAN_L, r=0.09, seg=6, kind='fabric')
cyl('pp_cous', 0.02, 0.6, (0, 0.627, -0.405), CRAN_D, rot=(0, 0, PI2), seg=10)
# le dossier : un fond, un gros rouleau en haut, le capitonnage de face (côté pièce) et des gros boudins verticaux au dos
rbox('dossier', (1.04, 0.8, 0.26), (0, 0.76, 0.35), CRAN, r=0.11, rot=(-0.08, 0, 0), seg=6, kind='fabric')
ell('sommet', (0.54, 0.09, 0.15), (0, 1.07, 0.35), CRAN_L, seg=24, kind='fabric')
for x in (-0.32, 0, 0.32):
    ell('boudin', (0.15, 0.3, 0.045), (x, 0.74, 0.455), CRAN_L if x else CRAN, seg=18, kind='fabric')
for (x, y) in ((0, 0.95), (-0.44, 0.95), (0.44, 0.95), (-0.22, 0.78), (0.22, 0.78), (0, 0.61), (-0.44, 0.61), (0.44, 0.61), (-0.22, 1.06), (0.22, 1.06)):
    ell('capiton', (0.12, 0.09, 0.055), (x, y, 0.2), CRAN_L, seg=16, kind='fabric')
for (x, y) in ((-0.22, 0.95), (0.22, 0.95), (0, 0.78), (-0.22, 0.61), (0.22, 0.61), (0, 1.06), (-0.44, 0.78), (0.44, 0.78)):
    ell('bouton', (0.028, 0.028, 0.02), (x, y, 0.205), CRAN_D, seg=10)
# les accoudoirs : un bloc, un rouleau, la volute de face
for s in (-1, 1):
    rbox('accoudoir', (0.2, 0.46, 0.94), (s * 0.5, 0.54, -0.02), CRAN, r=0.08, seg=6, kind='fabric')
    cyl('rouleau', 0.13, 0.92, (s * 0.5, 0.79, -0.01), CRAN_L, rot=(PI2, 0, 0), seg=20, kind='fabric')
    ell('bout_r', (0.13, 0.13, 0.05), (s * 0.5, 0.79, -0.475), CRAN_L, seg=18, kind='fabric')
    torus('volute', 0.09, 0.025, (s * 0.5, 0.79, -0.515), CRAN_D, rot=(PI2, 0, 0), seg=24, minor=8)
    ell('boss', (0.035, 0.035, 0.03), (s * 0.5, 0.79, -0.535), CRAN_D, seg=10)
    ell('epaule', (0.13, 0.12, 0.12), (s * 0.5, 0.79, 0.45), CRAN_L, seg=16, kind='fabric')
save('armchair', bake=256, normal=0.5, pattern=0.35)

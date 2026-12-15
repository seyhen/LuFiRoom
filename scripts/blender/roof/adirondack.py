"""Les deux fauteuils Adirondack du coin du feu (sarcelle et moutarde) : dossier en éventail de lattes aux bouts arrondis, assise à lattes
inclinée, larges accoudoirs sur montants, pieds avant et arrière, traverses, un coussin crème, une trace d'usage (le bois mis à nu sur
l'accoudoir). Repère : pied au sol, l'assise regarde +z, le dossier est à -z."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
CREAM, CREAM_D = 0xefe4cf, 0xdccfb2


def build(name, col, dark, wear):
    reset()
    th = -0.45  # le dossier se couche vers l'arrière
    ct, st = math.cos(th), math.sin(th)

    def hinge(x, ly, lz=0.0):
        return (x, 0.3 + ly * ct - lz * st, -0.3 + ly * st + lz * ct)
    for x in (-0.28, 0.28):
        rbox('pied_av', (0.07, 0.5, 0.08), (x, 0.25, 0.28), col, r=0.025, seg=3, kind='wood')
        rbox('pied_ar', (0.07, 0.3, 0.08), (x, 0.15, -0.36), dark, r=0.025, seg=3, kind='wood')
        rbox('montant', (0.06, 0.24, 0.06), (x * 1.15, 0.38, 0.2), col, r=0.022, seg=3, kind='wood')
        rbox('flanc', (0.06, 0.07, 0.86), (x, 0.24, -0.04), dark, r=0.025, seg=3, rot=(-0.12, 0, 0), kind='wood')
        # l'accoudoir large, un peu plus clair à l'endroit où la main se pose
        rbox('accoudoir', (0.17, 0.05, 0.74), (x * 1.18, 0.51, -0.0), col, r=0.022, seg=3, kind='wood')
        rbox('usure', (0.13, 0.008, 0.24), (x * 1.18, 0.536, 0.08), wear, r=0.003, seg=2, kind='wood')
    rbox('traverse_av', (0.6, 0.05, 0.05), (0, 0.3, 0.28), dark, r=0.02, seg=3, kind='wood')
    rbox('traverse_ar', (0.6, 0.06, 0.05), (0, 0.22, -0.34), dark, r=0.02, seg=3, kind='wood')
    # l'assise : cinq lattes inclinées
    for i in range(5):
        z = -0.28 + i * 0.13
        rbox('latte', (0.58, 0.035, 0.115), (0, 0.32 + z * 0.12, z), (col if i % 2 == 0 else dark), r=0.016, seg=3, rot=(-0.12, 0, 0), kind='wood')
    # le dossier : sept lattes en éventail, d'autant plus hautes qu'elles sont au centre
    for k, x in enumerate((-0.24, -0.16, -0.08, 0.0, 0.08, 0.16, 0.24)):
        h = 0.78 + (0.1 - abs(x) * 0.5) * 0.8
        px, py, pz = hinge(x * 1.04, h / 2 + 0.02, 0.0)
        rbox('lat_dos', (0.072, h, 0.034), (px, py, pz), col if k % 2 == 0 else dark, r=0.017, seg=3, rot=(th, 0, -x * 0.3), kind='wood')
    for y, w in ((0.22, 0.66), (0.5, 0.64)):
        px, py, pz = hinge(0, y, -0.03)
        rbox('trav_dos', (w, 0.045, 0.034), (px, py, pz), dark, r=0.016, seg=3, rot=(th, 0, 0), kind='wood')
    # le coussin d'assise et un petit coussin de dossier
    rbox('coussin', (0.46, 0.08, 0.42), (0, 0.375, 0.0), CREAM, r=0.035, seg=5, rot=(-0.12, 0, 0), kind='fabric')
    rbox('liseré', (0.47, 0.02, 0.43), (0, 0.352, 0.0), CREAM_D, r=0.01, seg=3, rot=(-0.12, 0, 0), kind='fabric')
    n = export(os.path.join(OUT, name), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.35)
    print(name, n, 'faces')


build('adirondack_teal.glb', 0x2f6b6b, 0x265a5a, 0x3f7c78)
build('adirondack_mustard.glb', 0xd9a441, 0xc48f30, 0xe3b556)

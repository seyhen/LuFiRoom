"""Le panier à linge en osier, avec ses cerclages de bois, ses deux poignées de corde et son couvercle de bois bombé ; le couvercle est un peu de travers.
Le coin de serviette qui dépasse est dans le modèle. Pied au centre."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WICK, WOOD, WOOD_D, CLOTH = 0xd6b27a, 0xc29866, 0x8f6644, 0xe9a9b4
reset()
lathe_p('fut', [(0.001, 0), (0.205, 0), (0.232, 0.012), (0.245, 0.15), (0.262, 0.35), (0.275, 0.55), (0.278, 0.612), (0.26, 0.612), (0.001, 0.58)], (0, 0, 0), WICK, seg=36, kind='knit')
cyl('fond', 0.235, 0.014, (0, 0.007, 0), WOOD_D, seg=28, bevel=0.004, kind='wood')
for y, r in ((0.2, 0.243), (0.4, 0.266), (0.6, 0.277)):
    lathe_p('cercle', [(r - 0.004, y - 0.022), (r + 0.012, y - 0.016), (r + 0.016, y), (r + 0.012, y + 0.016), (r - 0.004, y + 0.022)], (0, 0, 0), WOOD_D, seg=36, kind='wood')
for sg in (-1, 1):
    torus('anse', 0.04, 0.0095, (0, 0.5, sg * 0.282), CLOTH, rot=(math.pi / 2, 0, 0), seg=16, minor=6)
# le couvercle : un plateau bombé, de travers, avec son bouton
tilt = (-0.06, 0, 0.1)
lid = lathe_p('couvercle', [(0.001, 0.0), (0.285, 0.0), (0.298, 0.012), (0.296, 0.03), (0.24, 0.05), (0.14, 0.066), (0.001, 0.072)], (-0.02, 0.612, -0.01), WOOD, seg=36, kind='wood', rot=tilt)
ell('bouton', (0.04, 0.03, 0.04), (-0.02 - 0.0, 0.612 + 0.082, -0.01), WOOD_D, seg=12)
# un coin de serviette pêche qui dépasse, retombant sur le bord
link('pli', (0.17, 0.605, 0.02), (0.272, 0.615, 0.03), 0.034, 0xf2b99a, seg=12)
link('pli2', (0.272, 0.615, 0.03), (0.302, 0.5, 0.035), 0.03, 0xf2b99a, seg=12)
ell('pli_b', (0.028, 0.065, 0.1), (0.305, 0.47, 0.035), 0xfdf1e2, seg=14)
n = export(os.path.join(OUT, 'hamper.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.4)
print('hamper', n, 'faces')

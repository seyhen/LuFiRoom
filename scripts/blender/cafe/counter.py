"""Le comptoir du café, passe 4b : noyer chaud, socle en retrait, panneaux bombés dans des cadres biseautés foncés, marbre crème veiné à bord en bec de corbin sur une doucine moulurée,
barre repose-pieds de laiton sur supports, pied à gâteaux, clochette, couvercle de la boîte de shortbread. Un seul modèle. Origine : le centre du comptoir au sol, (-1.3, 0, -2.6)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _bar import *

WAL, WAL_D, WAL_L = 0x86502f, 0x56301d, 0xa46438
OAK, MARBLE, BRASS, CREAM, PINK = 0xb98a5c, 0xf0e6d2, 0xe8b040, 0xfff7ef, 0xf08aa8
reset()
rbox('socle', (2.2, 0.14, 0.7), (0, 0.07, 0), WAL_D, r=0.05, seg=6, kind='wood')
rbox('corps', (2.3, 0.84, 0.78), (0, 0.56, 0), WAL, r=0.12, seg=8, kind='wood')
for i in range(4):
    x = -0.6 + i * 0.4
    rbox('cadre', (0.37, 0.58, 0.06), (x, 0.55, 0.4), WAL_D, r=0.04, seg=5, kind='wood')
    rbox('panneau', (0.29, 0.46, 0.11), (x, 0.55, 0.405), OAK, r=0.07, seg=6)
for s in (-1, 1):
    rbox('coin', (0.09, 0.84, 0.09), (s * 1.14, 0.56, 0.385), BRASS, r=0.04, seg=5, kind='metal')
rbox('doucine', (2.34, 0.07, 0.84), (0, 0.945, 0.0), WAL_L, r=0.03, seg=5, kind='wood')
rbox('gorge', (2.4, 0.05, 0.9), (0, 0.985, 0.025), WAL_D, r=0.02, seg=4, kind='wood')
rbox('marbre', (2.44, 0.1, 0.94), (0, 1.03, 0.05), MARBLE, r=0.05, seg=8, kind='marble')
lathe('pied', [(0.0001, 0), (0.13, 0), (0.14, 0.012), (0.12, 0.026), (0.065, 0.036), (0.048, 0.05), (0.052, 0.058), (0.18, 0.06), (0.205, 0.066), (0.205, 0.07), (0.0001, 0.07)],
      (0.2, 1.08, 0.25), CREAM, seg=36)
torus('liseré_pied', 0.201, 0.009, (0.2, 1.0705, 0.25), PINK, seg=40, minor=6)
# la barre repose-pieds sur trois supports à platines
cyl('barre', 0.038, 2.2, (0, 0.19, 0.52), BRASS, rot=(0, 0, math.pi / 2), seg=24, bevel=0.012, kind='metal')
for s in (-1, 1):
    ell('embout', (0.06, 0.06, 0.06), (s * 1.1, 0.19, 0.52), BRASS, seg=16, kind='metal')
for x in (-1.0, 0.0, 1.0):
    cyl('support', 0.026, 0.14, (x, 0.19, 0.46), BRASS, rot=(math.pi / 2, 0, 0), seg=12, bevel=0.005, kind='metal')
    cyl('platine', 0.06, 0.03, (x, 0.19, 0.4), BRASS, rot=(math.pi / 2, 0, 0), seg=18, bevel=0.012, kind='metal')
# la clochette (-0.68, ., -2.15) -> local (0.62, ., 0.45) et le couvercle de la boîte (-2.4, ., -2.3) -> local (-1.1, ., 0.3)
cyl('socle_cloche', 0.08, 0.02, (0.62, 1.09, 0.45), BRASS, seg=24, bevel=0.008, kind='metal')
lathe('cloche', [(0.0001, 0), (0.068, 0), (0.068, 0.008), (0.062, 0.025), (0.048, 0.045), (0.024, 0.059), (0.0001, 0.064)], (0.62, 1.1, 0.45), BRASS, seg=24, kind='metal')
ell('poussoir', (0.022, 0.02, 0.022), (0.62, 1.168, 0.45), 0xe0586e, seg=10)
cyl('couvercle', 0.098, 0.03, (-1.1, 1.226, 0.3), BRASS, seg=28, bevel=0.01, kind='metal')
ell('bouton', (0.028, 0.022, 0.028), (-1.1, 1.25, 0.3), BRASS, seg=12, kind='metal')
cyl('bague', 0.095, 0.02, (-1.1, 1.09, 0.3), BRASS, seg=28, bevel=0.005, kind='metal')
n = export(os.path.join(OUT, 'counter.glb'), bake=bk(512), pattern=0.3)
print('counter', n, 'faces')

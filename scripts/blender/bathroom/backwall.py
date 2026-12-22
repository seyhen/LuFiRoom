"""Le mur du fond, à gauche de la baignoire (dans le repère du monde) : le sèche-serviettes à barreaux de chrome et ses trois serviettes
jetées (crème à ourlet rose, sauge, pêche : le pli sur le barreau, un pan devant, un pan derrière, deux plis creusés, l'ourlet tissé),
et la robe de chambre en éponge crème pendue à sa patère de laiton (épaules, manches et revers de manche, col châle croisé, ceinture rose
nouée aux pans qui pendent, deux poches, une boucle de suspension)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
CHROME, CHROME_D, BRASS = 0xeaf0f3, 0xc9d3d8, 0xd9b25a
CREAM, ROSE, SAGE, SAGE_L, PEACH, PEACH_L, TRIM = 0xf4ead8, 0xeeb0bd, 0xa9c9ac, 0xeef4e6, 0xf2b99a, 0xfdf1e2, 0xfbf4ea
reset()
# le sèche-serviettes
LX, LZ = -1.85, -2.86
for x in (-0.23, 0.23):
    cyl('montant', 0.018, 1.78, (LX + x, 1.16, LZ), CHROME, seg=14, kind='metal')
    ball('bouchon', 0.022, (LX + x, 2.06, LZ), CHROME, seg=12)
    ball('bouchon', 0.022, (LX + x, 0.26, LZ), CHROME, seg=12)
    for y in (0.3, 2.0):
        cyl('patte', 0.024, 0.11, (LX + x, y, LZ - 0.06), CHROME_D, rot=(math.pi / 2, 0, 0), seg=12, bevel=0.004, kind='metal')
        cyl('rosace', 0.04, 0.012, (LX + x, y, -2.995), CHROME, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.003)
for y in (0.52, 0.84, 1.16, 1.48, 1.8):
    link('barreau', (LX - 0.23, y, LZ), (LX + 0.23, y, LZ), 0.014, CHROME, seg=10)


def towel(x, y, w, drop, color, hem, bar=0.014):
    t = bar + 0.018
    cyl('pli', t, w - 0.02, (x, y + 0.004, LZ), color, rot=(0, 0, math.pi / 2), seg=16, kind='fabric')
    rbox('pan', (w, drop, 0.03), (x, y - drop / 2, LZ + t), color, r=0.014, seg=4, kind='fabric')
    back = drop * 0.75
    rbox('pan_d', (w, back, 0.028), (x, y - back / 2, LZ - t), color, r=0.013, seg=4, kind='fabric')
    rbox('ourlet', (w + 0.004, 0.055, 0.034), (x, y - drop + 0.07, LZ + t), hem, r=0.013, seg=3, kind='fabric')
    rbox('filet', (w + 0.004, 0.012, 0.034), (x, y - drop + 0.125, LZ + t), hem, r=0.005, seg=2, kind='fabric')
    for dx in (-w * 0.22, w * 0.18):
        ell('bouffant', (0.024, drop * 0.36, 0.014), (x + dx, y - drop * 0.52, LZ + t + 0.014), color, seg=14, kind='fabric')


towel(LX, 1.8, 0.4, 0.66, CREAM, ROSE)
towel(LX - 0.02, 1.16, 0.4, 0.5, SAGE, SAGE_L)
towel(LX, 0.84, 0.34, 0.3, PEACH, PEACH_L)

# la robe de chambre (la patère au mur à RX, RY)
RX, RY, WZ = -2.55, 2.15, -2.99
cyl('platine', 0.04, 0.02, (RX, RY, WZ + 0.01), BRASS, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.005, kind='metal')
link('fut', (RX, RY, WZ + 0.015), (RX, RY + 0.02, WZ + 0.15), 0.012, BRASS, seg=8)
ball('bouton', 0.022, (RX, RY + 0.022, WZ + 0.155), BRASS, seg=12)
torus('boucle', 0.025, 0.006, (RX, RY - 0.01, WZ + 0.13), ROSE, rot=(0, math.pi / 2, 0), seg=14, minor=5)
ZC, SQ = WZ + 0.11, 0.34
prof = [(0.001, -0.02), (0.1, -0.03), (0.19, -0.08), (0.215, -0.14), (0.225, -0.32), (0.215, -0.5), (0.24, -0.68), (0.27, -0.95), (0.285, -1.06), (0.26, -1.09), (0.001, -1.09)]
body = lathe_p('robe', prof, (RX, RY, ZC), CREAM, seg=36, kind='fabric')
body.scale = (1, SQ, 1)
def front(r):
    return ZC + r * SQ
# les manches qui pendent, leurs revers roses
for s in (-1, 1):
    link('manche', (RX + s * 0.17, RY - 0.1, ZC), (RX + s * 0.27, RY - 0.6, ZC + 0.01), 0.07, CREAM, r1=0.085, seg=16, kind='fabric')
    link('revers', (RX + s * 0.262, RY - 0.56, ZC + 0.01), (RX + s * 0.272, RY - 0.63, ZC + 0.012), 0.09, ROSE, seg=16, kind='fabric')
    ell('epaule', (0.09, 0.06, 0.075), (RX + s * 0.17, RY - 0.1, ZC), CREAM, seg=14, kind='fabric')
# le col châle : deux bourrelets qui partent de la nuque et se croisent sur la poitrine
for s in (-1, 1):
    sweep('col', [(RX + s * 0.09, RY - 0.03, ZC + 0.01), (RX + s * 0.1, RY - 0.1, front(0.2) + 0.005), (RX + s * 0.05, RY - 0.3, front(0.225) + 0.012), (RX - s * 0.04, RY - 0.48, front(0.215) + 0.01)], 0.03, TRIM, seg=10, sub=6, kind='fabric')
# la ceinture rose : un bandeau, le nœud, deux pans qui pendent
belt = lathe_p('ceinture', [(0.222, RY * 0 - 0.025), (0.232, -0.02), (0.232, 0.02), (0.222, 0.025)], (RX, RY - 0.5, ZC), ROSE, seg=36, kind='fabric')
belt.scale = (1, SQ * 1.04, 1)
ell('noeud', (0.045, 0.035, 0.03), (RX + 0.04, RY - 0.5, front(0.232) + 0.02), ROSE, seg=14, kind='fabric')
link('pan_c', (RX + 0.035, RY - 0.51, front(0.232) + 0.025), (RX + 0.01, RY - 0.76, front(0.25) + 0.02), 0.018, ROSE, seg=10, kind='fabric')
link('pan_c', (RX + 0.05, RY - 0.51, front(0.232) + 0.025), (RX + 0.09, RY - 0.72, front(0.25) + 0.02), 0.018, ROSE, seg=10, kind='fabric')
# les deux poches, leur liseré
for s in (-1, 1):
    rbox('poche', (0.1, 0.1, 0.024), (RX + s * 0.13, RY - 0.72, front(0.245) - 0.004), TRIM, r=0.012, seg=3, kind='fabric')
    rbox('liseré', (0.1, 0.014, 0.028), (RX + s * 0.13, RY - 0.675, front(0.245) - 0.002), ROSE, r=0.006, seg=2, kind='fabric')
n = export(os.path.join(OUT, 'backwall.glb'), bake=BAKE, bake_ao=0.3, normal=0.35, pattern=0.3)
print('backwall', n, 'faces')

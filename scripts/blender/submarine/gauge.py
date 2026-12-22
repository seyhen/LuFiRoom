"""Le manomètre de pression (repère de Gauge.tsx : le centre du cadran à l'origine, la face vers +z, contre le mur du fond) : une
platine de fonte à oreilles boulonnées, le boîtier de laiton à lunette moletée, quatre vis, le raccord coudé et le tuyau de cuivre qui
monte au plafond avec son robinet d'isolement. Le cadran peint, l'aiguille et la vitre restent dans le TSX."""
from _lib import *

reset()
cyl('platine', 0.5, 0.06, (0, 0, 0), HULL_D, rot=(PI2, 0, 0), seg=40, bevel=0.02, kind='metal')
for a in (0.7, 2.3, 3.9, 5.5):
    ell('oreille', (0.07, 0.07, 0.03), (math.cos(a) * 0.5, math.sin(a) * 0.5, 0.0), HULL_D, seg=14, kind='metal')
    ell('oreille_vis', (0.024, 0.024, 0.014), (math.cos(a) * 0.52, math.sin(a) * 0.52, 0.03), BRASS_D, seg=10, kind='metal')
cyl('boitier', 0.44, 0.05, (0, 0, 0.04), BRASS_D, rot=(PI2, 0, 0), seg=40, kind='metal')
torus('lunette', 0.41, 0.06, (0, 0, 0.045), BRASS, rot=(PI2, 0, 0), seg=48, minor=14, kind='metal')
for k in range(24):
    a = k / 24 * PI * 2
    ell('molette', (0.012, 0.012, 0.03), (math.cos(a) * 0.47, math.sin(a) * 0.47, 0.045), BRASS_D, seg=6, kind='metal')
for a in (0.0, PI2, PI, -PI2):
    ell('vis', (0.022, 0.022, 0.012), (math.cos(a + 0.4) * 0.41, math.sin(a + 0.4) * 0.41, 0.1), BRASS_D, seg=8, kind='metal')
# le raccord, le robinet et le tuyau qui monte au plafond
cyl('raccord', 0.06, 0.12, (0, 0.5, -0.0), BRASS, seg=16, kind='metal')
cyl('tuyau', 0.04, 0.7, (0, 0.9, -0.02), COPPER, seg=14, kind='metal')
cyl('robinet', 0.06, 0.1, (0, 0.78, -0.02), BRASS, seg=16, bevel=0.015, kind='metal')
cyl('robinet_tige', 0.012, 0.09, (0, 0.78, 0.07), BRASS_D, rot=(PI2, 0, 0), seg=8, kind='metal')
rbox('robinet_poignee', (0.16, 0.03, 0.024), (0, 0.78, 0.12), RED, r=0.012, seg=3)
for y in (1.0, 1.2):
    cyl('collier', 0.054, 0.04, (0, y, -0.02), BRASS_D, seg=14, kind='metal')
finish('gauge', 128)

"""Le tabouret de l'orgue (repère de Organ.tsx : posé au sol devant le clavier, l'origine au pied) : une assise de cuir lie-de-vin
bombée et capitonnée, son jonc et sa ceinture de clous de laiton, un plateau tourné, trois pieds de laiton évasés à sabot, un cercle
d'entretoise, et la vis de réglage de hauteur sous l'assise."""
from _lib import *

reset()
lathe('assise', [(0.0, 0.475), (0.24, 0.475), (0.252, 0.49), (0.256, 0.51), (0.25, 0.53), (0.22, 0.555), (0.15, 0.572), (0.0, 0.578)], (0, 0, 0), WINE, seg=36, kind='leather')
ell('assise_dome', (0.18, 0.02, 0.18), (0, 0.565, 0), WINE_L, seg=28, kind='leather')
ell('capiton', (0.018, 0.012, 0.018), (0, 0.585, 0), WINE_D, seg=10, kind='leather')
for k in range(6):
    a = k / 6 * PI * 2
    ell('capiton', (0.014, 0.01, 0.014), (math.cos(a) * 0.11, 0.577, math.sin(a) * 0.11), WINE_D, seg=8, kind='leather')
torus('jonc', 0.25, 0.012, (0, 0.53, 0), WINE_D, seg=36, minor=6, kind='leather')
for k in range(18):
    a = k / 18 * PI * 2
    ell('clou', (0.013, 0.013, 0.008), (math.cos(a) * 0.256, 0.5, math.sin(a) * 0.256), BRASS, rot=(0, -a, 0), seg=8, kind='metal')
cyl('plateau', 0.21, 0.03, (0, 0.46, 0), WOOD_D, seg=32, bevel=0.01, kind='wood')
cyl('vis', 0.035, 0.12, (0, 0.39, 0), BRASS_D, seg=14, kind='metal')
for k in range(5):
    torus('filet', 0.036, 0.005, (0, 0.345 + k * 0.022, 0), BRASS, seg=12, minor=4, kind='metal')
cyl('moyeu', 0.07, 0.06, (0, 0.33, 0), BRASS, seg=18, bevel=0.015, kind='metal')
for i in range(3):
    a = i / 3 * PI * 2 + 0.5
    c, s = math.cos(a), math.sin(a)
    tube('pied', [(c * 0.06, 0.33, s * 0.06), (c * 0.12, 0.24, s * 0.12), (c * 0.18, 0.12, s * 0.18), (c * 0.22, 0.03, s * 0.22)], 0.022, BRASS, seg=10, kind='metal')
    ell('sabot', (0.035, 0.025, 0.035), (c * 0.225, 0.022, s * 0.225), WOOD_D, seg=12, kind='wood')
torus('entretoise', 0.165, 0.011, (0, 0.15, 0), BRASS_D, seg=28, minor=6, kind='metal')
finish('stool', 128)

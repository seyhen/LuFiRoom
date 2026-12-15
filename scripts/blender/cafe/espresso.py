"""La machine à café à leviers, façon La Pavoni, passe 4b : base de laque bordeaux, grosse chaudière chromée verticale coiffée d'une boule de laiton, deux groupes à grands leviers
recourbés à poignée de bakélite, manomètre rond, bac chromé à grille, buse de vapeur. Un seul modèle. Origine : le pied de la machine (-1.85, 1.08, -2.62).
Les tasses, le cadran du manomètre et les voyants sont dans Counter.tsx."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _bar import *

CHROME, CHROME_D, BRASS, BURG, CREAM, BAKE = 0xd8dee6, 0xb9c2cc, 0xe8b040, 0x9a2f40, 0xfff3d6, 0x2e2220
reset()
rbox('jupe', (0.86, 0.07, 0.54), (0, 0.035, 0), CHROME_D, r=0.035, seg=6, kind='metal')
rbox('corps', (0.78, 0.38, 0.46), (0, 0.26, 0), BURG, r=0.15, seg=8)
rbox('plateau', (0.8, 0.05, 0.48), (0, 0.475, 0), CHROME, r=0.025, seg=6, kind='metal')
rbox('plaque', (0.34, 0.2, 0.04), (0, 0.3, 0.235), CREAM, r=0.03, seg=5)
# la chaudière : cylindre chromé bombé, bagues de laiton, dôme, boule
lathe('chaudière', [(0.0001, 0), (0.15, 0), (0.17, 0.03), (0.17, 0.3), (0.15, 0.36), (0.1, 0.4), (0.06, 0.42), (0.0001, 0.43)], (0, 0.5, -0.07), CHROME, seg=32, kind='metal')
torus('bague_bas', 0.172, 0.018, (0, 0.55, -0.07), BRASS, seg=32, minor=10, kind='metal')
torus('bague_haut', 0.172, 0.018, (0, 0.76, -0.07), BRASS, seg=32, minor=10, kind='metal')
cyl('col', 0.05, 0.05, (0, 0.945, -0.07), BRASS, seg=16, bevel=0.01, kind='metal')
ell('boule', (0.06, 0.06, 0.06), (0, 0.995, -0.07), BRASS, seg=18, kind='metal')
# le manomètre rond, en façade
torus('manomètre', 0.07, 0.022, (0, 0.3, 0.262), CHROME, rot=(math.pi / 2, 0, 0), seg=28, minor=10, kind='metal')
# deux groupes de laiton, porte-filtres à manche de bakélite, grands leviers recourbés
for s in (-1, 1):
    x = s * 0.22
    lathe('groupe', [(0.0001, 0), (0.06, 0), (0.075, 0.014), (0.078, 0.04), (0.078, 0.11), (0.06, 0.118), (0.0001, 0.118)], (x, 0.16, 0.2), BRASS, seg=24, kind='metal')
    cyl('panier', 0.056, 0.05, (x, 0.14, 0.2), CHROME_D, seg=20, bevel=0.01, kind='metal')
    cyl('manche', 0.026, 0.2, (x, 0.14, 0.33), BAKE, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.008)
    ell('bout', (0.065, 0.045, 0.045), (x, 0.14, 0.45), BAKE, seg=16)
    tube('levier', [(x, 0.28, 0.2), (x, 0.6, 0.2), (x, 0.72, 0.26), (x, 0.76, 0.33)], 0.03, CHROME, kind='metal')
    ell('poignée', (0.045, 0.045, 0.11), (x, 0.77, 0.42), BAKE, seg=16, rot=(-0.25, 0, 0))
# le bac égouttoir chromé et sa grille, la buse de vapeur sur son robinet
rbox('bac', (0.74, 0.06, 0.3), (0, 0.03, 0.3), CHROME, r=0.025, seg=5, kind='metal')
for i in range(6):
    rbox('barreau', (0.05, 0.02, 0.26), (-0.3 + i * 0.12, 0.07, 0.3), 0x4a3a5a, r=0.008, seg=2)
cyl('robinet', 0.045, 0.045, (0.405, 0.36, 0.14), BRASS, rot=(0, 0, math.pi / 2), seg=18, bevel=0.01, kind='metal')
ell('volant', (0.055, 0.055, 0.055), (0.47, 0.36, 0.14), BAKE, seg=14)
tube('buse', [(0.43, 0.36, 0.14), (0.43, 0.36, 0.23), (0.43, 0.09, 0.23)], 0.024, CHROME, kind='metal')
cyl('embout', 0.028, 0.04, (0.43, 0.075, 0.23), BRASS, seg=12, bevel=0.005, r_top=0.022, kind='metal')
n = export(os.path.join(OUT, 'espresso.glb'), bake=bk(256), pattern=0.3)
print('espresso', n, 'faces')

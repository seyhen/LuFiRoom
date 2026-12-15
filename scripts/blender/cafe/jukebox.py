"""Le jukebox gummy façon Wurlitzer 1015, passe 4b : coffre en arche sur pieds, bandes colorées et chaîne de bulles qui suivent la courbe, anneau chromé autour de la vitre,
panneau de sélection, grande grille de haut-parleur à losanges, couronne. Un seul modèle. Origine : le pied du jukebox (vitre bombée et disque dans Jukebox.tsx)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _bar import *

WAL, WAL_D, CHROME, BRASS = 0x86502f, 0x56301d, 0xd8dee6, 0xe8b040
reset()
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('pied', (0.045, 0.04, 0.045), (sx * 0.24, 0.025, sz * 0.12), WAL_D, seg=12)
rbox('plinthe', (0.6, 0.07, 0.36), (0, 0.075, 0), WAL_D, r=0.03, seg=5, kind='wood')
extrude('arche', arch_pts(0.54, 0.05, 0.47), 0.3, (0, 0, 0), WAL, r=0.07, seg=6, kind='wood')
extrude('arche_dos', arch_pts(0.6, 0.05, 0.47), 0.2, (0, 0, -0.03), WAL_D, r=0.05, seg=4, kind='wood')
# les bandes qui suivent la courbe : anneau chromé, chaîne de bulles, bande corail ; plus bas, les jambes
band('anneau', 0, 0.3, 0.47, 0.222, 0.2, 0.04, (0, 0, 0.165), CHROME, r=0.012, seg=3, kind='metal')
band('bande_corail', 0, 0.3, 0.47, 0.27, 0.252, 0.04, (0, 0, 0.165), 0xe0586e, r=0.01, seg=3)
cols = (0xf6d071, 0x8fd8c6, 0xf08aa8)
n_a = 15
for i in range(n_a):
    a = math.pi * i / (n_a - 1)
    ell('bulle', (0.02, 0.02, 0.02), (0.236 * math.cos(a), 0.47 + 0.236 * math.sin(a), 0.175), cols[i % 3], seg=12)
for s in (-1, 1):
    for i in range(1, 5):
        ell('bulle_côté', (0.02, 0.02, 0.02), (s * 0.236, 0.47 - i * 0.04, 0.175), cols[(i + 1) % 3], seg=12)
cyl('socle_couronne', 0.055, 0.035, (0, 0.74, 0), BRASS, seg=16, bevel=0.012, kind='metal')
ell('couronne', (0.05, 0.05, 0.05), (0, 0.8, 0), BRASS, seg=14, kind='metal')
# le panneau de sélection : platine crème, quatre gros boutons, fente à pièces
rbox('platine', (0.44, 0.07, 0.035), (0, 0.235, 0.155), 0xfff3d6, r=0.015, seg=4)
for x, c in ((-0.15, 0xe0586e), (-0.075, 0xf6d071), (0.0, 0x8fd8c6), (0.075, 0xf08aa8)):
    ell('touche', (0.028, 0.028, 0.02), (x, 0.235, 0.18), c, seg=14)
rbox('fente', (0.06, 0.045, 0.02), (0.165, 0.235, 0.175), BRASS, r=0.01, kind='metal')
# la grille de haut-parleur : toile bordeaux, cadre chromé, losanges en relief
rbox('toile', (0.44, 0.15, 0.03), (0, 0.12, 0.152), 0x8e2f3a, r=0.012, seg=3, kind='fabric')
rbox('cadre_grille', (0.48, 0.19, 0.025), (0, 0.12, 0.145), CHROME, r=0.012, seg=3, kind='metal')
for y, xs in ((0.085, (-0.12, 0.0, 0.12)), (0.155, (-0.18, -0.06, 0.06, 0.18))):
    for x in xs:
        rbox('losange', (0.05, 0.05, 0.03), (x, y, 0.18), CHROME, r=0.018, seg=3, rot=(0, 0, math.pi / 4), kind='metal')
n = export(os.path.join(OUT, 'jukebox.glb'), bake=bk(256), pattern=0.3)
print('jukebox', n, 'faces')

"""Le coin des outils (origine : le pied de la pile de pots ; tout le coin est en un modèle) : une pile de quatre pots emboîtés, un seau
de zinc ouvert (cuve tournée, bord roulé, deux cerclages, anse de fil et ses oreilles) avec une truelle dedans, un râteau de jardinier
adossé, une fourche à bêcher, un petit arrosoir de zinc, un tas de terreau renversé."""
import os
from _lib import *
reset()
# la pile de pots
for k in range(4):
    pot(0, 0.003 + k * 0.06, 0, 0.12, 0.14, TERRA if k % 2 == 0 else TERRA_D, soil=False, seg=20)
# le seau de zinc : profil extérieur, bord roulé, paroi intérieure, fond
bx, bz = 0.32, 0.06
lathe('seau', [(0.001, 0), (0.095, 0), (0.1, 0.012), (0.115, 0.13), (0.128, 0.27), (0.136, 0.278), (0.14, 0.286), (0.134, 0.296), (0.124, 0.292), (0.12, 0.26), (0.108, 0.1), (0.001, 0.024)], (bx, 0, bz), ZINC, seg=28, kind='metal')
for y in (0.07, 0.2):
    torus('cerclage', 0.1 + y * 0.13 + 0.004, 0.006, (bx, y, bz), STEEL, seg=28, minor=6, kind='metal')
# l'anse : un arc de fil, rabattu, avec ses oreilles
for sd in (-1, 1):
    ell('oreille', (0.014, 0.014, 0.014), (bx + math.cos(0.5) * 0.13 * sd, 0.27, bz - math.sin(0.5) * 0.13 * sd), IRON_D, seg=8)
pts = [(bx + math.cos(0.5) * 0.13 * math.cos(a) * 1.0 + math.sin(0.5) * 0 , 0.27 + 0.07 * math.sin(a) + 0.03 * math.sin(a), bz - math.sin(0.5) * 0.13 * math.cos(a)) for a in [PI * i / 10 for i in range(11)]]
tube('anse', pts, 0.005, IRON_D, seg=6, kind='metal', steps=2)
# une truelle plantée dans le seau (manche de bois qui dépasse)
link('truelle_m', (bx - 0.03, 0.12, bz + 0.0), (bx - 0.1, 0.4, bz - 0.04), 0.012, WOOD_D, seg=8)
rbox('truelle_l', (0.05, 0.1, 0.012), (bx - 0.02, 0.14, bz + 0.01), STEEL, r=0.005, seg=2, rot=(0.1, 0, 0.2), kind='metal')
# le râteau : manche de bois adossé, tête de fer, dents recourbées
link('rateau_m', (0.4, 0.02, -0.02), (0.55, 1.2, -0.1), 0.011, WOOD_D, seg=8, kind='wood')
rbox('rateau_t', (0.24, 0.025, 0.035), (0.4, 0.025, -0.02), STEEL, r=0.008, seg=3, kind='metal')
for i in range(6):
    rbox('dent', (0.012, 0.05, 0.012), (0.295 + i * 0.042, 0.0, -0.02), STEEL, r=0.004, seg=2, kind='metal')
# la fourche à bêcher à côté : manche, poignée en T, quatre dents plates
link('fourche_m', (0.52, 0.28, -0.12), (0.64, 1.18, -0.16), 0.012, WOOD_D, seg=8, kind='wood')
rbox('fourche_p', (0.2, 0.03, 0.03), (0.64, 1.2, -0.16), WOOD_D, r=0.012, seg=3, kind='wood')
rbox('fourche_t', (0.17, 0.03, 0.02), (0.52, 0.27, -0.12), STEEL, r=0.008, seg=3, kind='metal')
for i in range(4):
    rbox('dent', (0.018, 0.26, 0.012), (0.452 + i * 0.047, 0.14, -0.12), STEEL, r=0.006, seg=2, kind='metal')
# un petit arrosoir de zinc au pied du seau
ax, az = 0.12, 0.38
lathe('arrosoir', [(0.001, 0), (0.07, 0), (0.08, 0.012), (0.084, 0.07), (0.08, 0.15), (0.088, 0.165), (0.08, 0.172), (0.068, 0.17), (0.066, 0.14)], (ax, 0, az), ZINC, seg=22, kind='metal')
tube('bec', [(ax + 0.06, 0.04, az), (ax + 0.14, 0.08, az + 0.02), (ax + 0.2, 0.16, az + 0.04), (ax + 0.24, 0.24, az + 0.05)], 0.014, ZINC, seg=8, kind='metal')
link('pomme', (ax + 0.24, 0.24, az + 0.05), (ax + 0.285, 0.265, az + 0.055), 0.016, ZINC, r1=0.038, seg=14, kind='metal')
tube('anse', [(ax - 0.06, 0.16, az), (ax - 0.13, 0.2, az), (ax - 0.15, 0.1, az), (ax - 0.08, 0.04, az)], 0.009, IRON_D, seg=8, kind='metal')
# le terreau renversé et un morceau de tesson
ell('tas', (0.14, 0.025, 0.09), (0.0, 0.012, 0.3), SOIL, seg=14)
ell('motte', (0.05, 0.03, 0.045), (-0.06, 0.02, 0.33), 0x5e4636, seg=10)
print('odds', export(os.path.join(OUT, 'odds.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

"""Ce qui fleurit sur le présentoir à gradins (même origine que plantstand.py : le pied du gradin du milieu, face à +x) : quatre
rosettes au gradin bas, trois orchidées au milieu, deux fougères en haut. Couleurs de sommets."""
import os
from _plants import *
reset()
bag = Bag()
for k, z in enumerate((-0.45, -0.15, 0.15, 0.45)):
    rosette(bag, (0, 0.455, z), 0.11, 12, [G_LIGHT, G_LEAF, 0x9ccf8a] if k % 2 else [0x9cb89a, 0xb0c8a8, 0x8aa88a], seed=k)
for k, z in enumerate((-0.4, 0.0, 0.4)):
    orchid(bag, -0.12, 0.725, z, pink=k % 2 == 0, pot_=False, seed=k + 4)
for k, z in enumerate((-0.25, 0.25)):
    N = 8
    for i in range(N):
        a = (i / N) * math.tau + k
        lean = 0.6 + (i % 3) * 0.25
        L = 0.28 + ((i * 7) % 5) * 0.025
        d0 = (math.sin(lean) * math.cos(a), math.cos(lean), math.sin(lean) * math.sin(a))
        frond(bag, (-0.24 + math.cos(a) * 0.02, 1.23, z + math.sin(a) * 0.02), d0, L, [G_FERN, G_LIGHT, 0x6db060], stem=0x4f8a4a, droop=0.75, pairs=11, pinna=0.15, width=0.32, stem_r=0.004, seed=i + 9 * k, bare=0.08, forward=0.35, hang=0.15)
bag.flush('gradins')
print('stand_plants', export(os.path.join(OUT, 'stand_plants.glb'), **PLANT_EXPORT), 'faces')

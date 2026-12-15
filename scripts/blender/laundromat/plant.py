"""La sansevieria du coin : pot de céramique blanche galbé (lèvre roulée, deux filets menthe), soucoupe de bois, terre et galets, une
touffe de feuilles en épée bordées de jaune. Repère de Props.tsx (Plant) : le pied du pot à l'origine."""
import math, os
from _lib import *

POT, MINT, WOOD, SOIL = 0xf6f3ea, 0x6fc2a6, 0xc9935e, 0x5a4030
LEAF, EDGE = 0x3f8a5a, 0x9cbf5a
reset()
cyl('soucoupe', 0.18, 0.03, (0, 0.015, 0), WOOD, seg=28, bevel=0.006, r_top=0.18, kind='wood')
lathe('pot', [(0.001, 0.03), (0.11, 0.03), (0.135, 0.046), (0.17, 0.12), (0.2, 0.23), (0.205, 0.32), (0.185, 0.39), (0.19, 0.435), (0.2, 0.455), (0.195, 0.47), (0.18, 0.462), (0.178, 0.45), (0.172, 0.39), (0.001, 0.39)], (0, 0, 0), POT, seg=40, kind='stone')
for y, r in ((0.23, 0.205), (0.27, 0.204)):
    torus('filet', r, 0.008, (0, y + 0.03, 0), MINT, seg=40, minor=8)
cyl('terre', 0.176, 0.02, (0, 0.395, 0), SOIL, seg=26)
for a in range(7):
    t = a * 2.3
    ell('galet', (0.026, 0.012, 0.02), (math.cos(t) * 0.12, 0.409, math.sin(t) * 0.12), (0xcfc6b4, 0xa9a090, 0xd9d2c2)[a % 3], rot=(0, t, 0), seg=10)
# les feuilles : des épées qui montent, plus hautes au cœur, un liseré jaune autour du vert
n = 14
for i in range(n):
    age = 1 - i / n
    L = 0.95 * (0.5 + 0.5 * age)
    az = i * 2.39996
    lean = 0.12 + (1 - age) * 0.42 + 0.05 * (i % 3)
    w = 0.036 + 0.014 * (i % 2)
    d = Vector((math.sin(az) * math.sin(lean), math.cos(lean), math.cos(az) * math.sin(lean)))
    base = Vector((math.sin(az) * 0.03 * (1 - age) * 3, 0.4, math.cos(az) * 0.03 * (1 - age) * 3))
    c = base + d * (L / 2)
    R = rot_to(d)
    # rot_to met y le long de d ; x puis z en découlent : on veut la face large tournée vers l'extérieur, donc l'axe fin (z) dans le plan de la pente
    o = ell('feuille', (w, L / 2, 0.012), (0, 0, 0), LEAF, seg=14)
    place(o, c, R)
    o2 = ell('bord', (w * 1.18, L / 2 * 1.005, 0.007), (0, 0, 0), EDGE, seg=14)
    place(o2, c, R)
n = export(os.path.join(OUT, 'plant.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('plant', n)

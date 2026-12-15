"""Le coin de repos de la plage, en repère monde : un pouf de maille corail (coutures en quartiers, ceinture, creux) et deux coussins de sol
empilés (un vert d'eau, un rayé marine et crème). Origine : celle de la pièce."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

CORAL, CORAL_D, SEAG, CREAM, NAVY = 0xf08a76, 0xc9604e, 0xa8dccb, 0xf6efe4, 0x2f4a6b
reset()
# le pouf : un bloc rond dodu, creusé dessus, quatre coutures et une ceinture
cx, cz, ry = 0.2, 1.6, 0.3
pillow('pouf', (0.6, 0.34, 0.6), (cx, 0.17, cz), CORAL, rot=(0, ry, 0), p=3.0, seg=40, dimple=0.04, kind='knit')
torus('ceinture', 0.285, 0.011, (cx, 0.15, cz), CORAL_D, rot=(0, ry, 0), seg=40, minor=6, kind='knit')
for k in range(4):
    a = k * PI2 / 2 * 1.0 + ry
    tube('couture', [(cx + math.cos(a) * 0.05 * 0 + math.cos(a) * r, 0.17 + 0.17 * math.sqrt(max(0, 1 - (r / 0.3) ** 2)) + 0.006, cz - math.sin(a) * r) for r in (0.06, 0.12, 0.18, 0.24, 0.28)], 0.006, CORAL_D, seg=5, steps=2)
ell('bouton_pouf', (0.03, 0.012, 0.03), (cx, 0.335, cz), CORAL_D, seg=12, kind='knit')
# les coussins de sol : un grand vert d'eau, un plus petit rayé dessus
pillow('sol1', (0.62, 0.16, 0.62), (-0.75, 0.08, 1.0), SEAG, rot=(0, 0.4, 0), p=4.0, seg=40, dimple=0.025)
pillow('sol2', (0.5, 0.12, 0.5), (-0.72, 0.215, 0.98), CREAM, rot=(0, 0.25, 0), p=4.0, stripe=(NAVY, CREAM, 7), seg=72, dimple=0.02)
save('lounge', bake=256, normal=0.5, pattern=0.3, bake_ao=0.5)

"""L'aiguille de granit sous la pièce, d'un seul volume (repère de la pièce) : des assises de roche qui s'étrécissent vers le bas,
bosselées, fondues en une peau (remaillage), des blocs au pied du mur, des plaques de varech vert sur les replats, des bandes de
lichen ocre, le pied mouillé plus sombre (couleurs reprises par `polish` : occlusion, creux, variation). Remplace les `Rock` du code."""
import random
from _lib import *
reset()
rnd = random.Random(7)
GR = (0x6f7a8a, 0x5c6676, 0x7b8494)
WEED, WEED_D, LICHEN = 0x4f7a5c, 0x3d6448, 0x8e8a72
# [x, y (le bas), z, demi-largeur, hauteur, teinte] (ISLAND de LighthouseShell.tsx)
ISLAND = [(-0.07, -1.45, -0.07, 3.45, 0.72, 0), (0.1, -2.15, 0, 2.7, 0.8, 1), (-0.1, -2.9, 0.05, 1.8, 0.85, 2), (0.1, -3.55, 0, 1.0, 0.75, 1),
          (3.2, -1.35, 2.5, 0.75, 0.62, 2), (-3.1, -1.3, 2.9, 0.65, 0.55, 0), (0.8, -1.3, 3.3, 0.7, 0.5, 1)]
for i, (x, y, z, w, h, t) in enumerate(ISLAND):
    cy = y + h * 0.5
    # le corps et ses bosses : des ellipsoïdes décalés, aplatis comme des strates
    ell('roche', (w * 0.92, h * 0.5, w * 0.84), (x, cy, z), GR[t], rot=(0, rnd.uniform(0, 3), 0), seg=28, kind='stone')
    for k in range(7 if i < 4 else 3):
        a = rnd.uniform(0, TAU)
        rr = w * rnd.uniform(0.55, 0.85)
        ell('bosse', (w * rnd.uniform(0.25, 0.42), h * rnd.uniform(0.28, 0.45), w * rnd.uniform(0.25, 0.4)),
            (x + math.cos(a) * rr, cy + rnd.uniform(-0.25, 0.2) * h, z + math.sin(a) * rr), GR[(t + k) % 3], rot=(0, a, 0), seg=16, kind='stone')
    # le varech, en plaques sur le haut des blocs (côté caméra surtout) et du lichen en bandes
    for k in range(7 if i < 4 else 3):
        a = rnd.uniform(-0.6, 2.2)
        rr = w * rnd.uniform(0.7, 0.88)
        ell('varech', (min(w * 0.15, 0.42), h * 0.13, min(w * 0.12, 0.34)), (x + math.cos(a) * rr, y + h * rnd.uniform(0.15, 0.4), z + math.sin(a) * rr), WEED if k % 2 else WEED_D, rot=(0, -a, 0), seg=14, kind='knit')
    a = rnd.uniform(0, 1.6)
    ell('lichen', (min(w * 0.14, 0.3), h * 0.07, min(w * 0.1, 0.22)), (x + math.cos(a) * w * 0.82, y + h * 0.72, z + math.sin(a) * w * 0.75), LICHEN, rot=(0, -a, 0), seg=12, kind='stone')
save('islet', blend=0.07, polish=True, ao=0.35, edge=0.25, vary=0.025, disp=0.025, disp_freq=2.5, foot=0.0, maxlen=0.16, cap=14000,
     bake=256, normal=0.6, pattern=0.4, bake_ao=0.5)

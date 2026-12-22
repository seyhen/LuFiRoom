"""Une lanterne de papier rouge (chōchin), pendue (repère : le point d'accroche à l'origine, la lanterne en dessous) : le crochet et son
fil, la couronne de laque noire, le corps de papier tendu sur des cerceaux de bambou (plis serrés, ventre large), la couronne du bas,
le cordon et son gland rouge. Le balancement et la lueur du soir restent dans le TSX (Signs.tsx)."""
from _lib import *

reset()
RED_P, INK_L = 0xd8402e, 0x2a2420
cyl('fil', 0.005, 0.2, (0, -0.1, 0), INK_L, seg=6)
torus('crochet', 0.02, 0.005, (0, -0.005, 0), IRON, rot=(PI2, 0, 0), seg=12, minor=5, kind='metal')
# les couronnes : bord roulé, bandeau
for y, flip in ((-0.235, 1), (-0.64, -1)):
    lathe('couronne', [(0.0001, 0), (0.062, 0), (0.072, 0.008 * flip), (0.072, 0.034 * flip), (0.062, 0.044 * flip), (0.046, 0.048 * flip), (0.0001, 0.048 * flip)][::flip if flip > 0 else 1],
          (0, y, 0), INK_L, seg=20, kind='wood')
    torus('couronne_filet', 0.072, 0.004, (0, y + 0.02 * flip, 0), 0xd9a84a, seg=20, minor=4, kind='metal')
# le corps : des cerceaux qui font des plis serrés, plus larges au ventre
RIBS = 11
prof = [(0.045, -0.64)]
for i in range(RIBS * 2 + 1):
    u = i / (RIBS * 2)
    belly = math.sin(u * math.pi) ** 0.55
    prof.append((0.045 + 0.1 * belly - (0.012 * belly if i % 2 else 0), -0.625 + u * 0.4))
prof.append((0.045, -0.21))
lathe('papier', prof, (0, 0, 0), RED_P, seg=24, kind='fabric')
# un cercle de papier plus clair au ventre, face à la caméra (le blason, sans lettrage)
ell('blason', (0.06, 0.06, 0.012), (0.0, -0.425, 0.142), 0xf0c8a0, rot=(0.0, 0, 0), seg=18)
ell('blason2', (0.06, 0.06, 0.012), (0.142, -0.425, 0.0), 0xf0c8a0, rot=(0, PI2, 0), seg=18)
# le cordon et le gland
cyl('cordon', 0.004, 0.07, (0, -0.72, 0), INK_L, seg=5)
ell('gland_noeud', (0.014, 0.014, 0.014), (0, -0.755, 0), RED, seg=10)
cyl('gland', 0.016, 0.07, (0, -0.8, 0), RED, r_top=0.01, seg=10, bevel=0.006, kind='fabric')
save('chochin', bake=128)

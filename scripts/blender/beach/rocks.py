"""Les rochers du rivage, trois groupes dans un seul fichier par lancement : rocks_moss (à gauche, moussu), rocks_sea (au large à gauche). Voir
_rocks.py pour la forme ; rocks.py écrit rocks (le grand chicot de droite et son petit, avec son crabe)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _rocks import *

# repère : l'eau est à y = 0, origine au pied du grand rocher ; le petit est vers (+1, +1,2)
reset()
rock([((0, 0.25, 0), (0.95, 0.85, 0.85)), ((-0.3, 0.9, -0.1), (0.62, 0.62, 0.6)), ((0.42, 0.45, 0.3), (0.55, 0.62, 0.5)), ((-0.05, 1.35, -0.15), (0.34, 0.36, 0.34)), ((-0.65, 0.1, 0.45), (0.42, 0.4, 0.4))], 3, tide=0.34, moss=0.2)
rock([((1.02, 0.08, 1.2), (0.5, 0.46, 0.44)), ((1.35, 0.0, 1.0), (0.3, 0.32, 0.3)), ((0.75, 0.0, 1.5), (0.26, 0.24, 0.26))], 8, tide=0.2, moss=0.0)
for p, s, c in (((0.62, 0.58, 0.72), 0.13, CORAL), ((0.95, 0.46, 1.52), 0.11, 0xf6d071)):
    star(p, s, c, 0xfff1e0, rot=(0.9, 0.3, -0.35))
crab((0.4, 1.12, 0.42), 0.55, 1.0)
barnacles(5)
cull(-0.2, -0.85)
vc('rocks', ao=0.45, ao_dist=0.4, edge=0.3, vary=0.05, decimate=0.6)

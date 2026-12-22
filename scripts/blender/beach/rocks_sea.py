"""Le chicot du large, à gauche : une petite arche percée, un éboulis, un cormoran absent (la mouette passe). L'eau est à y = 0."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _rocks import *

reset()
rock([((-0.55, 0.3, 0), (0.42, 0.62, 0.42)), ((0.5, 0.25, 0.1), (0.4, 0.55, 0.4)), ((-0.42, 0.95, 0), (0.36, 0.34, 0.36)), ((0.02, 1.14, 0.03), (0.4, 0.24, 0.32)), ((0.42, 0.88, 0.07), (0.33, 0.34, 0.33))], 4, tide=0.3, moss=0.35, h=0.065)
rock([((1.1, 0.02, 0.55), (0.3, 0.26, 0.28)), ((-1.1, 0.0, 0.5), (0.24, 0.2, 0.24))], 12, tide=0.16, moss=0.0)
barnacles(6)
cull(-0.2, -0.85)
vc('rocks_sea', ao=0.45, ao_dist=0.35, edge=0.3, vary=0.05, decimate=0.6)

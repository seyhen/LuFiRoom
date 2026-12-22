"""Le pied de la lampe de table (texture 128) : socle tourné de laiton à deux gradins et feutre, fût à bagues et nœud, douille et
interrupteur à molette, cordon tressé. L'abat-jour plissé et ses glands, l'ampoule et la lumière restent dans le TSX (ils s'allument).
Repère : le pied posé sur la tablette."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

reset()
cyl('feutre', 0.098, 0.006, (0, 0.003, 0), VEL_D, seg=26, kind='fabric')
lathe('socle', [(0.001, 0.006), (0.105, 0.006), (0.11, 0.016), (0.09, 0.03), (0.07, 0.036), (0.06, 0.05), (0.03, 0.058), (0.001, 0.058)], (0, 0, 0), BR, seg=28, kind='metal')
lathe('fut', [(0.001, 0), (0.018, 0), (0.014, 0.08), (0.03, 0.1), (0.032, 0.12), (0.014, 0.15), (0.012, 0.3), (0.022, 0.31), (0.001, 0.32)], (0, 0.056, 0), BR, seg=16, kind='metal')
cyl('douille', 0.024, 0.05, (0, 0.395, 0), BR, seg=14, kind='metal')
cyl('molette', 0.008, 0.03, (0.03, 0.39, 0), GOLD, rot=(0, 0, PI2), seg=8, kind='metal')
ell('molette_tete', (0.012, 0.012, 0.012), (0.048, 0.39, 0), GOLD, seg=8, kind='metal')
tube('cordon', [(-0.03, 0.04, -0.06), (-0.08, 0.01, -0.12), (-0.16, 0.008, -0.2), (-0.3, 0.008, -0.24)], 0.007, VEL, seg=6)
save('lamp', 128)

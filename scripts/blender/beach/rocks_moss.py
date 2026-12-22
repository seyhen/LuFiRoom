"""Le rocher moussu de la plage, à gauche, et ses galets : voir _rocks.py. L'origine est au sol."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _rocks import *

reset()
rock([((0, 0.2, 0), (0.75, 0.55, 0.62)), ((0.25, 0.5, -0.12), (0.45, 0.42, 0.42)), ((-0.45, 0.12, 0.25), (0.38, 0.34, 0.36))], 5, tide=0.1, moss=0.95)
rock([((0.72, 0.05, 0.52), (0.28, 0.22, 0.24))], 9, tide=0.05, moss=0.0)
rock([((0.35, 0.02, 0.82), (0.17, 0.14, 0.16))], 11, tide=0.05, moss=0.0)
star((0.32, 0.5, 0.42), 0.12, CORAL, 0xfff1e0, rot=(0.95, 0.2, -0.2))
for k in range(7):  # trois touffes de criste-marine au pied
    a = k * 0.9
    ell('criste', (0.05, 0.1 + 0.03 * (k % 3), 0.05), (-0.62 + math.cos(a) * 0.09, 0.12, 0.62 + math.sin(a) * 0.09), [0x7fbf8c, 0x9fd49a, 0x6fae7a][k % 3], rot=(0, 0, math.cos(a) * -0.3), seg=10)
cull(-0.2, -0.85)
vc('rocks_moss', ao=0.45, ao_dist=0.3, edge=0.3, vary=0.05, decimate=0.6)

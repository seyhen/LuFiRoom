"""L'écharpe moutarde pliée sur l'assise sous l'ocarina (repère de Ocarina.tsx : le dessus de l'assise à l'origine) : quatre épaisseurs
qui bâillent un peu, une rayure brune et un liseré, un bout qui dépasse et ses glands épais."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

MUST, MUST_D, BROWN, CREAM = 0xe0b050, 0xcc9a40, 0xc07a38, 0xf6ead2
reset()
for i in range(4):
    rbox('pli', (0.5 - i * 0.01, 0.012, 0.42 - i * 0.012), (0.004 * i, 0.006 + i * 0.008, -0.004 * i), MUST if i % 2 == 0 else MUST_D, r=0.007, rot=(0, 0.02 * (i - 1.5), 0), seg=3, kind='knit')
rbox('raie', (0.505, 0.04, 0.06), (0, 0.02, 0.11), BROWN, r=0.026, seg=4, kind='knit')
rbox('liseré', (0.505, 0.038, 0.02), (0, 0.019, -0.06), BROWN, r=0.009, seg=3, kind='knit')
rbox('bout', (0.46, 0.012, 0.1), (0, 0.006, 0.24), MUST, r=0.005, seg=2, kind='knit')
for x in (-0.18, -0.09, 0.0, 0.09, 0.18):
    cyl('brin', 0.009, 0.05, (x, 0.008, 0.3), BROWN, rot=(math.pi / 2, 0, 0), seg=6, kind='knit')
    ell('pompon', (0.02, 0.016, 0.02), (x, 0.012, 0.33), BROWN, seg=12, kind='knit')
save('scarf', bake=128, normal=0.3, pattern=0.25)

"""La monture du sablier (une seule texture, 128) : deux disques de laiton moulurés et leurs liserés dorés, trois colonnettes tournées.
Elle se retourne avec le verre et le sable dans le TSX (Hourglass.tsx). Repère : le pied du sablier (y = 0, comme le groupe `turn`)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

reset()
for y0, up in ((0.0, 1), (0.3, -1)):
    lathe('disque', [(0.001, 0), (0.08, 0), (0.084, 0.006), (0.078, 0.014), (0.07, 0.018), (0.001, 0.018)], (0, y0, 0), BR, rot=(0, 0, 0 if up > 0 else math.pi), seg=30, kind='metal')
    cyl('liseré', 0.062, 0.012, (0, y0 + up * 0.024, 0), GOLD, seg=30, kind='metal')
for i in range(3):
    a = i * math.tau / 3 + 0.5
    x, z = math.cos(a) * 0.064, math.sin(a) * 0.064
    lathe('colonnette', [(0.001, 0), (0.011, 0), (0.008, 0.02), (0.006, 0.06), (0.009, 0.135), (0.006, 0.21), (0.008, 0.25), (0.011, 0.27), (0.001, 0.27)], (x, 0.015, z), BR, seg=10, kind='metal')
save('hourglass', 128)

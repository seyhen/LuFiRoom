"""Un fût de bière (moteur v3) : acier brossé à gros ventre, rebords roulés, cerceaux, étiquette crème à filet, bonde de laiton, anse en arceau.
Pied au sol, 0,53 de haut ; le TSX en pose trois à l'échelle 1,25."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

STEEL, STEEL_D, IRON, BRASS, CREAM, TEAL = 0xa8bad8, 0x7d90b4, 0x2a2a38, 0xf2b93a, 0xfff3dc, 0x2fa4c0
reset()
prof = [(0.0001, 0), (0.15, 0), (0.18, 0.01), (0.19, 0.04), (0.18, 0.07), (0.2, 0.12), (0.225, 0.2), (0.235, 0.27), (0.225, 0.36), (0.2, 0.43),
        (0.18, 0.47), (0.19, 0.5), (0.18, 0.525), (0.14, 0.53), (0.0001, 0.53)]
lathe('fut', prof, (0, 0, 0), STEEL, seg=36, bevel=0.012, kind='metal')
def rad(y):
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
        if y0 <= y <= y1 and y1 > y0:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return 0.15
for y in (0.1, 0.44):
    band('cerceau', rad(y) + 0.004, 0.02, y, IRON, seg=36, minor=7)
# l'étiquette : un manchon crème à bords nets, deux filets turquoise, une pastille moutarde
r = rad(0.27)
lathe('etiquette', [(r - 0.02, 0.2), (r + 0.016, 0.2), (r + 0.016, 0.34), (r - 0.02, 0.34)], (0, 0, 0), CREAM, seg=36, bevel=0.008)
for y in (0.212, 0.328):
    band('filet', r + 0.017, 0.007, y, TEAL, seg=36, minor=5)
place(cyl('medaillon', 0.06, 0.016, (0, 0, 0), BRASS, seg=18, bevel=0.005), (0, 0.27, r + 0.02), eul(math.pi / 2, 0, 0))
cyl('bonde', 0.075, 0.05, (0, 0.545, 0), BRASS, seg=16, bevel=0.015, kind='metal')
sweep('anse', [(-0.14, 0.52, 0), (-0.13, 0.62, 0), (0, 0.67, 0), (0.13, 0.62, 0), (0.14, 0.52, 0)], 0.022, BRASS, seg=8, sub=5, kind='metal')
# le robinet : une petite pipe de laiton qui sort du flanc, vers +z
link('robinet', (0, 0.2, 0.22), (0, 0.2, 0.33), 0.035, BRASS, seg=10)
sweep('bec', [(0, 0.2, 0.33), (0, 0.18, 0.37), (0, 0.12, 0.385)], 0.03, BRASS, seg=8, sub=4, kind='metal')
n = export(os.path.join(OUT, 'keg.glb'), bake=BAKE)
print('keg', n, 'faces')

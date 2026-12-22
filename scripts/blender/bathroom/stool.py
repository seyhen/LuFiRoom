"""Le tabouret rond de rotin sur trois pieds tournés, avec son anneau d'entretoise, son dessus de bois et le pli de serviette rose où repose le kalimba.
Pied au centre ; le kalimba reste dans le TSX."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
lathe_p('assise', [(0.001, 0.43), (0.21, 0.43), (0.24, 0.44), (0.255, 0.458), (0.25, 0.48), (0.22, 0.486), (0.001, 0.482)], (0, 0, 0), 0xdcb98c, seg=32, kind='wood')
lathe_p('rotin', [(0.19, 0.36), (0.236, 0.375), (0.246, 0.4), (0.24, 0.426), (0.19, 0.432)], (0, 0, 0), 0xe6c98f, seg=32, kind='knit')
for i in range(3):
    a = i / 3 * math.tau + 0.5
    x, z = math.cos(a) * 0.19, math.sin(a) * 0.19
    tx, tz = math.cos(a) * 0.09, math.sin(a) * 0.09
    p = [(0.001, 0), (0.017, 0), (0.024, 0.025), (0.018, 0.11), (0.016, 0.22), (0.021, 0.33), (0.031, 0.4), (0.036, 0.435), (0.001, 0.44)]
    # pied tourné, évasé vers l'extérieur de 0,09 rad
    lathe_p('pied', p, (x + math.cos(a) * 0.0, 0, z), 0xc29866, seg=12, kind='wood', rot=(-math.sin(a) * 0.09, 0, math.cos(a) * 0.09))
torus('entretoise', 0.172, 0.012, (0, 0.2, 0), 0xc29866, rot=(0, 0, 0), seg=28, minor=6, kind='wood')
# le pli de serviette (trois plis d'éponge rose) sur l'assise
for i in range(3):
    rbox('pli', (0.44 - i * 0.02, 0.013, 0.3), (0, 0.4905 + i * 0.012, 0), 0xeeb0bc if i != 1 else 0xfbe6e6, r=0.006, seg=3, kind='fabric', rot=(0, 0.2, 0))
# le sac de toile rose du kalimba, posé au sol près du tabouret (le tabouret est agrandi de 1,2 dans la pièce : cotes divisées) :
# un sac mou couché, son col froncé, le cordon noué et une étiquette de papier
R = Matrix.Rotation(0.5, 3, 'Y')
def bag(o, d):
    place(o, (0.433 + R[0][0] * d[0] + R[0][2] * d[2], d[1], 0.3 + R[2][0] * d[0] + R[2][2] * d[2]), R)
bag(rbox('sac', (0.17, 0.07, 0.135), (0, 0, 0), 0xe9a9b4, r=0.032, seg=5, kind='fabric'), (-0.01, 0.035, 0))
bag(ell('col', (0.03, 0.03, 0.05), (0, 0, 0), 0xe29aa8, seg=14, kind='fabric'), (0.085, 0.035, 0))
bag(ell('fronce', (0.025, 0.04, 0.06), (0, 0, 0), 0xe9a9b4, seg=14, kind='fabric'), (0.115, 0.036, 0))
o = cyl('cordon', 0.006, 0.16, (0, 0, 0), 0xf4ecdc, seg=6)
place(o, (0.433 + R[0][0] * 0.095, 0.04, 0.3 + R[2][0] * 0.095), R @ Matrix.Rotation(math.pi / 2, 3, 'X'))
for k in (-1, 1):
    bag(ell('gland', (0.012, 0.012, 0.016), (0, 0, 0), 0xf4ecdc, seg=8), (0.1, 0.012, k * 0.09))
bag(rbox('etiquette', (0.04, 0.004, 0.05), (0, 0, 0), 0xf4ecdc, r=0.002, seg=2), (-0.03, 0.073, 0.02))
n = export(os.path.join(OUT, 'stool.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.3)
print('stool', n, 'faces')

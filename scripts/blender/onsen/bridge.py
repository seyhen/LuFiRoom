"""Le pont arqué vermillon (taikobashi) du ruisseau (repère de Bridge dans out/Shrine.tsx : centre de la portée, axe de la portée en x) :
un tablier de planches de cèdre en arc, deux poutres dessous sur des piles de pierre, deux garde-corps vermillon à deux lisses, leurs
montants coiffés de giboshi de laiton (boutons en bulbe), et les abouts noirs des planches."""
from _lib import *

reset()
SPAN, RISE = 2.6, 0.5
VERM, CED, BRASS, BLACK = 0xd8452e, 0x8a5e3e, 0xd9a84a, 0x2a2624


def arc(t):
    return (-SPAN / 2 + SPAN * t, RISE * math.sin(math.pi * t))


N = 14
for i in range(N):
    t = (i + 0.5) / N
    x, y = arc(t)
    slope = math.atan(RISE * math.pi * math.cos(math.pi * t) / SPAN)
    rbox('planche', (SPAN / N - 0.016, 0.055, 1.0), (x, y, 0), CED if i % 2 else 0x7e553a, r=0.018, rot=(0, 0, slope), seg=3, kind='wood')
for dz in (-0.36, 0.36):
    tube('poutre', [(arc(i / 8)[0], arc(i / 8)[1] - 0.09, dz) for i in range(9)], 0.07, 0.07, BLACK, seg=10, kind='wood')
for dz in (-0.46, 0.46):
    for h, r in ((0.62, 0.036), (0.32, 0.026)):
        tube('lisse', [(arc(i / 8)[0], arc(i / 8)[1] + h, dz) for i in range(9)], r, r, VERM, seg=10)
    for t in (0, 0.25, 0.5, 0.75, 1):
        x, y = arc(t)
        cyl('montant', 0.05, 0.7, (x, y + 0.31, dz), VERM, seg=14, bevel=0.015)
        # le giboshi : un col, un bulbe, une pointe arrondie
        lathe('giboshi', [(0.0001, 0), (0.05, 0), (0.042, 0.03), (0.06, 0.07), (0.064, 0.1), (0.05, 0.14), (0.02, 0.18), (0.014, 0.2), (0.0001, 0.21)], (x, y + 0.66, dz), BRASS, seg=16, kind='metal')
# les piles de pierre aux deux bouts
for s in (-1, 1):
    rock('pile', (s * 1.32, -0.25, 0), (0.28, 0.35, 0.6), 0x8a867c, ry=0.2 * s, seed=4 + (s > 0), flat=True, sub=2)
save('bridge', bake=256)

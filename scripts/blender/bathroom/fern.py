"""La fougère de Boston suspendue au mur du fond : la potence de laiton (platine, bras, volute de renfort, anneau), trois chaînettes à
maillons, le panier d'osier tressé et sa terre, onze frondes arquées qui retombent (rachis et folioles), deux brins de pothos qui pendent.
Repère : la platine sur le mur (`position` du composant HangingFern)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
BRASS, BRASS_D = 0xd9b25a, 0xb98c3c
DROP = 0.7
reset()
rbox('platine', (0.1, 0.16, 0.025), (0, -0.08, 0.012), BRASS_D, r=0.01, seg=3, kind='metal')
link('bras', (0, 0, 0.02), (0, 0, 0.5), 0.014, BRASS_D, seg=8)
sweep('volute', [(0, -0.15, 0.02), (0, -0.12, 0.1), (0, -0.05, 0.2), (0, -0.005, 0.28)], 0.009, BRASS_D, seg=6, sub=5)
ball('bout', 0.026, (0, 0, 0.5), BRASS, seg=12)
torus('anneau', 0.025, 0.006, (0, -0.03, 0.46), BRASS, rot=(0, math.pi / 2, 0), seg=14, minor=5)
# les trois chaînettes : des maillons alternés
BY = -DROP
for i in range(3):
    a = i / 3 * math.tau
    top = Vector((0, -0.05, 0.46))
    bot = Vector((math.cos(a) * 0.17, BY + 0.0, 0.46 + math.sin(a) * 0.17))
    n = 11
    for k in range(n):
        p = top.lerp(bot, (k + 0.5) / n)
        R = rot_to(tuple(bot - top)) @ Matrix.Rotation(k * math.pi / 2, 3, 'Y')
        place(torus('maillon', 0.018, 0.004, (0, 0, 0), BRASS, rot=(math.pi / 2, 0, 0), seg=10, minor=4), tuple(p), R @ Matrix.Rotation(math.pi / 2, 3, 'X'))
# le panier d'osier, son bord roulé, la terre
lathe_p('panier', [(0.001, BY - 0.16), (0.05, BY - 0.16), (0.1, BY - 0.14), (0.15, BY - 0.085), (0.18, BY - 0.015), (0.19, BY), (0.175, BY + 0.004), (0.001, BY - 0.01)], (0, 0, 0.46), 0xd8b47a, seg=32, kind='knit')
torus('bord', 0.185, 0.016, (0, BY + 0.004, 0.46), 0xc9a66c, seg=32, minor=8, kind='knit')
cyl('terre', 0.165, 0.012, (0, BY + 0.002, 0.46), 0x4e3a2c, seg=20)
# les frondes, en éventail tout autour, plus longues devant
C = Vector((0, BY + 0.01, 0.46))
for i in range(11):
    a = i / 11 * math.tau + 0.2
    d = Vector((math.cos(a), 0.25, math.sin(a)))
    L = 0.42 + 0.12 * (0.5 + 0.5 * math.sin(a)) + (i % 3) * 0.04
    frond(tuple(C + Vector((math.cos(a), 0, math.sin(a))) * 0.05), tuple(d), L, 0x5faa5c, 0x93c978, pairs=10, w=0.075, droop=0.9 + (i % 2) * 0.3)
for i in range(3):
    a = i * 1.7 + 0.5
    frond(tuple(C), (math.cos(a) * 0.3, 1, math.sin(a) * 0.3), 0.3, 0x6fb86a, 0x93c978, pairs=7, w=0.06, droop=0.25)
# deux brins de pothos qui pendent du bord, côté caméra
for s, L in ((1, 0.22), (0.6, 0.16)):
    p0 = C + Vector((s * 0.16, 0, 0.1))
    pts = [tuple(p0 + Vector((s * 0.03 * k, -L * k / 4, 0.02 * k))) for k in range(5)]
    sweep('liane', pts, 0.004, 0x3f8a5a, seg=5, sub=3)
    for k in range(1, 5):
        q = Vector(pts[k])
        paddle(tuple(q), (0.6, -0.3, 0.8), 0.07, 0.055, 0x58a56a if k % 2 else 0x93c978, th=0.005, seg=10)
n = export(os.path.join(OUT, 'fern.glb'), bake=BAKE, bake_ao=0.3, normal=0.25, pattern=0.1)
print('fern', n, 'faces')

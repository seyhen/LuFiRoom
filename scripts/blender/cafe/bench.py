"""Le banc de fonte et de chêne, deuxième passe : lattes épaisses et larges (quatre à l'assise, trois au dossier), flancs de fonte
épais à volute, accoudoirs ronds, plaque de laiton, écharpe bordeaux. Centre au sol, dos vers -z, longueur 1,6 sur x."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

OAK, OAK_L, IRON, IRON_L, BRASS, BURG, CREAM = 0xd18040, 0xe0985a, 0x2a2a38, 0x4a4a60, 0xf2b93a, 0xc23048, 0xfff3dc

reset()
L = 1.6
for i, z in enumerate((-0.17, -0.01, 0.15, 0.31)):
    rbox('latte', (L, 0.07, 0.15), (0, 0.46, z), OAK if i % 2 == 0 else OAK_L, r=0.03, seg=4, kind='wood')
for i, y in enumerate((0.62, 0.78, 0.94)):
    z = -0.27 - (y - 0.62) * 0.2
    o = rbox('dossier', (L, 0.14, 0.06), (0, 0, 0), OAK_L if i % 2 else OAK, r=0.028, seg=4, kind='wood')
    place(o, (0, y, z), eul(-0.2, 0, 0))
pz = -0.27 - 0.32 * 0.2 + 0.045
pl = rbox('plaque', (0.2, 0.07, 0.02), (0, 0, 0), BRASS, r=0.01, seg=2)
place(pl, (0, 0.94, pz), eul(-0.2, 0, 0))
for s in (-1, 1):
    x = s * 0.76
    link('pied-avant', (x, 0.0, 0.31), (x, 0.44, 0.28), 0.05, IRON, r1=0.04)
    link('pied-arriere', (x, 0.0, -0.2), (x, 0.44, -0.19), 0.05, IRON, r1=0.04)
    for z in (0.31, -0.2):
        cyl('patin', 0.075, 0.035, (x, 0.018, z), IRON, seg=12, bevel=0.01)
    link('montant', (x, 0.44, -0.19), (x, 1.0, -0.36), 0.042, IRON, r1=0.034)
    ball('montant-bout', 0.055, (x, 1.02, -0.365), IRON_L, seg=10)
    rbox('accoudoir', (0.09, 0.07, 0.6), (x, 0.68, 0.02), IRON, r=0.032, seg=4)
    ball('accoudoir-bout', 0.06, (x, 0.68, 0.33), IRON_L, seg=10)
    link('jambage', (x, 0.68, 0.28), (x, 0.47, 0.28), 0.032, IRON)
    torus('volute', 0.09, 0.02, (x, 0.54, 0.17), IRON, rot=(0, 0, math.pi / 2), seg=18, minor=7)
    rbox('traverse', (0.08, 0.06, 0.66), (x, 0.4, 0.06), IRON, r=0.025, seg=3)
sc = rbox('echarpe', (0.4, 0.08, 0.16), (0, 0, 0), BURG, r=0.035, seg=3)
place(sc, (0.42, 0.535, 0.06), eul(0, 0.25, 0))
rbox('echarpe-pend', (0.15, 0.24, 0.06), (0.52, 0.42, 0.4), BURG, r=0.025, seg=3)
rbox('echarpe-raie', (0.15, 0.03, 0.065), (0.52, 0.44, 0.403), CREAM, r=0.01, seg=2)
# volutes de fonte sous les accoudoirs (balayages), pieds en pattes
for s_ in (-1, 1):
    x = s_ * 0.76
    sweep('volute-s', [(x, 0.66, 0.3), (x, 0.58, 0.36), (x, 0.5, 0.33), (x, 0.5, 0.26), (x, 0.55, 0.25)], 0.022, IRON_L, seg=8, sub=5, kind='metal')
    sweep('volute-d', [(x, 0.5, -0.2), (x, 0.42, -0.3), (x, 0.3, -0.3), (x, 0.28, -0.22), (x, 0.34, -0.2)], 0.022, IRON_L, seg=8, sub=5, kind='metal')
for o in list(__import__('gummy')._objs):
    if o.name.split('.')[0] in ('pied-avant', 'pied-arriere', 'patin', 'montant', 'accoudoir', 'traverse', 'volute', 'jambage', 'accoudoir-bout', 'montant-bout'):
        set_kind(o, 'metal')
    if o.name.split('.')[0].startswith('echarpe'):
        set_kind(o, 'fabric')
n = export(os.path.join(OUT, 'bench.glb'), bake=BAKE)
print('bench', n, 'faces')

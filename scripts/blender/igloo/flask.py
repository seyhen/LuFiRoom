"""Le thermos de cacao, la pièce qui bouge de Thermos.tsx (repère de son groupe `flask` : le centre du corps à l'origine, le fond à
y = -0,125, le bec à y = 0,175 ; il se lève et se penche en TSX) : le corps d'émail vert au fond arrondi et à l'épaule qui se resserre,
le pied d'acier, le col et le bec verseur, le bouchon intérieur, le bandeau rouille du milieu et son étiquette crème, les deux bagues
sombres qui tiennent l'anse, l'anse en boucle de métal avec sa poignée gainée. Des éclats d'émail sur le flanc, une coulure de cacao
séché sous le bec."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
GREEN, GREEN_L, COCOA, CREAM = 0x3f7a5a, 0x4f8c6a, 0x5a3424, 0xf3e6cc
reset()
# le corps : fond arrondi, flanc droit, épaule qui se resserre vers le col
lathe('corps', [(0.0001, -0.122), (0.04, -0.122), (0.054, -0.116), (0.06, -0.1), (0.06, 0.085), (0.057, 0.108), (0.047, 0.126), (0.042, 0.136), (0.0001, 0.136)], (0, 0, 0), GREEN, seg=36, bevel=0.003, kind='metal')
# le pied d'acier, un peu plus large, et son bourrelet
lathe('pied', [(0.0001, -0.128), (0.058, -0.128), (0.064, -0.122), (0.064, -0.106), (0.061, -0.1), (0.0001, -0.1)], (0, 0, 0), STEEL, seg=36, bevel=0.002, kind='metal')
# le col, le bec verseur et le bouchon sombre au fond du bec
lathe('col', [(0.0001, 0.128), (0.047, 0.128), (0.05, 0.14), (0.044, 0.152), (0.036, 0.16), (0.0001, 0.16)], (0, 0, 0), STEEL, seg=32, bevel=0.002, kind='metal')
lathe('bec', [(0.0001, 0.155), (0.03, 0.155), (0.03, 0.172), (0.026, 0.177), (0.0001, 0.177)], (0, 0, 0), STEEL, seg=24, bevel=0.002, kind='metal')
ell('levre', (0.016, 0.006, 0.012), (0.03, 0.173, 0), STEEL, seg=12)
cyl('bouchon', 0.02, 0.008, (0, 0.176, 0), STEEL_D, seg=16, bevel=0.002)
# le bandeau rouille du milieu et son étiquette crème (une barre rouille dessus), côté caméra
b = lathe('bandeau', [(0.0001, -0.035), (0.063, -0.035), (0.066, -0.031)] + [(0.066, -0.028 + k * 0.004) for k in range(15)] + [(0.066, 0.031), (0.063, 0.035), (0.0001, 0.035)], (0, 0.02, 0), RUST, seg=64, kind='fabric')
def label(p, c):
    a = math.atan2(p.z, p.x)
    if -0.15 < a < 1.75 and abs(p.y) < 0.023:
        return RUST if abs(p.y) < 0.006 else CREAM
    return None
repaint(b, label)
# les deux bagues sombres qui tiennent l'anse
for y in (0.07, -0.06):
    torus('bague', 0.062, 0.007, (0, y, 0), STEEL_D, seg=36, minor=6, kind='metal')
# l'anse : une boucle de métal sur le flanc -x, sa poignée gainée de caoutchouc
pts = [(-0.058 - 0.066 * math.sin(a), 0.005 + 0.066 * math.cos(a), 0) for a in [k / 8 * math.pi for k in range(9)]]
sweep('anse', pts, 0.0085, STEEL_D, seg=8, sub=4, kind='metal')
link('gaine', (-0.124, 0.035, 0), (-0.124, -0.025, 0), 0.013, 0x2c3238, seg=12)
for y in (0.036, -0.026):
    torus('virole', 0.013, 0.004, (-0.124, y, 0), STEEL, seg=12, minor=4)
# des éclats d'émail (l'acier qui paraît dessous), côté caméra
for (a, y, s) in ((0.5, -0.07, 1.0), (1.1, 0.1, 0.7), (-0.2, -0.03, 0.6), (0.9, -0.09, 0.5)):
    ell('eclat', (0.004, 0.011 * s, 0.012 * s), (math.cos(a) * 0.059, y, math.sin(a) * 0.059), STEEL, rot=(0, -a, 0), seg=10)
# une coulure de cacao séché sous le bec
ell('coulure', (0.005, 0.03, 0.01), (0.05, 0.115, 0.02), COCOA, rot=(0, -0.38, -0.45), seg=10)
ell('goutte', (0.007, 0.008, 0.009), (0.062, 0.088, 0.024), COCOA, seg=10)
n = export(os.path.join(OUT, 'flask.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.25)
print('flask', n)

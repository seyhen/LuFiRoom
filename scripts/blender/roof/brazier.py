"""Le braséro de corten : vasque creuse martelée, bourrelet, bandeau à rivets, deux anses, trois pieds cintrés sur patins, lit de cendre et de braises
éteintes, cinq bûches croisées à la coupe claire, un tisonnier et une brochette de guimauves posés sur le bord. Les braises qui luisent et les
flammes restent en TSX. Pied au sol, à l'origine. Texture cuite (256) : c'est la pièce du milieu."""
import math, os
from _toy import *
BAKE = int(os.environ.get('BAKE', '256'))
if BAKE == 1:
    BAKE = 256
reset()
C, CL, CD = 0x9c5836, 0xb87048, 0x7a4028
LOG, LOGL, CUT = 0x7a5640, 0x8e6850, 0xe0b888
lathe('vasque', [(0.001, 0.36), (0.16, 0.365), (0.3, 0.4), (0.43, 0.48), (0.5, 0.585), (0.52, 0.62), (0.49, 0.62), (0.455, 0.56), (0.38, 0.49), (0.28, 0.45), (0.001, 0.44)], (0, 0, 0), C, seg=40, kind='stone')
torus('bord', 0.512, 0.034, (0, 0.625, 0), CL, seg=40, minor=10, kind='metal')
torus('bandeau', 0.468, 0.016, (0, 0.52, 0), CD, seg=40, minor=8, kind='metal')
for k in range(18):
    a = k / 18 * math.tau
    ell('rivet', (0.017, 0.017, 0.017), (math.cos(a) * 0.487, 0.52, math.sin(a) * 0.487), CL, seg=8)
for i in range(3):
    a = i / 3 * math.tau + 0.3
    c, s = math.cos(a), math.sin(a)
    sweep('pied', [(c * 0.24, 0.42, s * 0.24), (c * 0.37, 0.3, s * 0.37), (c * 0.36, 0.14, s * 0.36), (c * 0.43, 0.03, s * 0.43)], 0.042, STEEL, r1=0.034, seg=10, sub=4)
    ell('patin', (0.065, 0.03, 0.065), (c * 0.435, 0.028, s * 0.435), STEEL_L, seg=12)
torus('cercle', 0.34, 0.018, (0, 0.17, 0), STEEL_L, seg=30, minor=7)
for s in (-1, 1):
    a = 0.9
    ca, sa = math.cos(a) * s, -math.sin(a) * s
    t = Vector((-sa, 0, ca))
    o = Vector((ca * 0.53, 0.56, sa * 0.53))
    n = Vector((ca, 0, sa))
    sweep('anse', [o - t * 0.09, o - t * 0.085 + n * 0.08 - Vector((0, 0.01, 0)), o + t * 0.085 + n * 0.08 - Vector((0, 0.01, 0)), o + t * 0.09], 0.018, STEEL, seg=8, sub=4)
cyl('cendre', 0.42, 0.05, (0, 0.49, 0), 0x6a625f, seg=28, bevel=0.02, kind='stone')
rng = random.Random(5)
for k in range(22):
    a, q = k * 2.4, math.sqrt((k + 0.5) / 22) * 0.38
    r = 0.03 + rng.random() * 0.025
    ell('charbon', (r, r * 0.6, r * 0.8), (math.cos(a) * q, 0.52, math.sin(a) * q), (0x3a3436, 0x4a4244, 0x857c78)[k % 3], rot=(0, a, 0), seg=7)
# les bûches : deux couchées, trois en faisceau
for (a, b, r) in (((-0.27, 0.56, 0.12), (0.26, 0.565, 0.17), 0.062), ((-0.25, 0.56, -0.13), (0.28, 0.56, -0.1), 0.058), ((-0.12, 0.645, -0.27), (-0.05, 0.655, 0.29), 0.055), ((0.14, 0.64, 0.27), (0.09, 0.655, -0.26), 0.052), ((-0.22, 0.735, 0.06), (0.24, 0.73, -0.03), 0.05)):
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    set_kind(link('buche', a, b, r, LOG, r1=r * 0.94, seg=14, bevel=0.01), 'wood')
    for e, s in ((a, -1), (b, 1)):
        link('coupe', e - d * s * 0.004, e + d * s * 0.006, r * 0.82, CUT, seg=14)
        link('coeur', e, e + d * s * 0.009, r * 0.36, 0xc08a5a, seg=10)
    p = a.lerp(b, 0.4)
    ell('noeud', (0.024, 0.024, 0.024), (p.x, p.y + r * 0.85, p.z), LOGL, seg=8)
# le tisonnier, appuyé sur le bord, et la brochette de guimauves
link('tisonnier', (0.12, 0.665, 0.36), (0.45, 0.72, 0.66), 0.013, STEEL_L, seg=8)
torus('boucle', 0.035, 0.011, (0.475, 0.725, 0.683), BRASS, rot=(0, 0.75, 0), seg=14, minor=6)
link('brochette', (0.05, 0.75, 0.3), (-0.3, 0.68, 0.62), 0.008, TEAK_L, seg=6)
for t, c in ((0.02, 0xfff4e8), (0.2, 0xf6c0c4), (0.38, 0xfff4e8)):
    a = Vector((0.05, 0.75, 0.3)).lerp(Vector((-0.3, 0.68, 0.62)), t)
    d = (Vector((-0.3, 0.68, 0.62)) - Vector((0.05, 0.75, 0.3))).normalized()
    link('guimauve', a - d * 0.028, a + d * 0.028, 0.032, c, seg=12, bevel=0.012)
n = export(os.path.join(OUT, 'brazier.glb'), bake=BAKE, bake_ao=0.45, normal=0.5, pattern=0.4)
print('brazier', n, 'faces')

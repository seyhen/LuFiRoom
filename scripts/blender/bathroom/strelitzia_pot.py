"""Le strelitzia (oiseau de paradis) en grand pot blanc : panse galbée, lèvre roulée, terre en monticule et cailloux, une soucoupe basse ;
neuf tiges et leurs grandes feuilles en palette qui s'arquent (deux demi-feuilles à pente différente, une nervure claire), une feuille
fendue par l'âge, deux fleurs en bec d'oiseau (spathe gris-vert, crête orange, langue bleue). Pied au centre (le composant l'échelle de 0,9)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
h, r = 0.46, 0.28
prof = [(0.001, 0), (0.5, 0), (0.56, 0.02), (0.8, 0.14), (0.97, 0.38), (1.0, 0.6), (0.92, 0.82), (0.84, 0.93), (0.86, 0.96), (0.93, 1.0), (0.9, 1.02), (0.8, 1.0), (0.78, 0.94), (0.8, 0.88)]
lathe_p('pot', [(a * r, 0.012 + b * h) for a, b in prof], (0, 0, 0), 0xfdf8f2, seg=32)
lathe_p('soucoupe', [(0.001, 0), (0.17, 0), (0.22, 0.012), (0.255, 0.02), (0.22, 0.026), (0.001, 0.026)], (0, 0, 0), 0xe5d8c8, seg=28)
ell('terre', (r * 0.78, h * 0.12, r * 0.78), (0, 0.012 + h * 0.89, 0), 0x4e3a2c, seg=18)
for i in range(5):
    a = i * 1.3
    ell('caillou', (0.03, 0.02, 0.03), (math.cos(a) * 0.14, 0.012 + h * 0.89 + 0.03, math.sin(a) * 0.14), 0xd9c9bd, seg=8)
G, G2, RIB, STEM = 0x58a56a, 0x2f7a50, 0x93c978, 0x3f7a4a
top = 0.012 + h * 0.89 + 0.02
for i in range(9):
    a = i / 9 * math.tau + 0.3
    lean = 0.12 + (i % 3) * 0.1
    hh = 0.62 + (i % 4) * 0.16
    out = Vector((math.cos(a), 0, -math.sin(a)))
    b = Vector((0, top, 0)) + out * 0.04
    tip = b + out * math.sin(lean) * hh + Vector((0, math.cos(lean) * hh, 0))
    link('tige', tuple(b), tuple(tip), 0.013, STEM, r1=0.009, seg=8)
    L, W = 0.5 + (i % 4) * 0.06, 0.17 + (i % 3) * 0.02
    col = G if i % 2 else G2
    pitch = 0.5 + (i % 3) * 0.12
    d1 = out * math.sin(pitch) + Vector((0, math.cos(pitch), 0))
    d2 = out * math.sin(pitch + 0.7) + Vector((0, math.cos(pitch + 0.7), 0))
    paddle(tuple(tip), tuple(d1), L * 0.55, W, col, rib=RIB, th=0.01)
    paddle(tuple(tip + d1.normalized() * L * 0.48), tuple(d2), L * 0.5, W * 0.92, col, rib=RIB, th=0.01)
    if i in (2, 6):
        # deux fleurs : la spathe en bec, la crête orange en éventail, la langue bleue
        fb = b + out * 0.03 + Vector((0, hh * 0.72, 0))
        link('hampe', tuple(b), tuple(fb), 0.009, STEM, seg=6)
        side = out.cross(Vector((0, 1, 0))).normalized()
        place(ell('spathe', (0.025, 0.11, 0.022), (0, 0, 0), 0x6f9a7a, seg=12), tuple(fb + side * 0.08), frame_of(tuple(side + Vector((0, 0.15, 0)))))
        for k in range(3):
            dd = side * 0.4 + Vector((0, 1, 0)) + out * (k - 1) * 0.35
            place(ell('crete', (0.014, 0.07, 0.01), (0, 0, 0), 0xf49a3c if k != 1 else 0xf8b04c, seg=10), tuple(fb + side * 0.06 + dd.normalized() * 0.07), frame_of(tuple(dd)))
        dd = side * 0.6 + Vector((0, 0.8, 0))
        place(ell('langue', (0.01, 0.055, 0.008), (0, 0, 0), 0x6a8ee0, seg=8), tuple(fb + side * 0.1 + dd.normalized() * 0.05), frame_of(tuple(dd)))
n = export(os.path.join(OUT, 'strelitzia_pot.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.15)
print('strelitzia_pot', n, 'faces')

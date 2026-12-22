"""Le guéridon tourné de bois clair du monstera (pied évasé, bulbe, fût, plateau à bord roulé) et son pot rose galbé avec la terre. Dessus, sept tiges arquées et leurs grandes feuilles fendues (limbe, trois lobes de chaque côté, oreilles en cœur, nervure claire), une jeune feuille roulée.
Pied au centre, plateau à 0,48."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
reset()
lathe_p('pied', [(0.001, 0), (0.17, 0), (0.18, 0.014), (0.15, 0.035), (0.08, 0.07), (0.06, 0.1), (0.075, 0.14), (0.05, 0.19), (0.04, 0.3), (0.045, 0.4), (0.08, 0.46), (0.1, 0.48), (0.001, 0.482)], (0, 0, 0), 0xdcb98c, seg=28, kind='wood')
lathe_p('plateau', [(0.001, 0.47), (0.19, 0.47), (0.215, 0.482), (0.225, 0.5), (0.215, 0.518), (0.19, 0.52), (0.001, 0.52)], (0, 0, 0), 0xc29866, seg=28, kind='wood')
h, r, y0 = 0.2, 0.15, 0.515
prof = [(0.001, 0), (0.5, 0), (0.56, 0.02), (0.8, 0.14), (0.97, 0.38), (1.0, 0.6), (0.92, 0.82), (0.84, 0.93), (0.86, 0.96), (0.93, 1.0), (0.9, 1.02), (0.8, 1.0), (0.78, 0.94), (0.8, 0.88)]
lathe_p('pot', [(a * r, y0 + b * h) for a, b in prof], (0, 0, 0), 0xf2bcc6, seg=26)
ell('terre', (r * 0.78, h * 0.12, r * 0.78), (0, y0 + h * 0.89, 0), 0x4e3a2c, seg=16)
top = y0 + h * 0.95
for i in range(7):
    a = i / 7 * math.tau
    lean = 0.35 + (i % 3) * 0.14
    hh = 0.38 + (i % 4) * 0.1
    out = Vector((math.cos(a), 0, -math.sin(a)))
    b = Vector((0, top, 0)) + out * 0.03
    mid = b + out * math.sin(lean) * hh * 0.45 + Vector((0, math.cos(lean) * hh * 0.6, 0))
    tip = b + out * math.sin(lean) * hh + Vector((0, math.cos(lean) * hh, 0))
    sweep('tige', [tuple(b), tuple(mid), tuple(tip)], 0.009, 0x3f8a5a, seg=6, sub=4)
    pitch = 0.95 + (i % 2) * 0.25
    d = out * math.sin(pitch) + Vector((0, math.cos(pitch), 0))
    L = 0.34 + (i % 3) * 0.04
    monstera_leaf(tuple(tip), tuple(d), L, L * 0.95, 0x2f8050 if i % 2 else 0x3a9058, 0x6fbf7e)
# la jeune feuille encore roulée, au centre
link('pousse', (0, top, 0), (0.02, top + 0.3, 0.01), 0.008, 0x3f8a5a, seg=6)
ell('cornet', (0.022, 0.07, 0.022), (0.025, top + 0.34, 0.012), 0x84cf8f, rot=(0, 0, -0.15), seg=12)
n = export(os.path.join(OUT, 'monstera_stand.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.15)
print('monstera_stand', n, 'faces')

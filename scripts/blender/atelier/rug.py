"""Le tapis berbère, épais : laine écrue un peu bosselée aux bords ronds, losanges bruns en relief, petits losanges de terre cuite, galons
aux deux bouts et gros glands noués. Repère : le centre du tapis, au sol (dessus à 0,028)."""
from _lib import *

reset()
W, D, Y = 3.0, 2.25, 0.018
LAINE, BRUN = 0xf2e9da, 0x6a4f3e
o = rbox('laine', (W, 0.03, D), (0, 0.005, 0), LAINE, r=0.012, seg=3)
def bar(a, b, w, c, h=0.012):
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1]))
    o = rbox('raie', ((b - a).length + w * 0.6, h, w), (0, 0, 0), c, r=h * 0.45, seg=2)
    put(o, ((a.x + b.x) / 2, Y + 0.003, (a.z + b.z) / 2), 0, -math.atan2(b.z - a.z, b.x - a.x), 0)
hw, hh = 0.27, 0.86
for i in range(5):
    cx = -1.08 + i * 0.54
    for sx in (-1, 1):
        for sz in (-1, 1):
            bar((cx + sx * hw, 0), (cx, sz * hh), 0.036, BRUN)
    c = (TERRA, OCHRE, PRUSS, OCHRE, TERRA)[i]
    for k, (a, b, col) in enumerate(((0.13, 0.4, c), (0.055, 0.17, LAINE))):
        raw('losange', [(a, 0, 0), (0, 0, b), (-a, 0, 0), (0, 0, -b), (0, 0.007, 0), (0, -0.01, 0)], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [1, 0, 5], [2, 1, 5], [3, 2, 5], [0, 3, 5]], col, (cx, Y + 0.004 + k * 0.004, 0))
    for sz in (-1, 1):
        for k in range(3):
            bar((cx + 0.27 - 0.05 * (k + 1) * 1.0, sz * (0.92 - k * 0.0)), (cx + 0.27 - 0.05 * (k + 1), sz * (0.98)), 0.022, TERRA)
for sx in (-1, 1):
    for x, w, c in ((1.42, 0.04, TERRA), (1.365, 0.02, BRUN)):
        bar((sx * x, -1.08), (sx * x, 1.08), w, c)
    for i in range(19):
        z = -1.08 + i * 0.12
        ell('noeud', (0.028, 0.017, 0.024), (sx * 1.515, 0.014, z), CREAM, seg=8)
        o = lathe('gland', [(0.001, 0), (0.016, 0.005), (0.026, 0.07), (0.022, 0.1), (0.001, 0.108)], (0, 0, 0), CREAM if i % 3 else 0xe3cfae, seg=8)
        warp(o, lambda x, y, zz: (x, y, zz * 0.6))
        place(o, (sx * 1.53, 0.013, z), rot_to((sx, -0.03, 0.12 * math.sin(i * 2.1))))
savev('rug', maxlen=0.24, cap=5600, ao_dist=0.03, ao=0.12, vary=0.05, disp=0.0022, disp_freq=16)

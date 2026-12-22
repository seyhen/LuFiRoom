"""Les sapins de la forêt, hauteur 1, rayon 0,36, pied à l'origine : des jupes à lobes qui retombent, chacune sous son édredon de neige au bord
en vagues, la cime toute blanche. `fir_a` quatre étages, `fir_b` trois, `fir_far` trois et pâle (la forêt lointaine). Posés en série (Batch) par
out/Forest.tsx, qui relit les mêmes lobes pour les boules du sapin de Noël."""
from _lib import *


def fir(name, n, lobes, per, rows, lo, hi, trunk, sl, sh, **kw):
    reset()
    cyl('tronc', 0.045, 0.2, (0, 0.06, 0), trunk, seg=8, r_top=0.035)
    h = {4: 0.31, 3: 0.4}[n]
    y0, y1 = 0.12, 0.985 - h * 1.16
    for i in range(n):
        t = i / (n - 1)
        L = lobes - (2 if t > 0.7 else 0)
        skirt(y0 + (y1 - y0) * t, 0.36 * (1 - t * 0.52), h * (1 + 0.16 * t), L, i * 1.1, lo, hi, L * per, rows, sl, sh, 0.62 - 0.2 * min(1, t * 1.6) + (0.06 if i == n - 1 else 0))
    ell('cime', (0.036, 0.036, 0.036), (0, y1 + h * 1.17, 0), sh, seg=8)
    save(name, polish=True, maxlen=0, edge=0.1, vary=0.06, **kw)


fir('fir_a', 4, 9, 5, 4, 0x2c7458, 0x4aa07c, 0x7a5038, 0xcfdcf2, 0xf5f8ff, ao=0.35, ao_dist=0.12, ao_rays=12)
fir('fir_b', 3, 8, 5, 4, 0x2f7b5e, 0x52a884, 0x7a5038, 0xcfdcf2, 0xf5f8ff, ao=0.35, ao_dist=0.12, ao_rays=12)
fir('fir_far', 3, 7, 3, 3, 0x5d9a86, 0x78ad9b, 0x7a6a68, 0xd9e4f4, 0xeef3fb, ao=0.2, ao_dist=0.12, ao_rays=8)

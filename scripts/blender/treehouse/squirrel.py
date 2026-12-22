"""L'écureuil roux du garde-corps (repère de Creatures.tsx `Squirrel`, avant l'échelle 1,7 : x vers l'avant, y en haut, pieds à
l'origine). Deux modèles : `squirrel` (buste dressé, ventre crème, cuisses, pieds à doigts, pattes de devant qui tiennent un gland,
tête, joues, museau, truffe, yeux brillants, oreilles à pinceaux) et `squirreltail` (le panache, à partir de son pied, qui bat)."""
from _lib import *
RED, RED_D, CREAM, NOSE, TAILC = 0xc8622c, 0x9a4420, 0xf4e2c2, 0x3a2420, 0xd8783c
reset()


def pr(fn, *a, **k):
    """Une forme et son double de l'autre côté (z → -z)."""
    fn(*a, **k)
    a = list(a)
    a[2] = (a[2][0], a[2][1], -a[2][2])
    if 'rot' in k:
        r = k['rot']
        k['rot'] = (-r[0], -r[1], r[2])
    fn(*a, **k)


ell('buste', (0.075, 0.11, 0.068), (0, 0.13, 0), RED, rot=(0, 0, -0.2), seg=24, kind='knit')
ell('dos', (0.06, 0.09, 0.058), (-0.025, 0.15, 0), RED_D, rot=(0, 0, -0.25), seg=20, kind='knit')
ell('ventre', (0.05, 0.085, 0.054), (0.036, 0.12, 0), CREAM, seg=20, kind='knit')
pr(ell, 'cuisse', (0.07, 0.058, 0.04), (-0.01, 0.06, 0.045), RED, seg=18, kind='knit')
pr(ell, 'pied', (0.062, 0.016, 0.026), (0.05, 0.014, 0.05), RED_D, seg=14)
for z in (0.05, -0.05):
    for k in range(3):
        ell('doigt', (0.012, 0.008, 0.007), (0.105, 0.01, z + (k - 1) * 0.011), RED_D, seg=8)
# la tête
ell('tete', (0.066, 0.058, 0.056), (0.035, 0.27, 0), RED, seg=24, kind='knit')
ell('museau', (0.036, 0.03, 0.032), (0.092, 0.253, 0), RED, seg=16)
ell('menton', (0.04, 0.022, 0.04), (0.07, 0.232, 0), CREAM, seg=16)
pr(ell, 'joue', (0.028, 0.024, 0.016), (0.068, 0.248, 0.032), CREAM, seg=12)
ell('truffe', (0.012, 0.01, 0.014), (0.127, 0.258, 0), NOSE, seg=10)
pr(ell, 'oeil', (0.011, 0.013, 0.008), (0.083, 0.288, 0.038), 0x1c1612, seg=12)
pr(ell, 'reflet', (0.003, 0.003, 0.002), (0.088, 0.293, 0.045), 0xffffff, seg=6)
pr(ell, 'sourcil', (0.016, 0.005, 0.008), (0.08, 0.302, 0.036), CREAM, seg=8)
# les oreilles et leurs pinceaux
for s in (1, -1):
    rod('oreille', (0.02, 0.31, 0.03 * s), (0.0, 0.37, 0.036 * s), 0.022, RED, seg=10, r2=0.01)
    ell('oreille_dedans', (0.012, 0.022, 0.006), (0.016, 0.34, 0.044 * s), CREAM, seg=8)
    for k in range(3):
        rod('pinceau', (0.0, 0.36, 0.036 * s), (-0.006 + k * 0.006, 0.4 - k * 0.004, (0.036 + 0.006 * (k - 1)) * s), 0.006, RED_D, seg=6, r2=0.002)
    # les pattes de devant, qui tiennent le gland, et leurs doigts
    rod('bras', (0.055, 0.2, 0.04 * s), (0.105, 0.175, 0.018 * s), 0.019, RED, seg=10, r2=0.013)
    ell('main', (0.016, 0.014, 0.012), (0.11, 0.175, 0.018 * s), RED_D, seg=8)
# le gland
ell('gland', (0.026, 0.034, 0.026), (0.13, 0.17, 0), 0xc99a52, seg=14)
ell('cupule', (0.029, 0.017, 0.029), (0.13, 0.198, 0), 0x7a5a3a, seg=14, kind='knit')
cyl('queue_gland', 0.004, 0.015, (0.13, 0.215, 0), 0x7a5a3a, seg=5)
finish('squirrel', 128)

# le panache, de son pied (le pivot) vers le bout, enroulé au-dessus de la tête : des touffes qui se chevauchent, plus claires dessus
reset()
PTS = [(-0.06, 0.05), (-0.15, 0.1), (-0.2, 0.2), (-0.19, 0.31), (-0.14, 0.4), (-0.07, 0.43), (-0.03, 0.41)]
x0, y0 = PTS[0]
# un panache continu : des boules serrées le long du chemin (quatre entre deux points), qui gonflent au milieu
N = (len(PTS) - 1) * 4
for i in range(N + 1):
    f = i / N * (len(PTS) - 1)
    k = min(len(PTS) - 2, int(f))
    t = f - k
    x = PTS[k][0] + (PTS[k + 1][0] - PTS[k][0]) * t - x0
    y = PTS[k][1] + (PTS[k + 1][1] - PTS[k][1]) * t - y0
    u = i / N
    rr = 0.04 + 0.034 * math.sin(math.pi * min(1, u * 1.15))
    ell('panache', (rr, rr, rr * 0.8), (x, y, 0), RED if i % 3 else TAILC, seg=16, kind='knit')
    if i % 2 == 1:
        # des mèches couchées sur les flancs, plus sombres ou plus claires
        for side in (-1, 1):
            ell('meche', (rr * 0.6, rr * 0.3, rr * 0.25), (x - 0.006, y + 0.006, side * rr * 0.62), RED_D if i % 4 == 1 else TAILC, rot=(0, 0, 0.7 * side), seg=8, kind='knit')
ell('bout', (0.03, 0.026, 0.026), (PTS[-1][0] - x0 + 0.01, PTS[-1][1] - y0 - 0.01, 0), CREAM, seg=12, kind='knit')
finish('squirreltail', 128)

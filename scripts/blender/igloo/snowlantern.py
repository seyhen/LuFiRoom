"""La lanterne de neige au devant de l'île (repère de `SnowLantern`, Outside.tsx) : une pyramide de boules de neige posées en rangs
décalés (un peu cabossées, de tailles inégales), une boule au sommet, la bougie au cœur (sa flamme et sa lueur en TSX), la neige tassée au
pied, deux boules roulées en attente à côté et une moufle oubliée dessus. Le matériau s'allume du dedans le soir (lueur orange en TSX)."""
import os, math, random
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
SNOW_S, CREAM, RED = 0xd2e0ee, 0xe9e2d2, 0xb83a32
reset()
rnd = random.Random(7)
ell('pied', (0.42, 0.04, 0.42), (0, 0.0, 0), SNOW_S, seg=28)
for (n, rr, y, s) in ((9, 0.3, 0.09, 0.1), (7, 0.23, 0.26, 0.095), (5, 0.15, 0.42, 0.085), (3, 0.075, 0.56, 0.075)):
    for i in range(n):
        t = i / n * math.tau + y * 3
        k = 1 + (rnd.random() - 0.5) * 0.14
        ell('boule', (s * k, s * k * 0.94, s * k), (math.cos(t) * rr, y, math.sin(t) * rr), SNOW, rot=(0, rnd.random() * 3, 0), seg=18)
ell('sommet', (0.07, 0.066, 0.07), (0, 0.67, 0), SNOW, seg=16)
cyl('bougie', 0.03, 0.08, (0, 0.04, 0), CREAM, seg=14, bevel=0.006)
ell('coulure', (0.012, 0.02, 0.008), (0.022, 0.06, 0.018), 0xf6efe0, seg=8)
# deux boules roulées en attente, la moufle rouge oubliée sur l'une
ell('attente', (0.11, 0.1, 0.11), (0.48, 0.1, -0.12), SNOW, seg=18)
ell('attente', (0.08, 0.075, 0.08), (0.42, 0.07, 0.16), SNOW, seg=16)
ell('moufle', (0.05, 0.022, 0.035), (0.48, 0.205, -0.12), RED, rot=(0, 0.6, 0), seg=14, kind='knit')
ell('pouce', (0.02, 0.016, 0.016), (0.455, 0.2, -0.08), RED, seg=10, kind='knit')
ell('manchette', (0.025, 0.024, 0.036), (0.53, 0.2, -0.155), CREAM, rot=(0, 0.6, 0), seg=10, kind='knit')
n = export(os.path.join(OUT, 'snowlantern.glb'), bake=BAKE, bake_ao=0.25, normal=0.3, pattern=0.2)
print('snowlantern', n)

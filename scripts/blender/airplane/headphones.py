"""Le casque à réduction de bruit, objet « radio » de la cabine (repère de Headphones.tsx : le point où les coques touchent la tablette
à l'origine, les coques le long de x) : deux coques lilas bombées sur leur tranche, leurs coussins crème moelleux, la plaque et la bague
d'acier au dehors, la fourche et la coulisse d'acier crantée qui montent au serre-tête, le serre-tête en arche et son coussin piqué,
la diode, et le cordon qui file sur la tablette jusqu'à la tablette tactile, sa fiche."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

CUP, CUP_D, CUSH, CUSH_D, BAND, STEEL, CORD, LED = 0xb8a4e6, 0x9e88d6, 0xf0e6d8, 0xd8ccb8, 0x8f7ad2, 0xdde2e8, 0xeae4f4, 0x9fdcc6
reset()
YC = 0.12
for s in (-1, 1):
    k = mark()
    # la coque : un galet tourné, axe y avant rotation (on le couche le long de x)
    lathe('coque', [(0.0001, -0.034), (0.072, -0.034), (0.096, -0.02), (0.104, 0.0), (0.1, 0.02), (0.078, 0.032), (0.04, 0.036), (0.0001, 0.036)], (0, 0, 0), CUP, seg=36)
    cyl('plaque', 0.072, 0.012, (0, 0.04, 0), CUP_D, seg=32)
    torus('bague', 0.056, 0.007, (0, 0.047, 0), STEEL, seg=32, minor=6)
    ell('logo', (0.022, 0.006, 0.022), (0, 0.049, 0), STEEL, seg=14)
    # le coussin, un anneau mou côté oreille, son creux
    torus('coussin', 0.075, 0.03, (0, -0.052, 0), CUSH, seg=36, minor=14, kind='leather')
    cyl('fond', 0.06, 0.012, (0, -0.05, 0), CUSH_D, seg=24, kind='fabric')
    group(k, T(s * 0.18, YC, 0) @ Rz(-s * PI2))
    # la fourche (un U d'acier autour de la coque) et la coulisse crantée qui monte au serre-tête
    tube('fourche', [(s * 0.17, YC + 0.0, -0.105), (s * 0.165, YC + 0.08, -0.1), (s * 0.16, YC + 0.11, 0.0), (s * 0.165, YC + 0.08, 0.1), (s * 0.17, YC + 0.0, 0.105)], 0.01, STEEL, seg=8, kind='metal')
    rbox('coulisse', (0.02, 0.07, 0.03), (s * 0.165, YC + 0.14, 0), STEEL, r=0.009, seg=2, kind='metal')
    for i in range(3):
        rbox('cran', (0.024, 0.006, 0.032), (s * 0.165, YC + 0.12 + i * 0.016, 0), 0xb8bec8, r=0.002, seg=1)
# le serre-tête : une arche, son coussin piqué dessous
pts = [(math.cos(a) * 0.175, YC + 0.16 + math.sin(a) * 0.13, 0) for a in [i / 16 * math.pi for i in range(17)]]
tube('arche', pts, 0.02, BAND, seg=12, steps=3, kind='leather')
pts2 = [(math.cos(a) * 0.162, YC + 0.16 + math.sin(a) * 0.118, 0) for a in [0.55 + i / 10 * (math.pi - 1.1) for i in range(11)]]
tube('coussin_t', pts2, 0.022, CUSH, seg=12, steps=3, kind='leather')
for i in range(5):
    a = 0.75 + i / 4 * (math.pi - 1.5)
    ell('piqure', (0.006, 0.006, 0.018), (math.cos(a) * 0.141, YC + 0.16 + math.sin(a) * 0.1, 0), CUSH_D, seg=8)
ell('diode', (0.008, 0.008, 0.008), (0.205, YC - 0.03, 0.06), LED, seg=8)
# le cordon sur la tablette, sa fiche
tube('cordon', [(-0.18, 0.03, 0.05), (-0.24, 0.012, 0.12), (-0.36, 0.01, 0.1), (-0.46, 0.01, 0.06), (-0.56, 0.01, 0.2), (-0.68, 0.01, 0.17)], 0.008, CORD, seg=7)
cyl('fiche', 0.012, 0.05, (-0.7, 0.012, 0.16), STEEL, rot=(0, 0, PI2), seg=10, kind='metal')
save('headphones', bake=256, normal=0.3, pattern=0.25)

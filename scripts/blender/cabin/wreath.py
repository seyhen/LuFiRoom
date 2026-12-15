"""La couronne de Noël : anneau de sapin fait de rameaux couchés sur deux rangs, baies, pommes de pin, gros nœud canneberge et ses queues, ruban d'accroche.
Origine : le centre de la couronne ; la face regarde +z."""
from _lib import *
reset()
R = 0.33
GREENS = [0x3f9474, 0x58a886, 0x2f7d63]
torus('ame', R, 0.06, (0, 0, 0.02), 0x2f7d63, rot=(PI2, 0, 0), seg=40, minor=10)
for i in range(56):
    a = i / 56 * TAU
    rr = R + (0.05 if i % 2 else -0.05) + (hash(i) - 0.5) * 0.04
    ell('rameau', (0.1, 0.034, 0.05), (math.cos(a) * rr, math.sin(a) * rr, 0.07 + hash(i + 7) * 0.04), GREENS[i % 3], rot=(hash(i + 5) * 0.8, (hash(i + 2) - 0.5) * 0.6, a + PI2 * 0 + (0.5 if i % 4 < 2 else -0.5)), seg=8)
for k, a in enumerate((0.5, 1.35, 2.3, 3.1, 3.9, 5.6, 4.7)):
    for j in range(3):
        rr = R + 0.05 - j * 0.03
        ell('baie', (0.03, 0.03, 0.03), (math.cos(a + j * 0.09) * rr, math.sin(a + j * 0.09) * rr, 0.125), 0xfff4e6 if k % 3 == 2 else 0xd25c72, seg=8)
for a in (1.9, 3.5, 5.2):
    ell('pomme', (0.032, 0.05, 0.032), (math.cos(a) * R, math.sin(a) * R, 0.12), 0x8a5232, rot=(0, 0, a - PI2), seg=8)
for sg in (-1, 1):
    ell('boucle', (0.12, 0.075, 0.045), (sg * 0.1, -R + 0.02, 0.13), 0xd25c72, rot=(0, 0, sg * 0.45), seg=14)
    rbox('queue', (0.07, 0.24, 0.025), (sg * 0.06, -R - 0.13, 0.11), 0xd25c72, r=0.012, rot=(0, 0, sg * 0.25), seg=2)
ell('noeud', (0.055, 0.055, 0.05), (0, -R + 0.01, 0.15), 0xb8475d, seg=12)
rbox('ruban', (0.05, 0.42, 0.02), (0, R + 0.21, 0.01), 0xd25c72, r=0.01, seg=2)
ell('crochet', (0.03, 0.03, 0.03), (0, R + 0.43, 0.02), GOLD, seg=10)
save('wreath', bake=128, normal=0.4, pattern=0.3)

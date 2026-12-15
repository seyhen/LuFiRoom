"""La glacière de la plage : corps turquoise, couvercle blanc, poignées de corde, fermoirs corail, quatre pieds marine ; dessus une serviette
rayée pliée, un flacon de crème solaire couché et des lunettes de soleil. Origine : le centre du pied, face à +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

TURQ, TURQ_D, LINEN, NAVY, CORAL, BUTTER, ROPE, SEAG, CREAM = 0x3fb8b0, 0x2f9a94, 0xf7f1e6, 0x2f4a6b, 0xf08a76, 0xf6d071, 0xd8c49c, 0xa8dccb, 0xf6efe4
reset()
rbox('corps', (0.62, 0.34, 0.38), (0, 0.17, 0), TURQ, r=0.05, seg=5)
rbox('nervure', (0.64, 0.03, 0.4), (0, 0.3, 0), TURQ_D, r=0.012, seg=3)
rbox('couvercle', (0.66, 0.07, 0.42), (0, 0.375, 0), LINEN, r=0.03, seg=5)
rbox('creux', (0.5, 0.012, 0.28), (0, 0.412, 0), 0xe9e0d0, r=0.006, seg=2)
rbox('filet', (0.62, 0.012, 0.012), (0, 0.325, 0.202), SEAG, r=0.004, seg=1)
for s in (-1, 1):
    # poignée de corde : une boucle qui sort du petit côté
    tube('poignee', [(s * 0.31, 0.2, -0.07), (s * 0.37, 0.24, -0.05), (s * 0.385, 0.28, 0.0), (s * 0.37, 0.24, 0.05), (s * 0.31, 0.2, 0.07)], 0.013, ROPE, seg=7, steps=4)
    rbox('fermoir', (0.05, 0.1, 0.014), (s * 0.16, 0.34, 0.2), CORAL, r=0.006, seg=2)
    ell('rivet', (0.008, 0.008, 0.006), (s * 0.16, 0.36, 0.208), 0xfff4e6, seg=8)
    for z in (-0.14, 0.14):
        rbox('pied', (0.06, 0.035, 0.06), (s * 0.27, 0.0175, z), NAVY, r=0.012, seg=3)
# serviette pliée en trois, ses rayures marine en bandes en relief
rbox('serviette', (0.42, 0.045, 0.3), (-0.06, 0.4535, 0.0), CREAM, r=0.02, seg=3, rot=(0, -0.15, 0), kind='fabric')
for i in range(4):
    dx = -0.17 + i * 0.1
    rbox('rayure', (0.034, 0.051, 0.308), (-0.06 + dx * math.cos(0.15), 0.4535, -dx * math.sin(0.15) * -1), NAVY, r=0.012, seg=2, rot=(0, -0.15, 0), kind='fabric')
# crème solaire couchée : flacon corail, bouchon beurre, étiquette
cyl('flacon', 0.034, 0.15, (0.22, 0.447, 0.07), CORAL, rot=(0, 0.5, PI2), seg=16, bevel=0.01)
cyl('bouchon', 0.022, 0.04, (0.22 + 0.095 * math.cos(0.5), 0.447, 0.07 - 0.095 * math.sin(0.5)), BUTTER, rot=(0, 0.5, PI2), seg=12)
# lunettes de soleil : deux verres, un pont, une branche repliée
for x in (-0.145, -0.055):
    torus('monture', 0.032, 0.007, (x, 0.418, 0.16), NAVY, rot=(0, 0.3, 0), seg=18, minor=6)
    cyl('verre', 0.03, 0.006, (x, 0.418, 0.16), 0x56506a, rot=(0, 0.3, 0), seg=16)
bar('pont', (-0.113, 0.418, 0.16), (-0.087, 0.418, 0.16), 0.005, NAVY, seg=6)
save('cooler', bake=128, normal=0.3, pattern=0.2, bake_ao=0.45)

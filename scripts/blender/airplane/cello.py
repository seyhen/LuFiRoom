"""Le violoncelle sanglé sur le siège A de la rangée 2, objet « berceuse » (repère intérieur de Cello.tsx, avant ses deux rotations : la
table d'harmonie regarde +z, la pique à l'origine, la volute en haut) : une caisse aux hanches rondes en érable roux verni (le contour
extrudé à gros congés), la table d'épicéa plus claire et son filet sombre, deux ouïes en f, le chevalet et ses pieds, le cordier d'ébène et
ses boutons, la pique et son bouton, le manche d'érable, la touche d'ébène qui s'avance, le sillet, le cheviller, ses quatre chevilles
et la volute enroulée ; la sangle en travers de la taille et ses deux boucles ; l'archet debout contre le flanc (baguette, hausse,
mèche crème, bouton) ; l'étiquette de bagage sous la volute. Les cordes, qui s'allument quand la berceuse joue, restent dans le TSX."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

VARNISH, VARNISH_D, SPRUCE, PURF, EBONY, MAPLE, MAPLE_D = 0xa4501e, 0x84401a, 0xc06a34, 0x3a1a0c, 0x211a1c, 0xe0b074, 0xc8945a
STEEL, STRAP, BUCKLE, CREAM, NAVY = 0xdde2e8, 0x6a74a0, 0xdfe4ea, 0xfff6ec, 0x31407c
LB = 0.9
HALF = [(0, 0), (0.12, 0.012), (0.22, 0.07), (0.262, 0.19), (0.245, 0.32), (0.19, 0.43), (0.163, 0.5), (0.17, 0.56), (0.2, 0.66), (0.205, 0.77), (0.17, 0.86), (0.11, 0.9), (0, 0.905)]


def outline(scale=1.0):
    pts = HALF[:-1] + [(-x, y) for x, y in reversed(HALF[1:])]
    pts = smooth_closed(pts, 5)
    c = LB / 2
    return [(x * scale, c + (y - c) * scale) for x, y in pts]


reset()
PZ = 0.114
# la caisse : le contour extrudé, ses éclisses ; la table et le fond, un peu plus clairs ; le filet
extrude('caisse', outline(), 0.2, (0, 0, 0), VARNISH, r=0.045, seg=5, kind='wood_v')
extrude('table', outline(0.965), 0.012, (0, 0, 0.098), SPRUCE, r=0.006, seg=2, kind='wood_v')
pts = outline(0.93)
tube('filet', [(x, y, 0.105) for x, y in pts[::2]], 0.0045, PURF, seg=5, closed=True, steps=2)
# les ouïes en f : une fente, deux œils ronds, deux crans
for s in (-1, 1):
    x0 = s * 0.078
    tube('oui', [(x0 - s * 0.012, 0.29, 0.106), (x0 + s * 0.006, 0.36, 0.106), (x0 - s * 0.004, 0.42, 0.106), (x0 + s * 0.01, 0.5, 0.106)], 0.0075, PURF, seg=6)
    ell('oui_o', (0.014, 0.014, 0.006), (x0 - s * 0.014, 0.285, 0.105), PURF, seg=10)
    ell('oui_o', (0.014, 0.014, 0.006), (x0 + s * 0.012, 0.505, 0.105), PURF, seg=10)
    rbox('oui_c', (0.016, 0.005, 0.006), (x0, 0.395, 0.107), PURF, r=0.002, seg=1)
# le chevalet : un pont d'érable à deux pieds et son cœur ajouré
extrude('chevalet', [(-0.08, 0.0), (-0.05, 0.0), (-0.035, 0.025), (0.035, 0.025), (0.05, 0.0), (0.08, 0.0), (0.075, 0.03), (0.05, 0.055), (0.0, 0.062), (-0.05, 0.055), (-0.075, 0.03)], 0.014, (0, 0.4, 0.103), MAPLE, r=0.004, seg=2, rot=(PI2, 0, 0), kind='wood')
ell('chevalet_c', (0.012, 0.009, 0.012), (0, 0.4, 0.135), PURF, seg=8)
# le cordier, ses boutons, le fil qui le tient au bouton de la pique
extrude('cordier', [(-0.032, 0.0), (0.032, 0.0), (0.024, 0.17), (-0.024, 0.17)], 0.016, (0, 0.035, PZ + 0.012), EBONY, r=0.007, seg=3)
for x in (-0.016, 0.016):
    ell('cordier_b', (0.008, 0.008, 0.008), (x, 0.06, PZ + 0.024), BUCKLE, seg=8)
ell('bouton', (0.022, 0.016, 0.022), (0, 0.0, 0.0), EBONY, seg=14)
cyl('pique', 0.008, 0.1, (0, -0.05, 0), STEEL, r_top=0.005, seg=10, kind='metal')
cyl('pique_v', 0.016, 0.02, (0, -0.012, 0), EBONY, seg=12)
# le manche, la touche, le sillet
rbox('manche', (0.055, 0.64, 0.055), (0, 1.1, 0.065), MAPLE, r=0.022, seg=4, kind='wood_v')
ell('talon', (0.04, 0.05, 0.05), (0, 0.8, 0.075), MAPLE_D, seg=14)
extrude('touche', [(-0.04, 0.0), (0.04, 0.0), (0.027, 0.55), (-0.027, 0.55)], 0.022, (0, 0.78, 0.12), EBONY, r=0.006, seg=2, rot=(-0.085, 0, 0))
rbox('sillet', (0.06, 0.014, 0.022), (0, 1.335, 0.08), 0xf0e6d0, r=0.005, seg=2)
# le cheviller, ses quatre chevilles en bouton de trèfle, la volute
rbox('cheviller', (0.064, 0.18, 0.074), (0, 1.43, 0.05), MAPLE, r=0.022, seg=4, kind='wood_v')
rbox('cheviller_c', (0.036, 0.14, 0.02), (0, 1.43, 0.087), PURF, r=0.01, seg=2)
for kk in (0, 1):
    for s in (-1, 1):
        y = 1.395 + kk * 0.07
        cyl('cheville', 0.011, 0.08, (s * 0.065, y, 0.05), EBONY, rot=(0, 0, PI2), seg=10)
        ell('cheville_t', (0.01, 0.024, 0.022), (s * 0.108, y, 0.05), EBONY, seg=12)
pts = []
for i in range(40):
    t = i / 39
    a = t * 2.2 * math.pi
    rr = 0.06 * (1 - 0.72 * t)
    pts.append((0, 1.56 + math.sin(a) * rr, 0.045 + math.cos(a) * rr))
tube('volute', pts, 0.024, MAPLE, seg=10, r_end=0.012, steps=2, kind='wood')
ell('volute_c', (0.03, 0.035, 0.03), (0, 1.56, 0.045), MAPLE_D, seg=14)
# la sangle en travers de la taille, ses boucles
rbox('sangle', (0.6, 0.05, 0.016), (0, 0.52, 0.128), STRAP, r=0.007, seg=2, kind='fabric')
for s in (-1, 1):
    rbox('boucle', (0.05, 0.064, 0.022), (s * 0.27, 0.52, 0.132), BUCKLE, r=0.009, seg=3, kind='metal')
    rbox('boucle_c', (0.026, 0.04, 0.024), (s * 0.27, 0.52, 0.133), STRAP, r=0.006, seg=2)
# l'archet debout contre le flanc : baguette, hausse, mèche, bouton, pointe
bar('baguette', (-0.3, 0.14, 0.13), (-0.325, 1.12, 0.13), 0.008, EBONY, seg=8)
rbox('hausse', (0.026, 0.08, 0.03), (-0.31, 0.14, 0.13), EBONY, r=0.01, seg=3)
ell('hausse_o', (0.008, 0.008, 0.006), (-0.31, 0.14, 0.146), CREAM, seg=8)
cyl('bouton_a', 0.01, 0.03, (-0.3, 0.09, 0.13), BUCKLE, seg=10, kind='metal')
bar('meche', (-0.293, 0.17, 0.13), (-0.313, 1.1, 0.13), 0.005, CREAM, seg=6)
rbox('pointe', (0.022, 0.04, 0.018), (-0.322, 1.13, 0.13), CREAM, r=0.007, seg=2)
# l'étiquette de bagage sous la volute, au bout de son cordon
tube('cordon', [(0.04, 1.52, 0.07), (0.06, 1.48, 0.08), (0.07, 1.45, 0.08)], 0.003, STRAP, seg=5)
rbox('etiquette', (0.1, 0.05, 0.008), (0.075, 1.42, 0.085), CREAM, r=0.008, rot=(0, 0, 0.2), seg=2)
rbox('etiquette_b', (0.1, 0.014, 0.009), (0.072, 1.434, 0.086), NAVY, r=0.005, rot=(0, 0, 0.2), seg=2)
save('cello', bake=512, normal=0.4, pattern=0.3)

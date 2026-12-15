"""Le ukulélé de la plage (l'objet « radio ») : corps en huit de bois miel (face, éclisses, fond), rosace et chevalet, manche, touche sombre
et frettes, tête à chevilles beurre, ruban corail ; debout sur son support de bois flotté. Les quatre cordes restent dans Ukulele.tsx
(elles vibrent). Origine : le pied du support, face à +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

HONEY, HONEY_L, HONEY_D, WOOD, INK, BUTTER, CORAL, DRIFT = 0xdcaa66, 0xeac080, 0xb98a5e, 0xa47445, 0x3a2f38, 0xf6d071, 0xf08a76, 0xc9b49a
reset()
# support de bois flotté : une planche épaisse ronde, une encoche
rbox('support', (0.34, 0.03, 0.2), (0, 0.015, 0), DRIFT, r=0.012, seg=3, kind='wood')
rbox('cale', (0.1, 0.05, 0.05), (0, 0.04, 0.0), 0xa89378, r=0.014, seg=3, kind='wood')
# le corps : contour en huit (demi-largeur par hauteur), extrudé, très arrondi
half = [(0.0, 0.035), (0.09, 0.04), (0.15, 0.09), (0.172, 0.17), (0.17, 0.25), (0.14, 0.31), (0.105, 0.345), (0.108, 0.385), (0.12, 0.44), (0.118, 0.5), (0.09, 0.545), (0.0, 0.555)]
pts = smooth_closed([(x, y) for x, y in half] + [(-x, y) for x, y in reversed(half[1:-1])], 5)
extrude('corps', pts, 0.1, (0, 0.0, 0.0), HONEY, r=0.032, seg=6, kind='wood')
# la table d'harmonie : un peu plus claire, au-dessus du bord (décalée de 0,006)
inner = [(x * 0.88, y * 0.98 + 0.006) for x, y in pts]
extrude('table', inner, 0.012, (0, 0.0, 0.056), HONEY_L, r=0.004, seg=2, kind='wood')
# rosace : ouverture sombre, anneau, filet autour
cyl('trou', 0.052, 0.014, (0, 0.335, 0.064), INK, rot=(PI2, 0, 0), seg=28)
torus('anneau', 0.058, 0.0075, (0, 0.335, 0.064), WOOD, rot=(PI2, 0, 0), seg=28, minor=6, kind='wood')
torus('filet', 0.075, 0.003, (0, 0.335, 0.062), HONEY_D, rot=(PI2, 0, 0), seg=28, minor=4)
# chevalet et sellette
rbox('chevalet', (0.13, 0.026, 0.03), (0, 0.158, 0.066), WOOD, r=0.01, seg=3, kind='wood')
rbox('sellette', (0.1, 0.008, 0.012), (0, 0.17, 0.082), 0xefe3cf, r=0.003, seg=1)
for x in (-0.04, 0.0, 0.04):
    ell('cheville_ch', (0.008, 0.008, 0.008), (x, 0.158, 0.082), 0xefe3cf, seg=8)
# le manche : bois, touche sombre et frettes, sillet
rbox('manche', (0.056, 0.52, 0.044), (0, 0.8, 0.0), WOOD, r=0.016, seg=4, kind='wood_v')
rbox('touche', (0.05, 0.47, 0.014), (0, 0.78, 0.027), INK, r=0.005, seg=2, kind='wood_v')
for i in range(8):
    y = 0.58 + i * 0.058 * (1 - i * 0.02)
    rbox('frette', (0.054, 0.005, 0.005), (0, y, 0.0345), 0xe8c9a0, r=0.002, seg=1, kind='metal')
for x in (-0.012, 0.012):
    ell('point', (0.005, 0.005, 0.003), (x, 0.665, 0.035), 0xefe3cf, seg=6)
rbox('sillet', (0.052, 0.01, 0.012), (0, 1.02, 0.03), 0xefe3cf, r=0.003, seg=1)
# la tête : plaque de bois, chevilles beurre aux quatre coins
rbox('tete', (0.085, 0.16, 0.034), (0, 1.1, 0.0), WOOD, r=0.02, seg=4, kind='wood_v')
for s in (-1, 1):
    for y in (1.06, 1.13):
        cyl('axe', 0.006, 0.05, (s * 0.058, y, 0.0), 0xcbbba0, rot=(0, 0, PI2), seg=8, kind='metal')
        ell('cheville', (0.016, 0.02, 0.012), (s * 0.085, y, 0.0), BUTTER, seg=10)
# le ruban corail noué à la tête
for s in (-1, 1):
    rbox('ruban', (0.05, 0.1, 0.012), (s * 0.03, 0.97, 0.03), CORAL, r=0.005, seg=2, rot=(0, 0, s * 0.5))
ell('noeud', (0.02, 0.02, 0.014), (0, 0.99, 0.034), CORAL, seg=10)
save('ukulele', bake=128, normal=0.4, pattern=0.25, bake_ao=0.45)

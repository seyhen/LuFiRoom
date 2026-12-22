"""Le pouf de cuir de l'oasis et la paire de babouches posée sur le petit tapis, en un seul modèle : le pouf galbé (cuir orange, bandeau crème brodé
de chevrons indigo et terre cuite, liserés piqués, dessus matelassé à pans, bouton creusé), et les deux babouches à pointe relevée (semelle sombre,
semelle intérieure crème, empeigne brodée de points dorés, talon écrasé). Origine : le pied du pouf, (0 ; 0 ; 2,6) de la pièce."""
from _lib import *

LEATHER, LEATHER_D, CREAM, INDIGO, TERRA, GOLD = 0xc4682c, 0x7a3e1c, 0xe6cf9c, 0x2a417d, 0xb5532c, 0xd9a84a

reset()
POUF = [(0.0001, 0.0), (0.2, 0.0), (0.27, 0.025), (0.295, 0.08), (0.3, 0.14), (0.285, 0.2), (0.24, 0.245), (0.15, 0.27), (0.05, 0.268), (0.0001, 0.255)]
o = lathe('pouf', POUF, (0, 0, 0), LEATHER, seg=40, kind='leather')
# les pans du dessus (cuirs cousus en étoile, un sur deux plus sombre)
paint_obj(o, lambda x, y, z: (0xb05a24 if int((math.atan2(z, x) + 4) / (math.tau / 8)) % 2 else None) if y > 0.22 else (LEATHER_D if y < 0.02 else None))
band = lathe('bandeau', [(0.296, 0.095), (0.309, 0.106), (0.311, 0.14), (0.309, 0.172), (0.296, 0.184)], (0, 0, 0), CREAM, seg=40, kind='fabric')
def chevron(x, y, z):
    a = math.atan2(z, x) * 0.311
    k = abs(((a / 0.06) % 2) - 1)
    yy = 0.125 + k * 0.03
    if abs(y - yy) < 0.008:
        return INDIGO
    if abs(y - yy - 0.022) < 0.005 or abs(y - yy + 0.022) < 0.005:
        return TERRA
    return None
paint_obj(band, chevron)
for y, r in ((0.07, 0.293), (0.205, 0.279)):
    torus('lisere', r, 0.009, (0, y, 0), LEATHER_D, seg=40, minor=6, kind='leather')
for k in range(8):  # les coutures des pans du dessus
    t = (k + 0.5) / 8 * math.tau
    tube('couture', [(math.cos(t) * 0.04, 0.268, math.sin(t) * 0.04), (math.cos(t) * 0.14, 0.266, math.sin(t) * 0.14), (math.cos(t) * 0.235, 0.247, math.sin(t) * 0.235)], 0.0045, LEATHER_D, seg=5, steps=3)
torus('couture_ronde', 0.12, 0.0045, (0, 0.27, 0), LEATHER_D, seg=32, minor=4)
ell('bouton', (0.03, 0.016, 0.03), (0, 0.268, 0), LEATHER_D, seg=14)
torus('bouton_creux', 0.034, 0.007, (0, 0.264, 0), 0xa04e1e, seg=18, minor=5)


def babouche(pos, ry):
    i0 = begin()
    o = cyl('semelle', 0.07, 0.024, (0, 0.012, 0), LEATHER_D, seg=28, kind='leather')
    squash(o, 2.5, 1.0, 1.0)
    o = cone('pointe', 0.035, 0.07, (0.2, 0.03, 0), LEATHER, seg=12)
    turn(o, (0, 0, -math.pi / 2 + 0.45))
    o = cyl('interieur', 0.062, 0.006, (-0.035, 0.025, 0), CREAM, seg=24, kind='fabric')
    squash(o, 1.9, 0.95, 1.0)
    ell('empeigne', (0.13, 0.055, 0.07), (0.07, 0.03, 0), LEATHER, seg=24, kind='leather')
    ell('talon', (0.05, 0.016, 0.064), (-0.145, 0.03, 0), LEATHER, seg=14, kind='leather')
    o = torus('ourlet', 0.058, 0.007, (-0.07, 0.034, 0), LEATHER_D, seg=24, minor=5)
    squash(o, 1.45, 1.0, 1.0)
    for k in range(7):  # la broderie dorée de l'empeigne
        a = -0.9 + k * 0.3
        ell('broderie', (0.007, 0.007, 0.007), (0.08 + math.cos(a) * 0.05, 0.07 + math.sin(abs(a)) * -0.012, math.sin(a) * 0.05), GOLD, seg=6)
    end(i0, pos, (0, ry, 0))


i0 = begin()
babouche((0, 0, -0.095), 0.1)
babouche((0.02, 0, 0.095), -0.12)
end(i0, (1.0, 0.016, -0.3), (0, 0.35, 0))
kinds(pouf='leather', bandeau='fabric', semelle='leather', empeigne='leather', talon='leather', interieur='fabric')
print(save('pouf', bake=BK(256)))

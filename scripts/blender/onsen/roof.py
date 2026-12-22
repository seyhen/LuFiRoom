"""L'avant-toit de tuiles de l'aile du ryokan (repère du monde de la pièce ; le pan est penché de -0,32 autour de z, posé en
(-2,35, 3,38, 0,15) comme l'ancien groupe du TSX) : la planche du pan, les tuiles plates, trente et une rangées de tuiles rondes
(marugawara) faites de tuiles qui se chevauchent, leurs tuiles d'about à bouton crème (nokigawara), la planche de rive, les rives
des pignons, le faîtage à deux assises et son cordon, un onigawara à volutes à chaque bout, et les abouts des chevrons sous la lèvre."""
from _lib import *

reset()
SLATE, TILE, TILE_L, CREAM = 0x4c4858, 0x3c3c46, 0x4a4a56, 0xeae4d8
CED, CED_L = 0x4a3428, 0x5d4334
G = Grp((-2.35, 3.38, 0.15), rz=-0.32)


def at(p, rot=(0, 0, 0)):
    return dict(pos=G.p(p), rot=G.r(rot))


rbox('planche', (1.6, 0.1, 6.2), **at((0, 0, 0)), color=CED, r=0.03, seg=3, kind='wood')
rbox('tuiles_plates', (1.6, 0.04, 6.16), **at((0.0, 0.065, 0)), color=TILE, r=0.015, seg=2, kind='stone')
ROWS = [-3.0 + i * 0.2 for i in range(31)]
for i, z in enumerate(ROWS):
    # une rangée : cinq tuiles rondes qui se chevauchent (un seul profil tourné : chaque tuile s'évase vers la lèvre, +x local, et
    # recouvre la suivante d'un bourrelet)
    prof = [(0.0001, -0.8), (0.036, -0.8)]
    for k in range(5):
        y0 = -0.8 + k * 0.32
        prof += [(0.04, y0 + 0.01), (0.043, y0 + 0.2), (0.047, y0 + 0.3), (0.05, y0 + 0.315)]
    prof += [(0.04, 0.8), (0.0001, 0.8)]
    lathe('marugawara', [(r, y) for r, y in prof], **at((0.0, 0.098, z), (0, 0, -PI2)), color=TILE_L if i % 3 else TILE, seg=10, kind='stone')
    # la tuile d'about : un disque ardoise, son bouton crème
    cyl('nokigawara', 0.058, 0.03, **at((0.85, 0.09, z), (0, 0, PI2)), color=SLATE, seg=14, bevel=0.008, kind='stone')
    cyl('bouton', 0.022, 0.018, **at((0.869, 0.09, z), (0, 0, PI2)), color=CREAM, seg=8)
# la planche de rive sous la lèvre et les rives des pignons
rbox('rive', (0.05, 0.16, 6.3), **at((0.83, -0.04, 0)), color=CED_L, r=0.018, seg=3, kind='wood')
for s in (-1, 1):
    rbox('pignon', (1.66, 0.18, 0.06), **at((0, 0.0, s * 3.13)), color=CED_L, r=0.02, seg=3, kind='wood')
# les abouts des chevrons sous la lèvre
for k in range(26):
    z = -3.0 + k * 0.24
    rbox('chevron', (0.3, 0.05, 0.06), **at((0.62, -0.07, z)), color=CED_L, r=0.015, seg=2, kind='wood')
# le faîtage : deux assises plates et le cordon de tuiles rondes
rbox('faitage1', (0.28, 0.06, 6.26), **at((-0.68, 0.09, 0)), color=SLATE, r=0.02, seg=3, kind='stone')
rbox('faitage2', (0.2, 0.05, 6.22), **at((-0.7, 0.14, 0)), color=TILE_L, r=0.018, seg=3, kind='stone')
cyl('cordon', 0.075, 6.22, **at((-0.7, 0.2, 0), (PI2, 0, 0)), color=SLATE, seg=16, bevel=0.02, kind='stone')
for k in range(21):
    torus('cordon_joint', 0.077, 0.01, **at((-0.7, 0.2, -3.0 + k * 0.3), (PI2, 0, 0)), color=TILE, seg=16, minor=5)
# les onigawara : un bloc, un disque à bouton (le blason), et deux volutes qui se redressent
for s in (-1, 1):
    z = s * 3.08
    rbox('oni', (0.22, 0.2, 0.16), **at((-0.7, 0.27, z)), color=SLATE, r=0.06, seg=4, kind='stone')
    cyl('oni_blason', 0.06, 0.02, **at((-0.7, 0.28, z + s * 0.085), (PI2, 0, 0)), color=TILE_L, seg=16, bevel=0.008)
    cyl('oni_bouton', 0.025, 0.02, **at((-0.7, 0.28, z + s * 0.1), (PI2, 0, 0)), color=CREAM, seg=12, bevel=0.007)
    for d in (-1, 1):
        torus('oni_volute', 0.045, 0.022, **at((-0.7 + d * 0.07, 0.4, z), (PI2, 0, 0)), color=SLATE, seg=16, minor=8, kind='stone')
    ell('oni_tete', (0.06, 0.05, 0.06), **at((-0.7, 0.43, z)), color=CREAM, seg=14)
save('roof', bake=512)

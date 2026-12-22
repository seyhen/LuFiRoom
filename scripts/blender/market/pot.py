"""La marmite de bouillon sur son réchaud (le corps fixe) : couronne de fonte à trois pattes et manette, grand faitout d'acier ouvert (paroi, bord roulé,
paroi intérieure, fond), le bouillon doré dedans à 4 cm sous le bord avec ses yeux de gras et deux rondelles de poireau, une frette sombre et deux anses
rivetées, une coulure de bouillon séchée sur la panse, le couvercle debout contre la panse (poignée de bois), la louche en travers, le tuyau de gaz.
Repère du groupe `pot` du TSX (pied du réchaud au sol du groupe). Les bulles et la vapeur restent en TSX (le bouillon est à y = 0,07 + 0,40)."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
STEEL, STEEL_D, IRON, BROTH, FAT, WOOD_D, WOOD_P, RED, SCAL, LEEK = 0xa5b0c2, 0x4b5568, 0x2c2838, 0xc98a3c, 0xe8b860, 0x4e3128, 0xd8a878, 0xd6334f, 0x6fcf6a, 0xeef3d8
R, H, B0 = 0.27, 0.44, 0.07
BROTH_Y = B0 + H - 0.04
reset()
# le réchaud : couronne, trois pattes qui portent la marmite, manette rouge sur le devant
lathe('rechaud', [(0.0001, 0.0), (0.22, 0.0), (0.225, 0.02), (0.205, 0.06), (0.17, 0.068), (0.12, 0.05), (0.0001, 0.05)], (0, 0, 0), IRON, seg=32, kind='metal')
band('rechaud-bague', 0.214, 0.01, 0.035, STEEL_D, seg=32, minor=6)
for i in range(3):
    a = i / 3 * math.tau + 0.4
    rbox('patte', (0.05, 0.03, 0.08), (math.cos(a) * 0.19, 0.072, math.sin(a) * 0.19), IRON, r=0.012, rot=(0, -a, 0), kind='metal')
cyl('manette-axe', 0.012, 0.05, (0, 0.035, 0.235), STEEL, rot=(math.pi / 2, 0, 0), seg=8)
cyl('manette', 0.03, 0.03, (0, 0.035, 0.265), RED, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.008)
rbox('manette-ergot', (0.05, 0.012, 0.012), (0, 0.035, 0.282), 0xf0e6d0, r=0.005, seg=2)
# le faitout ouvert, la frette, le fond un peu brûlé (cerne sombre au pied)
vessel('faitout', R * 0.96, R, H, 0.012, (0, B0, 0), STEEL, seg=40, kind='metal', lip=0.014)
band('cerne', R * 0.962, 0.008, B0 + 0.02, STEEL_D, seg=40, minor=6)
band('frette', R * 0.985, 0.013, B0 + 0.15, STEEL_D, seg=40, minor=8)
band('frette2', R * 0.995, 0.009, B0 + H - 0.06, STEEL_D, seg=40, minor=6)
# le bouillon, ses yeux de gras, deux rondelles de poireau
ri = R - 0.012 - 0.002
cyl('bouillon', ri, 0.012, (0, BROTH_Y - 0.006, 0), BROTH, seg=40)
for i, (x, z, rr) in enumerate(((0.06, -0.05, 0.022), (-0.09, 0.04, 0.016), (0.02, 0.11, 0.013), (-0.04, -0.12, 0.018), (0.13, 0.06, 0.012))):
    ell('gras', (rr, 0.004, rr), (x, BROTH_Y + 0.002, z), FAT, seg=10)
for x, z in ((-0.12, -0.08), (0.1, -0.13)):
    torus('poireau', 0.02, 0.008, (x, BROTH_Y + 0.004, z), LEEK, rot=(math.pi / 2, 0, 0), seg=14, minor=6)
    cyl('poireau-coeur', 0.012, 0.006, (x, BROTH_Y + 0.003, z), SCAL, seg=10)
# la coulure séchée sur la panse, côté caméra
sweep('coulure', [(0.17, B0 + H + 0.005, 0.2), (0.175, B0 + H - 0.06, 0.205), (0.18, B0 + H - 0.14, 0.2)], 0.008, BROTH, r1=0.012, seg=6, sub=4)
# deux anses rivetées
for s in (-1, 1):
    m = mark()
    torus('anse', 0.05, 0.013, (0, 0, 0), STEEL_D, rot=(0, 0, 0), seg=18, minor=8)
    group(m, (s * (R + 0.035), B0 + H - 0.05, 0), Rx(math.pi / 2))
    for dz in (-0.045, 0.045):
        ell('rivet', (0.012, 0.012, 0.012), (s * (R + 0.004), B0 + H - 0.05, dz), STEEL_D, seg=8)
# le couvercle, debout contre la panse côté client, poignée de bois vers nous
LA, LT, LR = 0.8, 0.25, 0.235
c = Vector((math.sin(LA) * (R + 0.02 + LR * math.sin(LT)), LR * math.cos(LT) + 0.012, math.cos(LA) * (R + 0.02 + LR * math.sin(LT))))
m = mark()
lathe('couvercle', [(0.0001, -0.012), (0.235, -0.012), (0.24, 0.0), (0.2, 0.012), (0.08, 0.024), (0.0001, 0.026)], (0, 0, 0), STEEL, seg=36, kind='metal')
band('couvercle-bord', 0.236, 0.008, -0.006, STEEL_D, seg=36, minor=6)
cyl('couvercle-pied', 0.03, 0.02, (0, 0.034, 0), WOOD_D, seg=12)
ell('couvercle-bouton', (0.045, 0.03, 0.045), (0, 0.055, 0), WOOD_D, seg=14)
group(m, tuple(c), Ry(LA) @ Rx(math.pi / 2 - LT))
# la louche : cuilleron trempé dans le bouillon, manche appuyé sur le bord
m = mark()
link('louche-manche', (-0.08, BROTH_Y + 0.02, 0), (0.36, BROTH_Y + 0.155, 0), 0.012, WOOD_P, seg=10)
link('louche-col', (-0.1, BROTH_Y + 0.01, 0), (-0.06, BROTH_Y + 0.03, 0), 0.01, STEEL, seg=8)
lathe('louche-cuilleron', [(0.0001, -0.03), (0.035, -0.024), (0.055, -0.01), (0.06, 0.0), (0.0001, 0.0)], (-0.11, BROTH_Y + 0.006, 0), STEEL, seg=16)
ell('louche-bout', (0.016, 0.016, 0.016), (0.365, BROTH_Y + 0.157, 0), RED, seg=10)
group(m, (0, 0, 0), Ry(-0.7))
# le tuyau d'arrivée du gaz, qui part vers le devant du comptoir, et son collier
sweep('tuyau', [(0.08, 0.03, 0.2), (0.1, 0.03, 0.4), (0.18, 0.028, 0.6)], 0.022, IRON, seg=10, sub=5)
m = mark()
band('collier', 0.027, 0.008, 0.0, STEEL, seg=14, minor=5)
group(m, (0.093, 0.03, 0.32), Rx(math.pi / 2) @ Rz(0.1))
print('pot', export(os.path.join(OUT, 'pot.glb'), bake=BAKE), 'faces')

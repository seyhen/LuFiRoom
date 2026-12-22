"""L'aquarium du marchand de koï (le corps fixe, repère du groupe `aquarium` du TSX : la grande vitre vers +z) : tréteau de bois sombre (plateau, pieds,
entretoises, étagère, tablier), pompe à air et boîte de nourriture sur l'étagère, platine, poteaux d'angle et cadre du haut de la cuve, rampe de
lumière, gravier, galets, pierre à air, herbes rubanées, filtre suspendu et son bec, tuyau d'air. Le verre, l'eau, le fond peint, la planche du
marchand, les poissons et les bulles restent en TSX."""
import math, random
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD_D, IRON, RED, ROCK, GRAVEL, WEED, WEED_D, CREAM, TEAL = 0x4e3128, 0x2c2838, 0xd6334f, 0x8c9aa6, 0xc8b898, 0x58c878, 0x3a9a5a, 0xf0e6d0, 0x2f9a98
GY, SURF = 0.69, 0.84
random.seed(3)
reset()
rbox('plateau', (0.92, 0.04, 0.44), (0, 0.44, 0), WOOD_D, r=0.012, kind='wood')
for x in (-0.4, 0.4):
    for z in (-0.18, 0.18):
        cyl('pied', 0.028, 0.42, (x, 0.21, z), WOOD_D, r_top=0.024, seg=12, kind='wood_v')
    rbox('entretoise', (0.024, 0.026, 0.34), (x, 0.3, 0), WOOD_D, r=0.008, kind='wood')
rbox('etagere', (0.84, 0.025, 0.36), (0, 0.14, 0), WOOD_D, r=0.01, kind='wood')
rbox('tablier', (0.78, 0.1, 0.02), (0, 0.37, 0.205), WOOD_D, r=0.008, kind='wood')
# la pompe et la boîte de nourriture
rbox('pompe', (0.1, 0.06, 0.07), (0.25, 0.195, 0), IRON, r=0.02)
ell('pompe-pied', (0.012, 0.006, 0.012), (0.21, 0.162, 0.025), IRON, seg=6)
cyl('pompe-sortie', 0.009, 0.04, (0.25, 0.235, 0), IRON, seg=8)
cyl('boite', 0.052, 0.07, (-0.22, 0.1825, 0.04), RED, seg=18, bevel=0.008)
cyl('boite-couvercle', 0.056, 0.018, (-0.22, 0.232, 0.04), WOOD_D, seg=18, bevel=0.005)
band('boite-bande', 0.053, 0.008, 0.18, CREAM, pos=(-0.22, 0, 0.04), seg=18, minor=5)
# la cuve : platine, poteaux, cadre, rampe
rbox('platine', (0.88, 0.02, 0.44), (0, 0.47, 0), IRON, r=0.008)
for x in (-0.42, 0.42):
    for z in (-0.2, 0.2):
        rbox('poteau', (0.03, 0.42, 0.03), (x, GY, z), IRON, r=0.008)
for z in (-0.2, 0.2):
    rbox('cadre', (0.88, 0.025, 0.03), (0, 0.9125, z), IRON, r=0.008)
for x in (-0.42, 0.42):
    rbox('cadre', (0.03, 0.025, 0.43), (x, 0.9125, 0), IRON, r=0.008)
rbox('rampe', (0.86, 0.03, 0.09), (0, 0.938, -0.155), IRON, r=0.012)
rbox('rampe-lampe', (0.8, 0.008, 0.05), (0, 0.921, -0.155), 0xe8fbff, r=0.003, seg=1)
# le fond : gravier, galets, pierre à air, herbes
rbox('gravier', (0.81, 0.05, 0.37), (0, 0.505, 0), GRAVEL, r=0.02, kind='stone')
for i in range(40):
    ell('grain', (0.012, 0.007, 0.012), (random.uniform(-0.38, 0.38), 0.53, random.uniform(-0.16, 0.16)), random.choice((0xa89878, 0xe0d0b0, 0x8c8070)), seg=6)
for (x, z, s, c) in ((-0.26, 0.08, (0.085, 0.075, 0.07), ROCK), (0.17, -0.1, (0.07, 0.09, 0.06), 0x9aa4b0), (0.32, 0.11, (0.055, 0.05, 0.05), 0x7c8a96)):
    ell('galet', s, (x, 0.525, z), c, seg=14, kind='stone')
cyl('pierre-air', 0.02, 0.026, (-0.2, 0.543, -0.1), ROCK, seg=10, bevel=0.006, kind='stone')
for (px, pz, n, face) in ((-0.31, -0.1, 7, 1.26), (0.31, -0.12, 6, -1.2), (-0.04, -0.14, 5, 0.2)):
    for i in range(n):
        ry = face + (i - (n - 1) / 2) * 0.42
        ln = 0.17 + ((i * 53) % 10) * 0.012
        tilt = 0.1 + ((i * 37) % 10) * 0.02
        d = Vector((math.sin(ry) * math.sin(tilt + 0.25), math.cos(tilt), math.cos(ry) * math.sin(tilt + 0.25)))
        b = Vector((px, 0.525, pz))
        sweep('herbe', [tuple(b), tuple(b + Vector((0, ln * 0.5, 0)) + d * ln * 0.1), tuple(b + Vector((0, ln * 0.9, 0)) + d * ln * 0.45)], 0.009, WEED if i % 2 else WEED_D, r1=0.004, seg=5, sub=4, kind='knit')
# le filtre suspendu, sur la vitre de droite
rbox('filtre', (0.07, 0.2, 0.13), (0.475, 0.83, 0), IRON, r=0.02)
rbox('filtre-pont', (0.14, 0.02, 0.1), (0.43, 0.95, 0), IRON, r=0.008)
place(rbox('filtre-bec', (0.07, 0.012, 0.07), (0, 0, 0), IRON, r=0.005, seg=2), (0.37, 0.93, 0), eul(0, 0, -0.18))
cyl('filtre-prise', 0.01, 0.36, (0.385, 0.74, 0.07), IRON, seg=8)
cyl('filtre-crepine', 0.024, 0.05, (0.385, 0.57, 0.07), ROCK, seg=12, bevel=0.006)
for k in range(3):
    band('crepine-fente', 0.025, 0.004, 0.555 + k * 0.015, IRON, pos=(0.385, 0, 0.07), seg=12, minor=4)
sweep('tuyau-air', [(0.25, 0.225, 0), (0.27, 0.28, -0.12), (0.29, 0.36, -0.195), (0.3, 0.45, -0.224), (0.31, 0.9, -0.224), (0.31, 0.945, -0.2), (0.3, 0.9, -0.182), (0.3, 0.56, -0.182), (0.14, 0.546, -0.15), (-0.2, 0.548, -0.1)], 0.0065, IRON, seg=6, sub=4)
print('aquarium', export(os.path.join(OUT, 'aquarium.glb'), bake=BAKE), 'faces')

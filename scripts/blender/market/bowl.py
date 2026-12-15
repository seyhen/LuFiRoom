"""Un bol de ramen : bol blanc à liseré rouge et pied, bouillon doré, nid de nouilles, deux chashu, œuf mollet coupé en deux, narutomaki,
pousses de bambou, nori, oignon vert, baguettes et cuillère de porcelaine. Pied au sol (y = 0), rayon 0,15 ; le TSX pose la vapeur. Échelle 1,35 en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
BOWL, RED, BROTH, NOODLE, PORK, PORK_E, EGG, YOLK, NARU, BAMBOO, NORI, SCAL, WOOD = 0xf6f0e4, 0xd6334f, 0xc98a3c, 0xf2d88a, 0xe9a890, 0xb06a4a, 0xfff4dc, 0xf6a828, 0xff8aa0, 0xd8a878, 0x1d2b24, 0x6fcf6a, 0xe8c090
reset()
lathe('bol', [(0.0001, 0.0), (0.06, 0.0), (0.075, 0.01), (0.1, 0.03), (0.14, 0.075), (0.155, 0.11), (0.15, 0.118), (0.138, 0.112), (0.11, 0.085), (0.0001, 0.06)], (0, 0, 0), BOWL, seg=32, bevel=0.004)
band('liseré', 0.152, 0.009, 0.1, RED, seg=32, minor=6)
band('liseré-bas', 0.082, 0.007, 0.018, RED, seg=24, minor=6)
cyl('bouillon', 0.134, 0.008, (0, 0.096, 0), BROTH, seg=28)
ell('nouilles', (0.1, 0.045, 0.095), (0, 0.108, 0), NOODLE, seg=18)
for i in range(6):
    a = i / 6 * math.tau
    torus('mèche', 0.03, 0.007, (math.cos(a) * 0.05, 0.14, math.sin(a) * 0.05), NOODLE, rot=(math.pi / 2, 0, a), seg=14, minor=6)
for s in (-1, 1):
    place(cyl('chashu', 0.052, 0.012, (0, 0, 0), PORK, seg=16, bevel=0.003), (-0.075, 0.13 + (0.008 if s > 0 else 0), s * 0.04), eul(0, s * 0.3, 0.35))
    place(cyl('chashu-gras', 0.052, 0.005, (0, 0, 0), PORK_E, seg=16), (-0.075, 0.14 + (0.008 if s > 0 else 0), s * 0.04), eul(0, s * 0.3, 0.35))
for i in range(2):
    ell('oeuf', (0.036, 0.028, 0.026), (0.07, 0.135, 0.03 - i * 0.055), EGG, rot=(0.2, 0, -0.25), seg=14)
    ell('jaune', (0.02, 0.016, 0.016), (0.07, 0.15, 0.03 - i * 0.055), YOLK, rot=(0.2, 0, -0.25), seg=12)
place(cyl('naruto', 0.036, 0.01, (0, 0, 0), EGG, seg=18, bevel=0.003), (0, 0.145, -0.085), eul(0.45, 0, 0))
place(torus('naruto-spirale', 0.02, 0.005, (0, 0, 0), NARU, rot=(math.pi / 2, 0, 0), seg=14, minor=6), (0, 0.15, -0.088), eul(0.45, 0, 0))
for i in range(3):
    place(rbox('bambou', (0.05, 0.014, 0.014), (0, 0, 0), BAMBOO, r=0.005, seg=2), (i * 0.02, 0.15 + i * 0.004, 0.085 - i * 0.012), eul(0, 0.3 + i * 0.5, 0))
place(rbox('nori', (0.06, 0.07, 0.008), (0, 0, 0), NORI, r=0.003, seg=2), (0.02, 0.17, 0.125), eul(-0.3, 0, 0.1))
for i in range(9):
    a = i * 2.3
    r = 0.03 + (i % 3) * 0.02
    torus('oignon', 0.009, 0.004, (math.cos(a) * r + 0.02, 0.155, math.sin(a) * r), SCAL, rot=(math.pi / 2, 0, 0), seg=10, minor=5)
for k, z in enumerate((0.0, 0.02)):
    link('baguette', (-0.07, 0.162 + k * 0.004, 0.14 + z - 0.1), (0.2, 0.17 + k * 0.004, -0.14 + z + 0.06), 0.005, WOOD, seg=5)
link('cuillère-manche', (-0.14, 0.116, 0.07), (-0.05, 0.13, 0.15), 0.007, BOWL, seg=6)
ell('cuillère', (0.035, 0.014, 0.025), (-0.04, 0.125, 0.13), BOWL, seg=12)
print('bowl', export(os.path.join(OUT, 'bowl.glb'), bake=BAKE), 'faces')

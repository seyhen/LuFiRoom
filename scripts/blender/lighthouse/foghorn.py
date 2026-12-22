"""La corne de brume (fixe : elle vibre en bloc dans le TSX) : une platine de fonte boulonnée au mur, la cuve d'air marine à dôme
et ses deux colliers de laiton, son manomètre, le robinet et le tuyau qui monte à la corne, le grand pavillon de laiton épais qui
s'évase vers la pièce (trois bagues, une lèvre roulée, creux dedans), et le levier de manœuvre. La corde qui pend et les ondes
restent dans Foghorn.tsx. Origine : le pied de la corne sur le mur (HORN)."""
from _lib import *
reset()
cyl('platine', 0.27, 0.05, (-0.02, 0, 0), IRON, rot=(0, 0, PI2), seg=32, bevel=0.015, kind='metal')
for k in range(6):
    a = k / 6 * TAU
    ell('boulon', (0.014, 0.022, 0.022), (0.008, math.sin(a) * 0.21, math.cos(a) * 0.21), IRON_L, seg=8, kind='metal')
# la cuve
cyl('cuve', 0.16, 0.5, (0.14, -0.4, 0), NAVY, seg=28, bevel=0.03, kind='metal')
ell('dome', (0.158, 0.11, 0.158), (0.14, -0.15, 0), NAVY, seg=24, kind='metal')
ell('fond', (0.158, 0.06, 0.158), (0.14, -0.65, 0), NAVY_D, seg=24, kind='metal')
for y in (-0.56, -0.24):
    torus('collier', 0.165, 0.018, (0.14, y, 0), BRASS_D, seg=28, minor=6, kind='metal')
rbox('patte', (0.16, 0.05, 0.06), (0.06, -0.24, 0), IRON, r=0.015, seg=2, kind='metal')
# le manomètre, sur le devant de la cuve
cyl('mano', 0.06, 0.04, (0.14, -0.38, 0.17), BRASS, rot=(PI2, 0, 0), seg=18, bevel=0.008, kind='metal')
cyl('mano_f', 0.048, 0.01, (0.14, -0.38, 0.19), CREAM, rot=(PI2, 0, 0), seg=18)
rbox('mano_a', (0.006, 0.04, 0.004), (0.15, -0.37, 0.196), RED, r=0.002, seg=1, rot=(0, 0, -0.6))
# le tuyau et son robinet, de la cuve au pied du pavillon
tube('tuyau', [(0.14, -0.08, 0), (0.14, -0.02, 0), (0.1, 0.0, 0)], 0.028, BRASS_D, seg=10, kind='metal')
cyl('robinet', 0.04, 0.05, (0.14, -0.05, 0), BRASS, seg=12, bevel=0.008, kind='metal')
rbox('volant', (0.1, 0.012, 0.02), (0.14, -0.05, 0.06), RED, r=0.005, seg=2)
# le pavillon : épais, creux, trois bagues et une lèvre roulée
with grp((0.05, 0, 0), rz=-0.1):
    with grp(rz=-PI2):
        N = 22
        outer = [(0.06 + 0.28 * (i / N) ** 2.3, i / N) for i in range(N + 1)]
        inner = [(0.046 + 0.27 * (i / N) ** 2.3, i / N) for i in range(N, -1, -1)]
        lathe('pavillon', [(0.0001, 0.0)] + outer + inner + [(0.0001, 0.02)], (0, 0, 0), BRASS, seg=36, kind='metal')
        torus('levre', 0.335, 0.022, (0, 1.0, 0), BRASS, seg=40, minor=8, kind='metal')
        for y in (0.18, 0.5, 0.82):
            torus('bague', 0.06 + 0.28 * y ** 2.3 + 0.006, 0.014, (0, y, 0), BRASS_D, seg=32, minor=6, kind='metal')
        lathe('embout', [(0.0001, -0.06), (0.075, -0.06), (0.08, -0.02), (0.065, 0.02), (0.0001, 0.02)], (0, 0, 0), BRASS_D, seg=20, kind='metal')
# le levier de manœuvre
rbox('levier', (0.05, 0.28, 0.04), (0.14, 0.05, 0.2), IRON, r=0.015, seg=3, rot=(0, 0, 0.3), kind='metal')
ell('poignee', (0.03, 0.04, 0.03), (0.1, 0.18, 0.2), RED, seg=10)
cyl('pivot', 0.02, 0.08, (0.14, -0.02, 0.17), BRASS_D, rot=(PI2, 0, 0), seg=10, kind='metal')
save('foghorn', bake=256, normal=0.4, pattern=0.25, bake_ao=0.35)

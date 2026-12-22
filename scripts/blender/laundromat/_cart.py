"""Le chariot à linge : cadre de tube chromé sur quatre roulettes, sac de toile bleue suspendu au cerceau (le linge bombe par-dessus),
tablette du bas, barre de penderie en haut. Les cintres et les vêtements (Garment) restent dans le TSX. Repère de Props.tsx (Cart)."""
import math, os
from _lib import *

CH, CANVAS, CANVAS_L, RUBBER, GRIP = 0xeef3f6, 0x4f78b0, 0x5b84bb, 0x2b3237, 0xf6d77a
PI2 = math.pi / 2
reset()
for sx in (-1, 1):
    for sz in (-1, 1):
        x, z = sx * 0.24, sz * 0.36
        cyl('montant', 0.016, 1.5, (x, 0.82, z), CH, seg=12, kind='metal')
        ell('bout', (0.018, 0.018, 0.018), (x, 1.57, z), CH, seg=10)
        # la roulette : fourche, roue, moyeu
        rbox('chape', (0.05, 0.03, 0.06), (x, 0.082, z), CH, r=0.01, seg=3, kind='metal')
        for s in (-1, 1):
            rbox('joue', (0.04, 0.05, 0.01), (x, 0.055, z + s * 0.022), CH, r=0.004, seg=2, kind='metal')
        cyl('roue', 0.04, 0.026, (x, 0.04, z), RUBBER, rot=(PI2, 0, 0), seg=16, bevel=0.006)
        cyl('moyeu', 0.014, 0.034, (x, 0.04, z), CH, rot=(PI2, 0, 0), seg=10)
# la barre de penderie : deux longerons, une traverse, des poignées de caoutchouc jaune
for s in (-1, 1):
    cyl('longeron', 0.016, 0.72, (s * 0.24, 1.56, 0), CH, rot=(PI2, 0, 0), seg=12, kind='metal')
    cyl('poignee', 0.022, 0.16, (s * 0.24, 1.56, 0.26), GRIP, rot=(PI2, 0, 0), seg=12, bevel=0.004)
cyl('traverse', 0.018, 0.48, (0, 1.56, 0), CH, rot=(0, 0, PI2), seg=12, kind='metal')
# le cerceau du sac et la tablette du bas
for s in (-1, 1):
    cyl('cerceau_x', 0.01, 0.7, (s * 0.235, 0.66, 0), CH, rot=(PI2, 0, 0), seg=8, kind='metal')
    cyl('cerceau_z', 0.01, 0.48, (0, 0.66, s * 0.355), CH, rot=(0, 0, PI2), seg=8, kind='metal')
rbox('tablette', (0.46, 0.02, 0.7), (0, 0.16, 0), CH, r=0.01, seg=3, kind='metal')
rbox('bord_t', (0.47, 0.03, 0.02), (0, 0.175, 0.355), CH, r=0.008, seg=3, kind='metal')
# le sac de toile : un gros coussin souple, son ourlet roulé, ses sangles sur le cerceau
rbox('sac', (0.43, 0.5, 0.67), (0, 0.41, 0), CANVAS, r=0.11, seg=6, kind='fabric')
ell('ourlet', (0.2, 0.04, 0.31), (0, 0.655, 0), CANVAS_L, seg=22)
for s in (-1, 1):
    rbox('sangle', (0.05, 0.1, 0.012), (s * 0.228, 0.62, 0.0), CANVAS_L, r=0.004, seg=2)
# le linge qui bombe
ell('serviette', (0.18, 0.09, 0.24), (0, 0.64, 0.05), 0x9fe0c4, seg=20, kind='fabric')
ell('drap', (0.12, 0.06, 0.1), (0.04, 0.72, -0.16), 0xf4a6c6, seg=16, kind='fabric')
ell('blanc', (0.1, 0.055, 0.11), (-0.06, 0.74, 0.17), 0xf7f7f2, seg=16, kind='fabric')
ell('rouleau', (0.09, 0.05, 0.07), (0.0, 0.7, 0.0), 0xf6d77a, seg=14, kind='fabric')
# la poche plaquée sur le flanc +x, son fil clair
rbox('poche', (0.016, 0.2, 0.28), (0.217, 0.4, 0), CANVAS_L, r=0.006, seg=2, kind='fabric')
for dy in (-0.1, 0.1):
    rbox('couture', (0.004, 0.008, 0.28), (0.2265, 0.4 + dy, 0), 0xe8eef6, r=0.002, seg=1)
for dz in (-0.14, 0.14):
    rbox('couture', (0.004, 0.2, 0.008), (0.2265, 0.4, dz), 0xe8eef6, r=0.002, seg=1)
n = export(os.path.join(OUT, 'cart.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.4, pattern=0.35)
print('cart', n)

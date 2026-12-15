"""Le coffre en planches sous la fenêtre : corps, couvercle (dessus plat à 0,71 pour le tourne-disque), planches en relief de tons variés, pentures de fer
et rivets, coins, serrure, moraillon, poignée de corde. Origine : le pied au centre (TSX à x = 1,9, z = -2,7) ; la façade regarde +z."""
from _lib import *
reset()
IRON, BRASS = 0x4a3a3f, 0xe9b948
rbox('corps', (1.4, 0.64, 0.72), (0, 0.32, 0), BEAM, r=0.1, seg=5, kind='wood')
rbox('couvercle', (1.46, 0.1, 0.78), (0, 0.66, 0), 0xe2b08b, r=0.05, seg=5, kind='wood')
rbox('socle', (1.44, 0.08, 0.76), (0, 0.04, 0), LOG, r=0.03, seg=3, kind='wood')
TONES = [0xb9794f, 0xa86a44, 0xc58a5e, 0xb07048]
for i, y in enumerate((0.165, 0.305, 0.445, 0.585)):
    rbox('planche_av', (1.38, 0.124, 0.024), (0, y, 0.36), TONES[i], r=0.012, seg=2, kind='wood_v')
    rbox('planche_flanc', (0.024, 0.124, 0.7), (0.7, y, 0), TONES[(i + 2) % 4], r=0.012, seg=2, kind='wood_v')
for x, z in ((-0.62, 0.3), (0.62, 0.3), (-0.62, -0.3), (0.62, -0.3)):
    rbox('pied', (0.14, 0.06, 0.14), (x, 0.03, z), LOG, r=0.025, seg=2, kind='wood')
for x in (-0.43, 0.43):
    rbox('penture', (0.08, 0.56, 0.025), (x, 0.36, 0.366), IRON, r=0.01, seg=2, kind='metal')
    rbox('penture_h', (0.08, 0.1, 0.025), (x, 0.66, 0.395), IRON, r=0.01, seg=2, kind='metal')
    for y in (0.16, 0.33, 0.5):
        ell('rivet', (0.02, 0.02, 0.012), (x, y, 0.382), BRASS, seg=10)
for x, y in ((-0.6, 0.55), (0.6, 0.55), (-0.6, 0.14), (0.6, 0.14)):
    rbox('coin', (0.09, 0.09, 0.03), (x, y, 0.372), BRASS, r=0.012, seg=2, kind='metal')
rbox('platine', (0.17, 0.16, 0.025), (0, 0.47, 0.37), BRASS, r=0.02, seg=3, kind='metal')
rbox('trou', (0.026, 0.05, 0.02), (0, 0.45, 0.382), 0x3d2c30, r=0.009, seg=2)
ell('trou_r', (0.018, 0.018, 0.012), (0, 0.48, 0.382), 0x3d2c30, seg=10)
rbox('moraillon', (0.07, 0.13, 0.022), (0, 0.6, 0.4), BRASS, r=0.012, seg=2, kind='metal')
rbox('plaque_poignée', (0.025, 0.1, 0.22), (0.712, 0.44, 0), IRON, r=0.01, seg=2, kind='metal')
torus('poignée', 0.075, 0.017, (0.745, 0.41, 0), 0xf0c897, rot=(0, 0, PI2), seg=18, minor=6)
save('chest', bake=256, normal=0.4, pattern=0.15, bake_ao=0.3)

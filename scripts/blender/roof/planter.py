"""La jardinière de teck du parapet : quatre pieds, parois de planches à clairevoie, montants d'angle, sangles de fer, liseré sur le bord,
terre et cailloux, une étiquette plantée. 1,9 x 0,48 x 0,44, pieds au sol, devant vers +z. La terre arrive à y = 0,46 (les plantes restent en TSX)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
T1, T2, T3, TD = 0xa8754a, 0xb98558, 0x946440, 0x5e3f2a
STEEL = 0x2e2c34
reset()
L, D = 1.9, 0.44
for x in (-L / 2 + 0.12, L / 2 - 0.12):
    for z in (-D / 2 + 0.07, D / 2 - 0.07):
        rbox('pied', (0.1, 0.06, 0.1), (x, 0.03, z), TD, r=0.025, seg=3, kind='wood')
rbox('fond', (L - 0.06, 0.05, D - 0.06), (0, 0.075, 0), TD, r=0.02, seg=3, kind='wood')
# les planches de chaque long côté : quatre, avec un jeu qui laisse voir le sombre du dedans
for z in (D / 2 - 0.02, -D / 2 + 0.02):
    for i in range(4):
        y = 0.12 + i * 0.1
        rbox('planche', (L - 0.1, 0.088, 0.04), (0, y + 0.044, z), (T1, T2, T1, T3)[i], r=0.02, seg=3, kind='wood')
# les bouts : trois planches debout
for s in (-1, 1):
    for i in range(3):
        rbox('bout', (0.04, 0.4, 0.12), (s * (L / 2 - 0.02), 0.31, -0.15 + i * 0.15), (T2, T1, T3)[i], r=0.02, seg=3, kind='wood')
# les montants d'angle, qui dépassent un peu en haut
for x in (-L / 2 + 0.03, L / 2 - 0.03):
    for z in (-D / 2 + 0.03, D / 2 - 0.03):
        rbox('montant', (0.07, 0.43, 0.07), (x, 0.265, z), TD, r=0.025, seg=3, kind='wood')
# le rebord : un liseré sur les quatre côtés
for z in (D / 2 - 0.01, -D / 2 + 0.01):
    rbox('rebord', (L + 0.02, 0.04, 0.07), (0, 0.46, z), T2, r=0.02, seg=3, kind='wood')
for s in (-1, 1):
    rbox('rebord_b', (0.07, 0.04, D - 0.1), (s * (L / 2 - 0.005), 0.46, 0), T2, r=0.02, seg=3, kind='wood')
# deux sangles de fer qui font le tour (devant, derrière), avec leurs vis
for x in (-0.62, 0.62):
    for z in (D / 2 + 0.005, -D / 2 - 0.005):
        rbox('sangle', (0.06, 0.4, 0.02), (x, 0.28, z), STEEL, r=0.008, seg=2, kind='metal')
        for y in (0.15, 0.42):
            ell('vis', (0.014, 0.014, 0.01), (x, y, z + (0.012 if z > 0 else -0.012)), 0x55525e, seg=8)
# la terre, ses cailloux, une étiquette plantée au bout
rbox('terre', (L - 0.12, 0.05, D - 0.1), (0, 0.435, 0), 0x5a4030, r=0.02, seg=3)
for x, z, r, c in ((-0.8, 0.08, 0.04, 0x9a9eb0), (-0.35, -0.1, 0.03, 0xb0b6c8), (0.3, 0.1, 0.035, 0x9a9eb0), (0.85, -0.08, 0.03, 0xb0b6c8), (-0.05, 0.13, 0.025, 0x8e94b0)):
    ball('caillou', r, (x, 0.46, z), c, seg=10, sy=0.6)
rbox('tige', (0.012, 0.16, 0.006), (-0.85, 0.54, 0.14), 0xd8c8a4, r=0.003, seg=2)
rbox('etiquette', (0.07, 0.05, 0.008), (-0.85, 0.63, 0.14), 0xf3e6c8, r=0.006, seg=2)
n = export(os.path.join(OUT, 'planter.glb'), bake=BAKE, bake_ao=0.35, normal=0.6, pattern=0.4)
print('planter', n, 'faces')

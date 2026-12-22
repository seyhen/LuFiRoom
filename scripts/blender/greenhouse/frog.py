"""La grenouille chanteuse, sans sa gorge (qui gonfle en TSX) : origine sous le ventre, le museau vers +x. Un corps trapu et lisse, une
tête large, de gros yeux saillants (bille dorée, pupille noire, reflet), une raie claire sur le dos, des taches, les pattes avant
posées, les pattes arrière repliées avec cuisse, genou et pied palmé à doigts ronds. Couleurs de sommets."""
import os
from _plants import *
reset()
FR, FR_D, BELLY = 0x6fae4e, 0x4e8a3a, 0xe8f0b8
ell('corps', (0.075, 0.05, 0.065), (0, 0.045, 0), FR)
ell('tete', (0.055, 0.04, 0.06), (0.06, 0.06, 0), FR)
ell('ventre', (0.065, 0.03, 0.05), (0.01, 0.028, 0), BELLY)
ell('raie', (0.06, 0.012, 0.012), (0.0, 0.092, 0), 0x9ccf6a, rot=(0, 0, 0.15))
for (x, z, r) in ((-0.03, 0.035, 0.012), (0.015, -0.04, 0.01), (-0.045, -0.025, 0.009), (0.0, 0.045, 0.008)):
    ell('tache', (r, r * 0.5, r), (x, 0.088 - abs(z) * 0.4, z), FR_D, seg=10)
for s in (-1, 1):
    ell('oeil_b', (0.024, 0.024, 0.024), (0.075, 0.093, s * 0.035), FR, seg=14)
    ell('oeil', (0.017, 0.017, 0.017), (0.085, 0.1, s * 0.039), 0xd8aa4a, seg=14)
    ell('pupille', (0.008, 0.009, 0.009), (0.098, 0.103, s * 0.042), 0x1a1a1a, seg=10)
    ell('reflet', (0.003, 0.003, 0.003), (0.1, 0.11, s * 0.04), 0xffffff, seg=6)
    ell('narine', (0.003, 0.002, 0.003), (0.112, 0.075, s * 0.012), FR_D, seg=6)
    # patte avant : bras, main posée
    link('bras', (0.06, 0.04, s * 0.045), (0.085, 0.01, s * 0.06), 0.011, FR, seg=8)
    ell('main', (0.018, 0.006, 0.014), (0.092, 0.006, s * 0.062), FR_D, seg=8)
    # patte arrière repliée : cuisse, jambe, pied palmé vers l'avant
    ell('cuisse', (0.045, 0.026, 0.022), (-0.03, 0.035, s * 0.06), FR, rot=(0, s * 0.3, 0.2), seg=12)
    link('jambe', (-0.05, 0.02, s * 0.075), (0.0, 0.012, s * 0.085), 0.012, FR, seg=8)
    ell('pied', (0.035, 0.006, 0.02), (0.03, 0.006, s * 0.085), FR_D, seg=10)
    for k in range(3):
        ell('doigt', (0.006, 0.005, 0.006), (0.062, 0.006, s * (0.075 + k * 0.01)), FR_D, seg=6)
print('frog', export(os.path.join(OUT, 'frog.glb'), bake=0, polish=True, ao=0.35, ao_rays=12, ao_dist=0.04, edge=0.1, vary=0.04, maxlen=0), 'faces')

"""La lanterne de jardin, sans la vitre qui s'allume (en TSX) : origine au sol. Trois pieds en griffe de fonte, une cloche, une colonne
cannelée et ses bagues de laiton, une cage de laiton (plateau, quatre montants, chapiteau), un toit en pavillon à quatre pans arrondis
et sa frise, un fleuron et l'anneau de suspension ; dedans la bougie sur sa soucoupe, une coulure de cire."""
import os
from _lib import *
reset()
for i in range(3):
    a = i * math.tau / 3
    c, s = math.cos(a), math.sin(a)
    tube('griffe', [(c * 0.04, 0.12, s * 0.04), (c * 0.12, 0.08, s * 0.12), (c * 0.2, 0.03, s * 0.2)], 0.022, IRON_D, seg=8, steps=4, kind='metal', r_end=0.016)
    ell('ongle', (0.03, 0.02, 0.03), (c * 0.21, 0.02, s * 0.21), IRON_D, seg=10, kind='metal')
lathe('cloche', [(0.001, 0.05), (0.08, 0.05), (0.085, 0.07), (0.06, 0.12), (0.045, 0.16), (0.04, 0.17), (0.001, 0.17)], (0, 0, 0), IRON_D, seg=20, kind='metal')
cyl('colonne', 0.03, 0.98, (0, 0.65, 0), IRON, r_top=0.024, seg=16, kind='metal')
for k in range(8):
    a = k * math.tau / 8
    link('cannelure', (math.cos(a) * 0.03, 0.2, math.sin(a) * 0.03), (math.cos(a) * 0.024, 1.1, math.sin(a) * 0.024), 0.006, 0x3a6a56, seg=5)
for y, r in ((0.2, 0.042), (0.5, 0.04), (1.12, 0.05)):
    torus('bague', r, 0.012, (0, y, 0), BRASS, seg=20, minor=6, kind='metal')
# la cage
rbox('plateau', (0.27, 0.03, 0.27), (0, 1.16, 0), BRASS, r=0.012, seg=3, kind='metal')
for sx in (-1, 1):
    for sz in (-1, 1):
        cyl('montant', 0.011, 0.34, (sx * 0.115, 1.34, sz * 0.115), 0xd8aa4a, seg=8, kind='metal')
        ell('perle', (0.016, 0.016, 0.016), (sx * 0.115, 1.175, sz * 0.115), BRASS, seg=8)
rbox('chapiteau', (0.31, 0.035, 0.31), (0, 1.525, 0), BRASS, r=0.014, seg=3, kind='metal')
# le toit en pavillon : quatre pans arrondis, une frise de perles au bord
lathe('toit', [(0.001, 1.54), (0.25, 1.54), (0.24, 1.565), (0.06, 1.68), (0.03, 1.7), (0.001, 1.7)], (0, 0, 0), IRON_D, rot=(0, PI / 4, 0), seg=4, bevel=0.02, kind='metal')
for k in range(12):
    t = k / 12
    side = int(t * 4)
    f = t * 4 - side
    corners = [(0.17, 0.17), (-0.17, 0.17), (-0.17, -0.17), (0.17, -0.17)]
    (x0, z0), (x1, z1) = corners[side], corners[(side + 1) % 4]
    ell('frise', (0.014, 0.014, 0.014), (x0 + (x1 - x0) * f, 1.55, z0 + (z1 - z0) * f), BRASS, seg=8)
ell('fleuron', (0.032, 0.036, 0.032), (0, 1.73, 0), BRASS, seg=14, kind='metal')
torus('anneau', 0.03, 0.008, (0, 1.79, 0), BRASS, rot=(PI / 2, 0, 0), seg=16, minor=6, kind='metal')
# la bougie
lathe('soucoupe', [(0.001, 0), (0.04, 0), (0.048, 0.01), (0.044, 0.014), (0.001, 0.008)], (0, 1.175, 0), CREAM, seg=18)
cyl('bougie', 0.022, 0.12, (0, 1.245, 0), 0xf6efdc, seg=16)
ell('coulure', (0.008, 0.03, 0.006), (0.021, 1.28, 0.006), 0xf6efdc, seg=8)
link('meche', (0, 1.305, 0), (0, 1.315, 0), 0.002, 0x2a2420, seg=4)
print('lantern', export(os.path.join(OUT, 'lantern.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')

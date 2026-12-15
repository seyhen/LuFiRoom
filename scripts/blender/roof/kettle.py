"""Le barbecue boule : cuve noire, couvercle émaillé rouille, trois pieds évasés avec roulettes, cendrier, tablette de teck sur consoles,
poignée, évent, bouton de laiton, bouteille de sauce, crochets. Pied au sol, la tablette part vers +x, la poignée est côté +z."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
STEEL, STEEL_L, RUST, RUST_D, TEAK, TEAK_L, BRASS = 0x2e2c34, 0x45424e, 0xb4573a, 0x9a4630, 0xa8754a, 0xbf8a5a, 0xd9b25a
reset()
for i in range(3):
    a = i / 3 * math.tau + 0.5
    c, s = math.cos(a), math.sin(a)
    link('pied', (c * 0.3, 0.52, s * 0.3), (c * 0.4, 0.04, s * 0.4), 0.02, STEEL, seg=8)
    if i != 1:
        ell('roue', (0.04, 0.04, 0.03), (c * 0.4, 0.04, s * 0.4), STEEL_L, seg=10)
    else:
        ell('patin', (0.035, 0.02, 0.035), (c * 0.4, 0.015, s * 0.4), STEEL_L, seg=10)
cyl('anneau', 0.3, 0.03, (0, 0.36, 0), STEEL_L, seg=28, bevel=0.01, kind='metal')
cyl('cendrier', 0.27, 0.025, (0, 0.33, 0), STEEL, seg=28, bevel=0.008, kind='metal')
# la cuve et le couvercle, en bols tournés
lathe('cuve', [(0.001, 0.4), (0.12, 0.405), (0.26, 0.44), (0.33, 0.53), (0.35, 0.62), (0.345, 0.66), (0.001, 0.66)], (0, 0, 0), STEEL, seg=36, kind='metal')
lathe('lanterne', [(0.34, 0.655), (0.36, 0.665), (0.36, 0.685), (0.34, 0.695), (0.34, 0.655)], (0, 0, 0), STEEL_L, seg=36, kind='metal')
lathe('couvercle', [(0.35, 0.69), (0.35, 0.74), (0.31, 0.83), (0.2, 0.93), (0.08, 0.975), (0.001, 0.98)], (0, 0, 0), RUST, seg=36, kind='metal')
lathe('event', [(0.001, 0.98), (0.07, 0.975), (0.07, 0.995), (0.001, 1.0)], (0, 0, 0), STEEL, seg=18, kind='metal')
cyl('evtige', 0.013, 0.07, (0, 1.03, 0), BRASS, seg=8)
ell('bouton', (0.03, 0.03, 0.03), (0, 1.075, 0), BRASS, seg=10)
# la poignée en arc, devant (+z), sur deux supports
for x in (-0.11, 0.11):
    rbox('support', (0.03, 0.05, 0.06), (x, 0.84, 0.36), STEEL, r=0.012, seg=3)
sweep('poignee', [(-0.11, 0.84, 0.385), (-0.12, 0.88, 0.43), (0.0, 0.89, 0.45), (0.12, 0.88, 0.43), (0.11, 0.84, 0.385)], 0.015, STEEL_L, seg=8, sub=5)
rbox('cendre_l', (0.1, 0.03, 0.03), (0.0, 0.47, 0.34), STEEL_L, r=0.012, seg=3)
# la tablette de teck sur deux consoles, ses crochets, la bouteille de sauce, une pince
rbox('tablette', (0.4, 0.035, 0.24), (0.52, 0.58, 0), TEAK, r=0.014, seg=3, kind='wood')
for z in (-0.07, 0.07):
    link('console', (0.34, 0.52, z), (0.6, 0.555, z), 0.014, STEEL, seg=6)
rbox('rebord', (0.4, 0.03, 0.02), (0.52, 0.6, 0.11), TEAK_L, r=0.008, seg=2, kind='wood')
cyl('sauce', 0.032, 0.11, (0.62, 0.652, 0.0), 0xb83a2a, seg=14, bevel=0.01)
cyl('sauce_c', 0.016, 0.04, (0.62, 0.727, 0.0), 0xf3e6c8, seg=10)
rbox('pince', (0.2, 0.012, 0.02), (0.46, 0.607, -0.04), STEEL_L, r=0.005, seg=2, rot=(0, 0.2, 0))
rbox('spatule', (0.1, 0.01, 0.06), (0.43, 0.606, 0.0), STEEL_L, r=0.004, seg=2)
n = export(os.path.join(OUT, 'kettle.glb'), bake=BAKE, bake_ao=0.35, normal=0.4, pattern=0.3)
print('kettle', n, 'faces')

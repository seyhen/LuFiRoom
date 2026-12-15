"""Le réchaud de camp sur sa planchette : brûleur à pieds évasés, trois pattes, casserole d'acier cabossée OUVERTE (la neige qui fond dedans, la
cuillère de bois), son couvercle appuyé debout, l'anse, la cartouche de gaz bleue et son tuyau, la boîte d'allumettes, une tache de suie.
La flamme et la vapeur restent en TSX (flamme à y = 0,17 au-dessus du brûleur). Pied de la planchette au sol, face avant +z."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
GAS, WOOD_P = 0x2f6fb0, 0x8a5a3a
reset()
rbox('planchette', (0.5, 0.04, 0.4), (0, 0.02, 0), WOOD, r=0.015, seg=4, kind='wood')
rbox('cale', (0.46, 0.012, 0.03), (0, 0.044, -0.15), 0x6a4128, r=0.005, seg=2, kind='wood')
# le brûleur : pied évasé, col, coupelle (tourné)
lathe('bruleur', [(0.0001, 0.04), (0.09, 0.04), (0.092, 0.052), (0.075, 0.07), (0.062, 0.1), (0.068, 0.128), (0.078, 0.14), (0.05, 0.142), (0.0001, 0.138)], (0, 0, 0), STEEL, seg=28, bevel=0.003, kind='metal')
cyl('tete', 0.05, 0.02, (0, 0.15, 0), STEEL_D, seg=20, bevel=0.004, kind='metal')
for i in range(3):
    a = i / 3 * math.tau + 0.3
    rbox('patte', (0.14, 0.012, 0.022), (math.cos(a) * 0.085, 0.178, math.sin(a) * 0.085), STEEL_D, r=0.005, seg=2, rot=(0, -a, 0), kind='metal')
# la casserole : ouverte, 0,15 de rayon en haut, 0,16 de haut, posée sur les pattes (fond à y = 0,19)
PY = 0.19
lathe('casserole', [(0.0001, 0.0), (0.139, 0.0), (0.15, 0.16), (0.1425, 0.16), (0.132, 0.014), (0.0001, 0.014)], (0, PY, 0), STEEL_D, seg=36, bevel=0.004, kind='metal')
torus('bord', 0.1465, 0.009, (0, PY + 0.16, 0), STEEL, seg=36, minor=8, kind='metal')
# des bosses et la suie sur le flanc, côté caméra
ell('bosse', (0.035, 0.022, 0.006), (0.075, PY + 0.07, 0.146), 0x4a525a, seg=10)
ell('suie', (0.09, 0.05, 0.01), (0.0, PY + 0.03, 0.141), 0x23282d, seg=12)
# la neige qui fond : un lit plein sous le bord, avec une bosse
cyl('neige', 0.134, 0.02, (0, PY + 0.12, 0), SNOW, seg=28, bevel=0.006)
ell('neige_b', (0.09, 0.03, 0.08), (-0.03, PY + 0.14, 0.02), SNOW, seg=14)
ell('neige_c', (0.05, 0.022, 0.045), (0.06, PY + 0.135, -0.03), 0xe6eef8, seg=10)
# le couvercle appuyé debout contre le fond de la casserole (côté fond), sa poignée
LC = Vector((0.0, 0.485, -0.204)); R = eul(1.0, 0, 0)
def lid(o, loc):
    return place(o, tuple(LC + R @ Vector(loc)), R)
lid(cyl('couvercle', 0.155, 0.015, (0, 0, 0), STEEL, seg=32, bevel=0.004, kind='metal'), (0, 0, 0))
lid(ell('dome', (0.14, 0.03, 0.14), (0, 0, 0), STEEL, seg=24, kind='metal'), (0, 0.005, 0))
lid(ell('prise', (0.028, 0.028, 0.028), (0, 0, 0), STEEL_D, seg=10), (0, 0.04, 0))
# l'anse en arc, passée dans deux œillets
pts = [(0.165 * math.cos(a), PY + 0.15 + 0.115 * math.sin(a) * 1.0, 0.165 * 0.0 + 0.0) for a in ()]
sweep('anse', [(-0.158, PY + 0.14, 0.0), (-0.15, PY + 0.24, 0.0), (-0.07, PY + 0.3, 0.0), (0.07, PY + 0.3, 0.0), (0.15, PY + 0.24, 0.0), (0.158, PY + 0.14, 0.0)], 0.007, STEEL_D, seg=8, sub=5, kind='metal')
for s in (-1, 1):
    ell('oeillet', (0.014, 0.014, 0.014), (s * 0.152, PY + 0.14, 0.0), STEEL, seg=8)
# la cuillère de bois dans la casserole
link('cuillere', (-0.12, PY + 0.07, 0.07), (-0.02, PY + 0.34, 0.02), 0.012, 0xc89a62, r1=0.01, seg=8)
ell('cuilleron', (0.02, 0.03, 0.012), (-0.115, PY + 0.07, 0.072), 0xc89a62, seg=10)
# la cartouche de gaz bleue, son collet, son embout, et le tuyau jusqu'au brûleur
cx, cz = 0.2, 0.08
lathe('cartouche', [(0.0001, 0.04), (0.04, 0.04), (0.052, 0.048), (0.054, 0.06), (0.054, 0.152), (0.05, 0.166), (0.036, 0.176), (0.022, 0.181), (0.02, 0.189), (0.0001, 0.189)], (cx, 0, cz), GAS, seg=24, bevel=0.002, kind='metal')
cyl('bague', 0.056, 0.04, (cx, 0.1, cz), PAPER, seg=24, bevel=0.003)
cyl('valve', 0.016, 0.03, (cx, 0.2, cz), STEEL_D, seg=10, kind='metal')
sweep('tuyau', [(cx, 0.205, cz), (cx - 0.05, 0.22, cz - 0.03), (0.11, 0.2, 0.06), (0.06, 0.17, 0.03)], 0.01, 0x2a2a2e, seg=8, sub=5)
# la boîte d'allumettes ouverte et trois allumettes
rbox('boite', (0.07, 0.02, 0.045), (-0.17, 0.055, 0.12), RUST, r=0.004, seg=2, rot=(0, 0.4, 0))
rbox('tiroir', (0.066, 0.006, 0.034), (-0.17, 0.067, 0.12), PAPER, r=0.002, seg=2, rot=(0, 0.4, 0))
for i in range(3):
    rbox('allumette', (0.05, 0.004, 0.004), (-0.1 + i * 0.01, 0.048, 0.17 - i * 0.012), 0xe8d3a0, r=0.001, seg=1, rot=(0, 0.2 * i, 0))
n = export(os.path.join(OUT, 'stove.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.4)
print('stove', n)

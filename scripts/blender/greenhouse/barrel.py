"""Le tonneau d'eau de pluie, sans l'eau ni le filet (en TSX, eau à y = 0,76) : origine au pied. Vingt douves de chêne bombées, de
teintes un peu différentes, séparées par de vraies rainures, le bord qui se roule vers l'intérieur ; quatre cerceaux de fer rivetés de
laiton, une bonde de bois, une louche de cuivre accrochée au bord, la descente de gouttière en fonte le long du poteau avec ses colliers,
son coude et sa goulotte au-dessus du tonneau, et une flaque de mousse au pied."""
import os
from _lib import *
import bmesh
from mathutils import Vector
from gummy import _mesh_obj, _keep
reset()
BH, WATER = 0.9, 0.76
def rAt(y):
    return 0.385 + 0.085 * math.sin(math.pi * min(1, max(0, (y + 0.06) / (BH + 0.12)))) ** 0.9 * (1 + 0.02 * y)
NS = 20
TINTS = [0xc4985f, 0xb88a52, 0xcca468, 0xbe9058]
for k in range(NS):
    a0 = math.tau * k / NS + 0.012
    a1 = math.tau * (k + 1) / NS - 0.012
    bm = bmesh.new()
    NY, NA = 14, 4
    out, inn = [], []
    for j in range(NY + 1):
        y = BH * j / NY
        r = rAt(y)
        out.append([bm.verts.new(T2B @ Vector((math.cos(a) * r, y, math.sin(a) * r))) for a in [a0 + (a1 - a0) * i / NA for i in range(NA + 1)]])
        r2 = r - 0.03
        inn.append([bm.verts.new(T2B @ Vector((math.cos(a) * r2, max(y, 0.04), math.sin(a) * r2))) for a in [a0 + (a1 - a0) * i / NA for i in range(NA + 1)]])
    for j in range(NY):
        for i in range(NA):
            bm.faces.new((out[j][i], out[j][i + 1], out[j + 1][i + 1], out[j + 1][i]))
            bm.faces.new((inn[j][i + 1], inn[j][i], inn[j + 1][i], inn[j + 1][i + 1]))
    for i in range(NA):
        bm.faces.new((out[NY][i], out[NY][i + 1], inn[NY][i + 1], inn[NY][i]))
        bm.faces.new((inn[0][i], inn[0][i + 1], out[0][i + 1], out[0][i]))
    for j in range(NY):
        bm.faces.new((out[j][0], out[j + 1][0], inn[j + 1][0], inn[j][0]))
        bm.faces.new((inn[j][NA], inn[j + 1][NA], out[j + 1][NA], out[j][NA]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _keep(_mesh_obj('douve', bm), TINTS[k % 4], 0.008, 2, 'wood_v')
# le fond intérieur (sous l'eau), une ombre sombre entre les douves
cyl('fond', rAt(0.05) - 0.03, 0.02, (0, 0.04, 0), 0x6e4c30, seg=40)
lathe('ame', [(rAt(0.02) - 0.012, 0.01), (rAt(BH / 2) - 0.012, BH / 2), (rAt(BH - 0.02) - 0.012, BH - 0.02)], (0, 0, 0), 0x5a3e28, seg=48)
# les cerceaux et leurs rivets
for i, y in enumerate((0.07, 0.2, 0.7, 0.83)):
    hh = 0.034 if i % 3 == 0 else 0.026
    r = rAt(y)
    lathe('cerceau', [(r - 0.004, y - hh), (r + 0.012, y - hh), (r + 0.018, y - hh * 0.5), (r + 0.018, y + hh * 0.5), (r + 0.012, y + hh), (r - 0.004, y + hh)], (0, 0, 0), IRON_D, seg=56, kind='metal')
    if i % 3 == 0:
        for n in range(8):
            a = n * math.tau / 8 + i * 0.2
            ell('rivet', (0.01, 0.01, 0.01), (math.cos(a) * (r + 0.02), y, math.sin(a) * (r + 0.02)), BRASS, seg=8)
# la bonde de bois, face à la caméra
a = PI / 4
r = rAt(0.35)
cyl('bonde', 0.035, 0.03, (math.cos(a) * (r + 0.01), 0.35, math.sin(a) * (r + 0.01)), 0x8a6240, rot=(0, -a, PI / 2), seg=14, kind='wood')
# la louche de cuivre accrochée au bord
lx, lz, lr = 0.34, 0.3, 0.7
link('manche', (lx - 0.14, BH + 0.12, lz - 0.02), (lx + 0.04, BH + 0.0, lz + 0.03), 0.008, 0xd8aa4a, seg=8, kind='metal')
lathe('bol', [(0.001, 0), (0.025, 0.004), (0.04, 0.025), (0.044, 0.05), (0.04, 0.048), (0.034, 0.028), (0.02, 0.012), (0.001, 0.008)], (lx - 0.17, BH + 0.08, lz - 0.03), 0xd8aa4a, rot=(0.3, 0, 0.4), seg=18, kind='metal')
# la gouttière : descente le long du poteau, colliers, coude, goulotte (le filet d'eau en TSX part de (-0,02 ; 1,22 ; -0,02))
cyl('descente', 0.035, 2.4, (-0.38, 2.6, -0.42), IRON_D, seg=14, kind='metal')
for y in (1.45, 2.3, 3.2):
    torus('collier', 0.04, 0.01, (-0.38, y, -0.42), BRASS, seg=16, minor=6, kind='metal')
    rbox('patte', (0.03, 0.03, 0.08), (-0.38, y, -0.47), BRASS, r=0.01, seg=2, kind='metal')
ell('coude', (0.042, 0.042, 0.042), (-0.38, 1.4, -0.42), IRON_D, seg=14, kind='metal')
link('dauphin', (-0.38, 1.4, -0.42), (-0.03, 1.3, -0.03), 0.035, IRON_D, seg=14, kind='metal')
ell('coude2', (0.04, 0.04, 0.04), (-0.03, 1.3, -0.03), IRON_D, seg=12, kind='metal')
cyl('goulotte', 0.045, 0.09, (-0.02, 1.25, -0.02), BRASS, r_top=0.03, seg=16, kind='metal')
# la mousse et l'humidité au pied
for k, a in enumerate((0.6, 1.4, 2.4, 3.9)):
    ell('mousse', (0.09, 0.025, 0.05), (math.cos(a) * 0.43, 0.015, math.sin(a) * 0.43), 0x6f9a5e, rot=(0, -a, 0), seg=10)
print('barrel', export(os.path.join(OUT, 'barrel.glb'), bake=512, bake_ao=0.35, normal=0.6, pattern=0.4), 'faces')

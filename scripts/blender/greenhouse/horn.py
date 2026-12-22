"""Le pavillon du phonographe (origine : le col, axe +y ; le TSX le couche vers la caméra et le fait vibrer) : une corolle de laiton
à huit pans martelés, des nervures de rivets entre les pans, un col qui s'emboîte, un bord roulé épais."""
import os
from _lib import *
import bmesh
from mathutils import Vector
reset()
PROF = [(0.03, 0), (0.04, 0.06), (0.06, 0.14), (0.09, 0.24), (0.14, 0.36), (0.21, 0.46), (0.29, 0.54), (0.36, 0.6), (0.375, 0.615)]
# la corolle : un profil tourné, gonflé entre les nervures (huit pans)
def r_at(y):
    for (r0, y0), (r1, y1) in zip(PROF, PROF[1:]):
        if y <= y1:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return PROF[-1][0]
bm = bmesh.new()
NA, NY = 64, 26
rows = []
for j in range(NY + 1):
    y = 0.615 * j / NY
    r = r_at(y)
    ring = []
    for i in range(NA):
        a = math.tau * i / NA
        bulge = 1 + 0.035 * abs(math.sin(4 * a)) * min(1, y / 0.2)
        ring.append(bm.verts.new(T2B @ Vector((math.cos(a) * r * bulge, y, math.sin(a) * r * bulge))))
    rows.append(ring)
# la paroi intérieure, un peu en retrait (on voit dans le pavillon)
inner = []
for j in range(NY, -1, -1):
    y = 0.615 * j / NY
    r = r_at(y) - 0.008
    inner.append([bm.verts.new(T2B @ Vector((math.cos(math.tau * i / NA) * r, y + 0.004, math.sin(math.tau * i / NA) * r))) for i in range(NA)])
allr = rows + inner
for a, b in zip(allr, allr[1:]):
    for i in range(NA):
        bm.faces.new((a[i], a[(i + 1) % NA], b[(i + 1) % NA], b[i]))
bm.faces.new(inner[-1][::-1])
bm.faces.new(rows[0][::-1]) if False else None
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from gummy import _mesh_obj, _keep
_keep(_mesh_obj('corolle', bm), 0xd8aa4a, 0, 1, 'metal')
# les nervures entre les pans, et leurs rivets
for k in range(8):
    a = math.tau * (k + 0.5) / 8
    pts = [(math.cos(a) * (r_at(y) + 0.004), y, math.sin(a) * (r_at(y) + 0.004)) for y in [0.04 + 0.57 * t / 8 for t in range(9)]]
    tube('nervure', pts, 0.006, 0xc8963c, seg=6, steps=3, kind='metal')
# le bord roulé, le col
torus('bord', 0.372, 0.016, (0, 0.612, 0), 0xe2b860, seg=64, minor=8, kind='metal')
cyl('col', 0.04, 0.06, (0, 0.0, 0), BRASS, seg=20, kind='metal')
torus('bague', 0.042, 0.008, (0, 0.03, 0), 0xb88a36, seg=20, minor=6)
print('horn', export(os.path.join(OUT, 'horn.glb'), bake=256, bake_ao=0.25, normal=0.5, pattern=0.3), 'faces')

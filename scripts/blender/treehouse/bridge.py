"""Le pont de corde vers la vigie (repère de la pièce, d'après out/Surroundings.tsx `RopeBridge`) : planches à bouts arrondis sur deux
cordes porteuses, mains courantes de corde, suspentes nouées, les ligatures aux poteaux de l'ouverture ; les montures des trois
bocaux-lanternes (ficelle, couvercle). Le verre des bocaux (qui luit le soir) reste dans le TSX."""
from _lib import *
reset()
X1, BZ0, BZ1 = 3.0, -1.95, -1.15
NX, NZ, NY, NR = 7.0, -1.9, 0.35, 1.05
A = Vector((X1 + 0.05, -0.02, (BZ0 + BZ1) / 2))
B = Vector((NX - NR + 0.05, NY, NZ + 0.1))
SAG = 0.55
PX = X1 - 0.1


def at(t, dy=0.0, dz=0.0):
    p = A + (B - A) * t
    return (p.x, p.y - SAG * math.sin(PI * t) + dy, p.z + dz)


for dz in (-0.32, 0.32):
    tube('porteuse', [at(i / 16, -0.02, dz) for i in range(17)], 0.026, ROPE, seg=7, kind='knit')
for z, dz in ((BZ0, -0.36), (BZ1, 0.36)):
    tube('main', [(PX, 0.8, z)] + [at((i + 1) / 12, 0.75, dz) for i in range(12)], 0.021, ROPE, seg=7, kind='knit')
    ell('ligature', (0.08, 0.06, 0.08), (PX, 0.8, z), ROPE, seg=10, kind='knit')
    for k in range(3):
        torus('ligature_tour', 0.075, 0.012, (PX, 0.78 - k * 0.025, z), ROPE, seg=14, minor=5, kind='knit')
yaw = math.atan2(-(B.z - A.z), B.x - A.x)
for i in range(16):
    t = (i + 0.5) / 16
    p, q = Vector(at(t)), Vector(at(t + 0.01))
    sl = math.atan2(q.y - p.y, math.hypot(q.x - p.x, q.z - p.z))
    M = Euler((0, yaw, 0), 'XYZ').to_matrix() @ Euler((0, 0, sl), 'XYZ').to_matrix()
    e = M.to_euler('XYZ')
    rbox('planche', (0.14, 0.04, 0.72), tuple(p), PLANK if i % 3 else PLANK_D, r=0.018, seg=2, rot=(e.x, e.y, e.z), kind='wood')
    # les ligatures de la planche sur les cordes porteuses
    for dz in (-0.32, 0.32):
        ell('noeud', (0.03, 0.03, 0.03), at(t, -0.02, dz), TWINE, seg=8, kind='knit')
for i in range(7):
    t = (i + 1) / 8
    for dz in (-0.34, 0.34):
        a, b = at(t, 0, dz), at(t, 0.75, dz * 1.06)
        tube('suspente', [a, ((a[0] + b[0]) / 2 + 0.01, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2), b], 0.011, TWINE, seg=5)
        ell('suspente_noeud', (0.022, 0.026, 0.022), b, TWINE, seg=8)
for t, dz in ((0.22, 0.36), (0.5, -0.36), (0.78, 0.36)):
    p = at(t, 0.75, dz)
    rod('bocal_ficelle', (p[0], p[1] - 0.02, p[2]), (p[0], p[1] - 0.2, p[2]), 0.004, TWINE, seg=4)
    cyl('bocal_couvercle', 0.058, 0.03, (p[0], p[1] - 0.2, p[2]), IRON, seg=14, bevel=0.006, kind='metal')
    torus('bocal_bague', 0.06, 0.006, (p[0], p[1] - 0.218, p[2]), BRASS, seg=16, minor=4)
    cyl('bocal_fond', 0.056, 0.014, (p[0], p[1] - 0.345, p[2]), 0xe6e0c8, seg=14, bevel=0.004)
finish('bridge', 256)

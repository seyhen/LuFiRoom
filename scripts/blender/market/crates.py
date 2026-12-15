"""Le coin des caisses de bière contre le mur du fond : deux caisses de plastique empilées (la rouge en bas pleine, la jaune au-dessus entamée),
une bouteille debout, une autre couchée avec sa capsule tombée, et le carton de radis du primeur, ouvert, trois daïkon dedans. Repère du groupe du TSX
(position [2,4 ; 0 ; −2,55], rotation y 0,18), pied au sol."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
RED, YELLOW, IRON, GREEN, BROWN, CREAM, BRASS, KRAFT, DAIKON, SCAL = 0xd6334f, 0xf2c04a, 0x2c2838, 0x2d7a4c, 0x7a4418, 0xf0e6d0, 0xf2b93a, 0xc9a878, 0xeef3d8, 0x6fcf6a
CAPS = (RED, YELLOW, BRASS)
reset()
BOTTLE = [(0.0001, 0.006), (0.024, 0), (0.032, 0.007), (0.0345, 0.02), (0.0345, 0.128), (0.0325, 0.152), (0.026, 0.175), (0.018, 0.2), (0.0138, 0.222), (0.0136, 0.25), (0.0168, 0.255), (0.0168, 0.263), (0.0001, 0.263)]


def bottle(pos, glass, cap, rot=None):
    px, py, pz = pos
    o = lathe('bouteille', BOTTLE, (0, 0, 0), glass, seg=10)
    e = cyl('etiquette', 0.0355, 0.05, (0, 0.095, 0), CREAM, seg=10)
    c = cyl('capsule', 0.0185, 0.016, (0, 0.268, 0), cap, seg=8)
    for k in (o, e, c):
        if rot is None:
            k.location = T2B @ (Vector(pos) + (T2B.inverted() @ k.location))
        else:
            loc = Vector(pos) + rot @ (T2B.inverted() @ k.location)
            k.location = T2B @ loc
            k.rotation_euler = (T2B @ rot @ T2B.inverted()).to_euler('XYZ')


def crate(pos, ry, color, empty=()):
    px, py, pz = pos
    R3 = eul(0, ry, 0)

    def P(x, y, z):
        return tuple(Vector(pos) + R3 @ Vector((x, y, z)))

    def box(n, sz, p, c=color, r=0.008, **k):
        o = rbox(n, sz, (0, 0, 0), c, r=r, **k)
        return place(o, P(*p), R3)
    box('fond', (0.66, 0.02, 0.46), (0, 0.02, 0))
    for x in (-0.28, 0.28):
        for z in (-0.18, 0.18):
            box('pied', (0.06, 0.02, 0.06), (x, 0.01, z))
    for x in (-0.325, 0.325):
        for z in (-0.225, 0.225):
            box('montant', (0.05, 0.3, 0.05), (x, 0.15, z), r=0.012)
    for y in (0.08, 0.2):
        for z in (-0.225, 0.225):
            box('latte', (0.62, 0.07, 0.02), (0, y, z))
        for x in (-0.325, 0.325):
            box('latte-b', (0.02, 0.07, 0.4), (x, y, 0))
    for x in (-0.337, 0.337):
        box('poignee', (0.016, 0.05, 0.16), (x, 0.255, 0), c=IRON, r=0.01)
    for x in (-0.175, 0, 0.175):
        box('cloison', (0.012, 0.18, 0.42), (x, 0.11, 0), r=0.004)
    for z in (-0.075, 0.075):
        box('cloison-t', (0.62, 0.18, 0.012), (0, 0.11, z), r=0.004)
    n = 0
    for i, x in enumerate((-0.26, -0.087, 0.087, 0.26)):
        for j, z in enumerate((-0.15, 0, 0.15)):
            n = i * 3 + j
            if n not in empty:
                bottle(P(x, 0.03, z), GREEN if (i + j) % 2 == 0 else BROWN, CAPS[(i * 2 + j) % 3], R3)


crate((0, 0, 0), 0, RED)
crate((0.02, 0.3, 0.01), 0.08, YELLOW, empty=(1, 4, 7, 10))
bottle((-0.52, 0, 0.22), BROWN, RED)
bottle((-0.66, 0.0345, 0.08), GREEN, YELLOW, eul(0, 0.9, -math.pi / 2))
cyl('capsule-tombee', 0.018, 0.008, (-0.4, 0.004, 0.32), BRASS, seg=10, bevel=0.002)
# le carton de radis : fond, quatre parois, rabats, trois daïkon et leurs fanes
kx, kz, kr = -0.9, -0.1, 0.4
K3 = eul(0, kr, 0)
def kp(x, y, z): return tuple(Vector((kx, 0, kz)) + K3 @ Vector((x, y, z)))
def kbox(n, sz, p, c=KRAFT, r=0.004, rot=None):
    return place(rbox(n, sz, (0, 0, 0), c, r=r, seg=2, kind='fabric'), kp(*p), K3 if rot is None else K3 @ rot)
W, H, D, t = 0.52, 0.2, 0.4, 0.012
kbox('carton-fond', (W, 0.012, D), (0, 0.006, 0))
for s in (-1, 1):
    kbox('carton-av', (W, H, t), (0, H / 2, s * (D / 2 - t / 2)))
    kbox('carton-cote', (t, H, D - 2 * t), (s * (W / 2 - t / 2), H / 2, 0))
    kbox('rabat', (W - 0.01, 0.006, D / 2 - 0.01), (0, H + 0.025, s * (D / 2 + 0.1)), rot=eul(-s * 0.95, 0, 0))
kbox('bandeau', (W + 0.002, 0.04, t + 0.002), (0, 0.06, D / 2 - t / 2), c=IRON)
for (x, z, rz, rx) in ((-0.14, -0.08, 0.2, 0.1), (0.02, 0.06, -0.15, 0.14), (0.16, -0.06, 0.12, -0.2)):
    base = Vector(kp(x, 0.04, z))
    ax = K3 @ eul(rx, 0, rz) @ Vector((0, 1, 0))
    top = base + ax * 0.3
    link('daikon', tuple(base), tuple(top), 0.045, DAIKON, r1=0.012, seg=10)
    link('fane', tuple(top), tuple(top + Vector((0.02, 0.2, 0.0))), 0.016, SCAL, r1=0.006, seg=6)
    link('fane', tuple(top), tuple(top + Vector((-0.03, 0.18, 0.02))), 0.014, SCAL, r1=0.006, seg=6)
print('crates', export(os.path.join(OUT, 'crates.glb'), bake=BAKE), 'faces')

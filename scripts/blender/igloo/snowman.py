"""Le bonhomme de neige du devant : trois boules inégales un peu cabossées (des mottes collées, la boule du bas tassée sur sa congère),
un seau d'acier cabossé pour chapeau (son anse, un brin de sapin glissé dedans), des yeux et une bouche de charbon, un nez de carotte au
bout arrondi (ses stries), trois boutons de bois, une écharpe de laine rouge et crème à deux pans et pompons, des bras de branches avec
leurs brindilles, une moufle rouge enfilée au bout d'un bras. Pied au sol, face avant +z."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
SNOW_S, COAL, CARROT, CARROT_D = 0xd2e0ee, 0x2a2e34, 0xf07a2a, 0xd0601e
RED, CREAM, BARK, PINE = 0xb83a32, 0xe9e2d2, 0x6a4a34, 0x3f6e56
reset()
# la congère dont il sort, et quelques mottes tombées
ell('congere', (0.4, 0.05, 0.38), (0, 0.012, 0), SNOW_S, seg=28)
for (x, z, r) in ((0.3, 0.12, 0.05), (-0.26, 0.2, 0.04), (0.12, 0.3, 0.035)):
    ell('motte', (r, r * 0.7, r), (x, r * 0.4, z), SNOW, seg=12)
# les trois boules, chacune avec deux ou trois mottes collées (la neige roulée n'est pas une sphère)
for (y, R) in ((0.25, 0.28), (0.63, 0.21), (0.96, 0.155)):
    ell('boule', (R, R * 0.93, R), (0, y, 0), SNOW, seg=36)
    for k, a in enumerate((3.0, 4.4, 5.9)):
        ell('bosse', (R * 0.36, R * 0.28, R * 0.36), (math.cos(a) * R * 0.7, y + R * (0.25 - 0.25 * k), math.sin(a) * R * 0.7), SNOW, seg=14)
# un bourrelet de neige tassée entre deux boules (pas de pincement)
torus('joint', 0.17, 0.035, (0, 0.47, 0), SNOW, seg=28, minor=8)
torus('joint', 0.12, 0.03, (0, 0.82, 0), SNOW, seg=24, minor=8)
# le visage : deux yeux de charbon, la bouche en arc de cinq cailloux, le nez de carotte
for s in (-1, 1):
    ell('oeil', (0.024, 0.026, 0.016), (s * 0.056, 0.995, 0.142), COAL, seg=12)
for i in range(5):
    t = (i - 2) * 0.32
    ell('bouche', (0.013, 0.012, 0.01), (math.sin(t) * 0.085, 0.935 - (1 - math.cos(t)) * 0.05 * -1 - 0.01, 0.136 + 0.004 * (1 - abs(i - 2) / 2)), COAL, seg=8)
lathe_n = lathe('nez', [(0.0001, 0.0), (0.03, 0.0), (0.028, 0.05), (0.02, 0.12), (0.012, 0.17), (0.0001, 0.185)], (0, 0, 0), CARROT, seg=14, bevel=0.0)
place(lathe_n, (0, 0.955, 0.13), eul(math.pi / 2 - 0.1, 0, 0))
for k in range(3):
    zz = 0.17 + k * 0.035
    place(torus('strie', 0.026 - k * 0.004, 0.003, (0, 0, 0), CARROT_D, seg=12, minor=4), (0, 0.955 - (zz - 0.13) * 0.1, zz), eul(math.pi / 2 - 0.1, 0, 0))
# les trois boutons de bois sur le ventre
for i, y in enumerate((0.72, 0.6, 0.48)):
    z = math.sqrt(max(0, 0.21 ** 2 - (y - 0.63) ** 2)) if i < 2 else math.sqrt(max(0, 0.28 ** 2 - (y - 0.25) ** 2)) * 0.0 + 0.2
    cyl('bouton', 0.024, 0.014, (0, y, z + 0.004), 0x8a5a3a, rot=(math.pi / 2 - 0.3 + i * 0.2, 0, 0), seg=14, bevel=0.004, kind='wood')
# l'écharpe : un tour rouge épais, une rayure crème, deux pans qui pendent (rayés), des pompons au bout
torus('echarpe', 0.15, 0.042, (0, 0.8, 0), RED, seg=32, minor=10, kind='knit')
torus('rayure', 0.146, 0.02, (0, 0.838, 0), CREAM, seg=32, minor=8, kind='knit')
for (x, z, ry, rz, L) in ((0.1, 0.19, -0.2, -0.12, 0.3), (0.035, 0.205, 0.1, 0.08, 0.22)):
    R3 = eul(-0.3, ry, rz)
    top = Vector((x, 0.78, z))
    place(rbox('pan', (0.075, L, 0.03), (0, 0, 0), RED, r=0.012, seg=3, kind='knit'), tuple(top + R3 @ Vector((0, -L / 2, 0))), R3)
    place(rbox('pan_raie', (0.077, 0.03, 0.032), (0, 0, 0), CREAM, r=0.012, seg=3, kind='knit'), tuple(top + R3 @ Vector((0, -L + 0.06, 0))), R3)
    for dx in (-0.022, 0.022):
        ell('pompon', (0.016, 0.018, 0.016), tuple(top + R3 @ Vector((dx, -L - 0.012, 0))), CREAM, seg=10, kind='knit')
# le seau-chapeau : renversé, cabossé, un galon, l'anse qui pend, un brin de sapin glissé sous le bord
HC = Vector((0, 1.075, 0)); RH = eul(0.1, 0, -0.14)
def hat(o, loc, R=None):
    return place(o, tuple(HC + RH @ Vector(loc)), RH @ (R if R is not None else eul()))
hat(lathe('seau', [(0.0001, 0.12), (0.1, 0.12), (0.103, 0.115), (0.122, -0.025), (0.133, -0.03), (0.135, -0.04), (0.118, -0.04), (0.0001, -0.035)], (0, 0, 0), STEEL, seg=32, bevel=0.003, kind='metal'), (0, 0, 0))
hat(torus('galon', 0.112, 0.006, (0, 0, 0), BRASS, seg=32, minor=6, kind='metal'), (0, 0.03, 0))
hat(ell('bosse', (0.04, 0.03, 0.01), (0, 0, 0), 0x7f8a94, seg=10), (0.05, 0.06, 0.1), eul(0, 0.45, 0))
hat(ell('fond', (0.1, 0.008, 0.1), (0, 0, 0), 0x86929c, seg=24), (0, 0.122, 0))
for s in (-1, 1):
    hat(ell('oreille', (0.012, 0.014, 0.01), (0, 0, 0), STEEL_D, seg=8), (s * 0.118, 0.02, 0))
sweep('anse', [tuple(HC + RH @ Vector(p)) for p in ((-0.12, 0.02, 0), (-0.1, -0.05, 0.06), (0, -0.08, 0.1), (0.1, -0.05, 0.06), (0.12, 0.02, 0))], 0.005, STEEL_D, seg=6, sub=5, kind='metal')
for k in range(4):
    hat(ell('aiguille', (0.009, 0.04, 0.012), (0, 0, 0), PINE, seg=8), (-0.1 + k * 0.012, 0.0, 0.08), eul(0.3, 0, 0.8 - k * 0.3))
hat(ell('baie', (0.014, 0.014, 0.014), (0, 0, 0), RED, seg=8), (-0.09, -0.01, 0.1))
# les bras : des branches avec une brindille, une moufle rouge au bout du bras droit
for s in (-1, 1):
    base = Vector((s * 0.17, 0.66, 0))
    R3 = eul(0.2, 0, -s * 1.05)
    end = base + R3 @ Vector((0, 0.46, 0))
    sweep('bras', [tuple(base), tuple(base + R3 @ Vector((s * 0.02, 0.2, 0.01))), tuple(end)], 0.016, BARK, r1=0.009, seg=8, sub=5, kind='wood')
    tw0 = base + R3 @ Vector((0, 0.3, 0))
    sweep('brindille', [tuple(tw0), tuple(tw0 + R3 @ Vector((-s * 0.08, 0.06, 0.01)))], 0.008, BARK, r1=0.005, seg=6, sub=3, kind='wood')
    if s > 0:
        # la moufle : la paume, le pouce, la manchette crème
        ell('moufle', (0.045, 0.06, 0.03), tuple(end + Vector((0.01, 0.02, 0))), RED, rot=(0, 0, -1.05), seg=16, kind='knit')
        ell('pouce', (0.018, 0.028, 0.018), tuple(end + Vector((-0.03, 0.035, 0.015))), RED, rot=(0, 0, -0.3), seg=10, kind='knit')
        ell('manchette', (0.032, 0.03, 0.034), tuple(end + Vector((-0.03, -0.03, 0))), CREAM, rot=(0, 0, -1.05), seg=12, kind='knit')
n = export(os.path.join(OUT, 'snowman.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.25)
print('snowman', n)

"""Les plantes du jardin de l'onsen (repère du monde de la pièce) : le nanten (bambou sacré) au pied de la palissade, ses cannes fines, ses
étages de folioles rougies et ses grappes de baies vermillon ; quatre fougères en rosette (frondes arquées, folioles par paires) ;
trois touffes d'herbe du Japon (hakonechloa) peignées d'un seul côté ; un coussin de mousse. Les azalées taillées restent des `Foliage`."""
from _lib import *

reset()
CANE, LEAF_R, LEAF_G, BERRY = 0xcdb27a, 0xd8503a, 0x7a8a48, 0xe0281e
FERN, FERN_L, GRASS, GRASS_L = 0x6fa85a, 0x9cc874, 0xc4cc66, 0x9cc874


def rot_y(v, a):
    return Vector((v.x * math.cos(a) + v.z * math.sin(a), v.y, -v.x * math.sin(a) + v.z * math.cos(a)))


# ----- le nanten
NX, NZ = -0.15, -2.85
CANES = [(0, 0, 0.78, 0.05, 0), (0.08, 0.05, 0.64, 0.22, 0.8), (-0.07, 0.04, 0.7, 0.18, 2.6), (0.03, -0.06, 0.55, 0.28, 4.4), (-0.04, 0.08, 0.48, 0.3, 1.7)]
rnd = seeded(12)
for c, (x, z, h, tilt, a) in enumerate(CANES):
    base = Vector((NX + x, 0, NZ + z))
    d = rot_y(Vector((-math.sin(tilt), math.cos(tilt), 0)), a)
    top = base + d * h
    tube('canne', [tuple(base), tuple(base + d * h * 0.5), tuple(top)], 0.013, 0.009, CANE, seg=6, kind='wood_v')
    for k, f in enumerate((0.72, 0.95)):
        node = base + d * h * f
        for i in range(5):
            ang = i * 1.26 + k * 0.6 + c
            out = Vector((math.cos(ang), 0, math.sin(ang)))
            droop = 0.25 - (i % 3) * 0.12
            l = 0.13 - k * 0.02
            tip = node + out * l + Vector((0, droop * l * 0.6, 0))
            mid = node + out * l * 0.5 + Vector((0, droop * l * 0.45 + 0.012, 0))
            blade('foliole', [tuple(node), tuple(mid), tuple(tip)], 0.028, 0.0, LEAF_G if (i + c + k) % 3 == 0 else LEAF_R, up=(0, 1, 0), t=0.005, steps=5)
    if c < 3:
        for k in range(9):
            p = top + d * -0.06 + Vector((math.cos(k * 2.4) * (0.012 + k * 0.004), -k * 0.014, math.sin(k * 2.4) * (0.012 + k * 0.004)))
            ell('baie', (0.017, 0.017, 0.017), tuple(p), BERRY, seg=7)
# ----- les fougères : (x, z, taille, frondes, orientation)
for fx, fz, size, n, ry in ((2.05, -2.62, 0.66, 6, 0), (-1.62, 2.35, 0.58, 6, 1), (1.0, 2.88, 0.54, 5, 2), (-1.5, -1.65, 0.48, 5, 0.5)):
    base = Vector((fx, 0, fz))
    for i in range(n):
        ang = ry + i * TAU / n + 0.3 * (i % 2)
        out = Vector((math.cos(ang), 0, math.sin(ang)))
        L = size * (0.85 + 0.15 * (i % 3) / 2)
        spine = [base + Vector((0, 0.02, 0)), base + out * L * 0.25 + Vector((0, L * 0.55, 0)), base + out * L * 0.7 + Vector((0, L * 0.6, 0)), base + out * L * 1.0 + Vector((0, L * 0.35, 0))]
        tube('fronde', [tuple(p) for p in spine], 0.009, 0.004, 0x5a8a48, seg=5, kind=None)
        side = out.cross(Vector((0, 1, 0))).normalized()
        for k in range(9):
            f = 0.18 + k * 0.09
            # point sur la courbe (interpolation simple entre les points de la nervure)
            seg = min(2, int(f * 3))
            u = f * 3 - seg
            p = spine[seg].lerp(spine[seg + 1], u)
            ln = L * 0.3 * (1 - f * 0.6)
            for s in (-1, 1):
                tip = p + side * s * ln + out * ln * 0.35 + Vector((0, -ln * 0.25, 0))
                blade('foliole_f', [tuple(p), tuple(p.lerp(tip, 0.5) + Vector((0, 0.01, 0))), tuple(tip)], ln * 0.6, 0.0, FERN if (k + i) % 3 else FERN_L, up=(0, 1, 0), t=0.004, steps=3)
    ell('fougere_coeur', (0.05, 0.03, 0.05), tuple(base + Vector((0, 0.015, 0))), 0x5a7a40, seg=10, kind='fabric')
# ----- l'herbe du Japon : (x, z, échelle, orientation)
for gx, gz, s, ry in ((-0.55, 0.25, 1.3, 0.8), (1.85, 0.75, 1.15, -0.6), (2.55, -1.6, 1.1, 2.4)):
    base = Vector((gx, 0, gz))
    for i in range(18):
        a = ry + (i / 18) * 2.4 - 1.2
        dirv = Vector((math.cos(a), 0, math.sin(a)))
        comb = Vector((math.cos(ry), 0, math.sin(ry)))  # toutes peignées du même côté
        l = (0.32 + (i % 4) * 0.05) * s
        p0 = base + dirv * 0.02
        p1 = p0 + dirv * l * 0.15 + Vector((0, l * 0.55, 0))
        p2 = p0 + dirv * l * 0.35 + comb * l * 0.35 + Vector((0, l * 0.62, 0))
        p3 = p0 + dirv * l * 0.45 + comb * l * 0.7 + Vector((0, l * 0.35, 0))
        blade('brin', [tuple(p0), tuple(p1), tuple(p2), tuple(p3)], 0.034 * s, 0.0, GRASS if i % 3 else GRASS_L, up=(0, 1, 0), t=0.005, steps=6)
    ell('herbe_pied', (0.07 * s, 0.03, 0.06 * s), tuple(base + Vector((0, 0.01, 0))), 0x8a9a4e, seg=10, kind='fabric')
# ----- le coussin de mousse au pied de la palissade
ell('mousse', (0.3, 0.045, 0.25), (-0.95, 0.005, -2.6), MOSS, seg=18, kind='fabric')
ell('mousse2', (0.14, 0.04, 0.12), (-0.7, 0.008, -2.5), MOSS_D, seg=12, kind='fabric')
save('garden', bake=256)

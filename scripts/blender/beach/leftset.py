"""Le mur de gauche au ras du sol et l'étagère, en repère monde : la caisse à lattes et ses pochettes de disques (le ukulélé est posé dessus,
dessus à y = 0,5), l'étagère de bois flotté et ses trésors (le verre de la bouteille et du bocal, la bougie, restent dans Corner.tsx), la planche
de surf appuyée au mur, ses dérives et son leash. Texture cuite."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

DRIFT, DRIFT_D, SLAB, WOOD, WOOD_D, INK = 0xd6c3a6, 0xb59d80, 0xe8d6b8, 0xc4966a, 0x8f6a48, 0x4a3a34
ROPE, ROPE_D, CORAL, TURQ, SEAG, NAVY, BUTTER, PINK, CREAM = 0xe6d5b0, 0xc4a878, 0xf08a76, 0x3fb8b0, 0xa8dccb, 0x2f4a6b, 0xf6d071, 0xf7c3b4, 0xfbf4e6
reset()

# --- la caisse
st = mark()
rbox('ame', (0.86, 0.42, 0.44), (0, 0.25, 0), INK, r=0.02, seg=2)
R = rnd(7)
for k, y in enumerate((0.085, 0.2, 0.315, 0.43)):
    c = [SLAB, DRIFT, mix(SLAB, WOOD, 0.35), DRIFT][k]
    rbox('latte', (0.9, 0.1, 0.032), (0.004 * (k % 2), y, 0.236), c, r=0.013, rot=(0, 0, 0.006 * (1 - 2 * (k % 2))), seg=3, kind='wood')
    rbox('latte', (0.032, 0.1, 0.45), (0.443, y, 0.003), mix(c, WOOD, 0.12), r=0.013, rot=(0.008 * (1 - 2 * (k % 2)), 0, 0), seg=3, kind='wood')
    for x in (-0.4, 0.4):
        ell('clou', (0.011, 0.011, 0.007), (x, y, 0.276), 0x8a7a6c, seg=8)
for k, z in enumerate((-0.18, -0.06, 0.06, 0.18)):  # le dessus : quatre planches
    rbox('dessus', (0.96, 0.034, 0.115), (0, 0.483, z * 1.02), [DRIFT, SLAB, DRIFT, mix(SLAB, WOOD, 0.3)][k], r=0.013, seg=3, kind='wood')
for x, z in ((-0.43, 0.262), (0.43, 0.262), (0.468, -0.2), (0.468, 0.2)):
    rbox('montant', (0.07 if z > 0.25 else 0.026, 0.47, 0.026 if z > 0.25 else 0.07), (x, 0.245, z), WOOD, r=0.012, seg=3, kind='wood_v')
star((0.0, 0.258, 0.262), 0.105, CORAL, rot=(PI2, 0.15, 0), dots=True)
rope('poignee', [(0.46, 0.36, -0.1), (0.5, 0.33, -0.09), (0.515, 0.29, -0.04), (0.515, 0.285, 0.04), (0.5, 0.33, 0.09), (0.46, 0.36, 0.1)], 0.02, ROPE, ROPE_D, pitch=0.06, seg=5)
for z in (-0.1, 0.1):
    ell('noeud', (0.024, 0.026, 0.026), (0.478, 0.36, z), ROPE_D, seg=10)
for x, z in ((-0.36, 0.16), (0.36, 0.16), (0.36, -0.16)):
    ell('patin', (0.045, 0.03, 0.045), (x, 0.025, z), WOOD_D, seg=12)
# les pochettes, en éventail contre le flanc ; celle de devant porte un coucher de soleil
cols = [NAVY, CORAL, BUTTER, TURQ, PINK, SEAG, CORAL, CREAM]
for i, c in enumerate(cols):
    s2 = mark()
    rbox('pochette', (0.02, 0.315, 0.315), (0, 0.16, 0), c, r=0.006, seg=2)
    if i == len(cols) - 1:
        cyl('soleil', 0.085, 0.006, (0.011, 0.175, 0), CORAL, rot=(0, 0, PI2), seg=26, bevel=0.002)
        for k in range(3):
            rbox('raie', (0.006, 0.014, 0.2 - 0.03 * k), (0.0135, 0.15 - 0.032 * k, 0), CREAM, r=0.002, seg=1)
        rbox('mer', (0.005, 0.045, 0.28), (0.0105, 0.045, 0), TURQ, r=0.002, seg=1)
    else:
        ell('disque', (0.007, 0.13, 0.13), (0.004, 0.2, 0.05), 0x2e2a38, seg=22)
    xf(s2, (0.575 + i * 0.031, 0.004, 0.05 + 0.03 * R.random()), (0, 0.1 * (R.random() - 0.5), 0.17 - 0.012 * i))
xf(st, (-2.45, 0, 1.55))

# --- l'étagère : une planche au bord vivant, deux consoles galbées
st = mark()
o = rbox('planche', (0.31, 0.062, 1.56), (0, 0, 0), DRIFT, r=0.025, seg=4, kind='wood')
apply_mods(o)
bpy.context.view_layer.objects.active = o
m = o.modifiers.new('s', 'SUBSURF'); m.levels = 2; m.subdivision_type = 'SIMPLE'
jitter(o, 0.012, 5)
for z in (-0.56, 0.56):
    tube('console', [(-0.15, -0.2, z), (-0.1, -0.13, z), (0.0, -0.07, z), (0.1, -0.035, z)], 0.026, WOOD, seg=10, r_end=0.02, steps=4, kind='wood')
    rbox('talon', (0.035, 0.22, 0.07), (-0.155, -0.12, z), WOOD, r=0.014, seg=3, kind='wood_v')
T = 0.034
# le bateau en bouteille : son berceau, la coque, les voiles, la mer de cire (le verre : cylindre de 0,3 sur z, rayon 0,068, centre y = 0,125)
s2 = mark()
for z in (-0.09, 0.09):
    rbox('berceau', (0.13, 0.05, 0.03), (0, T + 0.022, z), WOOD_D, r=0.012, seg=3, kind='wood')
ell('mer', (0.05, 0.018, 0.12), (0, 0.082, 0), TURQ, seg=18)
ell('coque', (0.02, 0.022, 0.066), (0, 0.105, 0), CORAL, seg=16)
bar('mat', (0, 0.11, 0.004), (0, 0.176, 0.004), 0.0035, WOOD_D, seg=6)
raw('voile', [(0.004, 0.174, 0.0), (0.004, 0.118, 0.0), (0.004, 0.118, -0.052), (0.012, 0.135, -0.02), (-0.003, 0.172, 0.0), (-0.003, 0.12, 0.0), (-0.003, 0.12, -0.05)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (4, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 4, 0)], [CREAM] * 7)
raw('foc', [(0.004, 0.168, 0.008), (0.004, 0.118, 0.01), (0.004, 0.118, 0.052), (0.011, 0.132, 0.022), (-0.003, 0.166, 0.008), (-0.003, 0.12, 0.01), (-0.003, 0.12, 0.05)], [(0, 3, 1), (1, 3, 2), (2, 3, 0), (4, 5, 6), (0, 1, 5, 4), (1, 2, 6, 5), (2, 0, 4, 6)], [PINK] * 7)
cyl('bouchon', 0.022, 0.055, (0, 0.125, -0.235), 0xd9a878, rot=(PI2, 0, 0), seg=14, bevel=0.006)
torus('ficelle', 0.03, 0.006, (0, 0.125, -0.2), ROPE, rot=(PI2, 0, 0), seg=16, minor=6)
xf(s2, (0, 0, -0.45))
scallop((0.01, T, -0.24), 0.075, PINK, 0xe9806c, rot=(-0.95, 1.35, 0))
whelk((0.03, T, 0.0), 0.05, rot=(0, -0.7, 0))
star((-0.03, T + 0.085, 0.33), 0.095, CORAL, rot=(PI2 - 0.25, 0.0, 0) if False else (0, 0, -1.25))
scallop((0.05, T, 0.245), 0.045, 0xfde7da, 0xf7a993, rot=(0, 1.2, 0))
# le sable et le trésor du bocal (verre : pied en z = 0,12, rayon 0,058)
lathe('sable', [(0.001, 0), (0.05, 0), (0.051, 0.05), (0.047, 0.07), (0.02, 0.078), (0.001, 0.08)], (0, T + 0.006, 0.12), 0xf0dbb4, seg=20, kind='stone')
torus('couche', 0.0505, 0.004, (0, T + 0.036, 0.12), 0xe0b888, seg=20, minor=5)
whelk((0.0, T + 0.082, 0.12), 0.022, rot=(0, 0.9, 0.2))
# la succulente : un pot turquoise à liseré, une rosette en trois couronnes
s2 = mark()
lathe('pot', [(0.001, 0), (0.05, 0), (0.056, 0.008), (0.066, 0.07), (0.073, 0.076), (0.073, 0.094), (0.062, 0.094), (0.06, 0.082), (0.001, 0.082)], (0, 0, 0), TURQ, seg=24)
torus('lisere', 0.063, 0.005, (0, 0.045, 0), CREAM, seg=24, minor=6)
for ring, (n, r, h, tl, sz) in enumerate(((9, 0.05, 0.095, 0.35, 1.0), (7, 0.032, 0.112, 0.75, 0.85), (5, 0.014, 0.125, 1.1, 0.65))):
    for k in range(n):
        a = math.tau * k / n + ring * 0.4
        s3 = mark()
        ell('feuille', (0.036 * sz, 0.012, 0.02 * sz), (0.02 * sz, 0, 0), [0x6fbf95, 0x8fd4a6, 0xbfe8b8][ring], seg=12)
        ell('bout', (0.009 * sz, 0.007, 0.007), (0.053 * sz, 0.002, 0), 0xf2a090, seg=8)
        xf(s3, (0, 0, 0), (0, 0, tl))
        xf(s3, (math.cos(a) * r * 0.6, h, -math.sin(a) * r * 0.6), (0, a, 0))
xf(s2, (0, T, 0.62))
xf(st, (-2.82, 1.95, -0.3))

# --- la planche de surf : un nez rond, une queue fendue, le pont bombé, des bandes au nez et au milieu, une latte de bois
st = mark()
NL, NR = 56, 24
hw = lambda t: 0.3 * (max(0, 1 - abs(t) ** (2.6 if t > 0 else 3.4))) ** (0.62 if t > 0 else 0.5) * (1 if t > 0 else 1 - 0.18 * t * t)
rows = []
ts = []
for i in range(NL + 1):
    t = -math.cos(math.pi * i / NL)
    t = 0.5 * t + 0.5 * (-1 + 2 * i / NL)
    ts.append(t)
    w = max(0.012, hw(t))
    th = 0.036 * (1 - abs(t) ** 3 * 0.65)
    rock = 0.07 * max(0, t) ** 3 + 0.02 * max(0, -t) ** 3
    row = []
    for j in range(NR):
        a = math.tau * j / NR
        ca, sa = math.cos(a), math.sin(a)
        x = math.copysign(abs(ca) ** 0.85, ca) * w
        z = math.copysign(abs(sa) ** 0.8, sa) * th
        y = t * 1.12
        if t < -0.9:
            y += (1 - abs(x) / max(w, 0.02)) * 0.09 * ((-t - 0.9) / 0.1)
        row.append((x, y, z + rock))
    rows.append(row)
def paint(i, j):
    t = ts[min(i, NL)]
    front = 0 < j < NR / 2
    ed = j in (0, NR // 2, NR - 1, NR // 2 - 1)
    if ed:
        return CREAM
    if t > 0.7:
        return CORAL
    if t > 0.62:
        return CREAM
    if t > 0.52:
        return BUTTER
    if -0.42 < t < -0.34 or -0.62 < t < -0.54:
        return TURQ
    if -0.52 < t < -0.44:
        return NAVY
    return 0xfde9dc if front else CREAM
grid('planche_surf', rows, CREAM, paint=paint)
tube('latte', [(0, y, 0.0375 + (0.07 * max(0, y / 1.12) ** 3)) for y in (-0.95, -0.5, 0.0, 0.45, 0.8, 1.02)], 0.009, WOOD, seg=6, steps=3, kind='wood_v')
for x, y in ((-0.13, -0.8), (0.13, -0.8), (0, -0.92)):
    extrude('derive', smooth_closed([(-0.055, 0), (0.055, 0), (0.03, 0.06), (-0.03, 0.115), (-0.055, 0.12), (-0.035, 0.06)], 3), 0.016, (0, 0, 0), NAVY, r=0.006, seg=3)
    _o = mark() - 1
    xf(_o, (x, y, 0.03), (PI2, 0, 0))
    xf(_o, (0, 0, 0), (0, 0, 0))
pts = [(0.03 + math.cos(k * 0.7) * (0.075 - k * 0.001), -0.62 + math.sin(k * 0.7) * 0.075, 0.05 + k * 0.0016) for k in range(20)]
tube('leash', pts, 0.0095, TURQ, seg=6, steps=2)
ell('plot', (0.026, 0.026, 0.014), (0, -0.7, 0.04), NAVY, seg=12)
xf(st, (0, 0, 0), (0, PI2, 0))
xf(st, (0, 1.15, 0), (0.12, 0, 0))
xf(st, (-2.82, 0, 2.55), (0, 0, -0.18))
thin(0.58, ('ballon', 'planche_surf'))
save('leftset', bake=512, normal=0.35, pattern=0.22, bake_ao=0.4)

"""Le coin de pêche, dans le repère de `FishingHole` (FishingHole.tsx : le centre du trou au sol). La plaque de glace texturée, l'eau, le
flotteur, la ligne, le scion qui plie et le drapeau d'alerte restent en TSX ; ici la forme fixe autour :
- le bourrelet de neige repoussée à la pelle autour de la plaque (des tas inégaux qui se chevauchent, plus hauts d'un côté) ;
- les éclats de glace tirés du trou ;
- la tarière plantée dans la neige : la mèche en hélice, son bord roulé, le tube, la manivelle en T et ses poignées rouges ;
- le support de canne en X, ses ligatures ;
- la canne posée dedans (manche de liège, bague, moulinet et sa manivelle, corps rouille, anneaux) ;
- la boîte d'appâts ouverte (les boulettes orange), son couvercle retourné à côté ;
- l'écumoire à glace, son anneau, son fond percé, son manche."""
import os, math, random
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
TOP = 0.07
ICE, SNOW_S, CORK, RED, BAIT, AUG = 0xb8dcef, 0xd2e0ee, 0xc89a6a, 0xc23a32, 0xd8603a, 0x37404a
reset()


def edge(t):
    return 0.7 + 0.06 * math.sin(3 * t + 1) + 0.04 * math.sin(5 * t)


# ---- le bourrelet de neige
rnd = random.Random(41)
for i in range(34):
    t = i / 34 * math.tau + (rnd.random() - 0.5) * 0.15
    d = edge(t) + 0.05 + rnd.random() * 0.07
    w = 0.08 + rnd.random() * 0.12
    heap = 0.6 + 0.4 * math.sin(t * 2 + 0.7)
    hgt = (0.03 + rnd.random() * 0.035) * (0.6 + heap)
    # trois-quarts : z = sin(t) côté caméra (+z), comme dans l'ancien TSX ; le relief le long du bord
    ell('tas', (w, hgt, w * (0.6 + rnd.random() * 0.4)), (math.cos(t) * d, 0.01, math.sin(t) * d), SNOW if i % 3 else SNOW_S, rot=(0, -t, 0), seg=14)

# ---- les éclats de glace
for i, (t, d, s) in enumerate(((0.6, 0.42, 0.05), (1.7, 0.44, 0.04), (2.6, 0.4, 0.055), (3.9, 0.43, 0.045), (5.2, 0.41, 0.05))):
    rbox('eclat', (s * 1.4, s * 0.7, s), (math.cos(t) * d, TOP + s * 0.3, math.sin(t) * d), ICE if i % 2 else SNOW, r=s * 0.3, seg=3, rot=(0, t * 1.7, 0))


def frame(pos, R):
    P = Vector(pos)
    return (lambda o, loc, R2=None: place(o, tuple(P + R @ Vector(loc)), R @ (R2 if R2 is not None else eul()))), (lambda loc: tuple(P + R @ Vector(loc)))


# ---- la tarière, plantée
put, pt = frame((-0.72, 0, 0.42), eul(0.1, 0, 0.12))
put(cyl('tube', 0.018, 0.75, (0, 0, 0), STEEL, seg=12, kind='metal'), (0, 0.375, 0))
# la mèche : une bande en hélice (3 tours sur 0,32), épaissie, et son bord roulé
bm = bmesh.new()
rows = []
N = 96
for i in range(N + 1):
    u = i / N
    a = u * 3 * math.tau
    rows.append([bm.verts.new(T2B @ Vector(pt((math.cos(a) * r, 0.04 + u * 0.32, -math.sin(a) * r)))) for r in (0.016, 0.058)])
for i in range(N):
    bm.faces.new((rows[i][0], rows[i][1], rows[i + 1][1], rows[i + 1][0]))
from gummy import _mesh_obj, _keep
o = _mesh_obj('helice', bm)
m = o.modifiers.new('solid', 'SOLIDIFY'); m.thickness = 0.008; m.offset = 0
_keep(o, AUG, 0, 1, 'metal')
sweep('bord', [pt((math.cos(u * 3 * math.tau) * 0.058, 0.04 + u * 0.32, -math.sin(u * 3 * math.tau) * 0.058)) for u in [k / 30 for k in range(31)]], 0.006, STEEL, seg=6, sub=3, kind='metal')
ell('pointe', (0.02, 0.03, 0.02), pt((0, 0.03, 0)), STEEL_D, seg=10)
put(cyl('manivelle', 0.013, 0.4, (0, 0, 0), STEEL, seg=10, kind='metal'), (0, 0.75, 0), eul(0, 0, math.pi / 2))
for s in (-1, 1):
    put(cyl('poignee', 0.024, 0.11, (0, 0, 0), RED, seg=12, bevel=0.008), (s * 0.16, 0.75, 0), eul(0, 0, math.pi / 2))
put(ell('neige_pied', (0.1, 0.04, 0.09), (0, 0, 0), SNOW, seg=14), (0, 0.01, 0))

# ---- le support en X
put, pt = frame((0.5, TOP, -0.25), eul(0, 0.55, 0))
for sd in (-1, 1):
    put(cyl('bras', 0.013, 0.3, (0, 0, 0), WOOD, seg=8, bevel=0.004, kind='wood'), (0, 0.12, 0), eul(0, 0, sd * 0.55))
put(torus('ligature', 0.018, 0.006, (0, 0, 0), ROPE, seg=12, minor=5), (0, 0.12, 0), eul(math.pi / 2, 0, 0))

# ---- la canne posée dans le support (le scion et son bout restent en TSX, à -0,55 le long de x)
put, pt = frame((0.72, 0.1, -0.38), eul(0, 0.534, -0.531))
put(cyl('liege', 0.024, 0.18, (0, 0, 0), CORK, seg=14, bevel=0.006, r_top=0.022, kind='wood'), (-0.04, 0, 0), eul(0, 0, math.pi / 2))
put(cyl('talon', 0.027, 0.02, (0, 0, 0), STEEL_D, seg=12, bevel=0.004, kind='metal'), (-0.14, 0, 0), eul(0, 0, math.pi / 2))
put(cyl('bout', 0.026, 0.02, (0, 0, 0), 0x2a2a2e, seg=12, bevel=0.006), (0.055, 0, 0), eul(0, 0, math.pi / 2))
put(cyl('moulinet', 0.036, 0.032, (0, 0, 0), STEEL_D, seg=18, bevel=0.006, kind='metal'), (-0.08, -0.045, 0), eul(math.pi / 2, 0, 0))
put(rbox('pied', (0.03, 0.03, 0.012), (0, 0, 0), STEEL_D, r=0.004, seg=2), (-0.08, -0.018, 0))
put(rbox('manivelle', (0.012, 0.045, 0.008), (0, 0, 0), STEEL, r=0.003, seg=1), (-0.065, -0.045, 0.022))
put(ell('bouton', (0.01, 0.01, 0.01), (0, 0, 0), CORK, seg=8), (-0.065, -0.025, 0.03))
put(cyl('corps', 0.01, 0.4, (0, 0, 0), RUST, seg=10, r_top=0.008, kind='wood'), (-0.35, 0, 0), eul(0, 0, -math.pi / 2))
for x in (-0.3, -0.48):
    put(torus('anneau', 0.012, 0.0025, (0, 0, 0), STEEL, seg=10, minor=4), (x, -0.014, 0), eul(0, 0, math.pi / 2) @ eul(math.pi / 2, 0, 0))

# ---- la boîte d'appâts ouverte et son couvercle
B = Vector((0.36, TOP, 0.48)); RB = eul(0, 0.4, 0)
def bx(o, loc, R2=None):
    return place(o, tuple(B + RB @ Vector(loc)), RB @ (R2 if R2 is not None else eul()))
bx(lathe('boite', [(0.0001, 0.0), (0.07, 0.0), (0.072, 0.045), (0.064, 0.045), (0.062, 0.008), (0.0001, 0.008)], (0, 0, 0), STEEL, seg=24, bevel=0.002, kind='metal'), (0, 0, 0))
bx(cyl('mousse', 0.06, 0.02, (0, 0, 0), 0x5a3e2e, seg=20), (0, 0.02, 0))
for (x, z) in ((0.025, 0.012), (-0.018, 0.026), (0.004, -0.026), (-0.028, -0.008), (0.0, 0.0)):
    bx(ell('boulette', (0.016, 0.014, 0.016), (0, 0, 0), BAIT, seg=10), (x, 0.036, z))
bx(cyl('couvercle', 0.074, 0.014, (0, 0, 0), STEEL, seg=24, bevel=0.004, kind='metal'), (0.17, 0.007, 0))
bx(torus('rebord', 0.066, 0.005, (0, 0, 0), STEEL_D, seg=24, minor=5), (0.17, 0.015, 0))

# ---- l'écumoire à glace
S = Vector((-0.48, TOP + 0.006, 0.28)); RS = eul(0, 0.9, 0)
place(torus('anneau', 0.07, 0.009, (0, 0, 0), STEEL_D, seg=24, minor=6, kind='metal'), tuple(S), RS)
place(cyl('fond', 0.066, 0.005, (0, 0, 0), STEEL, seg=24, kind='metal'), tuple(S + Vector((0, -0.002, 0))), RS)
for k in range(7):
    a = k / 7 * math.tau
    rr = 0.035 if k else 0.0
    place(cyl('trou', 0.008, 0.007, (0, 0, 0), 0x2a3038, seg=8), tuple(S + RS @ Vector((math.cos(a) * rr, 0, math.sin(a) * rr))), RS)
place(cyl('manche', 0.009, 0.3, (0, 0, 0), WOOD, seg=8, bevel=0.003, kind='wood'), tuple(S + RS @ Vector((0.22, 0, 0))), RS @ eul(0, 0, math.pi / 2))
n = export(os.path.join(OUT, 'fishing.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.3)
print('fishing', n)

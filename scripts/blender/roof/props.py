"""Les petits meubles de la terrasse, un modèle chacun, pied à l'origine : tapis, lunette astronomique, bac à glace, glacière, lanterne, caisse de
l'arrosoir, poteau de guirlande. Tous en couleurs de sommets : ils fusionnent en un seul tracé (`useToy`)."""
from _toy import *

# --- le tapis de laine (2,6 × 3,0, centré) : larges rayures en relief, losanges et galons, gros glands aux deux bouts
reset()
W, L = 2.6, 3.0
CR = 0xe2d4bc
cols = [CR, TEAL, CR, MUST, CR, RED, CR, TEAL]
b = L / 8
its = []
for i, c in enumerate(cols):
    z = -L / 2 + b * (i + 0.5)
    rib = 3
    for k in range(rib):  # trois côtes par rayure
        its.append(((W, 0.03, b / rib - 0.004), (0, 0.015, z + (k - 1) * b / rib), mix(c, 0xffffff, 0.05 * (k == 1))))
boxes('laine', its, r=0.012)
mo = []
for i, c in enumerate(cols):
    z = -L / 2 + b * (i + 0.5)
    if c == CR:
        n = 8
        cc = (RED, TEAL, RUST, MUST)[(i // 2) % 4]
        for k in range(n):
            x = -W / 2 + W * (k + 0.5) / n
            mo.append(((0.13, 0.012, 0.13), (x, 0.03, z), cc, PI / 4))
            mo.append(((0.055, 0.012, 0.055), (x, 0.035, z), CR, PI / 4))
    else:
        n = 9
        for k in range(n):
            x = -W / 2 + W * (k + 0.5) / n
            mo.append(((0.15, 0.01, 0.034), (x, 0.031, z), CR))
boxes('motifs', mo, r=0)
for s in (-1, 1):
    boxes('lisiere', [((0.05, 0.036, L + 0.02), (s * W / 2, 0.017, 0), 0xcdb893)], r=0.014, seg=2)
    for k in range(16):
        x = -W / 2 + W * (k + 0.5) / 16
        ell('noeud', (0.026, 0.02, 0.022), (x, 0.018, s * (L / 2 + 0.018)), CR, seg=6)
        link('gland', (x, 0.016, s * (L / 2 + 0.025)), (x, 0.012, s * (L / 2 + 0.095)), 0.012, (CR, MUST)[k % 2], r1=0.024, seg=6)
toy('rug', ao=0.0, ao_dist=0.05, edge=0.25, vary=0.07)

# --- la lunette : trépied de bois à colliers de laiton, tablette, monture, tube sarcelle et laiton, pare-buée, chercheur, oculaire coudé
reset()
for i in range(3):
    a = i / 3 * math.tau + 0.5
    c, s = math.cos(a), math.sin(a)
    foot, top, kn = Vector((c * 0.42, 0.03, s * 0.42)), Vector((c * 0.055, 1.0, s * 0.055)), 0.5
    m = foot.lerp(top, kn)
    link('jambe', foot, m, 0.02, TEAK_L, r1=0.026, seg=10)
    link('jambe_h', m, top, 0.031, TEAK, r1=0.036, seg=10)
    place(cyl('collier', 0.038, 0.07, (0, 0, 0), BRASS, seg=12, bevel=0.01), m, rot_to(top - foot))
    ell('pied', (0.034, 0.03, 0.034), foot, STEEL, seg=10)
    link('entretoise', (0, 0.4, 0), foot.lerp(top, 0.38), 0.011, BRASS_D, seg=6)
cyl('tablette', 0.16, 0.026, (0, 0.415, 0), TEAK_L, seg=20, bevel=0.01)
torus('tablette_b', 0.158, 0.013, (0, 0.425, 0), TEAK_D, seg=20, minor=6)
for x, z, h in ((0.06, 0.05, 0.06), (-0.05, 0.07, 0.045), (0.0, -0.07, 0.07)):
    cyl('oculaire', 0.022, h, (x, 0.428 + h / 2, z), STEEL, seg=10, bevel=0.005)
    cyl('oculaire_b', 0.024, 0.012, (x, 0.428 + h, z), BRASS, seg=10)
cyl('tete', 0.085, 0.07, (0, 1.02, 0), BRASS, seg=18, bevel=0.018)
cyl('tete_b', 0.06, 0.06, (0, 1.08, 0), STEEL, seg=16, bevel=0.012)
rbox('fourche', (0.06, 0.16, 0.13), (0, 1.17, 0), BRASS_D, r=0.024, seg=3)
for x in (-0.05, 0.05):
    cyl('molette', 0.038, 0.03, (x, 1.18, 0), STEEL_L, rot=(0, 0, PI2), seg=12, bevel=0.007)
R, O = eul(-0.9, 0, 0), Vector((0, 1.27, 0))


def ring(name, y, r, h, col, r1=None, bev=0.0, seg=20):
    return place(cyl(name, r, h, (0, 0, 0), col, seg=seg, bevel=bev, r_top=r1), O + R @ Vector((0, y, 0)), R)


ring('tube', 0.14, 0.078, 0.62, TEAL, bev=0.006)
ring('tube_b', -0.27, 0.06, 0.24, BRASS, bev=0.006)
for y in (-0.16, 0.02, 0.24, 0.44):
    ring('bague', y, 0.088, 0.035, BRASS, bev=0.009)
ring('pare', 0.57, 0.098, 0.24, STEEL, bev=0.008)
ring('pare_b', 0.69, 0.107, 0.03, BRASS, bev=0.01)
ring('lentille', 0.702, 0.082, 0.02, 0x9fd0e0)
place(ell('eclat', (0.03, 0.006, 0.02), (0, 0, 0), 0xf4fdff, seg=8), O + R @ Vector((-0.025, 0.713, 0.02)), R)
place(cyl('chercheur', 0.03, 0.26, (0, 0, 0), STEEL, seg=12, bevel=0.006), O + R @ Vector((0.0, 0.12, 0.13)), R)
for y in (0.02, 0.22):
    place(rbox('patte', (0.03, 0.03, 0.08), (0, 0, 0), BRASS, r=0.01, seg=1), O + R @ Vector((0, y, 0.095)), R)
place(cyl('chercheur_b', 0.034, 0.02, (0, 0, 0), BRASS, seg=12), O + R @ Vector((0, 0.25, 0.13)), R)
place(rbox('renvoi', (0.08, 0.09, 0.09), (0, 0, 0), STEEL, r=0.025, seg=2), O + R @ Vector((0, -0.42, 0.0)), R)
place(cyl('ocul', 0.03, 0.1, (0, 0, 0), BRASS, seg=12, bevel=0.006), O + R @ Vector((0, -0.42, 0.08)), R @ eul(PI2, 0, 0))
place(cyl('ocul_b', 0.037, 0.035, (0, 0, 0), STEEL_D, seg=12, bevel=0.008), O + R @ Vector((0, -0.42, 0.14)), R @ eul(PI2, 0, 0))
for x in (-0.07, 0.07):
    place(cyl('mise', 0.024, 0.03, (0, 0, 0), BRASS_D, seg=10, bevel=0.005), O + R @ Vector((x, -0.3, 0)), R @ eul(0, 0, PI2))
toy('telescope', ao=0.4, ao_dist=0.12, edge=0.35)

# --- le bac à glace : zinc à nervures, ouvert, glace pilée, sept bouteilles et canettes, un torchon, un décapsuleur
reset()
lathe('bac', [(0.001, 0), (0.26, 0), (0.275, 0.015), (0.29, 0.1), (0.3, 0.11), (0.305, 0.13), (0.3, 0.15), (0.32, 0.27), (0.33, 0.28), (0.334, 0.3), (0.33, 0.32), (0.345, 0.39), (0.33, 0.4), (0.31, 0.39), (0.3, 0.3), (0.295, 0.27)], (0, 0, 0), ZINC, seg=30)
torus('ourlet', 0.34, 0.017, (0, 0.395, 0), ZINC_L, seg=30, minor=8)
cyl('fond', 0.31, 0.03, (0, 0.3, 0), 0xcfe4ee, seg=24)
for s in (-1, 1):
    sweep('anse', [(s * 0.33, 0.33, -0.08), (s * 0.4, 0.31, -0.06), (s * 0.41, 0.3, 0.06), (s * 0.33, 0.33, 0.08)], 0.014, ZINC_D, seg=7, sub=4)
    rbox('platine', (0.02, 0.06, 0.2), (s * 0.325, 0.33, 0), ZINC_D, r=0.008, seg=1)
rng = random.Random(3)
ice = []
for k in range(34):
    a, q = k * 2.4, math.sqrt((k + 0.5) / 34) * 0.265
    ice.append(((0.075, 0.06, 0.07), (math.cos(a) * q, 0.325 + rng.random() * 0.03, math.sin(a) * q), (0xe6f4fa, 0xd2e8f2, 0xf6fcff)[k % 3], eul(rng.uniform(-0.5, 0.5), rng.uniform(0, 3), rng.uniform(-0.5, 0.5))))
boxes('glacons', ice, r=0.018, seg=1)


def bottle(x, z, col, lab, capc, tx, tz, s=1.0, y=0.22):
    R3 = eul(tx, 0, tz)
    o = Vector((x, y, z))
    q = lambda prof, c, nm, sg: place(lathe(nm, [(r * s, h * s) for r, h in prof], (0, 0, 0), c, seg=sg), o, R3)
    q([(0.001, 0), (0.044, 0), (0.048, 0.02), (0.048, 0.19), (0.04, 0.225), (0.02, 0.262), (0.018, 0.33), (0.001, 0.33)], col, 'bouteille', 14)
    q([(0.02, 0.08), (0.0505, 0.08), (0.0505, 0.165), (0.02, 0.165)], lab, 'etiquette', 14)
    q([(0.001, 0.305), (0.025, 0.305), (0.024, 0.337), (0.001, 0.34)], capc, 'capsule', 10)


bottle(-0.13, 0.05, 0x8a2436, CREAM, BRASS, -0.1, 0.32, 1.15)
bottle(0.09, -0.12, 0x4c8a5c, CREAM, RED, -0.28, -0.12, 1.05)
bottle(0.13, 0.09, 0xd98a34, 0xf6e7c4, BRASS, 0.22, -0.28)
bottle(-0.05, -0.15, 0x4c8a5c, MUST, RED, -0.3, 0.12)
bottle(0.0, 0.15, 0x6ab4c4, 0xf6e7c4, STEEL_L, 0.3, 0.05, 0.95)
bottle(0.02, 0.0, 0xc4542e, CREAM, BRASS, 0.05, -0.06, 1.0, 0.25)
for x, z, c in ((-0.2, -0.08, 0xe2604c), (0.21, -0.03, 0xf0c04a)):
    R3 = eul(-0.2, 0, -x)
    o = Vector((x, 0.3, z))
    place(lathe('canette', [(0.001, 0), (0.036, 0), (0.042, 0.012), (0.042, 0.115), (0.034, 0.13), (0.001, 0.13)], (0, 0, 0), c, seg=12), o, R3)
    place(cyl('canette_c', 0.035, 0.008, (0, 0, 0), ZINC_L, seg=12), o + R3 @ Vector((0, 0.132, 0)), R3)
# le torchon plié sur le bord, côté caméra
RT = eul(0, 0.75, 0)
for i in range(7):
    c = CREAM if i % 2 == 0 else RED
    x = -0.105 + i * 0.035
    o = RT @ Vector((x, 0, 0.352))
    place(rbox('torchon', (0.0352, 0.2, 0.016), (0, 0, 0), c, r=0.007, seg=1), (o.x, 0.31, o.z), RT @ eul(-0.12, 0, 0))
    o = RT @ Vector((x, 0, 0.34))
    place(rbox('torchon_h', (0.0352, 0.03, 0.05), (0, 0, 0), c, r=0.012, seg=1), (o.x, 0.413, o.z), RT)
toy('icetub', ao=0.5, ao_dist=0.12, edge=0.35)

# --- la glacière : caisse rainurée, couvercle crème, poignées, robinet ; dessus : serviette rayée, carafe de citronnade et deux verres
reset()
rbox('caisse', (0.74, 0.36, 0.46), (0, 0.21, 0), TEAL, r=0.06, seg=3)
boxes('nervures', [((0.75, 0.03, 0.47), (0, y, 0), 0x3d8080) for y in (0.12, 0.3)], r=0.012)
for x in (-0.27, 0.27):
    boxes('patin', [((0.1, 0.05, 0.44), (x, 0.028, 0), STEEL)], r=0.015)
rbox('couvercle', (0.79, 0.1, 0.51), (0, 0.42, 0), CREAM, r=0.045, seg=3)
rbox('joint', (0.75, 0.02, 0.47), (0, 0.37, 0), CREAM_D, r=0.008, seg=1)
for s in (-1, 1):
    sweep('poignee', [(s * 0.37, 0.3, -0.12), (s * 0.44, 0.3, -0.1), (s * 0.44, 0.3, 0.1), (s * 0.37, 0.3, 0.12)], 0.018, STEEL, seg=8, sub=3)
rbox('fermoir', (0.11, 0.11, 0.03), (0, 0.35, 0.24), BRASS, r=0.014, seg=2)
rbox('plaque', (0.24, 0.1, 0.014), (-0.2, 0.21, 0.233), CREAM, r=0.03, seg=2)
rbox('plaque_b', (0.18, 0.03, 0.012), (-0.2, 0.21, 0.24), RED, r=0.008, seg=1)
cyl('robinet', 0.026, 0.05, (0.27, 0.1, 0.25), STEEL_L, rot=(PI2, 0, 0), seg=10, bevel=0.006)
boxes('serviette', [((0.052, 0.035, 0.3), (-0.29 + i * 0.05, 0.487, 0.0), (PINK, CREAM)[i % 2], 0) for i in range(6)], r=0.012, seg=1)
boxes('serviette2', [((0.052, 0.03, 0.27), (-0.28 + i * 0.05, 0.517, 0.01), (CREAM, PINK)[i % 2], 0) for i in range(5)], r=0.012, seg=1)
lathe('carafe', [(0.001, 0), (0.06, 0), (0.072, 0.02), (0.075, 0.1), (0.055, 0.15), (0.052, 0.17), (0.06, 0.19), (0.05, 0.19), (0.001, 0.165)], (0.14, 0.47, -0.05), 0xf6dc7a, seg=16)
sweep('anse', [(0.2, 0.63, -0.05), (0.26, 0.62, -0.05), (0.26, 0.54, -0.05), (0.21, 0.52, -0.05)], 0.011, 0xdceef0, seg=6, sub=3)
ell('citron', (0.036, 0.012, 0.036), (0.14, 0.645, -0.05), 0xfff0a8, seg=10)
for x, z in ((0.2, 0.12), (0.31, 0.05)):
    lathe('verre', [(0.001, 0), (0.028, 0), (0.036, 0.09), (0.03, 0.09), (0.001, 0.075)], (x, 0.47, z), 0xf8e69a, seg=12)
    link('paille', (x, 0.5, z), (x + 0.03, 0.62, z - 0.02), 0.006, RED, seg=5)
toy('cooler', ao=0.5, ao_dist=0.12, edge=0.35)

# --- la lanterne : socle, quatre montants, toit à deux étages, anneau (la bougie reste en TSX, dedans)
reset()
rbox('socle', (0.26, 0.035, 0.26), (0, 0.0175, 0), STEEL, r=0.014, seg=2)
rbox('socle2', (0.21, 0.025, 0.21), (0, 0.045, 0), STEEL_L, r=0.01, seg=1)
its = []
for sx in (-1, 1):
    for sz in (-1, 1):
        its.append(((0.024, 0.32, 0.024), (sx * 0.095, 0.2, sz * 0.095), STEEL))
for s in (-1, 1):
    for y in (0.07, 0.345):
        its += [((0.19, 0.02, 0.02), (0, y, s * 0.095), STEEL), ((0.02, 0.02, 0.19), (s * 0.095, y, 0), STEEL)]
boxes('montants', its, r=0.007)
lathe('toit', [(0.001, 0.355), (0.17, 0.355), (0.175, 0.37), (0.1, 0.43), (0.07, 0.44), (0.065, 0.46), (0.075, 0.47), (0.03, 0.5), (0.001, 0.505)], (0, 0, 0), STEEL, seg=4, rot=(0, PI / 4, 0))
ell('bouton', (0.018, 0.018, 0.018), (0, 0.508, 0), BRASS, seg=8)
torus('anneau', 0.05, 0.01, (0, 0.555, 0), STEEL_L, rot=(PI2, 0, 0), seg=16, minor=6)
toy('lantern', ao=0.4, ao_dist=0.08, edge=0.4)

# --- la caisse sous l'arrosoir : lattes, montants, une paire de gants et un transplantoir dedans
reset()
h = 0.4
its = [((0.36, 0.34, 0.36), (0, 0.19, 0), TEAK_DD)]
for j in range(3):
    y = 0.075 + j * 0.125
    for s in (-1, 1):
        its += [((0.42, 0.105, 0.028), (0, y, s * 0.197), (TEAK, TEAK_L, TEAK)[(j + (s > 0)) % 3]), ((0.028, 0.105, 0.42), (s * 0.197, y, 0), (TEAK_L, TEAK, TEAK_L)[j])]
for sx in (-1, 1):
    for sz in (-1, 1):
        its.append(((0.055, 0.39, 0.055), (sx * 0.19, 0.195, sz * 0.19), TEAK_D))
for i in range(4):
    its.append(((0.42, 0.028, 0.095), (0, 0.386, -0.156 + i * 0.104), (TEAK_L, TEAK, 0xc99a68, TEAK)[i]))
boxes('caisse', its, r=0.013, seg=1)
toy('canstand', ao=0.15, ao_dist=0.05, edge=0.35)

# --- un poteau de guirlande : pied de fonte, mât tourné, embout et crochet de laiton (haut du mât à 2,87)
reset()
lathe('mat', [(0.001, 0), (0.075, 0), (0.08, 0.02), (0.06, 0.05), (0.055, 0.1), (0.05, 1.4), (0.044, 2.72), (0.001, 2.72)], (0, 0, 0), TEAK, seg=12)
for y in (0.3, 1.5, 2.55):
    cyl('bague', 0.058, 0.05, (0, y, 0), STEEL, seg=12, bevel=0.01)
lathe('embout', [(0.045, 2.68), (0.062, 2.7), (0.062, 2.75), (0.04, 2.78), (0.03, 2.8), (0.055, 2.84), (0.06, 2.88), (0.04, 2.925), (0.001, 2.94)], (0, 0, 0), BRASS, seg=14)
toy('pole', ao=0.3, ao_dist=0.1, edge=0.3)

# --- le poteau de devant (l'interrupteur de la nuit) : le même, planté dans un grand pot fleuri de géraniums, une guirlande de fanions
reset()
lathe('mat', [(0.001, 0.25), (0.055, 0.25), (0.05, 1.4), (0.044, 2.72), (0.001, 2.72)], (0, 0, 0), TEAK, seg=12)
for y in (0.62, 1.5, 2.55):
    cyl('bague', 0.058, 0.05, (0, y, 0), STEEL, seg=12, bevel=0.01)
lathe('embout', [(0.045, 2.68), (0.062, 2.7), (0.062, 2.75), (0.04, 2.78), (0.03, 2.8), (0.055, 2.84), (0.06, 2.88), (0.04, 2.925), (0.001, 2.94)], (0, 0, 0), BRASS, seg=14)
pot((0, 0, 0), 0.245, 0.34, seg=24)
LEAF = shell_leaves(random.Random(2), (0, 0.36, 0), (0.24, 0.12, 0.24), 80, 0.1, 0.085, [0x5f9a52, 0x74b060, 0x4c8446])
ell('coeur', (0.19, 0.07, 0.19), (0, 0.35, 0), 0x42703a, seg=12)
leaves('feuilles', LEAF)
for k in range(11):
    a, q = k * 2.4 + 0.3, 0.14 + (k % 3) * 0.045
    x, z, y = math.cos(a) * q, math.sin(a) * q, 0.47 + (k % 4) * 0.022
    c = (0xe2503e, 0xf07a86, 0xe2503e, 0xf6b0a8)[k % 4]
    link('tige', (x * 0.7, 0.34, z * 0.7), (x, y, z), 0.007, 0x74b060, seg=4)
    for j in range(5):
        b = j * 1.2566
        ell('fleur', (0.022, 0.018, 0.022), (x + math.cos(b) * 0.024, y + 0.004 * (j % 2), z + math.sin(b) * 0.024), mix(c, 0xffffff, 0.1 * (j % 2)), seg=6)
    ell('fleur', (0.024, 0.02, 0.024), (x, y + 0.016, z), mix(c, 0xffffff, 0.15), seg=6)
# l'interrupteur : un boîtier de laiton et son levier, à hauteur de main
rbox('boitier', (0.1, 0.15, 0.06), (0, 1.3, 0.06), STEEL, r=0.02, seg=2)
rbox('levier', (0.024, 0.07, 0.03), (0, 1.32, 0.1), BRASS, r=0.01, seg=1, rot=(-0.4, 0, 0))
ell('voyant', (0.012, 0.012, 0.008), (0, 1.25, 0.093), 0xf6c24a, seg=8)
toy('lamppost', ao=0.45, ao_dist=0.12, edge=0.3)

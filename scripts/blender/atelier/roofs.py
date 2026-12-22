"""Les toits de Paris (le dehors de l'atelier), un modèle par élément, en couleurs de sommets ; tous partagent un matériau qui se fond dans la
brume et prend la neige (src/scene/atelier/out/props.ts). Les vitres (qui s'allument le soir) et les pans de zinc restent en TSX."""
from _lib import *
OUTK = dict(ao=0.4, ao_dist=0.22, vary=0.06)

# ---------------------------------------------------------------- la lucarne (repère de Dormer : centre du corps, face +z ; la vitre à z = 0,255)
reset()
rbox('joues', (0.58, 0.8, 0.56), (0, -0.01, -0.04), ZINC, r=0.03, seg=2)
def arch(rx, ry, n=9):
    return [(math.cos(i / n * PI) * rx, math.sin(i / n * PI) * ry) for i in range(n + 1)]
prism('toit', [(0.4, -0.03)] + arch(0.4, 0.2) + [(-0.4, -0.03)], 0.74, ZINC, pos=(0, 0.36, 0.0), r=0.02, seg=1)
prism('fronton', [(0.36, -0.03)] + arch(0.36, 0.165) + [(-0.36, -0.03)], 0.07, TRIM, pos=(0, 0.345, 0.375), r=0.015, seg=1)
prism('tympan', [(0.25, 0.0)] + arch(0.25, 0.1, 7) + [(-0.25, 0.0)], 0.02, 0xd9ccb6, pos=(0, 0.355, 0.41), r=0.006, seg=1)
ell('oeil', (0.045, 0.045, 0.018), (0, 0.395, 0.42), 0x5a6a80, seg=8)
for s in (-1, 1):
    rbox('jambage', (0.12, 0.72, 0.1), (s * 0.255, -0.02, 0.29), TRIM, r=0.022, seg=2)
    rbox('chapiteau', (0.15, 0.06, 0.13), (s * 0.255, 0.31, 0.3), TRIM, r=0.018, seg=1)
    rbox('base', (0.15, 0.07, 0.13), (s * 0.255, -0.34, 0.3), TRIM, r=0.018, seg=1)
rbox('appui', (0.66, 0.075, 0.2), (0, -0.4, 0.31), TRIM, r=0.025, seg=2)
rbox('bati_v', (0.03, 0.62, 0.035), (0, -0.04, 0.272), 0xfbf8f0, r=0.008, seg=1)
for y in (0.08, -0.14):
    rbox('bati_h', (0.4, 0.026, 0.032), (0, y, 0.272), 0xfbf8f0, r=0.008, seg=1)
lathe('epi', [(0.001, 0), (0.04, 0), (0.025, 0.03), (0.04, 0.07), (0.02, 0.11), (0.006, 0.19), (0.001, 0.19)], (0, 0.55, 0.3), ZINC_L, seg=8)
savev('dormer', **OUTK)

# ---------------------------------------------------------------- les souches de cheminée : enduit usé, briques qui affleurent, corniche, mitrons variés
def chimney(pots, seed):
    reset()
    r = random.Random(seed)
    w = 0.26 * pots + 0.14
    rbox('souche', (w, 1.1, 0.46), (0, 0.55, 0), PLASTER, r=0.035, seg=2)
    rbox('solin', (w + 0.1, 0.12, 0.56), (0, 0.05, 0), ZINC_L, r=0.03, seg=2)
    B = (0xc47a54, 0xb8694a, 0xd08a62)
    # des briques à nu, en paquets, sur la face avant (+z) et le côté (+x)
    spots = [(-0.24 * w, 0.68)] + ([(0.16 * w, 0.34)] if pots < 5 else [(0.02 * w, 0.32), (0.27 * w, 0.7)])
    for cx, cy in spots:
        for j in range(3):
            for i in range(3 - (j % 2)):
                rbox('brique', (0.115, 0.05, 0.02), (cx + (i - 1 + (j % 2) * 0.5) * 0.128, cy + j * 0.062, 0.228), r.choice(B), r=0.008, seg=1)
    for j in range(4):
        for i in range(2):
            rbox('brique_c', (0.02, 0.05, 0.115), (w / 2 - 0.002, 0.42 + j * 0.062, -0.05 + i * 0.128 + (j % 2) * 0.05), r.choice(B), r=0.008, seg=1)
    # les chaînes d'angle
    for s in (-1, 1):
        for j in range(5):
            rbox('chaine', (0.1 if j % 2 else 0.15, 0.13, 0.05), (s * (w / 2 - (0.045 if j % 2 else 0.07)), 0.2 + j * 0.19, 0.215), TRIM, r=0.016, seg=1)
    rbox('corniche', (w + 0.08, 0.07, 0.54), (0, 1.08, 0), TRIM, r=0.022, seg=2)
    rbox('corniche2', (w + 0.17, 0.075, 0.63), (0, 1.145, 0), TRIM, r=0.028, seg=2)
    rbox('dalle', (w + 0.04, 0.05, 0.5), (0, 1.2, 0), 0xd8c4a2, r=0.02, seg=1)
    for i in range(pots):
        x = -0.13 * (pots - 1) + i * 0.26
        h = 0.34 + 0.07 * r.random()
        c = r.choice((0xc7703e, 0xd27e4c, 0xb8623a))
        kind = (i * 7 + seed) % 5
        lathe('mitron', [(0.001, 0), (0.108, 0), (0.108, 0.04), (0.092, 0.06), (0.08, h * 0.8), (0.096, h * 0.84), (0.1, h * 0.93), (0.09, h), (0.066, h), (0.062, h * 0.7), (0.001, h * 0.7)], (x, 1.21, 0), c, seg=14)
        if kind == 1:  # un lanternon de zinc sur le mitron
            for k in range(3):
                a = k * math.tau / 3 + 0.3
                link('tige', (x + math.cos(a) * 0.07, 1.2 + h, math.sin(a) * 0.07), (x + math.cos(a) * 0.08, 1.31 + h, math.sin(a) * 0.08), 0.008, IRON, seg=5)
            lathe('chapeau', [(0.001, 0), (0.12, 0), (0.115, 0.016), (0.05, 0.07), (0.001, 0.085)], (x, 1.3 + h, 0), ZINC, seg=14)
        elif kind == 3:
            torus('cercle', 0.088, 0.01, (x, 1.21 + h * 0.5, 0), IRON, seg=14, minor=5)
    # les échelons de ramoneur, sur le côté
    for j in range(4):
        y = 0.28 + j * 0.2
        sweep('echelon', [(w / 2, y, 0.17), (w / 2 + 0.08, y, 0.17), (w / 2 + 0.08, y, 0.05), (w / 2, y, 0.05)], 0.011, IRON, seg=5, sub=2)
    savev(f'chimney{pots}', decimate=0.7, **OUTK)
for p, s in ((2, 2), (3, 4), (4, 7), (5, 11), (6, 18)):
    chimney(p, s)

# ---------------------------------------------------------------- l'antenne râteau
reset()
rbox('patte', (0.16, 0.05, 0.16), (0, 0.025, 0), ZINC, r=0.015, seg=1)
cyl('mat', 0.026, 1.7, (0, 0.85, 0), 0x8a929e, r_top=0.02, seg=8)
for y, L, n in ((1.55, 0.95, 6), (1.2, 0.7, 4)):
    M = eul(0, 0.5, 0)
    p = lambda x, z=0.0: tuple(Vector((0, y, 0)) + M @ Vector((x, 0, z)))
    link('barre', p(-L / 2), p(L / 2), 0.014, 0x9aa2ae, seg=6)
    for i in range(n):
        x = -L / 2 + 0.04 + i * (L - 0.08) / (n - 1)
        s = 0.12 + 0.1 * (1 - i / n)
        link('brin', p(x, -s), p(x, s), 0.0095, 0xb4bac4, seg=5)
    ell('serre', (0.034, 0.03, 0.034), (0, y, 0), IRON, seg=8)
for a in (0.4, 2.5, 4.6):
    link('hauban', (0, 1.0, 0), (math.cos(a) * 0.36, 0.01, math.sin(a) * 0.36), 0.006, 0x6a707c, seg=4)
savev('antenna', **OUTK)

# ---------------------------------------------------------------- le château d'eau de zinc
reset()
for x in (-1, 1):
    for z in (-1, 1):
        link('pied', (x * 0.4, 0, z * 0.4), (x * 0.33, 0.86, z * 0.33), 0.04, IRON, r1=0.034, seg=8)
        rbox('semelle', (0.15, 0.04, 0.15), (x * 0.4, 0.02, z * 0.4), TRIM, r=0.014, seg=1)
for (x0, z0), (x1, z1) in (((-1, 1), (1, 1)), ((1, 1), (1, -1)), ((-1, -1), (-1, 1)), ((1, -1), (-1, -1))):
    link('croix', (x0 * 0.39, 0.12, z0 * 0.39), (x1 * 0.34, 0.76, z1 * 0.34), 0.013, IRON, seg=5)
    link('croix', (x1 * 0.39, 0.12, z1 * 0.39), (x0 * 0.34, 0.76, z0 * 0.34), 0.013, IRON, seg=5)
rbox('plateforme', (1.0, 0.075, 1.0), (0, 0.885, 0), IRON, r=0.025, seg=2)
cyl('cuve', 0.45, 0.86, (0, 1.35, 0), ZINC, seg=30, bevel=0.03)
for i in range(20):  # les douelles de tôle
    a = i / 20 * math.tau
    link('joint', (math.cos(a) * 0.452, 0.95, math.sin(a) * 0.452), (math.cos(a) * 0.452, 1.75, math.sin(a) * 0.452), 0.011, ZINC_L, seg=4)
for y in (1.02, 1.36, 1.68):
    torus('cercle', 0.463, 0.021, (0, y, 0), 0x4a4f5c, seg=30, minor=6)
    for k in range(4):
        a = k * PI / 2 + 0.7
        ell('boulon', (0.03, 0.036, 0.03), (math.cos(a) * 0.478, y, math.sin(a) * 0.478), 0x6a7080, seg=8)
lathe('toit', [(0.001, 0), (0.52, 0), (0.55, 0.02), (0.53, 0.05), (0.3, 0.2), (0.1, 0.35), (0.05, 0.37), (0.001, 0.37)], (0, 1.78, 0), ZINC_L, seg=30)
for i in range(12):
    a = i / 12 * math.tau
    sweep('arete', [(math.cos(a) * 0.53, 1.835, math.sin(a) * 0.53), (math.cos(a) * 0.3, 1.985, math.sin(a) * 0.3), (math.cos(a) * 0.08, 2.14, math.sin(a) * 0.08)], 0.011, ZINC, seg=4, sub=2)
ell('boule', (0.055, 0.06, 0.055), (0, 2.18, 0), 0xd9a84a, seg=12)
for z in (-0.09, 0.09):
    link('echelle', (0.6, 0.0, z), (0.52, 1.85, z), 0.017, IRON, seg=6)
for i in range(8):
    y = 0.16 + i * 0.22
    link('barreau', (0.6 - 0.08 * y / 1.85, y, -0.09), (0.6 - 0.08 * y / 1.85, y, 0.09), 0.012, IRON, seg=5)
sweep('tuyau', [(0.0, 0.9, 0.46), (0.0, 0.5, 0.52), (0.05, 0.1, 0.56), (0.3, 0.05, 0.6)], 0.032, 0xb07a52, seg=8)
savev('watertower', **OUTK)

# ---------------------------------------------------------------- la verrière d'artiste (les vitres en TSX, mêmes cotes que Skylight)
reset()
W, D, E, H = 1.9, 1.3, 0.28, 0.5
rbox('socle', (W + 0.12, E, D + 0.12), (0, E / 2, 0), ZINC, r=0.04, seg=2)
rbox('bavette', (W + 0.24, 0.04, D + 0.24), (0, 0.02, 0), ZINC_L, r=0.014, seg=1)
for s in (-1, 1):
    prism('pignon', [(-D / 2, 0), (D / 2, 0), (0, H)], 0.05, 0xc9d1db, pos=(s * (W / 2 - 0.01), E, 0), R3=eul(0, PI / 2, 0), r=0.012, seg=1)
    link('rive', (s * W / 2, E + 0.02, D / 2), (s * W / 2, E + H + 0.02, 0), 0.032, IRON, seg=6)
    link('rive', (s * W / 2, E + 0.02, -D / 2), (s * W / 2, E + H + 0.02, 0), 0.032, IRON, seg=6)
for i in range(1, 6):
    x = -W / 2 + i * W / 6
    link('fer', (x, E + 0.02, D / 2), (x, E + H + 0.015, 0), 0.017, IRON, seg=5)
for t in (0.34, 0.67):
    link('fer_h', (-W / 2, E + H * t + 0.015, D / 2 * (1 - t)), (W / 2, E + H * t + 0.015, D / 2 * (1 - t)), 0.014, IRON, seg=5)
link('faitage', (-W / 2 - 0.03, E + H + 0.03, 0), (W / 2 + 0.03, E + H + 0.03, 0), 0.045, IRON, seg=8)
for s in (-1, 1):
    ell('epi', (0.05, 0.06, 0.05), (s * W / 2, E + H + 0.08, 0), 0xd9a84a, seg=8)
link('seuil', (-W / 2, E + 0.02, D / 2), (W / 2, E + 0.02, D / 2), 0.03, IRON, seg=6)
savev('skylight', **OUTK)

# ---------------------------------------------------------------- la cage d'escalier (la vitre en TSX : (0,3 ; 0,6 ; 0,48))
reset()
rbox('murs', (1.3, 0.96, 0.95), (0, 0.48, 0), PLASTER, r=0.04, seg=2)
rbox('solin', (1.4, 0.1, 1.05), (0, 0.04, 0), ZINC_L, r=0.03, seg=1)
put(rbox('corniche', (1.48, 0.08, 1.12), (0, 0, 0), TRIM, r=0.028, seg=2), (0, 0.98, 0), 0.07)
put(rbox('toit', (1.56, 0.06, 1.2), (0, 0, 0), ZINC, r=0.022, seg=2), (0, 1.045, 0), 0.07)
for i in range(6):
    put(rbox('joint', (0.03, 0.03, 1.18), (0, 0, 0), ZINC_L, r=0.01, seg=1), (-0.65 + i * 0.26, 1.085, 0), 0.07)
rbox('chambranle', (0.54, 0.8, 0.05), (-0.28, 0.42, 0.475), TRIM, r=0.02, seg=1)
rbox('porte', (0.42, 0.7, 0.05), (-0.28, 0.38, 0.492), 0x4a6a78, r=0.016, seg=1)
for y in (0.55, 0.24):
    rbox('panneau', (0.3, 0.24, 0.02), (-0.28, y, 0.518), 0x5f8290, r=0.012, seg=1)
ell('poignee', (0.022, 0.022, 0.022), (-0.12, 0.38, 0.535), 0xd9a84a, seg=8)
for s in (-1, 1):
    rbox('cadre', (0.05, 0.42, 0.05), (0.3 + s * 0.17, 0.6, 0.48), TRIM, r=0.014, seg=1)
    rbox('cadre_h', (0.42, 0.05, 0.06), (0.3, 0.6 + s * 0.18, 0.485), TRIM, r=0.014, seg=1)
rbox('croisillon', (0.022, 0.32, 0.02), (0.3, 0.6, 0.505), 0xfbf8f0, r=0.005, seg=1)
lathe('event', [(0.001, 0), (0.09, 0), (0.075, 0.03), (0.07, 0.46), (0.001, 0.46)], (0.45, 1.03, -0.2), ZINC, seg=14)
lathe('event_c', [(0.001, 0), (0.14, 0), (0.13, 0.03), (0.05, 0.1), (0.001, 0.11)], (0.45, 1.52, -0.2), ZINC_L, seg=14)
for x, z, c in ((-0.72, 0.66, 0xe0586e), (0.05, 0.62, 0xf0d27a)):
    potv(x, 0.0, z, 0.1, 0.17, 0xc7703e, seg=12)
    for i in range(7):
        a = i * 2.4
        ell('buis', (0.07, 0.06, 0.07), (x + math.cos(a) * 0.06, 0.22 + 0.02 * (i % 3), z + math.sin(a) * 0.06), LEAF, seg=8)
        ell('fleur', (0.028, 0.025, 0.028), (x + math.cos(a + 1) * 0.08, 0.28 + 0.01 * (i % 3), z + math.sin(a + 1) * 0.08), c, seg=6)
savev('staircage', **OUTK)

# ---------------------------------------------------------------- le linge (fil le long de x, de 0 à 3)
reset()
for x in (0, 3):
    lathe('poteau', [(0.001, 0), (0.1, 0), (0.095, 0.08), (0.07, 0.13), (0.06, 1.4), (0.085, 1.43), (0.085, 1.48), (0.05, 1.53), (0.001, 1.6)], (x, 0, 0), 0xc99466, seg=12)
    rbox('sabot', (0.3, 0.05, 0.3), (x, 0.025, 0), ZINC_L, r=0.016, seg=1)
def ly(x):
    return 1.4 - 0.2 * (1 - ((x - 1.5) / 1.5) ** 2) * 0.55
sweep('fil', [(x * 0.5, ly(x * 0.5), 0) for x in range(7)], 0.012, 0xf3eee2, seg=5, sub=3)
def pins(x, w):
    for s in (-0.42, 0.42):
        rbox('pince', (0.03, 0.075, 0.034), (x + s * w, ly(x + s * w) + 0.004, 0), 0xc99466, r=0.009, seg=1)
# la marinière (raies bleues), le drap crème, la serviette rose, le pantalon, le torchon
o = cloth(0.42, 0.5, 0xf6f1e6, (0.42, ly(0.42), 0), nx=8, ny=18, th=0.03)
recolor(o, lambda x, y, z, i: 0x4a6f9a if int((-y) / 0.0556) % 2 and y < -0.05 else 0xf6f1e6)
for s in (-1, 1):
    m = link('manche', (0.42 + s * 0.18, ly(0.42) - 0.05, 0), (0.42 + s * 0.3, ly(0.42) - 0.22, 0.01), 0.055, 0xf6f1e6, r1=0.045, seg=10)
    link('manche_r', (0.42 + s * 0.25, ly(0.42) - 0.15, 0.005), (0.42 + s * 0.275, ly(0.42) - 0.185, 0.008), 0.053, 0x4a6f9a, r1=0.0515, seg=10)
pins(0.42, 0.42)
cloth(0.66, 0.78, 0xfaf5ea, (1.06, ly(1.06), 0), nx=16, ny=6, amp=0.026)
pins(1.06, 0.66)
o = cloth(0.34, 0.44, 0xe58a8a, (1.64, ly(1.64), 0), nx=8, ny=14)
recolor(o, lambda x, y, z, i: 0xf6e0d8 if -0.4 < y < -0.31 else 0xe58a8a)
pins(1.64, 0.34)
rbox('ceinture', (0.32, 0.09, 0.055), (2.08, ly(2.08) - 0.045, 0), 0x3f5f86, r=0.02, seg=2)
for s in (-1, 1):
    link('jambe', (2.08 + s * 0.082, ly(2.08) - 0.06, 0), (2.08 + s * 0.105, ly(2.08) - 0.6, 0.015), 0.08, 0x3f5f86, r1=0.07, seg=12, bevel=0.01)
pins(2.08, 0.3)
cloth(0.4, 0.42, 0xf0d27a, (2.56, ly(2.56), 0), nx=10, ny=5)
pins(2.56, 0.4)
lathe('panier', [(0.001, 0), (0.17, 0), (0.22, 0.2), (0.235, 0.21), (0.21, 0.21), (0.165, 0.04), (0.001, 0.04)], (0.9, 0, 0.42), 0xc9a26a, seg=18)
torus('panier_b', 0.224, 0.018, (0.9, 0.21, 0.42), 0xa87c48, seg=18, minor=6)
for i, c in enumerate((0xfaf5ea, 0xa9c9a0, 0x8fb0d8)):
    ell('linge', (0.13, 0.07, 0.12), (0.9 + (i - 1) * 0.06, 0.2 + i * 0.02, 0.42 + (i % 2) * 0.05), c, seg=10)
savev('laundry', **OUTK)

# ---------------------------------------------------------------- le potager de toit : caisses de planches, salades, tomates, choux, arrosoir
reset()
rnd = random.Random(5)
WOOD, WOOD_D, TOM = 0xb9855a, 0x8f6240, 0xd9453b
def crate(z):
    for y in (0.07, 0.2):
        for s in (-1, 1):
            rbox('planche', (1.0, 0.115, 0.04), (0, y, z + s * 0.21), WOOD, r=0.014, seg=1)
            rbox('planche', (0.04, 0.115, 0.42), (s * 0.49, y, z), WOOD_D, r=0.014, seg=1)
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('coin', (0.07, 0.31, 0.07), (sx * 0.48, 0.155, z + sz * 0.205), WOOD_D, r=0.016, seg=1)
    rbox('terre', (0.94, 0.04, 0.4), (0, 0.25, z), SOIL, r=0.015, seg=1)
crate(0); crate(0.72)
def salad(x, z, c, c2, s=1.0):
    for ring, (n, up, L) in enumerate(((7, 0.35, 1.0), (5, 1.0, 0.75))):
        for i in range(n):
            a = i / n * math.tau + ring * 0.5
            leaf((x, 0.27 + ring * 0.02, z), (math.cos(a), up, math.sin(a)), (0, 1, 0), 0.15 * L * s, 0.13 * s, c if i % 2 else c2, bend=0.15, n=8)
    ell('coeur', (0.05 * s, 0.05 * s, 0.05 * s), (x, 0.32, z), c2, seg=8)
for i, x in enumerate((-0.34, -0.11, 0.12, 0.35)):
    salad(x, 0.05 * (-1) ** i, 0x86b86a, 0xa8d088) if i % 2 == 0 else salad(x, 0.05 * (-1) ** i, 0x8a5a7a, 0xb084a0)
def tomato(x, y, z, h, s=1.0):
    link('tuteur', (x, y, z), (x, y + h, z), 0.011, 0xd2b07c, seg=5)
    for k in range(6):
        a, yy = k * 2.4, y + h * (0.22 + 0.12 * k)
        for q in (0, 1):
            leaf((x, yy, z), (math.cos(a + q * 2.6), 0.25, math.sin(a + q * 2.6)), (0, 1, 0), 0.17 * s, 0.13 * s, LEAF if (k + q) % 2 else LEAF_D, bend=0.4, n=8)
    for k in range(5):
        a = k * 1.9 + 0.5
        ell('tomate', (0.045 * s, 0.04 * s, 0.045 * s), (x + math.cos(a) * 0.075 * s, y + h * (0.24 + 0.11 * k), z + abs(math.sin(a)) * 0.08 * s), TOM if k % 4 else 0xf0a040, seg=10)
for i, x in enumerate((-0.34, -0.11, 0.12, 0.35)):
    tomato(x, 0.26, 0.72 + 0.03 * (-1) ** i, 0.72)
potv(1.2, 0, 0.35, 0.21, 0.34, 0xc7703e)
tomato(1.2, 0.28, 0.35, 0.92, 1.35)
# l'arrosoir de zinc
cyl('arrosoir', 0.11, 0.2, (1.15, 0.1, -0.3), 0x7a9a8a, seg=16, bevel=0.012, r_top=0.095)
link('bec', (1.25, 0.07, -0.3), (1.42, 0.23, -0.3), 0.026, 0x7a9a8a, r1=0.018, seg=8)
link('pomme', (1.41, 0.22, -0.3), (1.45, 0.255, -0.3), 0.02, 0x7a9a8a, r1=0.04, seg=10)
sweep('anse', [(1.08, 0.18, -0.3), (1.04, 0.3, -0.3), (1.15, 0.34, -0.3), (1.23, 0.19, -0.3)], 0.013, 0x5f7d70, seg=6)
savev('roofgarden', **OUTK)

# ---------------------------------------------------------------- la parabole sur son mât
reset()
rbox('embase', (0.3, 0.07, 0.3), (0, 0.035, 0), TRIM, r=0.025, seg=1)
cyl('mat', 0.05, 1.0, (0, 0.55, 0), 0x8a929e, r_top=0.042, seg=12)
for y in (0.12, 0.95):
    cyl('collier', 0.064, 0.05, (0, y, 0), IRON, seg=12, bevel=0.01)
R = eul(0.8, 0, 0)
C = Vector((0, 1.05, 0.06))
o = hollow('cuvette', [(0.03, 0.0), (0.15, 0.012), (0.28, 0.05), (0.38, 0.11), (0.42, 0.155), (0.43, 0.17), (0.415, 0.172), (0.37, 0.125), (0.27, 0.068), (0.15, 0.03), (0.0001, 0.02)], (0, 0, 0), 0xb9c3d0, seg=32)
place(o, C, R)
place(torus('bord', 0.424, 0.014, (0, 0, 0), 0xe4e9f0, seg=32, minor=6), C + R @ Vector((0, 0.17, 0)), R)
f = C + R @ Vector((0, 0.36, 0.2))
link('bras', C + R @ Vector((0, 0.1, 0.36)), f, 0.02, 0x6a727e, seg=8)
for s in (-1, 1):
    link('tirant', C + R @ Vector((s * 0.2, 0.1, 0.32)), f, 0.009, 0x8a929e, seg=5)
RL = R @ eul(-0.5, 0, 0)
place(cyl('lnb', 0.04, 0.12, (0, 0, 0), 0xf4ede0, seg=12, bevel=0.012), f, RL)
place(cyl('lnb_b', 0.05, 0.035, (0, 0, 0), 0xd9453b, seg=12, bevel=0.008), f - RL @ Vector((0, 0.07, 0)), RL)
link('rotule', (0, 1.0, 0), C, 0.05, IRON, seg=10)
savev('dish', **OUTK)

# ---------------------------------------------------------------- les géraniums en jardinière (0,7 de large, face +z)
reset()
rnd = random.Random(8)
rbox('bac', (0.72, 0.19, 0.22), (0, 0.095, 0), 0xc7703e, r=0.035, seg=2)
rbox('bord', (0.76, 0.05, 0.26), (0, 0.185, 0), 0xd68350, r=0.02, seg=1)
for i in range(20):
    x, z = rnd.uniform(-0.31, 0.31), rnd.uniform(-0.05, 0.1)
    a = rnd.uniform(0, math.tau)
    leaf((x, 0.2 + rnd.uniform(0, 0.07), z), (math.cos(a), 0.6, abs(math.sin(a)) + 0.3), (0, 1, 0), 0.12, 0.13, rnd.choice((LEAF, LEAF_D, LEAF_L)), n=8)
for i in range(9):
    x, y, z = -0.3 + i * 0.075, 0.32 + 0.05 * (i % 2), 0.02 + 0.05 * (i % 3)
    for k in range(4):
        a = k * 1.6 + i
        ell('fleur', (0.033, 0.03, 0.033), (x + math.cos(a) * 0.03, y + 0.012 * (k % 2), z + math.sin(a) * 0.03), (0xe0586e, 0xf08a98, 0xd8404e)[i % 3], seg=6)
savev('geranium', decimate=0.7, **OUTK)

# ---------------------------------------------------------------- une fenêtre haussmannienne en relief, posée sur la fenêtre peinte (centre de la vitre ; 0,683 × 2,12)
reset()
for s in (-1, 1):
    rbox('chambranle', (0.12, 2.2, 0.1), (s * 0.4, -0.02, 0.04), 0xf0e6d2, r=0.025, seg=1)
    rbox('console', (0.13, 0.2, 0.17), (s * 0.4, 1.04, 0.07), 0xf0e6d2, r=0.035, seg=2)
rbox('linteau', (0.92, 0.1, 0.11), (0, 1.1, 0.045), 0xe9dcc4, r=0.025, seg=1)
rbox('corniche', (1.1, 0.075, 0.25), (0, 1.175, 0.1), TRIM, r=0.03, seg=2)
rbox('cle', (0.16, 0.17, 0.16), (0, 1.07, 0.07), TRIM, r=0.03, seg=2)
rbox('appui', (0.98, 0.08, 0.3), (0, -1.12, 0.13), TRIM, r=0.028, seg=2)
# le garde-corps de fer forgé, ventru, à volutes
def belly(y):
    return 0.2 + 0.05 * math.sin((y + 1.08) / 0.62 * PI)
for y in (-1.02, -0.5):
    link('lisse', (-0.43, y, 0.2), (0.43, y, 0.2), 0.02 if y > -0.6 else 0.014, IRON, seg=6)
for s in (-1, 1):
    link('retour', (s * 0.43, -0.5, 0.2), (s * 0.43, -0.5, 0.04), 0.018, IRON, seg=6)
    link('retour', (s * 0.43, -1.02, 0.2), (s * 0.43, -1.02, 0.04), 0.012, IRON, seg=6)
for i in range(9):
    x = -0.42 + i * 0.105
    sweep('barreau', [(x, -1.02, 0.2), (x, -0.78, 0.25), (x, -0.5, 0.2)], 0.0095, IRON, seg=4, sub=2)
for i in range(4):
    x = -0.315 + i * 0.21
    put(torus('volute', 0.066, 0.0105, (0, 0, 0), IRON, seg=12, minor=4), (x, -0.76, 0.252), PI / 2)
    ell('fleuron', (0.02, 0.02, 0.014), (x, -0.76, 0.256), 0xd9a84a, seg=6)
savev('winframe', decimate=0.6, **OUTK)

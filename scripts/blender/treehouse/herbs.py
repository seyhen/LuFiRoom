"""Ce qui pend et sèche sous le toit (repère de la pièce) : les trois bottes de plantes tête en bas sous la panne avant (lavande,
achillée, origan) et leurs nœuds ; le contenu et les couvercles des trois bocaux de tisane sur la main courante du fond ; la suspension
de lierre sous la panne du fond (anneau de laiton, trois cordons de chanvre en macramé, pot de terre cuite à liseré, lierre qui
retombe). Le verre et les étiquettes des bocaux restent dans le TSX."""
from _lib import *
reset()
roofY = lambda z: 3.45 + (z + 3.35) / 2.05 * (3.0 - 3.45)
r = rng(7)
LAV, YARROW, DRIED, STEM = 0x9a86c4, 0xf0e4c0, 0xb7a466, 0x8a9a5a

# les bottes de plantes
y0, z0 = roofY(-1.42) - 0.155, -1.42
for x, drop, kind in ((-1.5, 0.14, 'lavande'), (-1.12, 0.24, 'achillee'), (-0.48, 0.1, 'origan')):
    torus('noeud', 0.08, 0.013, (x, y0 + 0.07, z0), TWINE, rot=(0, 0, PI2), seg=18, minor=6, kind='knit')
    rod('ficelle', (x, y0, z0), (x, y0 - drop, z0), 0.008, TWINE, seg=5)
    cyl('lien', 0.03, 0.035, (x, y0 - drop - 0.01, z0), TWINE, seg=12, bevel=0.006, kind='knit')
    for i in range(11):
        a = i / 11 * math.tau + r()
        t = 0.12 + r() * 0.16
        l = 0.26 + r() * 0.1
        base = Vector((x, y0 - drop - 0.02, z0))
        d = Vector((math.cos(a) * math.sin(t), -math.cos(t), math.sin(a) * math.sin(t)))
        tip = base + d * l
        rod('tige', tuple(base), tuple(tip), 0.005, STEM if kind != 'origan' else 0x9a8a5a, seg=5)
        if kind == 'lavande':
            for k in range(6):
                ell('epi', (0.012, 0.016, 0.012), tuple(base + d * (l - 0.01 - k * 0.018)), LAV if k % 2 else 0x8a74b8, seg=6)
        elif kind == 'achillee':
            ell('ombelle', (0.042, 0.016, 0.042), tuple(tip), YARROW, seg=12, kind='knit')
            ell('ombelle_creux', (0.03, 0.01, 0.03), tuple(tip + Vector((0, -0.008, 0))), 0xe0d0a0, seg=10)
        else:
            for k in range(3):
                leaf('origan', tuple(base + d * (l * (0.5 + k * 0.2))), (0, a + k, PI - 0.5), 0.03, 0.05, DRIED, thick=0.004)
            ell('origan_tete', (0.016, 0.03, 0.016), tuple(tip), 0xc8a0b0, seg=8)
        # quelques feuilles le long des tiges
        if kind != 'origan' and i % 2 == 0:
            leaf('feuille', tuple(base + d * l * 0.45), (0.3, a, PI - 0.4), 0.02, 0.05, 0x9aa070, thick=0.004)

# les bocaux de tisane : le contenu, le fond, la bague et le couvercle de tissu noué
z = -3.1 + 0.08
for i, (x, s) in enumerate(((0.5, 1.35), (0.82, 1.5), (1.14, 1.35))):
    g = Grp((x, 0.92, z))
    P = lambda v, g=g, s=s: g.p((v[0] * s, v[1] * s, v[2] * s))
    fill = (DRIED, 0x5f8f48, YARROW)[i]
    h = 0.1 - i * 0.015
    cyl('tisane', 0.043 * s, h * s, P((0, 0.012 + h / 2, 0)), fill, seg=20, kind='knit')
    for k in range(5):
        a = k * 1.3
        ell('brin', (0.016 * s, 0.006 * s, 0.01 * s), P((math.cos(a) * 0.025, 0.012 + h + 0.002, math.sin(a) * 0.025)), fill if k % 2 else 0x8a9a5a, rot=(0.2, a, 0), seg=8)
    cyl('fond', 0.05 * s, 0.012 * s, P((0, 0.006, 0)), 0xc89a52, seg=20, bevel=0.003, kind='metal')
    cyl('bague', 0.048 * s, 0.022 * s, P((0, 0.158, 0)), 0xc89a52, seg=20, bevel=0.004, kind='metal')
    if i == 1:
        # un carré de tissu vert noué par une ficelle
        ell('tissu', (0.062 * s, 0.02 * s, 0.062 * s), P((0, 0.176, 0)), GREEN, seg=16, kind='fabric')
        torus('tissu_lien', 0.05 * s, 0.005 * s, P((0, 0.163, 0)), TWINE, seg=20, minor=5)
        for k in range(4):
            a = k * PI / 2 + 0.4
            ell('tissu_coin', (0.02 * s, 0.006 * s, 0.012 * s), P((math.cos(a) * 0.06, 0.152, math.sin(a) * 0.06)), GREEN, rot=(0, -a, 1.1), seg=8)
    else:
        cyl('couvercle', 0.047 * s, 0.026 * s, P((0, 0.172, 0)), 0xc89a52, seg=20, bevel=0.006, kind='metal')

# la suspension de lierre
x, z = 1.0, -3.1 + 0.1
beam = roofY(-3.0) - 0.08 - 0.07
ring = beam - 0.2
rim = ring - 0.5
rod('suspente', (x, beam, z), (x, ring + 0.03, z), 0.008, TWINE, seg=5)
torus('anneau', 0.03, 0.007, (x, ring, z), BRASS, seg=16, minor=6, kind='metal')
for a in (0, 2.1, 4.2):
    top = Vector((x, ring - 0.02, z))
    bot = Vector((x + math.cos(a) * 0.15, rim, z + math.sin(a) * 0.15))
    # deux brins qui se croisent en losange à mi-hauteur (macramé), un nœud
    mid = top + (bot - top) * 0.5
    tube('cordon', [tuple(top), tuple(mid + Vector((math.cos(a + 0.5) * 0.02, 0, math.sin(a + 0.5) * 0.02))), tuple(bot)], 0.006, TWINE, seg=5)
    tube('cordon', [tuple(top), tuple(mid + Vector((math.cos(a - 0.5) * 0.02, 0, math.sin(a - 0.5) * 0.02))), tuple(bot)], 0.006, TWINE, seg=5)
    ell('noeud_cordon', (0.014, 0.018, 0.014), tuple(mid), TWINE, seg=8, kind='knit')
ell('noeud_haut', (0.018, 0.03, 0.018), (x, ring - 0.04, z), TWINE, seg=10, kind='knit')
py = rim - 0.19
lathe('pot', [(0.0001, 0.0), (0.09, 0.0), (0.12, 0.04), (0.155, 0.12), (0.162, 0.185), (0.172, 0.2), (0.16, 0.208), (0.145, 0.2), (0.0001, 0.19)], (x, py, z), TERRA, seg=32, kind='stone')
torus('liseré', 0.153, 0.008, (x, py + 0.155, z), MUSTARD, seg=32, minor=6)
for k in range(10):
    a = k / 10 * math.tau
    ell('pois', (0.009, 0.009, 0.004), (x + math.cos(a) * 0.141, py + 0.09, z + math.sin(a) * 0.141), LINEN, rot=(0, -a + PI2, 0), seg=6)
ell('terre', (0.145, 0.018, 0.145), (x, py + 0.19, z), SOIL, seg=16)
# le lierre : une touffe sur le pot, des brins qui retombent, des feuilles en cœur alternées
for i in range(8):
    a = i * 2.4
    leaf('lierre_haut', (x + math.cos(a) * 0.06, py + 0.2, z + math.sin(a) * 0.06), tuple((Euler((0, -a, 0), 'XYZ').to_matrix() @ Euler((0, 0, -1.0), 'XYZ').to_matrix()).to_euler('XYZ')), 0.06, 0.07, 0x6f9a46 if i % 2 else 0x9cbf5a, lobes=1, vein=0x9cbf5a)
for (ax, az, ln) in ((0.12, 0.04, 0.55), (-0.1, 0.09, 0.4), (0.02, -0.12, 0.62), (-0.06, -0.1, 0.32), (0.11, -0.06, 0.46)):
    pts = []
    for k in range(9):
        t = k / 8
        pts.append((x + ax * (1 + 0.25 * t) + 0.02 * math.sin(t * 7), py + 0.19 - t * ln, z + az * (1 + 0.25 * t)))
    tube('lierre_brin', pts, 0.004, 0x5a7a3a, seg=5)
    for k in range(1, 9):
        p = pts[k]
        a = math.atan2(az, ax) + (0.6 if k % 2 else -0.6)
        leaf('lierre', p, tuple((Euler((0, -a, 0), 'XYZ').to_matrix() @ Euler((0, 0, -PI2 - 0.3), 'XYZ').to_matrix()).to_euler('XYZ')), 0.05 - k * 0.002, 0.055, 0x6f9a46 if k % 3 else 0x9cbf5a, lobes=1)
finish('herbs', 256)

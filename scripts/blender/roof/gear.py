"""Tout ce qui vit sur les toits voisins, en un seul modèle (coordonnées de la pièce, mêmes toits que out/Surroundings.tsx) : climatiseurs, verrière,
fûts d'aérateurs, parabole, cheminées, potager, cage d'escalier, pigeonnier, charpente du panneau « COFFEE », cheminée de vapeur, trois grands châteaux
d'eau, escaliers de secours fleuris, coin bronzette. Ce qui tourne ou s'allume reste en TSX (`fan`, `turbine`, vitres, affiche, ampoules)."""
from _toy import *
from _toy import _mesh_obj, _rgb
MET, METL, METD, COP, TAR = 0xb8bec8, 0xd2d7df, 0x7a808c, 0xd8ccb8, 0x6a626c
BR = ((0x9a5444, 0xac6452, 0x8a4a3c), (0xb9906a, 0xcaa27c, 0xa57e5a), (0x8a6a72, 0x9c7c84, 0x785a62))
WD, WDL, WDD = 0x9c7250, 0xb48a64, 0x7a5638
rng = random.Random(12)
T_RIGHT, T_FRONT, T_LEFT, T_B0, T_B1, T_B2 = -1.75, -3.3, -2.55, -2.3, -2.0, -1.5


def aircon(p, ry, tint=MET):
    m = mark()
    rbox('caisson', (1.02, 0.6, 0.8), (0, 0.42, 0), tint, r=0.07, seg=3)
    boxes('persiennes', [((0.8, 0.035, 0.05), (0, 0.22 + i * 0.085, 0.4), METL if i % 2 else METD, eul(0.5, 0, 0)) for i in range(5)] + [((0.05, 0.035, 0.6), (0.51, 0.22 + i * 0.085, 0), METL if i % 2 else METD, eul(0, 0, -0.5)) for i in range(5)], r=0.008)
    boxes('rails', [((0.12, 0.1, 0.86), (x, 0.05, 0), STEEL) for x in (-0.36, 0.36)], r=0.02)
    lathe('buse', [(0.36, 0.7), (0.37, 0.76), (0.35, 0.8), (0.31, 0.8), (0.3, 0.72)], (0, 0, 0), METD, seg=22)
    cyl('fond', 0.31, 0.02, (0, 0.725, 0), STEEL_D, seg=20)
    torus('grille', 0.33, 0.014, (0, 0.815, 0), STEEL, seg=22, minor=5)
    torus('grille', 0.18, 0.009, (0, 0.82, 0), STEEL, seg=16, minor=4)
    boxes('croix', [((0.66, 0.014, 0.018), (0, 0.822, 0), STEEL), ((0.018, 0.014, 0.66), (0, 0.822, 0), STEEL)], r=0.004)
    sweep('tuyau', [(-0.5, 0.35, 0.1), (-0.62, 0.34, 0.1), (-0.66, 0.2, 0.05), (-0.66, 0.06, -0.15), (-0.66, 0.05, -0.55)], 0.036, METL, seg=8, sub=3)
    sweep('tuyau', [(-0.5, 0.25, -0.05), (-0.58, 0.24, -0.05), (-0.59, 0.1, -0.1), (-0.58, 0.05, -0.55)], 0.026, RUST, seg=7, sub=3)
    rbox('plaque', (0.17, 0.09, 0.015), (0.3, 0.63, 0.402), RED, r=0.006, seg=1)
    move(m, p, ry)


def turbine_base(p):
    m = mark()
    lathe('fut', [(0.001, 0), (0.27, 0), (0.27, 0.04), (0.18, 0.09), (0.16, 0.12), (0.145, 0.5), (0.18, 0.53), (0.19, 0.57), (0.15, 0.6), (0.001, 0.6)], (0, 0, 0), MET, seg=18)
    torus('collier', 0.158, 0.018, (0, 0.28, 0), METD, seg=18, minor=6)
    move(m, p)


def chimney(p, b, pots, ry=0.0):
    m = mark()
    w = 0.34 * pots + 0.12
    its = [((w - 0.03, 0.9, 0.4), (0, 0.45, 0), 0xcdb8a2)]
    for j in range(8):
        n = max(2, round(w / 0.24))
        y = 0.06 + j * 0.112
        o = 0.5 if j % 2 else 0.0
        L = w / n
        for i in range(n + (1 if o else 0)):
            x0, x1 = max(-w / 2, -w / 2 + (i - o) * L), min(w / 2, -w / 2 + (i + 1 - o) * L)
            its.append(((x1 - x0 - 0.014, 0.098, 0.44), ((x0 + x1) / 2, y, 0), BR[b][rng.randrange(3)]))
    its += [((w + 0.08, 0.07, 0.52), (0, 0.955, 0), COP), ((w + 0.16, 0.08, 0.6), (0, 1.025, 0), mix(COP, 0xffffff, 0.2))]
    boxes('briques', its, r=0.014)
    for i in range(pots):
        x, h = -0.17 * (pots - 1) + i * 0.34, (0.34, 0.44, 0.38, 0.42)[i % 4]
        lathe('mitron', [(0.001, 0), (0.125, 0), (0.125, 0.04), (0.1, 0.07), (0.085, h - 0.08), (0.115, h - 0.05), (0.115, h), (0.075, h), (0.07, h - 0.08), (0.001, h - 0.1)], (x, 1.06, 0), (TERRA, TERRA_D, TERRA_L)[i % 3], seg=14)
    move(m, p, ry)


def skylight(p, w=1.4, d=0.9):
    """Le muret et la charpente ; les deux vitres sont en TSX (elles s'éclairent)."""
    m = mark()
    boxes('muret', [((w + 0.16, 0.28, 0.13), (0, 0.14, s * (d / 2 + 0.02)), COP) for s in (-1, 1)] + [((0.13, 0.28, d + 0.1), (s * (w / 2 + 0.02), 0.14, 0), COP) for s in (-1, 1)] + [((w + 0.26, 0.06, d + 0.24), (0, 0.29, 0), mix(COP, 0xffffff, 0.2))], r=0.022)
    its = []
    ey, hy, z0 = 0.32, 0.62, d / 2 + 0.06
    for s in (-1, 1):
        for i in range(6):
            x = -w / 2 + i * w / 5
            its.append(bar((x, ey, s * z0), (x, hy, 0), 0.02, STEEL))
        its.append(bar((-w / 2, ey, s * z0), (w / 2, ey, s * z0), 0.024, STEEL))
        a = 0.5
        its.append(bar((-w / 2, ey + (hy - ey) * a, s * z0 * (1 - a)), (w / 2, ey + (hy - ey) * a, s * z0 * (1 - a)), 0.015, STEEL_L))
    its.append(bar((-w / 2 - 0.05, hy, 0), (w / 2 + 0.05, hy, 0), 0.034, STEEL))
    boxes('charpente', its, r=0.007)
    move(m, p)


def dish(p, ry):
    m = mark()
    boxes('lest', [((0.24, 0.1, 0.24), (x, 0.05, z), 0xa8a2a0) for x in (-0.18, 0.18) for z in (-0.18, 0.18)], r=0.02)
    for a in range(3):
        c, s = math.cos(a * 2.094 + 0.5), math.sin(a * 2.094 + 0.5)
        link('pied', (c * 0.28, 0.06, s * 0.28), (0, 0.5, 0), 0.022, STEEL, seg=6)
    cyl('mat', 0.045, 0.6, (0, 0.45, 0), STEEL, seg=10)
    rbox('rotule', (0.13, 0.14, 0.13), (0, 0.76, 0), STEEL_L, r=0.035, seg=2)
    R3 = eul(0.75, 0, 0)
    o = Vector((0, 0.8, 0.06))
    place(lathe('coupe', [(0.001, 0), (0.18, 0.02), (0.36, 0.085), (0.5, 0.185), (0.53, 0.2), (0.53, 0.225), (0.49, 0.215), (0.34, 0.115), (0.17, 0.05), (0.001, 0.035)], (0, 0, 0), METL, seg=28), o, R3)
    place(torus('bord', 0.52, 0.02, (0, 0, 0), RUST, seg=28, minor=6), o + R3 @ Vector((0, 0.213, 0)), R3)
    for a in range(3):
        c, s = math.cos(a * 2.094 + 1.57), math.sin(a * 2.094 + 1.57)
        link('bras', o + R3 @ Vector((c * 0.44, 0.17, s * 0.44)), o + R3 @ Vector((0, 0.5, 0)), 0.013, STEEL, seg=5)
    place(cyl('tete', 0.06, 0.1, (0, 0, 0), STEEL_L, seg=12, bevel=0.012), o + R3 @ Vector((0, 0.5, 0)), R3)
    move(m, p, ry)


def bulkhead(p):
    m = mark()
    rbox('cube', (1.3, 1.9, 1.2), (0, 0.95, 0), BR[1][0], r=0.03, seg=2)
    its = [((1.4, 0.07, 1.3), (0, 1.86, 0), mix(COP, 0x6a5a58, 0.15)), ((1.5, 0.1, 1.4), (0, 1.95, 0), COP), ((0.11, 1.6, 0.07), (-0.36, 0.8, 0.615), COP), ((0.11, 1.6, 0.07), (0.46, 0.8, 0.615), COP), ((1.0, 0.13, 0.1), (0.05, 1.63, 0.62), COP)]
    for j in range(11):
        for i in range(5):
            if rng.random() < 0.45:
                its.append(((0.02, 0.12, 0.2), (0.655, 0.12 + j * 0.16, -0.46 + i * 0.23 + (j % 2) * 0.1), BR[1][1 + rng.randrange(2)]))
    boxes('pierre', its, r=0.016)
    rbox('porte', (0.7, 1.5, 0.06), (0.05, 0.78, 0.6), RUST, r=0.02, seg=2)
    boxes('ferrures', [((0.54, 0.5, 0.02), (0.05, 0.42, 0.632), 0xc66a4c), ((0.54, 0.5, 0.02), (0.05, 1.12, 0.632), 0xc66a4c), ((0.5, 0.05, 0.04), (0.05, 0.78, 0.65), STEEL)], r=0.012)
    sweep('col', [(0.05, 1.72, 0.62), (0.05, 1.85, 0.72), (0.05, 1.78, 0.82)], 0.02, STEEL, seg=6, sub=3)
    lathe('abat', [(0.03, 0.08), (0.06, 0.07), (0.13, 0), (0.12, 0.0), (0.03, 0.06)], (0.05, 1.68, 0.82), STEEL, seg=14)
    move(m, p)


def garden(p):
    m = mark()
    LV = []
    for row in (0, 1):
        z0 = row * 1.1
        its = [((2.3, 0.3, 0.5), (0, 0.16, z0), WDD)]
        for j in range(3):
            y = 0.08 + j * 0.12
            for s in (-1, 1):
                its += [((2.42, 0.105, 0.05), (0, y, z0 + s * 0.27), (WD, WDL)[(j + row) % 2])]
            its += [((0.05, 0.105, 0.55), (s * 1.2, y, z0), (WDL, WD)[j % 2]) for s in (-1, 1)]
        its += [((0.09, 0.42, 0.09), (sx * 1.19, 0.21, z0 + sz * 0.26), WDD) for sx in (-1, 1) for sz in (-1, 1)] + [((2.28, 0.04, 0.46), (0, 0.335, z0), SOIL)]
        boxes('bac', its, r=0.014)
        for i, x in enumerate((-0.92, -0.46, 0, 0.46, 0.92)):
            if row == 0:  # salades : des rosettes de larges feuilles, vert tendre et pourpre
                c = ((0x8cc060, 0xa6d478), (0x9a5a70, 0xb87a88))[i % 2]
                for ring, (n, L, t) in enumerate(((5, 0.13, 0.35), (7, 0.18, 1.1), (8, 0.21, 2.2))):
                    for k in range(n):
                        a = k / n * math.tau + ring * 0.4
                        LV.append(((x, 0.36, z0), (math.cos(a) * t, 1, math.sin(a) * t), L * 1.25, L * 0.95, c[(k + ring) % 2]))
            else:  # tomates tuteurées
                link('tuteur', (x, 0.34, z0 - 0.05), (x, 1.12, z0 - 0.05), 0.016, WDL, seg=5)
                for k in range(16):
                    a, t = k * 2.4, k / 16
                    LV.append(((x, 0.42 + t * 0.6, z0), (math.cos(a), 0.15, math.sin(a)), 0.26 * (1.1 - 0.5 * t), 0.14, (0x6aa456, 0x82ba6a)[k % 2]))
                for dx, y, dz in ((0.13, 0.56, 0.09), (-0.08, 0.7, 0.13), (0.09, 0.84, 0.09)):
                    ell('tomate', (0.05, 0.045, 0.05), (x + dx, y, z0 + dz), (0xe0503a, 0xea7a3e)[int(y * 10) % 2], seg=8)
    leaves('feuilles', LV)
    move(m, p)


def lounger(p, ry):
    """Une chaise longue de toile rayée, son parasol, une caisse et un livre : le coin bronzette du voisin."""
    m = mark()
    its = [((0.05, 0.05, 1.3), (s * 0.3, 0.27, 0.15), WDL) for s in (-1, 1)] + [((0.05, 0.27, 0.05), (sx * 0.3, 0.135, z), WD) for sx in (-1, 1) for z in (-0.4, 0.72)]
    its += [bar((s * 0.3, 0.27, -0.42), (s * 0.3, 0.75, -0.86), 0.025, WDL) for s in (-1, 1)]
    for i in range(6):
        x, c = -0.235 + i * 0.094, (TEAL, CREAM)[i % 2]
        its += [((0.092, 0.045, 1.16), (x, 0.305, 0.18), c), bar((x, 0.31, -0.42), (x, 0.79, -0.86), 0.046, c)]
    boxes('transat', its, r=0.012)
    rbox('oreiller', (0.46, 0.09, 0.2), (0, 0.75, -0.74), MUST, r=0.04, seg=3, rot=(-0.8, 0, 0))
    link('mat', (0.62, 0, -0.35), (0.62, 1.7, -0.35), 0.026, WDL, seg=8)
    cyl('pied', 0.2, 0.09, (0.62, 0.045, -0.35), 0xa8a2a0, seg=16, bevel=0.02)
    n = 12
    bm = bmesh.new()
    cl = bm.loops.layers.float_color.new('Col')
    top, low = Vector((0.62, 1.8, -0.35)), 1.45
    pt = lambda k, r, y: bm.verts.new(T2B @ Vector((0.62 + math.cos(k / n * math.tau) * r, y, -0.35 + math.sin(k / n * math.tau) * r)))
    tv, bv = bm.verts.new(T2B @ top), bm.verts.new(T2B @ (top - Vector((0, 0.05, 0))))
    R1, R2, R3_ = [pt(k, 0.42, 1.68) for k in range(n)], [pt(k, 0.78, low) for k in range(n)], [pt(k, 0.76, low - 0.04) for k in range(n)]
    for k in range(n):
        q = (k + 1) % n
        c = (RED, CREAM)[k % 2]
        for f in ((tv, R1[k], R1[q]), (R1[k], R2[k], R2[q], R1[q]), (R2[k], R3_[k], R3_[q], R2[q]), (R3_[k], bv, R3_[q])):
            fc = bm.faces.new(f)
            for l in fc.loops:
                l[cl] = _rgb(c)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = _mesh_obj('toile', bm)
    o['gummy_kind'] = 0
    gummy._objs.append(o)
    ell('pointe', (0.03, 0.05, 0.03), (0.62, 1.83, -0.35), BRASS, seg=8)
    boxes('caisse', [((0.34, 0.28, 0.3), (0.62, 0.14, 0.25), WD), ((0.36, 0.05, 0.32), (0.62, 0.26, 0.25), WDL), ((0.18, 0.04, 0.13), (0.6, 0.305, 0.22), 0x34568a, 0.4)], r=0.014)
    lathe('verre', [(0.001, 0), (0.03, 0), (0.04, 0.11), (0.001, 0.1)], (0.72, 0.285, 0.32), 0xf6dc7a, seg=10)
    move(m, p, ry)


def coop(p, ry):
    m = mark()
    W, H, D, L = 1.5, 0.95, 0.8, 0.35
    its = [((0.1, L, 0.1), (sx * (W / 2 - 0.1), L / 2, sz * (D / 2 - 0.1)), WDD) for sx in (-1, 1) for sz in (-1, 1)]
    its += [((W + 0.12, 0.08, D + 0.12), (0, L + 0.04, 0), WD), ((W - 0.06, H, D - 0.12), (0, L + 0.08 + H / 2, -0.05), 0x4a3a34)]
    n = 6
    for j in range(n):  # le bardage : des clins aux flancs et au dos
        y = L + 0.08 + H * (j + 0.5) / n
        for s in (-1, 1):
            its.append(((0.05, H / n - 0.012, D), (s * W / 2, y, 0), (0x7fa8a8, 0x90b8b6)[j % 2]))
    for k in (-1.5, -0.5, 0.5, 1.5):
        its.append(((0.09, H, 0.08), (k * (W - 0.04) / 3, L + 0.08 + H / 2, D / 2), CREAM))
    for y in (L + 0.12, L + 0.08 + H / 2, L + 0.04 + H):
        its.append(((W, 0.07, 0.07), (0, y, D / 2), CREAM))
    its += [((W + 0.1, 0.045, 0.26), (0, L + 0.1, D / 2 + 0.14), WDL)]
    for k in range(9):  # la tôle ondulée du toit
        its.append(((0.2, 0.045, D + 0.5), (-0.8 + k * 0.2, L + H + 0.21, 0.04), (0xb8604a, 0xc87058)[k % 2], eul(0.2, 0, 0)))
    for i in range(3):
        for k in range(3):
            its.append(((0.014, H - 0.1, 0.014), ((i - 1) * (W - 0.04) / 3 + (k - 1) * 0.11, L + 0.08 + H / 2, D / 2 - 0.02), STEEL_L))
    boxes('cabane', its, r=0.012)

    def bird(x, y, z, a, c, s=1.0):
        q = mark()
        ell('corps', (0.075, 0.07, 0.115), (0, 0.08, 0), c, rot=(-0.25, 0, 0), seg=10)
        ell('tete', (0.045, 0.045, 0.045), (0, 0.18, 0.085), mix(c, 0x5fae94, 0.4), seg=8)
        cone('bec', 0.014, 0.05, (0, 0.175, 0.14), 0xe0a050, rot=(PI2, 0, 0), seg=6)
        rbox('queue', (0.07, 0.02, 0.11), (0, 0.06, -0.15), mix(c, 0x303040, 0.5), r=0.008, seg=1, rot=(-0.2, 0, 0))
        move(q, (x, y, z), a, s)
    bird(-0.42, L + 0.12, D / 2 + 0.16, 0.5, 0xb4b8c6)
    bird(0.3, L + 0.12, D / 2 + 0.17, -0.6, 0xf0ece6)
    bird(0.5, L + 0.12, D / 2 + 0.15, 0.9, 0x8c90a4)
    bird(-0.1, L + H + 0.27, 0.0, 0.9, 0xd8b8a0)
    bird(0.0, L + 0.57, D / 2 - 0.12, 0.2, 0xc8ccd8)
    # le seau de grain, l'échelle de l'éleveur
    lathe('seau', [(0.001, 0), (0.12, 0), (0.155, 0.28), (0.135, 0.28), (0.125, 0.2), (0.001, 0.2)], (W / 2 + 0.4, 0, D / 2 + 0.05), METL, seg=16)
    ell('grain', (0.12, 0.05, 0.12), (W / 2 + 0.4, 0.22, D / 2 + 0.05), 0xe0b860, seg=10)
    boxes('echelle', [bar((-W / 2 - 0.5, 0, z), (-W / 2 - 0.08, 1.25, z), 0.024, WDL) for z in (-0.05, 0.3)] + [bar((-W / 2 - 0.5 + 0.084 * k, 0.25 * k, -0.05), (-W / 2 - 0.5 + 0.084 * k, 0.25 * k, 0.3), 0.017, WD) for k in range(1, 5)], r=0.008)
    move(m, p, ry)


def billboard(p, ry):
    m = mark()
    W, H, Y = 3.4, 1.5, 1.5
    its = []
    for x in (-1.3, 0, 1.3):
        its += [((0.13, Y + 0.2, 0.13), (x, (Y + 0.2) / 2, -0.25), STEEL), ((0.3, 0.06, 0.3), (x, 0.03, -0.25), STEEL_L), bar((x, 0.03, -0.95), (x, Y + 0.5, -0.27), 0.035, STEEL)]
    for a, b in ((-1.3, 0), (0, 1.3)):
        its += [bar((a, 0.25, -0.25), (b, 1.35, -0.25), 0.02, STEEL_L), bar((b, 0.25, -0.25), (a, 1.35, -0.25), 0.02, STEEL_L)]
    yc = Y + H / 2 + 0.1
    its += [((W + 0.1, H + 0.1, 0.08), (0, yc, -0.18), STEEL)]
    for s in (-1, 1):
        its += [((W + 0.26, 0.11, 0.15), (0, yc + s * (H / 2 + 0.05), -0.16), RUST), ((0.11, H + 0.2, 0.15), (s * (W / 2 + 0.05), yc, -0.16), RUST)]
    its += [((W + 0.3, 0.05, 0.42), (0, Y - 0.06, 0.08), STEEL_L), bar((-W / 2 - 0.12, Y + 0.28, 0.27), (W / 2 + 0.12, Y + 0.28, 0.27), 0.018, STEEL)]
    its += [bar((-W / 2 - 0.1 + i * (W + 0.2) / 6, Y - 0.04, 0.27), (-W / 2 - 0.1 + i * (W + 0.2) / 6, Y + 0.28, 0.27), 0.014, STEEL) for i in range(7)]
    boxes('charpente', its, r=0.014)
    for x in (-1.1, 0, 1.1):
        sweep('col', [(x, Y + H + 0.16, -0.18), (x, Y + H + 0.42, -0.14), (x, Y + H + 0.55, 0.1), (x, Y + H + 0.5, 0.28)], 0.022, STEEL, seg=7, sub=3)
        o = place(lathe('abat', [(0.03, 0.13), (0.06, 0.12), (0.15, 0.0), (0.135, 0.0), (0.04, 0.1)], (0, 0, 0), RUST, seg=16), (x, Y + H + 0.4, 0.33), eul(0.6, 0, 0))
    ell('boule', (0.07, 0.07, 0.07), (-W / 2 - 0.05, yc + H / 2 + 0.16, -0.16), BRASS, seg=10)
    ell('boule', (0.07, 0.07, 0.07), (W / 2 + 0.05, yc + H / 2 + 0.16, -0.16), BRASS, seg=10)
    move(m, p, ry)


def steam(p):
    m = mark()
    lathe('embase', [(0.001, 0), (0.42, 0), (0.42, 0.07), (0.3, 0.12), (0.28, 0.24), (0.001, 0.24)], (0, 0, 0), METD, seg=20)
    for i in range(7):
        cyl('bague', 0.205, 0.285, (0, 0.36 + i * 0.275, 0), (0xe07a3c, CREAM)[i % 2], seg=20, bevel=0.012)
    torus('col', 0.21, 0.03, (0, 2.17, 0), METD, seg=20, minor=7)
    lathe('gueule', [(0.2, 2.17), (0.29, 2.36), (0.3, 2.42), (0.25, 2.42), (0.18, 2.25), (0.001, 2.24)], (0, 0, 0), CREAM, seg=20)
    boxes('echelle', [bar((s * 0.08, 0.25, 0.25), (s * 0.08, 2.0, 0.25), 0.013, STEEL) for s in (-1, 1)] + [bar((-0.08, 0.4 + j * 0.2, 0.25), (0.08, 0.4 + j * 0.2, 0.25), 0.01, STEEL) for j in range(8)], r=0.004)
    move(m, p)


def escape(x0, x1, z, top, rich=False):
    """L'escalier de secours : paliers à claire-voie, rambardes, volées à marches, échelle rabattue, pots de fleurs et linge sur les paliers."""
    D = 0.66
    lv = [top - j * 2.6 - 2.12 for j in range(3 if rich else 2)]
    its, w = [], x1 - x0
    for j, y in enumerate(lv):
        n = 9
        its += [((w, 0.03, D / n - 0.022), ((x0 + x1) / 2, y, z + D * (i + 0.5) / n), STEEL_L) for i in range(n)]
        its += [((w + 0.05, 0.07, 0.045), ((x0 + x1) / 2, y - 0.01, z + D), STEEL), ((0.045, 0.07, D), (x0, y - 0.01, z + D / 2), STEEL), ((0.045, 0.07, D), (x1, y - 0.01, z + D / 2), STEEL)]
        its += [bar((x0, y + 0.92, z + D), (x1, y + 0.92, z + D), 0.026, STEEL), bar((x0, y + 0.5, z + D), (x1, y + 0.5, z + D), 0.015, STEEL)]
        nb = round(w / 0.24)
        its += [bar((x0 + i * w / nb, y, z + D), (x0 + i * w / nb, y + 0.92, z + D), 0.024 if i in (0, nb) else 0.013, STEEL) for i in range(nb + 1)]
        for x in (x0, x1):
            its += [bar((x, y + 0.92, z + 0.02), (x, y + 0.92, z + D), 0.022, STEEL), bar((x, y + 0.5, z + 0.02), (x, y + 0.5, z + D), 0.013, STEEL), bar((x, y - 0.42, z + 0.02), (x, y - 0.02, z + D - 0.06), 0.022, STEEL)]
        if j < len(lv) - 1:
            yb, xa, xb = lv[j + 1], (x0 + 0.35 if j % 2 else x1 - 0.35), (x1 - 0.9 if j % 2 else x0 + 0.9)
            zs = z + D * 0.52
            its += [bar((xa, y, zs + q), (xb, yb, zs + q), 0.026, STEEL) for q in (-0.19, 0.19)] + [bar((xa, y + 0.85, zs + 0.21), (xb, yb + 0.85, zs + 0.21), 0.018, STEEL)]
            its += [((0.17, 0.03, 0.37), (xa + (xb - xa) * (k + 0.5) / 10, y + (yb - y) * (k + 0.5) / 10, zs), STEEL_L) for k in range(10)]
    y = lv[-1]
    its += [bar((x0 + 0.42 + q, y - 1.6, z + 0.5), (x0 + 0.42 + q, y, z + 0.5), 0.02, STEEL) for q in (0, 0.36)] + [bar((x0 + 0.42, y - 0.2 - k * 0.25, z + 0.5), (x0 + 0.78, y - 0.2 - k * 0.25, z + 0.5), 0.013, STEEL) for k in range(6)]
    boxes('fer', its, r=0.006)
    LV = []
    for i, (dx, c) in enumerate(((0.3, 0xf07a86), (0.62, MUST), (w - 0.35, 0xc79ae0))):
        px, py, pz = x0 + dx, lv[0] + 0.02, z + D - 0.16
        pot((px, py, pz), 0.11, 0.17, col=(TERRA, 0x6f9aa8, TERRA_L)[i], seg=12)
        LV += shell_leaves(rng, (px, py + 0.22, pz), (0.14, 0.12, 0.14), 34, 0.11, 0.07, [0x6aa456, 0x82ba6a, 0x558f48])
        for k in range(6):
            a = k * 1.05
            ell('fleur', (0.03, 0.026, 0.03), (px + math.cos(a) * 0.1, py + 0.3 + 0.03 * (k % 2), pz + math.sin(a) * 0.1), c, seg=6)
    leaves('feuilles', LV)


def patches(b, top):
    """Le bitume d'un toit : ses lés, une bosse de réparation, le solin au pied du parapet."""
    x0, x1, z0, z1 = b
    its = [((x1 - x0 - 0.5, 0.012, 0.03), ((x0 + x1) / 2, top + 0.024, z0 + 0.24 + (z1 - z0 - 0.48) * i / 5), 0x4c464e) for i in range(1, 5)]
    its += [((0.7, 0.014, 0.5), (x0 + (x1 - x0) * 0.62, top + 0.026, z0 + (z1 - z0) * 0.45), 0x7a727a)]
    its += [((x1 - x0 - 0.46, 0.12, 0.05), ((x0 + x1) / 2, top + 0.08, z0 + 0.255), 0x8a828a), ((0.05, 0.12, z1 - z0 - 0.46), (x0 + 0.255, top + 0.08, (z0 + z1) / 2), 0x8a828a)]
    boxes('bitume', its, r=0.004)


def corbels(x0, x1, z0, z1, top, c):
    """Les consoles sous la corniche, sur les deux façades vues, et des pierres de couronnement séparées."""
    its = []
    n = round((x1 - x0) / 0.42)
    its += [((0.13, 0.2, 0.11), (x0 + (x1 - x0) * (i + 0.5) / n, top - 0.68, z1 + 0.055), c) for i in range(n)]
    n = round((z1 - z0) / 0.42)
    its += [((0.11, 0.2, 0.13), (x1 + 0.055, top - 0.68, z0 + (z1 - z0) * (i + 0.5) / n), c) for i in range(n)]
    boxes('consoles', its, r=0.02)
    # les dés d'angle du parapet
    boxes('des', [((0.34, 0.68, 0.34), (x, top + 0.29, z), c) for x in (x0 + 0.12, x1 - 0.12) for z in (z0 + 0.12, z1 - 0.12)] + [((0.42, 0.08, 0.42), (x, top + 0.64, z), mix(c, 0xffffff, 0.25)) for x in (x0 + 0.12, x1 - 0.12) for z in (z0 + 0.12, z1 - 0.12)], r=0.02)


reset()
SHADOW = True
aircon((-6.0, T_B0, -3.0), 0.3)
aircon((1.8, T_B2, -4.8), -0.2)
aircon((4.75, T_RIGHT, -0.2), 0.1)
aircon((6.25, T_RIGHT, -0.05), -0.05, 0xc6bfae)
for q in ((6.6, T_B1, -5.4), (8.6, T_RIGHT, -1.6), (-5.0, T_LEFT, 6.3)):
    turbine_base(q)
chimney((-1.4, T_B2, -5.0), 1, 3)
chimney((8.6, T_RIGHT, -3.4), 1, 3)
chimney((8.1, T_FRONT, 6.6), 2, 2)
chimney((-8.0, T_LEFT, 1.4), 1, 4)
skylight((6.3, T_RIGHT, -2.6))
dish((8.7, T_RIGHT, -0.1), 0.55)
bulkhead((-4.95, T_LEFT, 1.35))
garden((5.6, T_FRONT, 3.0))
coop((-7.5, T_LEFT, 5.8), PI / 4)
billboard((-6.2, T_LEFT, 3.8), PI / 4)
lounger((-6.45, T_LEFT, 5.3), 0.55)
steam((8.7, T_B1, -5.5))
for q, s in (((6.4, T_B1, -6.5), 1.0), ((-6.8, T_B0, -4.6), 0.9), ((8.05, T_FRONT, 2.6), 0.85)):
    m = mark()
    tank(24)
    move(m, q, 0.5, s)
escape(-3.2, -0.9, 3.37, -0.84, True)
escape(4.2, 6.6, 7.8, T_FRONT)
escape(-8.2, -5.8, 7.2, T_LEFT)
for b, t in (((3.62, 9.8, -4.4, 0.95), T_RIGHT), ((3.62, 9.2, 1.25, 7.8), T_FRONT), ((-9.0, -3.78, 0.3, 7.2), T_LEFT), ((3.62, 9.8, -8.2, -4.65), T_B1), ((-9.0, -3.78, -7.5, 0.05), T_B0)):
    patches(b, t)
corbels(3.62, 9.8, -4.4, 0.95, T_RIGHT, COP)
corbels(-9.0, -3.78, 0.3, 7.2, T_LEFT, COP)
corbels(3.62, 9.2, 1.25, 7.8, T_FRONT, COP)
toy('gear', ao=0.4, ao_dist=0.25, edge=0.3, vary=0.04, rays=14)

# les pales d'un climatiseur (elles tournent autour de y, à l'origine)
reset()
for k in range(5):
    a = k / 5 * math.tau
    place(rbox('pale', (0.25, 0.022, 0.13), (0, 0, 0), STEEL_L, r=0.01, seg=1), (math.cos(a) * 0.16, 0, math.sin(a) * 0.16), eul(0, -a, 0) @ eul(0.4, 0, 0))
lathe('moyeu', [(0.001, -0.02), (0.07, -0.02), (0.07, 0.02), (0.04, 0.045), (0.001, 0.05)], (0, 0, 0), RUST, seg=12)
toy('fan', ao=0.2, edge=0.3)
# la tête d'un aérateur : une boule d'ailettes galbées entre deux coupelles
reset()
ell('ame', (0.17, 0.17, 0.17), (0, 0, 0), METD, seg=14)
for k in range(14):
    a = k / 14 * math.tau
    pts = [(math.cos(a + t * 0.35) * r, y, math.sin(a + t * 0.35) * r) for t, r, y in ((0, 0.08, -0.17), (0.4, 0.2, -0.1), (0.8, 0.235, 0.0), (1.2, 0.2, 0.1), (1.6, 0.08, 0.17))]
    sweep('ailette', pts, 0.022, (MET, METL)[k % 2], seg=5, sub=2)
lathe('bas', [(0.001, -0.19), (0.15, -0.19), (0.16, -0.165), (0.1, -0.13), (0.001, -0.12)], (0, 0, 0), METD, seg=16)
lathe('haut', [(0.001, 0.13), (0.13, 0.14), (0.12, 0.175), (0.05, 0.2), (0.03, 0.23), (0.001, 0.235)], (0, 0, 0), METD, seg=16)
toy('turbine', ao=0.4, edge=0.3)

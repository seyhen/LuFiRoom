"""Les objets posés au sol autour de la pièce, en un seul modèle (repère de la pièce) : la caisse de disques, la lanterne sur ses livres, la souche-table au
livre ouvert, l'étoile de Noël et la balle du chien. Restent en TSX : le verre et la bougie de la lanterne (Lantern.tsx)."""
from _lib import *
reset()
WD, WD_L, WD_D = 0xb9794f, 0xd6a273, 0x9a6244
# ---- la caisse de disques, à droite du coffre
with at((2.83, 0, -1.74)):
    W, D = 0.52, 0.68
    for i, z in enumerate((-0.24, 0, 0.24)):
        rbox('fond', (W, 0.03, 0.2), (0, 0.06, z), WD, r=0.01, seg=1, kind='wood')
    for x in (-0.19, 0.19):
        rbox('patin', (0.06, 0.045, D + 0.04), (x, 0.0225, 0), WD_D, r=0.016, seg=2, kind='wood_v')
    T = (WD_L, 0xc58f62, 0xdfae80)
    for i in range(3):
        y = 0.12 + i * 0.108
        rbox('latte_f', (W + 0.05, 0.095, 0.03), (0, y, -D / 2), T[i], r=0.012, seg=2, kind='wood')
        rbox('latte_g', (0.03, 0.095, D), (-W / 2, y, 0), T[(i + 1) % 3], r=0.012, seg=2, kind='wood_v')
        if i < 2:
            rbox('latte_d', (0.03, 0.095, D), (W / 2, y, 0), T[(i + 2) % 3], r=0.012, seg=2, kind='wood_v')
            rbox('latte_av', (W + 0.05, 0.095, 0.03), (0, y, D / 2), T[i], r=0.012, seg=2, kind='wood')
            for x in (-0.24, 0.24):
                ell('clou', (0.009, 0.009, 0.006), (x, y, D / 2 + 0.016), 0xe9b948, seg=6)
    for sx in (-1, 1):
        for sz in (-1, 1):
            h = 0.36 if sz < 0 else 0.27
            rbox('montant', (0.048, h, 0.048), (sx * (W / 2 - 0.02), 0.04 + h / 2, sz * (D / 2 - 0.02)), WD_D, r=0.014, seg=2, kind='wood_v')
    for sx in (-1, 1):                                               # une note de musique au pochoir
        pass
    ell('note', (0.034, 0.026, 0.006), (-0.03, 0.145, D / 2 + 0.017), 0xfff1dc, seg=9); rbox('note_h', (0.013, 0.1, 0.008), (0.0, 0.19, D / 2 + 0.017), 0xfff1dc, r=0.003, seg=1); rbox('note_d', (0.05, 0.022, 0.008), (0.022, 0.232, D / 2 + 0.017), 0xfff1dc, r=0.004, seg=1)
    COV = [0xd25c72, 0xfff1dc, 0x2f8d7b, 0xf4c75a, 0x7fb4d6, 0xf3afc6, 0xb9794f, 0x6db492, 0xd25c72]
    for i, c in enumerate(COV):                                      # les pochettes, chacune son motif, un disque qui dépasse
        with at((-0.01 + (hash(i) - 0.5) * 0.03, 0.245 + (hash(i + 5) - 0.5) * 0.03, -0.27 + i * 0.066), (0.1 if i % 3 == 0 else -0.08, 0, 0)):
            rbox('pochette', (0.36, 0.36, 0.022), (0, 0, 0), c, r=0.006, seg=1)
            if i % 2 == 0:
                turn(cyl('vinyle', 0.165, 0.01, (0.0, 0.045, 0), 0x2a2430, seg=20), eul(PI2, 0, 0))
            if i in (0, 3, 6, 8):
                ell('motif', (0.075, 0.075, 0.005), (0, 0.07, 0.012), mixc(c, 0xffffff, 0.65), seg=12)
                ell('motif2', (0.035, 0.035, 0.005), (0, 0.07, 0.017), mixc(c, 0x3a2430, 0.45), seg=10)
    with at((0.06, 0.19, D / 2 + 0.16), (-0.32, 0.2, 0)):           # le disque appuyé contre la façade
        turn(cyl('galette', 0.175, 0.014, (0, 0, 0), 0x2a2430, seg=28, bevel=0.004), eul(PI2, 0, 0))
        for r in (0.15, 0.118, 0.088):
            turn(torus('sillon', r, 0.0035, (0, 0, 0.007), 0x4a4252, seg=26, minor=4), eul(PI2, 0, 0))
        turn(cyl('etiq', 0.062, 0.02, (0, 0, 0), 0xd25c72, seg=16), eul(PI2, 0, 0)); ell('trou', (0.01, 0.01, 0.012), (0, 0, 0.004), 0xfff1dc, seg=7)
# ---- la lanterne et ses livres (le verre, r = 0,12, de 0,235 à 0,555, et la bougie sont en TSX)
with at((2.5, 0, 1.7)):
    def book(y, w, h, d, r, c, s=0):
        with at((0, y, 0), (0, r, 0)):
            rbox('pages', (w - 0.045, h - 0.036, d - 0.03), (0.012, 0, 0), 0xfff3dc, r=0.008, seg=1, kind='fabric')
            for sg in (-1, 1):
                rbox('plat', (w, 0.022, d), (0, sg * (h / 2 - 0.011), 0), c, r=0.009, seg=2, kind='leather')
            tube('dos', [(-w / 2 + 0.01, 0, -d / 2 + 0.004), (-w / 2 + 0.01, 0, d / 2 - 0.004)], h / 2, c, seg=10, kind='leather')
            for z in (-0.13, 0.13):
                tube('nerf', [(-w / 2 + 0.008, 0, z - 0.012), (-w / 2 + 0.008, 0, z + 0.012)], h / 2 + 0.005, 0xf4c75a, seg=10)
    book(0.055, 0.62, 0.11, 0.46, 0.2, 0xd25c72)
    book(0.152, 0.5, 0.085, 0.38, -0.15, 0x6db492)
    turn(rbox('signet', (0.035, 0.008, 0.16), (0.16, 0.105, 0.24), 0xf4c75a, r=0.003, seg=1), eul(0.35, 0.2, 0))
    with at((0, 0.195, 0)):
        lathe('base', [(0.001, 0), (0.165, 0), (0.178, 0.014), (0.16, 0.032), (0.135, 0.044), (0.138, 0.058), (0.001, 0.058)], (0, 0, 0), 0xfff7ef, seg=22)
        lathe('chapeau', [(0.001, 0.352), (0.15, 0.352), (0.168, 0.366), (0.14, 0.396), (0.09, 0.424), (0.055, 0.452), (0.062, 0.47), (0.036, 0.486), (0.001, 0.492)], (0, 0, 0), 0xfff7ef, seg=22)
        for i in range(4):
            a = i * PI2 + 0.4
            link('montant', (math.cos(a) * 0.132, 0.045, math.sin(a) * 0.132), (math.cos(a) * 0.132, 0.36, math.sin(a) * 0.132), 0.0125, 0xfff7ef, seg=6)
            ell('cabochon', (0.014, 0.014, 0.014), (math.cos(a + 0.78) * 0.145, 0.385, math.sin(a + 0.78) * 0.145), 0xf4c75a, seg=6)
        turn(torus('anneau', 0.07, 0.013, (0, 0.55, 0), 0xe9b948, seg=20, minor=6, kind='metal'), eul(PI2, 0, 0.0) @ eul(0, 0, 0))
        with at((0.1, 0.35, 0.1), (-0.25, PI / 4, 0)):               # un brin de houx et son ruban
            bow((0, 0, 0.02), 0.11, 0xd25c72, 0xb8475d)
            for sg in (-1, 1):
                sprig((0, 0.02, 0), (sg, 0.25, 0.05), 0.13, PINE_L, n=3, seg=5, up=(0, 0, 1))
# ---- la souche-table
with at((-2.45, 0, -0.62), (0, 0.4, 0)):
    lathe('souche', [(0.001, 0), (0.31, 0), (0.285, 0.05), (0.25, 0.14), (0.24, 0.36), (0.225, 0.395), (0.001, 0.395)], (0, 0, 0), 0x9a6a4a, seg=18, kind='wood_v')
    for i in range(12):
        a = i / 12 * TAU
        link('ecorce', (math.cos(a) * 0.275, 0.04, math.sin(a) * 0.275), (math.cos(a) * 0.238, 0.36, math.sin(a) * 0.238), 0.022, 0x7a4f36 if i % 2 else 0x8a5c40, seg=6, kind='wood_v')
    for r, y, c in ((0.212, 0.398, 0xf0c897), (0.15, 0.402, 0xd9a56c), (0.13, 0.405, 0xf0c897), (0.07, 0.408, 0xd9a56c), (0.05, 0.411, 0xf0c897)):
        cyl('cerne', r, 0.02, (0, y, 0), c, seg=18)
    with at((-0.02, 0.428, 0.03), (0, 0.3, 0), 1.15):                # le livre ouvert, les lunettes dessus
        rbox('couv', (0.25, 0.012, 0.17), (0, 0, 0), 0xc9475f, r=0.005, seg=1)
        for sg in (-1, 1):
            grid('page', lambda u, v, sg=sg: (sg * (0.004 + u * 0.115), 0.012 + 0.022 * math.sin(min(1, u * 1.4) * PI) ** 0.7 * (1 - u * 0.3), (v - 0.5) * 0.155), 6, 1, 0xfffaf0, th=0.006)
            for k in range(4):
                turn(rbox('ligne', (0.07, 0.004, 0.007), (sg * 0.062, 0.0375, -0.05 + k * 0.03), 0xb7a596, r=0.001, seg=1), eul(0, 0, -sg * 0.12))
        rbox('signet', (0.012, 0.004, 0.1), (0.0, 0.03, 0.09), 0xf4c75a, r=0.001, seg=1)
    lathe('tasse', [(0.001, 0.0), (0.042, 0), (0.054, 0.02), (0.056, 0.09), (0.048, 0.094), (0.045, 0.07), (0.001, 0.07)], (-0.13, 0.42, -0.1), 0x6db492, seg=14)
    turn(torus('anse', 0.027, 0.0095, (-0.185, 0.468, -0.1), 0x6db492, seg=12, minor=5), eul(PI2, 0, 0)); cyl('the', 0.044, 0.008, (-0.13, 0.495, -0.1), 0xb0703c, seg=12)
    turn(rbox('livre2', (0.17, 0.04, 0.12), (0.1, 0.437, -0.13), PINE, r=0.01, seg=2), eul(0, 0.5, 0)); turn(rbox('livre3', (0.15, 0.032, 0.105), (0.1, 0.474, -0.13), 0xf4c75a, r=0.009, seg=2), eul(0, 0.2, 0))
    for sg in (0.0, 0.05):                                           # une poignée de noisettes
        ell('noisette', (0.018, 0.016, 0.018), (0.12 + sg, 0.425, 0.04 + sg * 0.6), 0xb0703c, seg=7)
# ---- l'étoile de Noël dans son pot enrubanné
with at((0.62, 0, -2.6), (0, 0, 0), 1.5):
    lathe('soucoupe', [(0.001, 0), (0.12, 0), (0.15, 0.018), (0.152, 0.026), (0.13, 0.022), (0.001, 0.016)], (0, 0, 0), 0xd9836c, seg=20)
    lathe('pot', [(0.001, 0.018), (0.095, 0.018), (0.105, 0.04), (0.128, 0.16), (0.146, 0.168), (0.15, 0.2), (0.142, 0.21), (0.124, 0.205), (0.12, 0.18), (0.001, 0.18)], (0, 0, 0), 0xee9d86, seg=22)
    ell('terre', (0.12, 0.025, 0.12), (0, 0.18, 0), 0x5e4436, seg=14)
    lathe('ruban', [(0.111, 0.085), (0.123, 0.085), (0.13, 0.125), (0.118, 0.125)], (0, 0, 0), 0xc9475f, seg=22)
    with at((0.09, 0.105, 0.09), (-0.15, PI / 4, 0)):
        bow((0, 0, 0.01), 0.1, 0xc9475f, 0xa8344f)
    def petal(a, r, y, L, up, c, w=0.44):
        d = Vector((math.cos(a) * math.cos(up), math.sin(up), math.sin(a) * math.cos(up)))
        base = Vector((math.cos(a) * r, y, math.sin(a) * r))
        n = 5
        o = grid('petale', lambda u, v: ((v - 0.5) * 2 * w * L * 0.5 * math.sin(min(1, u * 1.02) ** 0.75 * PI) ** 0.85, u * L, 0.012 * math.cos((v - 0.5) * PI) * 1.5 - 0.09 * L * u * u * 2), n + 2, 2, lambda u, v: mixc(c, 0xffffff, 0.16 if abs(v - 0.5) < 0.1 else 0.0), th=0.011)
        turn(o, along(d, (0, 1, 0)))
        o.location = T2B @ base
        link('nervure', base + d * L * 0.08, base + d * L * 0.6 + Vector((0, 0.004, 0)), 0.005, mixc(c, 0xffffff, 0.25), seg=4)
    for i in range(6):
        link('tige', (0, 0.18, 0), (math.cos(i * 1.05) * 0.09, 0.3 + (i % 2) * 0.05, math.sin(i * 1.05) * 0.09), 0.012, 0x4a8f63, seg=5)
    for i in range(8):
        petal(i / 8 * TAU + 0.3, 0.05, 0.26, 0.2, -0.05 - (i % 2) * 0.22, 0x3f9474 if i % 2 else 0x57ab88, 0.5)
    for i in range(8):
        petal(i / 8 * TAU, 0.03, 0.31, 0.19, 0.12, 0xcf4560 if i % 2 else 0xdb5a72)
    for i in range(6):
        petal(i / 6 * TAU + 0.4, 0.018, 0.33, 0.135, 0.45, 0xe7707f)
    for i in range(6):
        ell('fleur', (0.018, 0.018, 0.018), (math.cos(i * 1.05) * 0.024, 0.345, math.sin(i * 1.05) * 0.024), 0xf6d071 if i % 2 else 0x8dc26e, seg=7)
# ---- la balle rouge du chien (contre son museau) : posée sur le tapis
with at((0.05 + 1.15 * (0.8 * math.cos(-0.75) + 0.12 * math.sin(-0.75)), 0.045, 1.0 + 1.15 * (0.12 * math.cos(-0.75) - 0.8 * math.sin(-0.75)))):
    ell('balle', (0.068, 0.068, 0.068), (0, 0.068, 0), 0xd25c72, seg=16)
    turn(torus('couture', 0.0675, 0.009, (0, 0.068, 0), 0xfff4e6, seg=22, minor=5), eul(1.0, 0, 0.4))
save('floor', bake=512, normal=0.35, pattern=0.18, bake_ao=0.35)

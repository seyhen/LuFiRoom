"""Les réverbères du café, de fonte (moteur v3 : matière métal et cuisson d'ombres dans une texture) : celui de la rue (lamppost.glb, 3,2 m)
et celui qu'on voit par la vitre (windowlamp.glb, 2,5 m). Fût à gradins et gorges, quatre grandes volutes de fonte au pied, bras de
l'allumeur à volute et jardinière suspendue, lanterne à montants, perles de coin et pointe. Verre, halos et lumière restent dans le TSX."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

IRON, IRON_L, BRASS, TERRA, PINK, YEL, LEAF = 0x2a2a38, 0x4a4a60, 0xf2b93a, 0xd0653a, 0xf06a9c, 0xf6d23c, 0x4fae66
R45 = eul(0, math.pi / 4, 0)
M = 'metal'


def lantern(H, sock, glass_b, glass_t, gh, roof, post_r, beads=True):
    sb, st = sock
    place(lathe('socle', [(0.0001, 0), (sb, 0), (sb * 1.15, 0.025), (st + 0.02, 0.066), (st + 0.03, 0.08), (0.0001, 0.08)], (0, 0, 0), IRON, seg=4, bevel=0.02, kind=M), (0, H, 0), R45)
    y0, y1 = H + 0.08, H + 0.08 + gh
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2
        c, s = math.cos(a), math.sin(a)
        link('montant', (c * (glass_b + 0.004), y0, s * (glass_b + 0.004)), (c * (glass_t + 0.004), y1, s * (glass_t + 0.004)), post_r, IRON, seg=10).update_tag()
        ball('noeud', post_r * 1.45, (c * (glass_t + 0.004), y1, s * (glass_t + 0.004)), IRON_L, seg=10)
        if beads:
            ball('perle', post_r * 1.2, (c * (glass_b + 0.004), y0 + 0.01, s * (glass_b + 0.004)), BRASS, seg=8)
    rb, ht = roof
    # le collier d'où part le toit, puis le toit en pagode à gorge
    band('collier', glass_t * 1.12, post_r * 0.9, y1 + 0.004, IRON_L, seg=4, minor=8)
    place(lathe('chapeau', [(0.0001, 0), (rb, 0), (rb * 1.06, 0.03), (rb * 0.9, 0.055), (rb * 0.66, 0.085), (rb * 0.5, 0.115), (rb * 0.3, ht * 0.9), (rb * 0.18, ht), (0.0001, ht)], (0, 0, 0), IRON, seg=4, bevel=0.03, kind=M), (0, y1 + 0.004, 0), R45)
    top = y1 + 0.004 + ht
    ball('boule', post_r * 2.2, (0, top + 0.01, 0), BRASS, seg=14, sy=1.0)
    link('pointe', (0, top + 0.05, 0), (0, top + 0.16, 0), post_r * 0.9, IRON, r1=post_r * 0.4, seg=8)
    ball('pointe-bout', post_r * 0.9, (0, top + 0.17, 0), BRASS, seg=8)


def lamppost():
    reset()
    H = 3.2
    prof = [(0.0001, 0), (0.25, 0), (0.265, 0.02), (0.265, 0.05), (0.24, 0.08), (0.22, 0.12), (0.19, 0.2), (0.16, 0.3), (0.15, 0.42), (0.17, 0.55), (0.19, 0.6),
            (0.16, 0.66), (0.1, 0.72), (0.082, 0.8), (0.078, 1.3), (0.07, 2.0), (0.062, H - 0.3), (0.06, H - 0.15), (0.092, H - 0.1), (0.105, H - 0.02), (0.0001, H - 0.02)]
    lathe('fut', prof, (0, 0, 0), IRON, seg=28, bevel=0.01, kind=M)
    band('bague-pied', 0.19, 0.03, 0.34, BRASS, seg=28, minor=8)
    band('bague-laiton', 0.185, 0.03, 0.6, BRASS, seg=28, minor=8)
    band('anneau-1', 0.09, 0.026, 1.4, IRON_L, seg=24, minor=8)
    band('anneau-2', 0.075, 0.026, H - 0.35, BRASS, seg=24, minor=8)
    # quatre grandes volutes de fonte au pied : un crochet qui descend du fût et s'enroule
    for k in range(4):
        a = k * math.pi / 2 + 0.0
        d = Vector((math.cos(a), 0, math.sin(a)))
        pts = [d * 0.14 + Vector((0, 0.86, 0)), d * 0.23 + Vector((0, 0.8, 0)), d * 0.33 + Vector((0, 0.68, 0)), d * 0.36 + Vector((0, 0.52, 0)), d * 0.3 + Vector((0, 0.42, 0)), d * 0.24 + Vector((0, 0.47, 0)), d * 0.27 + Vector((0, 0.55, 0))]
        sweep('volute', [tuple(p) for p in pts], 0.03, IRON_L, r1=0.018, seg=8, sub=5, kind=M)
        ball('volute-bout', 0.032, tuple(pts[-1]), BRASS, seg=8)
    # le bras de l'allumeur : une barre épaisse, deux boules, une console en S et un crochet pour la jardinière
    yb = H - 0.42
    link('barre', (-0.32, yb, 0), (0.34, yb, 0), 0.032, IRON, seg=10, bevel=0.0)
    ball('boule-g', 0.055, (-0.32, yb, 0), IRON_L, seg=12)
    sweep('console', [(0.07, H - 0.78, 0), (0.1, H - 0.62, 0), (0.2, H - 0.5, 0), (0.3, yb - 0.02, 0), (0.33, yb - 0.1, 0), (0.28, yb - 0.14, 0), (0.25, yb - 0.09, 0)], 0.02, IRON_L, r1=0.014, seg=8, sub=5, kind=M)
    sweep('console-g', [(-0.07, H - 0.78, 0), (-0.1, H - 0.62, 0), (-0.2, H - 0.5, 0), (-0.3, yb - 0.02, 0)], 0.02, IRON_L, r1=0.014, seg=8, sub=5, kind=M)
    ball('boule-d', 0.05, (0.34, yb, 0), BRASS, seg=12)
    px = 0.34
    link('crochet', (px, yb, 0), (px, yb - 0.12, 0), 0.025, IRON, seg=8)
    ell('panier', (0.19, 0.12, 0.19), (px, yb - 0.26, 0), TERRA, seg=20)
    band('panier-bord', 0.17, 0.028, yb - 0.17, TERRA, pos=(px, 0, 0), seg=20, minor=8)
    ell('terre-panier', (0.15, 0.05, 0.15), (px, yb - 0.18, 0), LEAF, seg=14)
    for dx, dz, c in ((0.0, 0.0, PINK), (0.1, 0.05, YEL), (-0.09, 0.04, PINK), (0.03, -0.1, YEL), (-0.03, 0.1, PINK), (0.1, -0.07, PINK)):
        ball('fleur', 0.05, (px + dx, yb - 0.1, dz), c, seg=10)
    lantern(H, (0.085, 0.13), 0.1, 0.17, 0.38, (0.25, 0.14), 0.036)
    n = export(os.path.join(OUT, 'lamppost.glb'), bake=BAKE)
    print('lamppost', n, 'faces')


def windowlamp():
    reset()
    H = 2.5
    prof = [(0.0001, 0), (0.1, 0), (0.105, 0.03), (0.08, 0.07), (0.065, 0.14), (0.06, 0.4), (0.052, 1.5), (0.05, H - 0.3), (0.052, H - 0.12), (0.07, H - 0.07), (0.075, H - 0.01), (0.0001, H - 0.01)]
    lathe('fut', prof, (0, 0, 0), IRON, seg=20, bevel=0.008, kind=M)
    for y in (H - 0.85, H - 0.2):
        band('anneau', 0.058, 0.022, y, IRON_L, seg=20, minor=7)
    band('bague-laiton', 0.06, 0.022, H - 0.5, BRASS, seg=20, minor=7)
    yb = H - 0.12
    link('barre', (-0.24, yb, 0), (0.24, yb, 0), 0.026, IRON, seg=8)
    for s in (-1, 1):
        ball('boule-barre', 0.045, (s * 0.24, yb, 0), IRON_L, seg=10)
        sweep('console', [(s * 0.06, H - 0.62, 0), (s * 0.12, H - 0.45, 0), (s * 0.2, yb - 0.04, 0)], 0.016, IRON_L, seg=8, sub=4, kind=M)
    lantern(H, (0.06, 0.085), 0.08, 0.13, 0.3, (0.19, 0.1), 0.026)
    n = export(os.path.join(OUT, 'windowlamp.glb'), bake=BAKE // 2)
    print('windowlamp', n, 'faces')


lamppost()
windowlamp()

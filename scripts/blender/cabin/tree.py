"""Le sapin de Noël de la cabane : cinq jupes à festons avec leurs rameaux au bout, une guirlande de perles dorées en vagues, des boules pendues dans les
creux, des sucres d'orge, des nœuds canneberge, des bonshommes de pain d'épice, le tronc et la jupe de feutre à pompons. Origine : le pied du tronc.
Restent dans ChristmasTree.tsx : l'étoile, les ampoules qui scintillent (posées au bout des festons avec les mêmes formules) et les halos."""
from _lib import *
reset()
TIERS = [(0.58, 0.98, 0.5), (0.92, 0.83, 0.5), (1.25, 0.67, 0.48), (1.56, 0.5, 0.44), (1.83, 0.33, 0.46)]
LOBES = [11, 10, 9, 8, 6]
LO = [0x2f7f60, 0x33876a, 0x398f70, 0x419a7a, 0x4aa584]
HI = [0x4fae88, 0x55b58f, 0x5dbd97, 0x66c49f, 0x72cdaa]
BAUBLE = [0xd9506a, 0xf3c14e, 0xfff4e6, 0xf3a3b8, 0x4fb0bf]
for k, (y, R, h) in enumerate(TIERS):
    L, ph = LOBES[k], k * 1.1
    skirt(y, R, h, L, ph, LO[k], HI[k], L * 5, 5)
    for j in range(L):
        a = (j + 0.5) / L * TAU
        tip = skirt_at(y, R, h, L, ph, a, 0.8, 0.012)
        end = skirt_at(y, R, h, L, ph, a, 1.0, 0.015)
        sprig(tip, end - tip, 0.2 if k < 3 else 0.15, HI[k], w=0.34, n=3, fan=0.55, seg=5)
    # la guirlande de perles, en vagues d'un feston à l'autre
    n = int(TAU * R * 0.75 / 0.04)
    n -= n % 2
    pts = []
    for i in range(n + 1):
        a = i / n * TAU
        pts.append(skirt_at(y, R, h, L, ph, a, 0.56 + 0.14 * abs(math.sin(a * L / 2)), 0.02))
    tube('guirlande', pts, [0.027 if i % 2 else 0.013 for i in range(n + 1)], 0xf4c75a, seg=5, cap=False)
    # les boules dans les creux
    for j in range(L):
        if (j + k) % 2:
            continue
        a = j / L * TAU
        q = skirt_at(y, R, h, L, ph, a, 1.0, 0.03)
        r = 0.078 - k * 0.008
        c = BAUBLE[(j // 2 + k) % 5]
        ell('boule', (r, r, r), (q.x, q.y - r - 0.02, q.z), c, seg=10)
        cyl('capuchon', r * 0.36, r * 0.4, (q.x, q.y - 0.012, q.z), 0xf4c75a, seg=8)
        d = Vector((q.x, 0, q.z)).normalized()
        ell('reflet', (r * 0.24, r * 0.32, r * 0.24), (q.x + d.x * r * 0.74, q.y - r * 0.62, q.z + d.z * r * 0.74), mixc(c, 0xffffff, 0.6), seg=6)
# des décors sur le devant (la caméra voit +x et +z)
def on(k, a, t, out=0.05):
    y, R, h = TIERS[k]
    L, ph = LOBES[k], k * 1.1
    q = skirt_at(y, R, h, L, ph, a - ph, t, out)
    return q, eul(-0.35, PI2 - a, 0)
for k, a in ((0, 0.35), (1, 1.45), (2, 0.55), (3, 1.2)):          # nœuds canneberge
    q, rt = on(k, a, 0.72, 0.06)
    with at(q, rt):
        bow((0, 0, 0), 0.125, 0xd9506a, 0xb8405a)
for k, a in ((0, 1.25), (1, 0.05), (2, 1.75), (1, 0.8)):          # sucres d'orge
    q, rt = on(k, a, 0.78, 0.045)
    with at(q, rt):
        P = [(0, -0.12, 0), (0, 0.03, 0)] + [(0.035 - 0.035 * math.cos(u), 0.05 + 0.04 * math.sin(u), 0) for u in (0.5, 1.2, 1.9, 2.7, 3.3)]
        tube('sucre', P, 0.018, 0xfff7ef, seg=7)
        for yy in (-0.1, -0.055, -0.01, 0.035):
            turn(cyl('raie', 0.0195, 0.018, (0, yy, 0), 0xd9506a, seg=7), eul(0, 0, 0.4))
for k, a in ((0, 0.8), (2, 1.15), (1, 2.0), (3, 0.3)):            # pain d'épice
    q, rt = on(k, a, 0.8, 0.045)
    with at(q, rt, 1.15):
        G = 0xc07f45
        ell('tete', (0.042, 0.042, 0.017), (0, 0.055, 0), G, seg=10)
        ell('corps', (0.04, 0.05, 0.018), (0, -0.005, 0), G, seg=10)
        for sg in (-1, 1):
            link('bras', (sg * 0.02, 0.015, 0), (sg * 0.068, 0.03, 0), 0.017, G, seg=6)
            link('jambe', (sg * 0.016, -0.04, 0), (sg * 0.032, -0.088, 0), 0.019, G, seg=6)
            ell('oeil', (0.006, 0.008, 0.005), (sg * 0.015, 0.063, 0.017), 0x3b2a30, seg=6)
        for yy in (0.015, -0.012):
            ell('bouton', (0.008, 0.008, 0.006), (0, yy, 0.018), 0xfff4e6, seg=6)
cyl('tronc', 0.13, 0.62, (0, 0.31, 0), 0x8a6048, r_top=0.11, seg=14, kind='wood_v')
lathe('jupe', [(0.001, 0.0), (0.96, 0.0), (0.98, 0.02), (0.93, 0.036), (0.84, 0.045), (0.001, 0.05)], (0, 0, 0), WOOL, seg=48, kind='knit')
lathe('jupe_c', [(0.001, 0.055), (0.78, 0.052), (0.83, 0.058), (0.8, 0.066), (0.001, 0.075)], (0, 0, 0), 0xd25c72, seg=48, kind='fabric')
torus('galon', 0.74, 0.014, (0, 0.068, 0), GOLD, seg=48, minor=5)
for i in range(20):
    a = i / 20 * TAU
    ell('pompon', (0.05, 0.042, 0.05), (math.cos(a) * 0.96, 0.042, math.sin(a) * 0.96), 0xd25c72 if i % 2 else 0x4aa584, seg=8, kind='knit')
save('tree', bake=512, normal=0.3, pattern=0.15, bake_ao=0.4)

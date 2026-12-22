"""Le bac d'aromates au bord du devant et son arrosoir (repère de Extras.tsx `PlanterBox`, avant l'échelle 1,3 ; l'arrosoir est
replacé dans ce repère). Bac de quatre planches à poteaux d'angle, ferrures, terre ; un basilic en rosette, un thym en coussin,
une lavande en épis, trois étiquettes ; l'arrosoir de zinc à bandeau vert, son bec, sa pomme percée, ses anses, une goutte d'eau."""
from _lib import *
reset()
W, D, H = 0.66, 0.27, 0.2
ZINC = 0xc4cbc6
for z, c in ((D / 2 - 0.011, PLANK), (-D / 2 + 0.011, PLANK_D)):
    for k, y in enumerate((0.085, 0.165)):
        rbox('planche', (W - 0.02, 0.075, 0.024), (0, y, z), c if k else 0xd6b07c, r=0.01, kind='wood')
for x, c in ((W / 2 - 0.011, PLANK), (-W / 2 + 0.011, PLANK_D)):
    rbox('cote', (0.024, H - 0.05, D - 0.02), (x, 0.125, 0), c, r=0.01, kind='wood')
for sx in (-1, 1):
    for sz in (-1, 1):
        rbox('poteau', (0.045, H + 0.03, 0.045), (sx * (W / 2 - 0.01), (H + 0.03) / 2, sz * (D / 2 - 0.01)), BEAM, r=0.014, kind='wood_v')
        ell('tete', (0.024, 0.012, 0.024), (sx * (W / 2 - 0.01), H + 0.03, sz * (D / 2 - 0.01)), BEAM, seg=10)
# les ferrures d'angle sur la face de devant
for sx in (-1, 1):
    rbox('ferrure', (0.06, 0.05, 0.006), (sx * (W / 2 - 0.05), 0.1, D / 2 + 0.003), IRON, r=0.004, seg=2, kind='metal')
    for y in (0.085, 0.115):
        ell('clou', (0.006, 0.006, 0.004), (sx * (W / 2 - 0.05), y, D / 2 + 0.007), 0x2a2420, seg=6)
rbox('fond', (W - 0.04, 0.014, D - 0.04), (0, 0.02, 0), BEAM, r=0.005)
# la terre, bosselée
rbox('terre', (W - 0.05, 0.03, D - 0.05), (0, H - 0.035, 0), SOIL, r=0.012, kind='stone')
for (x, z) in ((-0.1, 0.06), (0.12, -0.07), (0.27, 0.07)):
    ell('motte', (0.03, 0.012, 0.025), (x, H - 0.018, z), 0x6a4c38, seg=8)
# le basilic : feuilles ovales bombées en rosette, sur deux étages
for i in range(12):
    a = i * 2.4
    lvl = i % 3
    leaf('basilic', (-0.2 + math.cos(a) * 0.01, H - 0.02 + lvl * 0.025, math.sin(a) * 0.01), tuple((Euler((0, a, 0), 'XYZ').to_matrix() @ Euler((-1.1 + lvl * 0.25, 0, 0), 'XYZ').to_matrix()).to_euler('XYZ')), 0.05, 0.09 - lvl * 0.012, 0x6f9a46 if lvl else 0x5f8f48, vein=0x9cbf5a)
# le thym : un coussin de petites boules, deux verts
for i, (x, y, z, r) in enumerate(((0, 0, 0, 0.065), (0.055, 0.01, 0.03, 0.048), (-0.05, 0.005, -0.04, 0.048), (0.03, 0.012, -0.05, 0.042), (-0.04, 0.01, 0.045, 0.04))):
    ell('thym', (r, r * 0.6, r), (0.02 + x, H - 0.02 + y + r * 0.3, 0.01 + z), 0x8aa860 if i % 2 else 0x6f8c45, seg=12, kind='knit')
for i in range(9):
    a = i * 2.4
    ell('thym_fleur', (0.007, 0.007, 0.007), (0.02 + math.cos(a) * 0.05, H + 0.035 + 0.008 * (i % 2), 0.01 + math.sin(a) * 0.04), 0xd8c4e8, seg=6)
# la lavande : des tiges et leurs épis en grains
for i in range(7):
    a = i * 1.1
    d = 0.03 + (i % 2) * 0.02
    h = 0.2 + (i % 3) * 0.04
    base = Vector((0.24 + math.cos(a) * d * 0.5, H - 0.02, math.sin(a) * d * 0.5))
    tip = base + Vector((math.cos(a) * 0.05, h, math.sin(a) * 0.05))
    rod('lavande_tige', tuple(base), tuple(tip), 0.0045, 0x8a9a5a, seg=5)
    for k in range(5):
        p = base + (tip - base) * (0.8 + k * 0.06)
        ell('lavande_grain', (0.011, 0.014, 0.011), tuple(p), 0x9a86c4 if k % 2 else 0x8a74b8, seg=8)
    leaf('lavande_feuille', tuple(base + Vector((0, 0.02, 0))), tuple(Euler((0, a, 0), 'XYZ').to_matrix().to_euler('XYZ')), 0.012, 0.07, 0x9aae80)
# trois étiquettes de bois, plantées côté caméra, un trait de crayon dessus
for i, x in enumerate((-0.2, 0.02, 0.24)):
    g = Grp((x, H - 0.03, D / 2 - 0.05), ry=0.1 * (i - 1))
    rbox('piquet', (0.014, 0.12, 0.007), g.p((0, 0.04, 0)), PLANK, r=0.003, rot=g.r(), seg=2, kind='wood')
    rbox('etiquette', (0.07, 0.045, 0.009), g.p((0, 0.105, 0)), PAPER, r=0.006, rot=g.r(), seg=2)
    rbox('ecrit', (0.045, 0.005, 0.002), g.p((0, 0.11, 0.0055)), 0x5a4a3a, r=0.001, rot=g.r(), seg=1)
    rbox('ecrit', (0.03, 0.005, 0.002), g.p((-0.007, 0.097, 0.0055)), 0x5a4a3a, r=0.001, rot=g.r(), seg=1)

# l'arrosoir, replacé dans le repère du bac (il était en (1,5 ; 2,6) à l'échelle 1,4, tourné de -0,5)
s = 1.4 / 1.3
g = Grp(((1.5 - 0.65) / 1.3, 0, (2.6 - 2.52) / 1.3), ry=-0.5)
P = lambda v: g.p((v[0] * s, v[1] * s, v[2] * s))
lathe('arrosoir', [(0.0001, 0.0), (0.085 * s, 0.0), (0.097 * s, 0.014 * s), (0.097 * s, 0.15 * s), (0.088 * s, 0.17 * s), (0.07 * s, 0.174 * s), (0.068 * s, 0.16 * s), (0.0001, 0.16 * s)], P((0, 0, 0)), ZINC, rot=g.r(), seg=32, kind='metal')
torus('bandeau', 0.098 * s, 0.012 * s, P((0, 0.1, 0)), GREEN, rot=g.r(), seg=32, minor=6)
torus('cerclage', 0.098 * s, 0.006 * s, P((0, 0.02, 0)), 0xa8b0ac, rot=g.r(), seg=32, minor=5)
torus('col', 0.079 * s, 0.01 * s, P((0, 0.172, 0)), ZINC, rot=g.r(), seg=28, minor=6)
cyl('eau', 0.066 * s, 0.004, P((0, 0.15, 0)), 0x6a8a90, rot=g.r(), seg=20)
gb = Grp(P((0.07, 0.06, 0)), ry=-0.5, rz=-0.85)
rod('bec', gb.p((0, 0, 0)), gb.p((0, 0.24 * s, 0)), 0.022 * s, ZINC, seg=12, r2=0.012 * s, kind='metal')
rod('pomme', gb.p((0, 0.235 * s, 0)), gb.p((0, 0.272 * s, 0)), 0.014 * s, ZINC, seg=16, r2=0.04 * s)
cyl('pomme_face', 0.038 * s, 0.006 * s, gb.p((0, 0.274 * s, 0)), 0x8a928e, rot=gb.r(), seg=16)
for k in range(7):
    a = k * 0.9
    r = 0.022 * s if k else 0
    cyl('trou', 0.0035 * s, 0.003, gb.p((math.cos(a) * r, 0.278 * s, math.sin(a) * r)), 0x3a3a3a, rot=gb.r(), seg=6)
# l'anse de dessus et la poignée arrière
pts = [P((math.cos(t) * 0.07, 0.165 + math.sin(t) * 0.08, 0)) for t in [i / 16 * PI for i in range(17)]]
tube('anse', pts, 0.01 * s, ZINC, seg=8, kind='metal')
pts = [P((-0.095 - math.sin(t) * 0.05, 0.095 + math.cos(t) * 0.06, 0)) for t in [i / 12 * PI for i in range(13)]]
tube('poignee', pts, 0.01 * s, ZINC, seg=8, kind='metal')
# une flaque d'eau sous le bec, une goutte
ell('flaque', (0.08, 0.003, 0.05), P((0.32, 0.006, 0.0)), 0x9ab8c0, rot=g.r(), seg=14)
finish('planter', 256)

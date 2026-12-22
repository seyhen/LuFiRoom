"""Le nichoir de la seconde branche (repère de Birdhouse.tsx, avant l'échelle BH_S : pied de la boîte à l'origine, façade vers +x).
Planche de dos et ses colliers de fil de fer, boîte peinte sauge écaillée, liseré crème, pignon, toit de bardeaux terracotta à deux
pans et son faîtage, trou d'envol bordé et son perchoir, paille qui dépasse, mangeoire en soucoupe pleine de graines.
Le rouge-gorge reste dans le TSX (il chante)."""
from _lib import *
reset()
W, H, D, LD = 0.24, 0.3, 0.22, 0.21
SAGE, SAGE_D = 0x8fae5e, 0x6f8c45
rbox('dos', (0.03, H + 0.32, W - 0.04), (-D / 2 - 0.015, H / 2 + 0.02, 0), PLANK, r=0.012, kind='wood')
for y in (0.02, H + 0.05):
    torus('collier', 0.105, 0.007, (-LD, y, 0), IRON, seg=28, minor=6)
    # la torsade du fil de fer
    ell('torsade', (0.012, 0.012, 0.012), (-LD - 0.105, y, 0), IRON, seg=8)
for y in (0.0, H + 0.18):
    ell('clou', (0.008, 0.008, 0.008), (-D / 2 - 0.0, y + 0.06, 0.06), IRON, seg=8)
# la boîte et ses planches (des joints en creux), le liseré crème
rbox('boite', (D, H, W), (0, H / 2, 0), SAGE, r=0.025, kind='wood_v')
for z in (-0.06, 0.06):
    rbox('joint', (D + 0.004, H - 0.04, 0.006), (0, H / 2, z), SAGE_D, r=0.002, seg=1)
rbox('liseré', (D + 0.022, 0.032, W + 0.022), (0, 0.016, 0), LINEN, r=0.012, kind='wood')
# des écailles de peinture : le bois blond dessous
for (y, z) in ((0.22, 0.08), (0.08, -0.07)):
    ell('ecaille', (0.004, 0.012, 0.016), (D / 2 + 0.001, y, z), PLANK, seg=8)
# le pignon de devant : un triangle de bois sous le toit
raw('pignon', [(D / 2 - 0.02, H - 0.005, -W / 2 + 0.01), (D / 2 - 0.02, H - 0.005, W / 2 - 0.01), (D / 2 - 0.02, H + 0.095, 0),
               (D / 2 + 0.005, H - 0.005, -W / 2 + 0.01), (D / 2 + 0.005, H - 0.005, W / 2 - 0.01), (D / 2 + 0.005, H + 0.095, 0)],
    [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], SAGE, r=0.006)
raw('pignon_ar', [(-D / 2 + 0.02, H - 0.005, -W / 2 + 0.01), (-D / 2 + 0.02, H - 0.005, W / 2 - 0.01), (-D / 2 + 0.02, H + 0.095, 0),
                  (-D / 2 - 0.005, H - 0.005, -W / 2 + 0.01), (-D / 2 - 0.005, H - 0.005, W / 2 - 0.01), (-D / 2 - 0.005, H + 0.095, 0)],
    [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], SAGE, r=0.006)
# le toit : deux pans, trois rangs de bardeaux arrondis sur chacun, le faîtage rond
ra = math.atan2(0.11, W / 2)
for k in (-1, 1):
    g = Grp((0, H + 0.06, k * (W / 4 + 0.025)), rx=k * ra)
    rbox('pan', (D + 0.1, 0.022, W / 2 + 0.07), g.p((0, 0, 0)), PLANK_D, r=0.01, rot=g.r(), kind='wood')
    for row in range(3):
        zz = k * (-0.055 + row * 0.05)
        for j in range(5):
            x = -0.13 + j * 0.065 + (0.032 if row % 2 else 0)
            if abs(x) > 0.16:
                continue
            rbox('bardeau', (0.06, 0.014, 0.06), g.p((x, 0.016 + row * 0.002, zz)), TERRA if (j + row) % 3 else 0xc46844, r=0.012, rot=g.r((k * -0.08, 0, 0)), seg=2, kind='wood')
cyl('faitage', 0.018, D + 0.13, (0, H + 0.105, 0), 0xb4603e, rot=(0, 0, PI2), seg=12, bevel=0.006, kind='wood')
# un peu de mousse sur le toit, côté ombre
ell('mousse', (0.05, 0.014, 0.03), (-0.06, H + 0.075, -0.07), MOSS, rot=(-ra, 0, 0), seg=12, kind='knit')
# le trou d'envol : un creux sombre (une lentille enfoncée), son bord clair, le perchoir et son trou
cyl('trou', 0.045, 0.012, (D / 2 + 0.0005, H * 0.66, 0), 0x2a2018, rot=(0, 0, PI2), seg=24)
torus('trou_bord', 0.048, 0.008, (D / 2 + 0.004, H * 0.66, 0), LINEN, rot=(0, 0, PI2), seg=24, minor=6)
cyl('perchoir', 0.01, 0.12, (D / 2 + 0.06, H * 0.36, 0), PLANK_D, rot=(0, 0, PI2), seg=10, kind='wood')
ell('perchoir_bout', (0.012, 0.012, 0.012), (D / 2 + 0.12, H * 0.36, 0), PLANK_D, seg=8)
# des brins de paille qui dépassent du trou
for (a, b, c) in ((0.4, 0, 1.2), (-0.5, 0, 1.4), (0.1, 0.3, 1.0)):
    cyl('paille', 0.005, 0.11, (D / 2 + 0.03, H * 0.62, 0.02 * math.sin(a * 5)), 0xd8c47a, rot=e3(a, b, c), seg=5)
# la mangeoire : soucoupe de terre cuite pendue par trois ficelles, pleine de graines
g = Grp((0.02, -0.2, 0))
lathe('soucoupe', [(0.0001, -0.015), (0.08, -0.015), (0.1, 0.012), (0.094, 0.016), (0.078, -0.006), (0.0001, -0.006)], g.p((0, 0, 0)), TERRA, seg=28, kind='stone')
for i in range(26):
    a = i * 2.399; r = 0.072 * math.sqrt((i + 0.5) / 26)
    ell('graine', (0.011, 0.007, 0.008), g.p((math.cos(a) * r, 0.0 + 0.004 * (i % 3), math.sin(a) * r)), (0xd8c08e, 0x9a7a4a, 0xece0b0)[i % 3], rot=(0, a, 0), seg=6)
for a in (0, 2.1, 4.2):
    rod('ficelle', g.p((math.cos(a) * 0.088, 0.012, math.sin(a) * 0.088)), (0.0, 0.0, 0.0), 0.005, TWINE, seg=5)
finish('birdhouse', 256)

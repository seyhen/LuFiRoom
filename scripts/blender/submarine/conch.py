"""Le piédestal de la conque (repère de Conch.tsx : pied au sol à l'origine, la plaque vers la pièce) : base de fonte moulée, fût de
cuivre vert-de-gris cannelé, bague et coupe de laiton, coussin de velours lie-de-vin à passepoil et glands, la plaque gravée rivetée ;
sur la base, une étoile de mer orange, un cauris tacheté et un petit escargot de mer. La conque elle-même est conchshell.py."""
from _lib import *

reset()
TOP = 0.77
lathe('base', [(0.0, 0), (0.33, 0), (0.34, 0.02), (0.33, 0.05), (0.3, 0.075), (0.2, 0.085), (0.0, 0.085)], (0, 0, 0), HULL_D, seg=36, kind='metal')
lathe('fut', [(0.0, 0.08), (0.2, 0.08), (0.19, 0.12), (0.16, 0.2), (0.15, 0.4), (0.155, 0.55), (0.175, 0.65), (0.19, 0.7), (0.0, 0.7)], (0, 0, 0), VERD, seg=32, kind='metal')
for k in range(12):
    a = k / 12 * PI * 2
    ell('cannelure', (0.016, 0.16, 0.016), (math.cos(a) * 0.152, 0.4, math.sin(a) * 0.152), 0x8ac4b2, seg=8, kind='metal')
torus('bague', 0.18, 0.018, (0, 0.2, 0), BAND, seg=32, minor=8, kind='metal')
torus('bague2', 0.16, 0.014, (0, 0.6, 0), BAND, seg=32, minor=8, kind='metal')
lathe('coupe', [(0.0, 0.69), (0.19, 0.69), (0.24, 0.72), (0.29, 0.75), (0.3, 0.765), (0.28, 0.775), (0.0, 0.76)], (0, 0, 0), BAND, seg=36, kind='metal')
# le coussin de velours, son passepoil et quatre glands aux coins
ell('coussin', (0.26, 0.045, 0.23), (0, TOP + 0.01, 0), WINE, seg=28, kind='fabric')
torus('coussin_pp', 0.24, 0.008, (0, TOP + 0.008, 0), WINE_D, seg=32, minor=6, kind='fabric')
for k in range(4):
    a = k / 4 * PI * 2 + PI / 4
    x, z = math.cos(a) * 0.25, math.sin(a) * 0.21
    ell('gland_noeud', (0.016, 0.016, 0.016), (x, TOP - 0.005, z), BAND, seg=8, kind='fabric')
    limb('gland', (x, TOP - 0.015, z), (x * 1.04, TOP - 0.07, z * 1.04), 0.014, BAND, r1=0.022, seg=8, kind='fabric')
# la plaque gravée, tournée vers la pièce (diagonale +x +z), et ses rivets
g = Grp((0, 0.4, 0), ry=PI / 4)
rbox('plaque', (0.15, 0.085, 0.012), g.p((0, 0, 0.165)), BAND, r=0.004, seg=2, rot=g.r(), kind='metal')
rbox('plaque_fond', (0.12, 0.05, 0.004), g.p((0, 0, 0.172)), HULL_D, r=0.002, seg=1, rot=g.r())
for k in range(3):
    rbox('plaque_trait', (0.08 - k * 0.02, 0.006, 0.003), g.p((0, 0.012 - k * 0.012, 0.175)), BAND, r=0.002, seg=1, rot=g.r())
for a_, b_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    ell('plaque_rivet', (0.007, 0.007, 0.005), g.p((a_ * 0.066, b_ * 0.034, 0.173)), BRASS_D, rot=g.r(), seg=6, kind='metal')
# l'étoile de mer, le cauris et l'escargot, sur la base devant
STAR = 0xf08a3c
sg = Grp((0.175, 0.085, 0.148), ry=0.5)
ell('etoile_coeur', (0.032, 0.016, 0.032), sg.p((0, 0.008, 0)), STAR, seg=12, kind='stone')
for i in range(5):
    a = i / 5 * PI * 2
    ell('etoile_bras', (0.06, 0.014, 0.02), sg.p((math.cos(a) * 0.042, 0.007, math.sin(a) * 0.042)), STAR, rot=sg.r((0, -a, 0)), seg=12, kind='stone')
    for k in (1, 2):
        ell('etoile_point', (0.006, 0.004, 0.006), sg.p((math.cos(a) * 0.03 * k, 0.019, math.sin(a) * 0.03 * k)), 0xffc070, seg=6)
cg = Grp((-0.1, 0.085, 0.26), ry=-0.4)
ell('cauris', (0.04, 0.024, 0.027), cg.p((0, 0.012, 0)), 0xf0d8b0, rot=cg.r(), seg=14, kind='stone')
for dx, dz in ((-0.015, -0.01), (0.012, -0.012), (0.0, 0.008), (0.02, 0.006)):
    ell('cauris_tache', (0.007, 0.004, 0.007), cg.p((dx, 0.032, dz)), 0xa87050, seg=6)
rbox('cauris_fente', (0.05, 0.005, 0.005), cg.p((0, 0.002, 0.026)), 0x8a5a40, r=0.002, seg=1, rot=cg.r())
eg = Grp((0.2, 0.085, -0.15), ry=1.2)
for k in range(4):
    ell('escargot_tour', (0.03 - k * 0.006, 0.022 - k * 0.003, 0.03 - k * 0.006), eg.p((k * 0.006, 0.014 + k * 0.012, 0)), 0xe8a868 if k % 2 else 0xf4c890, rot=eg.r(), seg=12, kind='stone')
finish('conch', 256)

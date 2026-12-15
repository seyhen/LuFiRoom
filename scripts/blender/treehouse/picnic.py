"""Le coin pique-nique (repère d'Extras.tsx `Picnic` : le centre du quilt au sol, quilt 1,0 × 0,74). Vieux quilt à carreaux et bordure
rayée, panier d'osier à anse et couvercle relevé, torchon à carreaux, miche, deux pommes ; le gobelet d'émail resté sur le quilt."""
from _lib import *
reset()
RED, CRM = 0xd88a64, 0xf2e2c4
rbox('quilt', (1.0, 0.02, 0.74), (0, 0.011, 0), RED, r=0.009, seg=3, kind='knit')
rbox('quilt_centre', (0.92, 0.012, 0.66), (0, 0.02, 0), CRM, r=0.005, seg=2, kind='knit')
for x in (-0.3, -0.1, 0.1, 0.3):
    rbox('carreau', (0.07, 0.004, 0.66), (x, 0.027, 0), RED, r=0.001, seg=1, kind='knit')
for z in (-0.2, 0, 0.2):
    rbox('carreau', (0.92, 0.004, 0.07), (0, 0.0275, z), RED, r=0.001, seg=1, kind='knit')
# un coin retourné et une tache : traces d'usage
rbox('coin_retourne', (0.14, 0.012, 0.14), (0.44, 0.03, 0.31), RED, r=0.004, seg=2, rot=(0.0, 0.8, 0.0), kind='knit')
ell('tache', (0.04, 0.002, 0.03), (-0.3, 0.0285, -0.2), 0xc9a06a, seg=10)
# le panier : panse qui s'évase, bord, montants, cerclages, anse
g = Grp((-0.12, 0.028, -0.04), ry=0.4)
lathe('panier', [(0.001, 0.004), (0.12, 0.004), (0.145, 0.04), (0.15, 0.12), (0.155, 0.16), (0.148, 0.164), (0.14, 0.16), (0.14, 0.158), (0.001, 0.015)], g.p((0, 0, 0)), CHEST_L, rot=g.r(), seg=32, kind='knit')
for i in range(16):
    a = i / 16 * math.tau
    cyl('montant', 0.005, 0.12, g.p((math.cos(a) * 0.15, 0.08, math.sin(a) * 0.15)), PLANK_D, seg=5, kind='wood')
for k, y in enumerate((0.05, 0.1, 0.145)):
    torus('cerclage', 0.145 + y * 0.03, 0.007, g.p((0, y, 0)), PLANK_D if k % 2 else BEAM, seg=32, minor=5, kind='knit')
torus('bord', 0.15, 0.011, g.p((0, 0.162, 0)), BEAM, seg=32, minor=6, kind='knit')
torus('anse', 0.15, 0.012, g.p((0, 0.16, 0)), CHEST_L, rot=g.r((0, 0, 0.9)), seg=28, minor=6, kind='wood')
rbox('torchon', (0.2, 0.012, 0.16), g.p((0.02, 0.17, 0.0)), RED, r=0.005, seg=2, rot=g.r((0.1, 0.3, 0.15)), kind='knit')
ell('miche', (0.1, 0.045, 0.045), g.p((-0.02, 0.19, -0.02)), MUSTARD, rot=g.r((0, 0.5, 0)), seg=16, kind='leather')
for k in (-0.04, 0.0, 0.04):
    ell('miche_entaille', (0.012, 0.005, 0.03), g.p((-0.02 + k * 0.9, 0.232, -0.02)), 0xd9a85a, rot=g.r((0, 0.5, 0.5)), seg=8)
ell('pomme', (0.036, 0.036, 0.036), g.p((0.07, 0.19, 0.06)), BLANKET, seg=14)
ell('pomme', (0.034, 0.034, 0.034), g.p((0.1, 0.185, -0.03)), GREEN, seg=14)
for x, z in ((0.07, 0.06), (0.1, -0.03)):
    cyl('queue', 0.003, 0.02, g.p((x, 0.222, z)), BEAM, seg=5)
# le gobelet d'émail bleu, bord chromé
cyl('gobelet', 0.036, 0.07, (0.28, 0.063, 0.12), 0x8fb6c8, r_top=0.036, seg=20, bevel=0.004)
torus('gobelet_bord', 0.034, 0.004, (0.28, 0.0985, 0.12), CHROME, seg=20, minor=5, kind='metal')
finish('picnic', 256)

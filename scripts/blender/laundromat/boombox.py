"""Le radiocassette posé sur le lave-linge n° 4 (Boombox.tsx), façade vers +x : le boîtier jaune beurre bombé, ses patins, la façade sombre
en relief, deux haut-parleurs (bague chromée, grille à anneaux), le cadre de la fenêtre de cassette et du cadran, les six touches de
lecture (l'une enfoncée), le bouton de volume, les deux curseurs, la poignée sur ses pattes, l'antenne repliée, le boîtier d'une autre
cassette posé à côté, un autocollant de cœur. Restent dans le TSX : la cassette et le cadran peints, le voyant, les cônes et les bobines
(ils bougent sur la musique)."""
from _kit import *

W, H, D = 0.56, 0.28, 0.15
FX = D / 2
YEL, YEL_L, DARK, GRILLE, REEL = 0xf4cf6a, 0xf9dc8a, 0x34393e, 0x4a5056, 0xf6f2e6
reset()
F = Frame()
# le boîtier : un pavé très arrondi, ses flancs bombés, un liseré clair autour de la façade
F.box('boitier', (D, H, W), (0, H / 2 + 0.012, 0), YEL, r=0.055, seg=6)
for s in (-1, 1):
    F.ell('flanc', (D * 0.42, H * 0.4, 0.02), (0, H / 2 + 0.012, s * (W / 2 - 0.004)), YEL_L, seg=20)
    # l'évent de basses sur le flanc
    F.torus('event', 0.03, 0.008, (0, 0.1, s * (W / 2 + 0.012)), DARK, R3=R(PI2, 0, 0), seg=18, minor=6)
for z in (-0.2, 0.2):
    F.box('patin', (0.1, 0.016, 0.08), (0, 0.008, z), RUBBER, r=0.007, seg=2)
# la façade sombre en léger relief
F.box('facade', (0.02, 0.21, W - 0.06), (FX + 0.0, 0.14, 0), DARK, r=0.018, seg=4)
# les deux haut-parleurs : la bague chromée épaisse, la grille sombre, ses anneaux concentriques
for z in (-0.17, 0.17):
    F.torus('bague', 0.072, 0.012, (FX + 0.012, 0.13, z), CHROME, R3=R(0, 0, PI2), seg=32, minor=10)
    F.cyl('grille', 0.07, 0.012, (FX + 0.004, 0.13, z), GRILLE, R3=R(0, 0, PI2), seg=28)
    for rr in (0.032, 0.05):
        F.torus('anneau', rr, 0.003, (FX + 0.011, 0.13, z), 0x5c636a, R3=R(0, 0, PI2), seg=24, minor=4)
# le cadre de la fenêtre de cassette et celui du cadran (les faces peintes sont posées par le TSX à FX + 0,012)
F.box('cadre_k7', (0.012, 0.085, 0.155), (FX + 0.006, 0.13, 0), 0x23272b, r=0.008, seg=2)
F.box('cadre_cadran', (0.012, 0.045, 0.32), (FX + 0.006, 0.215, 0), 0x23272b, r=0.008, seg=2)
# le bouton de volume (chromé, strié), deux curseurs de tonalité
F.cyl('volume', 0.02, 0.024, (FX + 0.016, 0.062, -0.05), CHROME, R3=R(0, 0, PI2), seg=16, bevel=0.005, kind='metal')
for k, z in enumerate((0.03, 0.075)):
    F.box('rainure', (0.006, 0.05, 0.008), (FX + 0.011, 0.064, z), 0x23272b, r=0.003, seg=1)
    F.box('curseur', (0.016, 0.014, 0.016), (FX + 0.016, 0.055 + k * 0.016, z), REEL, r=0.005, seg=2)
# les touches de lecture sur le dessus, à l'avant ; la troisième (lecture) est enfoncée et corail
for i, z in enumerate((-0.09, -0.054, -0.018, 0.018, 0.054, 0.09)):
    F.box('touche', (0.05, 0.024, 0.03), (0.03, H + 0.012 + (0.004 if i == 2 else 0.011), z), CORAL if i == 2 else REEL, r=0.009, seg=3)
F.box('logement', (0.06, 0.01, 0.22), (0.03, H + 0.01, 0), DARK, r=0.004, seg=2)
# la poignée sur ses deux pattes, l'antenne télescopique couchée le long du dessus
for z in (-0.2, 0.2):
    F.box('patte', (0.05, 0.055, 0.035), (-0.02, H + 0.035, z), DARK, r=0.014, seg=3)
F.cyl('poignee', 0.018, 0.44, (-0.02, H + 0.072, 0), CHROME, R3=R(PI2, 0, 0), seg=14, kind='metal')
F.cyl('grip', 0.024, 0.2, (-0.02, H + 0.072, 0), DARK, R3=R(PI2, 0, 0), seg=14, bevel=0.006, kind='leather')
A = Frame((-0.06, H + 0.02, -0.24), 0.0, F)
Ra = R(0.55, 0, 0.12)
A.put(cyl('antenne', 0.008, 0.3, (0, 0, 0), CHROME, seg=8, r_top=0.005, kind='metal'), tuple(Ra @ Vector((0, 0.15, 0))), Ra)
A.ell('bout', (0.013, 0.013, 0.013), tuple(Ra @ Vector((0, 0.3, 0))), CHROME, seg=8)
A.cyl('pivot', 0.016, 0.03, (0, 0.0, 0), CHROME, R3=R(0, 0, PI2), seg=12, bevel=0.004)
# un autocollant en cœur sur le haut de la façade, côté gauche (une trace d'usage), une éraflure sur le dessus
F.ell('coeur', (0.004, 0.022, 0.022), (FX + 0.012, 0.245, -0.22), CORAL, seg=12)
F.box('eraflure', (0.06, 0.003, 0.004), (-0.02, H + 0.024, 0.12), 0xd8b050, r=0.0015, seg=1, R3=R(0, 0.4, 0))
# le boîtier d'une autre cassette posé à plat, derrière : la coque claire, la jaquette corail
K = Frame((-0.17, 0.006, 0.2), 0.4, F)
K.box('k7', (0.07, 0.014, 0.11), (0, 0.0, 0), 0xdde8ee, r=0.005, seg=2)
K.box('jaquette', (0.062, 0.006, 0.1), (0, 0.004, 0), CORAL, r=0.003, seg=1)

n = export(os.path.join(OUT, 'boombox.glb'), bake=BAKE, bake_ao=0.35, normal=0.3, pattern=0.3)
print('boombox', n)

"""La caisse-étagère près du tronc (repère de Props.tsx `BookCrate` : le centre au sol, ouverte vers +x ; W 0,62 en z, H 0,44, D 0,36).
Planches à clous, une latte de renfort, cinq livres debout et un couché, une tasse émaillée et une pomme de pin dessus."""
from _lib import *
reset()
W, H, D = 0.62, 0.44, 0.36
# les planches de la caisse : fond, deux flancs, dessus, dessous ; une rainure et des clous
rbox('fond', (0.03, H, W), (-D / 2, H / 2, 0), PLANK_D, r=0.012, seg=3, kind='wood_v')
for k in (-1, 1):
    rbox('flanc', (D, H, 0.03), (0, H / 2, k * (W / 2 - 0.015)), PLANK, r=0.012, seg=3, kind='wood')
    rbox('flanc_latte', (D - 0.02, 0.05, 0.012), (0, H * 0.5, k * (W / 2 + 0.003)), PLANK_D, r=0.005, seg=2, kind='wood')
    for x in (-0.12, 0.12):
        for y in (0.08, 0.36):
            ell('clou', (0.012, 0.012, 0.006), (x, y, k * (W / 2 + 0.012)), IRON, seg=8)
for y in (H - 0.015, 0.015):
    rbox('plateau', (D, 0.03, W), (0, y, 0), PLANK, r=0.012, seg=3, kind='wood')
rbox('dessus_latte', (D - 0.04, 0.012, 0.05), (0, H + 0.004, 0.2), PLANK_D, r=0.005, seg=2, kind='wood')
rbox('dessus_latte', (D - 0.04, 0.012, 0.05), (0, H + 0.004, -0.2), PLANK_D, r=0.005, seg=2, kind='wood')
# les livres
BOOKS = [COVER, 0xd8794e, CHEST_L, MUSTARD, BLANKET, COVER]
for i, h in enumerate((0.26, 0.31, 0.24, 0.29, 0.33)):
    g = Grp((0.0, 0.03 + h / 2, -0.24 + i * 0.065), rx=-0.12 if i == 4 else 0)
    rbox('livre', (0.24, h, 0.055), g.p((0, 0, 0)), BOOKS[i], r=0.012, seg=3, rot=g.r(), kind='leather')
    rbox('pages', (0.016, h - 0.03, 0.044), g.p((-0.117, 0, 0)), PAPER, r=0.004, seg=2, rot=g.r())
    for y in (h / 2 - 0.035, -h / 2 + 0.035):
        rbox('filet', (0.008, 0.01, 0.057), g.p((0.121, y, 0)), BRASS, r=0.003, seg=2, rot=g.r())
    rbox('titre', (0.008, h * 0.4, 0.034), g.p((0.122, h * 0.05, 0)), PAPER, r=0.003, seg=2, rot=g.r())
    if i % 2 == 0:
        rbox('ruban', (0.01, 0.07, 0.006), g.p((0.05, h / 2 + 0.03, 0.01)), BLANKET, r=0.002, seg=2, rot=g.r((0, 0, -0.5)))
rbox('livre_couche', (0.24, 0.045, 0.18), (0.0, 0.0525, 0.17), BOOKS[5], r=0.012, seg=3, kind='leather')
rbox('livre_couche_pages', (0.22, 0.035, 0.16), (0.0, 0.093, 0.17), PAPER, r=0.012, seg=3)
# la tasse émaillée sur le dessus : paroi, boisson, bord de la couleur de la couverture, anse
cyl('tasse', 0.055, 0.1, (0.03, H + 0.05, -0.12), LINEN, r_top=0.05, seg=24, bevel=0.006)
cyl('tasse_cafe', 0.048, 0.006, (0.03, H + 0.095, -0.12), CHEST, seg=20)
torus('tasse_bord', 0.052, 0.006, (0.03, H + 0.1, -0.12), COVER, seg=24, minor=6)
torus('tasse_anse', 0.03, 0.009, (0.095, H + 0.055, -0.12), LINEN, rot=(0, 0, 0), seg=14, minor=6)
# la pomme de pin
g = Grp((0.02, H + 0.05, 0.14), rz=1.4)
ell('pigne', (0.04, 0.06, 0.04), g.p((0, 0, 0)), BEAM, rot=g.r(), seg=14)
for y in (0.03, 0.0, -0.03):
    torus('pigne_ecaille', 0.038 - abs(y) * 0.4, 0.012, g.p((0, y, 0)), 0x7a5a3a, rot=g.r((PI2, 0, 0)), seg=12, minor=5)
finish('bookcrate', 256)

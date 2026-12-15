"""La malle de voyage (repère de Banjo.tsx `Chest` : le centre au sol, 1,05 × 0,46 × 0,56, face avant +z). Bois sombre à lattes, deux sangles
de cuir à boucles, coins et serrure de laiton, poignée de corde ; dessus : un carré de tissu plié, la boîte à médiators et deux médiators.
L'autocollant de voyage (peint) reste dans le TSX."""
from _lib import *
reset()
w, d, h = 1.05, 0.56, 0.46
TOP = h + 0.1
rbox('corps', (w, h, d), (0, h / 2 + 0.01, 0), CHEST, r=0.045, seg=4, kind='wood')
for y in (0.12, 0.3):
    rbox('latte', (w + 0.02, 0.05, d + 0.02), (0, y, 0), CHEST_L, r=0.016, seg=3, kind='wood')
rbox('couvercle', (w + 0.05, 0.1, d + 0.05), (0, h + 0.05, 0), CHEST_L, r=0.038, seg=5, kind='wood')
rbox('couvercle_latte', (w - 0.1, 0.012, 0.05), (0, TOP + 0.004, 0.15), CHEST, r=0.005, seg=2, kind='wood')
rbox('couvercle_latte', (w - 0.1, 0.012, 0.05), (0, TOP + 0.004, -0.15), CHEST, r=0.005, seg=2, kind='wood')
for sx in (-0.3, 0.3):
    rbox('sangle', (0.07, h + 0.13, d + 0.08), (sx, (h + 0.13) / 2 - 0.005, 0), LEATHER, r=0.016, seg=3, kind='leather')
    rbox('boucle', (0.09, 0.07, 0.02), (sx, h - 0.06, d / 2 + 0.045), BRASS, r=0.008, seg=3, kind='metal')
    ell('boucle_ardillon', (0.008, 0.03, 0.006), (sx, h - 0.06, d / 2 + 0.058), IRON, seg=8)
for a in (-1, 1):
    for b in (-1, 1):
        rbox('coin', (0.07, 0.07, 0.07), (a * (w / 2 + 0.01), h + 0.06, b * (d / 2 + 0.01)), BRASS, r=0.022, seg=3, kind='metal')
        rbox('coin_bas', (0.06, 0.06, 0.06), (a * (w / 2 + 0.005), 0.05, b * (d / 2 + 0.005)), BRASS, r=0.02, seg=3, kind='metal')
rbox('serrure', (0.1, 0.12, 0.02), (0, h - 0.04, d / 2 + 0.025), BRASS, r=0.01, seg=3, kind='metal')
cyl('serrure_trou', 0.012, 0.01, (0, h - 0.04, d / 2 + 0.037), IRON, rot=(PI2, 0, 0), seg=8)
torus('poignee', 0.07, 0.014, (w / 2 + 0.035, h * 0.62, 0), ROPE, rot=(0, PI2, 0), seg=14, minor=6, kind='knit')
for z in (-0.07, 0.07):
    ell('poignee_noeud', (0.02, 0.02, 0.02), (w / 2 + 0.028, h * 0.62, z), TWINE, seg=8)
# un coin de planche éclaté, trace d'usage : une éraflure claire sur le chant du couvercle
rbox('eraflure', (0.2, 0.008, 0.012), (-0.28, h + 0.1, d / 2 + 0.026), 0xb08a5e, r=0.003, seg=2, kind='wood')
# le tissu plié, la boîte à médiators, deux médiators
rbox('tissu', (0.26, 0.025, 0.22), (0.33, TOP + 0.012, 0.08), BLANKET, r=0.012, seg=3, rot=(0, 0.2, 0), kind='knit')
rbox('tissu_pli', (0.26, 0.012, 0.22), (0.33, TOP + 0.03, 0.08), 0xd0714e, r=0.008, seg=3, rot=(0, 0.2, 0), kind='knit')
cyl('boite', 0.045, 0.025, (0.36, TOP + 0.038, 0.07), IRON, seg=20, bevel=0.005, kind='metal')
cyl('boite_couv', 0.038, 0.01, (0.36, TOP + 0.048, 0.07), BRASS, seg=20, kind='metal')
for (px, pz, ry, c) in ((0.27, -0.05, 0.4, TERRA), (0.2, 0.0, 1.6, MUSTARD)):
    cyl('mediator', 0.022, 0.006, (px, TOP + 0.003, pz), c, rot=(0, ry, 0), seg=3)
finish('chest', 128)

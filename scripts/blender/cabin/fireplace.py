"""La cheminée : âtre en dalles, deux piliers et un grand conduit de vraies pierres (blocs arrondis de tons variés, jointoyés), linteau, manteau de bois sur corbeaux,
fond de suie, chenets de fer. Origine : le sol au centre de l'âtre (groupe Fireplace à -1,9, 0, -2,69). Flammes, bûches, lumière, chaussettes et décor du manteau : TSX."""
from _lib import *
reset()
TONES = [0xeadccb, 0xe2d0bd, 0xf2e6d8, 0xdbc6b2, 0xe8d3be, 0xefdcc6]
MORTAR, DARK = 0xcdbba7, 0xc9ae98
IRON, BRASS = 0x4a3a3f, 0xe9b948
rbox('atre', (2.4, 0.14, 1.2), (0, 0.07, 0.22), DARK, r=0.05, seg=4, kind='stone')
for i, x in enumerate((-0.9, -0.3, 0.3, 0.9)):
    rbox('dalle', (0.58, 0.02, 0.2), (x, 0.145, 0.78), TONES[(i * 2) % 6], r=0.008, seg=1, kind='stone')

def courses(name, x0, x1, ytop, ybot, nrows, face, depthc, rnd):
    """Des rangs de blocs sur une face : face='z' (face avant, position depthc) ou 'x' (face latérale)."""
    rh = (ytop - ybot) / nrows
    for r in range(nrows):
        y = ybot + (r + 0.5) * rh
        width = x1 - x0
        n = 2 if width < 0.8 else 3 if width < 1.3 else 4
        cuts = [0.0]
        for j in range(1, n):
            cuts.append(j / n + (hash(r * 7 + j + rnd) - 0.5) * 0.28 / n + ((r % 2) - 0.5) * 0.3 / n)
        cuts.append(1.0)
        cuts = sorted(cuts)
        for a, b in zip(cuts, cuts[1:]):
            c0, c1 = x0 + a * width, x0 + b * width
            w = (c1 - c0) - 0.016
            if w < 0.05:
                continue
            col = TONES[int(hash(r * 13 + a * 50 + rnd) * 6) % 6]
            hh = rh - 0.018 + (hash(r + a * 9) - 0.5) * 0.012
            if face == 'z':
                rbox(name, (w, hh, 0.06), ((c0 + c1) / 2, y, depthc + 0.018), col, r=0.022, seg=3, kind='stone')
            else:
                rbox(name, (0.06, hh, w), (depthc + 0.018, y, (c0 + c1) / 2), col, r=0.022, seg=3, kind='stone')

for x in (-0.8, 0.8):
    rbox('pilier', (0.46, 1.5, 0.74), (x, 0.89, 0), MORTAR, r=0.1, seg=4)
    courses('bloc', x - 0.23, x + 0.23, 1.62, 0.15, 9, 'z', 0.37, int(x * 10))
courses('bloc_c', -0.37, 0.37, 1.62, 0.15, 9, 'x', 1.03, 3)    # le pilier de droite, sa face côté pièce
courses('bloc_g', -0.37, 0.37, 1.62, 0.15, 9, 'x', -0.57, 5)   # le pilier de gauche, sa face côté âtre
# le linteau : cinq claveaux, avec la clef au milieu
rbox('linteau', (1.5, 0.2, 0.72), (0, 1.55, 0), MORTAR, r=0.06, seg=4)
for i, x in enumerate((-0.56, -0.28, 0.0, 0.28, 0.56)):
    rbox('claveau', (0.26 if i == 2 else 0.27, 0.2 if i != 2 else 0.24, 0.06), (x, 1.55, 0.375), TONES[(i * 3 + 1) % 6], r=0.03, seg=3, kind='stone')
# le conduit
rbox('conduit', (1.55, 2.3, 0.6), (0, 3.05, -0.07), MORTAR, r=0.08, seg=4)
courses('bloc_k', -0.775, 0.775, 4.18, 1.92, 12, 'z', 0.23, 11)
courses('bloc_ks', -0.37, 0.23, 4.18, 1.92, 12, 'x', 0.775, 17)
# le manteau, sur deux corbeaux
rbox('manteau', (2.4, 0.24, 0.86), (0, 1.78, 0.08), BEAM, r=0.07, seg=5, kind='wood_v')
rbox('manteau_lev', (2.34, 0.04, 0.8), (0, 1.67, 0.1), 0x9a6244, r=0.015, seg=2, kind='wood')
for x in (-0.66, 0.66):
    rbox('corbeau', (0.16, 0.2, 0.34), (x, 1.58, 0.35), LOG, r=0.05, seg=4, kind='wood')
    ell('corbeau_v', (0.08, 0.1, 0.09), (x, 1.5, 0.48), LOG, seg=12)
# le fond de suie, le chenet
rbox('suie', (1.14, 1.3, 0.1), (0, 0.85, -0.3), 0x3d2c30, r=0.03, seg=3)
for sd in (-1, 1):
    rbox('chenet_barre', (0.04, 0.04, 0.6), (sd * 0.51, 0.17, 0.09), IRON, r=0.015, seg=2, kind='metal')
    cyl('chenet_poteau', 0.025, 0.4, (sd * 0.51, 0.34, 0.37), IRON, seg=10)
    ell('chenet_boule', (0.04, 0.04, 0.04), (sd * 0.51, 0.56, 0.37), BRASS, seg=12)
    ell('chenet_pied', (0.04, 0.03, 0.04), (sd * 0.51, 0.16, -0.19), IRON, seg=8)
save('fireplace', bake=512, normal=0.4, pattern=0.12, bake_ao=0.3)

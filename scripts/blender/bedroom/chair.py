"""La chaise de bureau à roulettes (repère de Chair.tsx : le pied de la chaise à l'origine ; on y est assis face à -z, la caméra voit le dos).
Deux modèles : chair (assise, dossier, manchettes, coussin beurre, cardigan jeté sur le dossier : peluche rose) et chairbase (piètement
en étoile prune laqué, vérin, tiges d'accoudoirs, roulettes)."""
from _lib import *
import math

PINK_C, PINK_DC, PLUM_C, BUTTER_C = 0xf3afc6, 0xe58aa8, 0x4a3a5a, 0xf6d071
FEET = [(i / 5) * math.tau + 0.3 for i in range(5)]


def seat():
    reset()
    F = 'fabric'
    rbox('assise', (0.76, 0.12, 0.70), (0, 0.66, 0), PINK_DC, r=0.06, seg=6, kind=F)
    ell('assise_bombe', (0.36, 0.07, 0.33), (0, 0.71, -0.02), PINK_C, seg=24, kind=F)
    # le dossier : une coque inclinée, bombée devant, avec sa bosse lombaire ; une bordure plus foncée
    rbox('dossier', (0.70, 0.80, 0.11), (0, 1.2, 0.36), PINK_DC, r=0.055, rot=(0.1, 0, 0), seg=6, kind=F)
    ell('dossier_bombe', (0.33, 0.38, 0.06), (0, 1.18, 0.32), PINK_C, rot=(0.1, 0, 0), seg=24, kind=F)
    ell('lombaire', (0.28, 0.10, 0.06), (0, 0.98, 0.31), PINK_C, seg=20, kind=F)
    # manchettes d'accoudoir
    for s in (-1, 1):
        rbox('manchette', (0.09, 0.05, 0.34), (s * 0.38, 0.955, 0.02), PINK_C, r=0.025, seg=4, kind=F)
        ell('manchette_b', (0.04, 0.03, 0.15), (s * 0.38, 0.968, 0.02), PINK_C, seg=14, kind=F)
    # un petit coussin beurre posé de travers sur l'assise, avec un bouton
    c = Grp((0, 0.8, -0.04), 0.2)
    rbox('coussin', (0.48, 0.08, 0.44), c.p((0, 0, 0)), BUTTER_C, r=0.04, rot=c.r(), seg=5, kind=F)
    ell('coussin_b', (0.22, 0.05, 0.2), c.p((0, 0.015, 0)), BUTTER_C, rot=c.r(), seg=18, kind=F)
    ell('coussin_bouton', (0.02, 0.014, 0.02), c.p((0, 0.065, 0)), 0xe2b34a, rot=c.r(), seg=8)
    # un cardigan lilas jeté sur le haut du dossier, une manche qui pend de chaque côté
    ell('cardigan', (0.2, 0.065, 0.10), (-0.1, 1.6, 0.37), LILAC, rot=(0, 0, 0.12), seg=20, kind='knit')
    rbox('cardigan_dos', (0.34, 0.42, 0.05), (-0.12, 1.4, 0.435), LILAC, r=0.022, rot=(0.12, 0, 0.05), seg=5, kind='knit')
    cyl('cardigan_ourlet', 0.016, 0.34, (-0.12, 1.19, 0.46), LILAC_D, rot=(0, 0, PI2), seg=10, kind='knit')
    limb('cardigan_manche', (-0.3, 1.5, 0.42), (-0.36, 1.18, 0.47), 0.05, LILAC, seg=14, kind='knit')
    ell('cardigan_poignet', (0.05, 0.03, 0.05), (-0.36, 1.12, 0.47), LILAC_D, seg=12, kind='knit')
    ell('cardigan_bouton', (0.014, 0.014, 0.012), (0.0, 1.5, 0.465), 0xfff6e2, seg=8)
    finish('chair', 256)


def base():
    reset()
    K = 'leather'
    limb('tige', (0, 0.62, 0.22), (0, 0.9, 0.38), 0.034, PLUM_C, seg=12, kind=K)
    for s in (1, -1):
        limb('accoudoir', (s * 0.36, 0.66, 0.1), (s * 0.38, 0.94, 0.08), 0.03, PLUM_C, seg=12, kind=K)
        rbox('accoudoir_sup', (0.10, 0.06, 0.40), (s * 0.38, 0.915, 0.02), PLUM_C, r=0.028, seg=4, kind=K)
    cyl('verin', 0.052, 0.28, (0, 0.28, 0), PLUM_C, r_top=0.06, seg=18, bevel=0.015, kind=K)
    cyl('verin_tige', 0.035, 0.22, (0, 0.52, 0), 0x6a5a80, seg=14, kind='metal')
    ell('moyeu', (0.09, 0.06, 0.09), (0, 0.12, 0), PLUM_C, seg=18, kind=K)
    for a in FEET:
        limb('branche', (0, 0.12, 0), (math.cos(a) * 0.34, 0.085, math.sin(a) * 0.34), 0.04, PLUM_C, seg=14, kind=K)
        x, z = math.cos(a) * 0.36, math.sin(a) * 0.36
        cyl('chape', 0.026, 0.05, (x, 0.085, z), 0x2e2438, r_top=0.02, seg=10)
        ell('roulette', (0.042, 0.042, 0.042), (x, 0.042, z), PLUM_C, seg=14)
    finish('chairbase', 128)


seat()
base()

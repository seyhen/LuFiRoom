"""Le guéridon de la partie d'échecs (une seule texture) : plateau d'acajou cerclé de laiton, fût tourné, trépied à griffes, l'échiquier
marqueté (64 cases) dans son cadre, la partie en cours en pièces tournées (pions, tours, fous, cavaliers, dames, rois), deux pièces
prises au bord, les lunettes pliées. Le verre de cognac (cristal) reste dans le TSX.
Repère : le pied du guéridon (x = 1,75, z = -0,35 dans la pièce, tourné de 0,4 dans le TSX)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

W_, B_ = 0xf3e6cf, 0x2a1a16
reset()
lathe('plateau', [(0.001, 0), (0.38, 0), (0.405, 0.012), (0.41, 0.028), (0.395, 0.04), (0.001, 0.04)], (0, 0.6, 0), MAHO, seg=40, kind='wood')
torus('cerclage', 0.402, 0.009, (0, 0.612, 0), BR, seg=40, minor=6, kind='metal')
lathe('fut', [(0.001, 0), (0.07, 0), (0.06, 0.04), (0.035, 0.1), (0.045, 0.2), (0.03, 0.32), (0.04, 0.42), (0.055, 0.5), (0.07, 0.56), (0.001, 0.56)], (0, 0.04, 0), MAHO_D, seg=18, kind='wood_v')
for i in range(3):
    a = i * math.tau / 3
    pts = [(math.cos(a) * r, y, math.sin(a) * r) for r, y in ((0.04, 0.12), (0.12, 0.09), (0.2, 0.05), (0.25, 0.035))]
    tube('jambe', pts, 0.028, MAHO_D, seg=8)
    ell('griffe', (0.04, 0.03, 0.04), (math.cos(a) * 0.26, 0.03, math.sin(a) * 0.26), BR, seg=10, kind='metal')
# l'échiquier : cadre, 64 cases marquetées
rbox('cadre', (0.46, 0.03, 0.46), (0, 0.655, 0), MAHO_D, r=0.012, seg=3, kind='wood')
S = 0.05
for c in range(8):
    for r in range(8):
        rbox('case', (S - 0.002, 0.008, S - 0.002), (-0.175 + c * S, 0.672, -0.175 + r * S), W_ if (c + r) % 2 else 0x5a3a2a, r=0.002, seg=1, kind='wood')
top = 0.676


def pawn(x, z, col):
    lathe('pion', [(0.001, 0), (0.019, 0), (0.02, 0.008), (0.012, 0.014), (0.008, 0.032), (0.014, 0.036), (0.008, 0.04), (0.001, 0.04)], (x, top, z), col, seg=14, kind='stone')
    ell('pion_tete', (0.013, 0.013, 0.013), (x, top + 0.05, z), col, seg=10, kind='stone')


def rook(x, z, col):
    lathe('tour', [(0.001, 0), (0.021, 0), (0.022, 0.01), (0.014, 0.018), (0.013, 0.05), (0.019, 0.056), (0.019, 0.07), (0.001, 0.07)], (x, top, z), col, seg=14, kind='stone')
    for k in range(4):
        a = k * math.tau / 4
        rbox('creneau', (0.01, 0.012, 0.01), (x + math.cos(a) * 0.013, top + 0.076, z + math.sin(a) * 0.013), col, r=0.003, rot=(0, -a, 0), seg=1, kind='stone')


def king(x, z, col, queen=False):
    lathe('roi', [(0.001, 0), (0.022, 0), (0.023, 0.01), (0.014, 0.02), (0.01, 0.06), (0.017, 0.066), (0.012, 0.072), (0.016, 0.086), (0.001, 0.09)], (x, top, z), col, seg=14, kind='stone')
    if queen:
        for k in range(6):
            a = k * math.tau / 6
            ell('couronne', (0.005, 0.005, 0.005), (x + math.cos(a) * 0.013, top + 0.09, z + math.sin(a) * 0.013), col, seg=6, kind='stone')
        ell('perle', (0.007, 0.007, 0.007), (x, top + 0.096, z), col, seg=6, kind='stone')
    else:
        rbox('croix_v', (0.006, 0.03, 0.006), (x, top + 0.104, z), col, r=0.002, seg=1, kind='stone')
        rbox('croix_h', (0.02, 0.006, 0.006), (x, top + 0.108, z), col, r=0.002, seg=1, kind='stone')


def knight(x, z, col, face):
    lathe('cavalier_pied', [(0.001, 0), (0.021, 0), (0.022, 0.01), (0.014, 0.018), (0.012, 0.024), (0.001, 0.024)], (x, top, z), col, seg=14, kind='stone')
    # la tête de cheval : encolure, chanfrein, oreilles, crinière
    ell('encolure', (0.014, 0.03, 0.018), (x, top + 0.045, z - 0.004 * face), col, rot=(0.3 * face, 0, 0), seg=10, kind='stone')
    ell('chanfrein', (0.011, 0.011, 0.022), (x, top + 0.068, z + 0.01 * face), col, rot=(-0.3 * face, 0, 0), seg=10, kind='stone')
    for s in (-1, 1):
        ell('oreille', (0.004, 0.009, 0.004), (x + s * 0.006, top + 0.083, z - 0.003 * face), col, seg=6, kind='stone')


def bishop(x, z, col):
    lathe('fou', [(0.001, 0), (0.02, 0), (0.021, 0.01), (0.013, 0.018), (0.009, 0.05), (0.015, 0.054), (0.009, 0.058), (0.001, 0.058)], (x, top, z), col, seg=14, kind='stone')
    ell('mitre', (0.012, 0.02, 0.012), (x, top + 0.074, z), col, seg=10, kind='stone')
    ell('bouton', (0.005, 0.005, 0.005), (x, top + 0.096, z), col, seg=6, kind='stone')


sq = lambda c, r: (-0.175 + c * S, -0.175 + r * S)
# la partie en cours (milieu de partie)
for c, r in ((0, 1), (1, 1), (2, 2), (5, 1), (6, 1), (7, 2), (3, 3)):
    pawn(*sq(c, r), W_)
for c, r in ((0, 6), (1, 5), (4, 4), (5, 6), (6, 6), (7, 5)):
    pawn(*sq(c, r), B_)
rook(*sq(0, 0), W_); rook(*sq(5, 0), W_); rook(*sq(0, 7), B_); rook(*sq(7, 7), B_)
king(*sq(6, 0), W_); king(*sq(3, 2), W_, queen=True); king(*sq(6, 7), B_); king(*sq(3, 7), B_, queen=True)
knight(*sq(2, 0), W_, 1); knight(*sq(5, 5), B_, -1)
bishop(*sq(4, 1), W_); bishop(*sq(2, 6), B_)
# deux pièces prises, couchées au bord du guéridon
cyl('prise_pion', 0.012, 0.045, (0.3, 0.646, -0.14), B_, rot=(0, 0, PI2), seg=12, kind='stone')
ell('prise_tete', (0.013, 0.013, 0.013), (0.33, 0.648, -0.14), B_, seg=8, kind='stone')
cyl('prise_cav', 0.015, 0.05, (0.27, 0.648, -0.22), W_, rot=(0, 0, PI2), seg=12, kind='stone')
# les lunettes pliées
for s in (-1, 1):
    torus('lunettes', 0.026, 0.005, (-0.3 + s * 0.035, 0.646, 0.2), GOLD, seg=16, minor=5, kind='metal')
cyl('lunettes_branches', 0.004, 0.1, (-0.3, 0.649, 0.17), GOLD, rot=(0, 0, PI2), seg=6, kind='metal')
save('chess', 256, decimate=0.55)

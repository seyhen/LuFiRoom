"""Ce qui traîne par terre dans la chambre (repère du monde, comme Slippers.tsx et BlanketBasket.tsx) : une paire de chaussons roses
duveteux sur le tapis, la pile de livres au pied du lit, le panier d'osier avec sa couverture tricotée, trois pelotes (rose, menthe,
beurre) et l'aiguille plantée. Un seul modèle (une seule texture) pour trois coins."""
from _lib import *
import math

reset()
# --- les chaussons : semelle, dessus, talon, ouverture creusée, collerette de fourrure, pompon ---
FLUFF, SOLE, UPPER = 0xfffaf4, 0xee9db6, 0xf6c3d3
for x, z, ry in ((-1.52, 0.84, 0.28), (-1.44, 1.04, 0.08)):
    g = Grp((x, 0.066, z), ry)
    P = lambda v: g.p(v)
    ell('chausson_semelle', (0.17, 0.026, 0.07), P((0, 0.0, 0)), SOLE, rot=g.r(), seg=22, kind='fabric')
    up = ell('chausson_dessus', (0.12, 0.058, 0.072), P((0.05, 0.034, 0)), UPPER, rot=g.r(), seg=22, kind='fabric')
    hl = ell('chausson_talon', (0.075, 0.048, 0.068), P((-0.1, 0.026, 0)), UPPER, rot=g.r(), seg=20, kind='fabric')
    tool = ell('outil', (0.085, 0.05, 0.05), P((-0.045, 0.074, 0)), UPPER, rot=g.r(), seg=20)
    carve(up, tool)
    carve(hl, tool)
    # la collerette de fourrure : un boudin crème qui suit le bord de l'ouverture
    ring = [P((-0.045 + 0.088 * math.cos(t), 0.088, 0.056 * math.sin(t))) for t in [i * math.tau / 20 for i in range(20)]]
    ring.append(ring[0]); ring.append(ring[1])
    tube('chausson_col', ring, 0.016, FLUFF, seg=8, cap=False, kind='fabric')
    ell('chausson_pompon', (0.042, 0.038, 0.042), P((0.085, 0.108, 0)), FLUFF, seg=14, kind='fabric')

# --- la pile de livres au pied du lit (deux couches par livre : couverture et pages) ---
for (bx, by, bz, w, h, d, r, c) in ((-2.45, 0.06, 1.05, 0.62, 0.11, 0.44, 0.3, 0x37a3b5), (-2.43, 0.17, 1.04, 0.56, 0.10, 0.40, -0.2, 0xf3afc6), (-2.46, 0.27, 1.05, 0.50, 0.10, 0.36, 0.5, 0xf6d071)):
    rbox('pile_livre', (w, h, d), (bx, by, bz), c, r=0.03, rot=(0, r, 0), seg=3, kind='leather')
    rbox('pile_pages', (w - 0.04, h - 0.025, d + 0.012), (bx, by, bz), 0xfff5e6, r=0.012, rot=(0, r, 0), seg=3)
    rbox('pile_etiquette', (0.012, 0.05, d * 0.45), (bx + math.cos(r) * w * 0.5 + 0.004 - 0.0, by, bz - math.sin(r) * w * 0.5), 0xfff5e6, r=0.004, rot=(0, r, 0), seg=2)

# --- le panier d'osier (groupe en (-1,1, 0, 2,55)) ---
BX, BZ = -1.1, 2.55
WICK, WICK_D = 0xd9a066, 0xb8824a
lathe('panier', [(0.001, 0.0), (0.22, 0.0), (0.25, 0.02), (0.3, 0.2), (0.33, 0.38), (0.34, 0.41), (0.32, 0.42), (0.3, 0.4), (0.28, 0.2), (0.001, 0.04)], (BX, 0, BZ), WICK, seg=36, kind='knit')
for y in (0.07, 0.14, 0.21, 0.28, 0.35):
    torus('panier_rang', 0.22 + (0.34 - 0.22) * (y / 0.41) + 0.012, 0.014, (BX, y + 0.015, BZ), WICK_D, seg=36, minor=6, kind='knit')
torus('panier_bord', 0.325, 0.022, (BX, 0.415, BZ), WICK_D, seg=36, minor=8, kind='knit')
for s in (-1, 1):
    torus('panier_anse', 0.07, 0.016, (BX + s * 0.34, 0.3, BZ), WICK_D, rot=(0, PI2, 0), seg=16, minor=6, kind='knit')
# la couverture tricotée : un tas qui remplit le panier et retombe sur le bord, deux tons
K1, K2 = 0xf6c3d3, 0xfffaf4
rbox('plaid', (0.52, 0.10, 0.52), (BX, 0.46, BZ), K1, r=0.04, seg=4, kind='knit')
ell('plaid_pli', (0.16, 0.07, 0.12), (BX + 0.06, 0.5, BZ - 0.06), K2, rot=(0, 0.4, 0), seg=16, kind='knit')
ell('plaid_pli', (0.14, 0.06, 0.1), (BX - 0.08, 0.5, BZ + 0.08), K1, rot=(0, -0.5, 0), seg=16, kind='knit')
ell('plaid_pan', (0.14, 0.05, 0.1), (BX + 0.12, 0.42, BZ + 0.16), K1, seg=16, kind='knit')
ell('plaid_retombe', (0.09, 0.14, 0.12), (BX - 0.15, 0.36, BZ + 0.08), K1, seg=16, kind='knit')
ell('plaid_retombe', (0.07, 0.12, 0.09), (BX - 0.12, 0.3, BZ - 0.12), K2, seg=14, kind='knit')
# trois pelotes de laine et leurs fils, l'aiguille plantée dans la rose
for i, (c, off) in enumerate(((0xf6aec6, (0.55, 0.075, 0.18)), (0x9fdcb8, (0.62, 0.065, -0.1)), (0xf6d071, (0.46, 0.06, -0.3)))):
    p = (BX + off[0], off[1], BZ + off[2])
    R = 0.1 - i * 0.008
    ell('pelote', (R, R, R), p, c, seg=18, kind='knit')
    torus('pelote_fil', R * 0.98, 0.006, p, c, rot=(0.9, 0.4 * i, 0.2), seg=24, minor=5, kind='knit')
    torus('pelote_fil', R * 0.98, 0.006, p, c, rot=(-0.5, 0.4 * i + 1.0, 0.6), seg=24, minor=5, kind='knit')
cyl('aiguille', 0.008, 0.34, (BX + 0.62, 0.17, BZ - 0.1), 0xd8ad85, rot=(0.3, 0, 0.5), seg=8, kind='wood')
ell('aiguille_bout', (0.018, 0.018, 0.018), (BX + 0.62 - 0.17 * math.sin(0.5), 0.17 + 0.17 * math.cos(0.5), BZ - 0.1), 0xd8ad85, seg=8)
finish('floor', 256)

"""Le lit de la chambre, en deux modèles (repère du monde, comme Bed.tsx : le lit est centré en x = -1,6, z = -0,7) :
- bed : cadre de bois avec son tiroir, pieds, matelas passepoilé, tête de lit nuage, couette matelassée (carrés gonflés, étoiles crème),
  pans qui retombent, revers roulé rose ;
- bedding : deux oreillers debout et deux couchés (avec un masque de sommeil), plaid tricoté et ses franges, croissant de lune en peluche,
  livre ouvert. Le chat (objets/Cat) se couche sur la couette : le dessus des carrés reste à y = 0,92."""
from _lib import *
import math
from mathutils import Euler, Vector

which = os.environ.get('WHICH', 'both')


def bed():
    reset()
    # le cadre, ses pieds, son tiroir rangé côté caméra
    rbox('cadre', (2.75, 0.30, 2.50), (-1.6, 0.27, -0.7), WOOD_L, r=0.12, seg=6, kind='wood')
    for x, z in ((-2.85, -1.82), (-2.85, 0.42), (-0.35, -1.82), (-0.35, 0.42)):
        cyl('pied', 0.045, 0.16, (x, 0.08, z), WOOD_LEG, r_top=0.07, seg=16, bevel=0.02, kind='wood')
    rbox('tiroir', (1.3, 0.2, 0.05), (-1.25, 0.27, 0.575), WOOD_LEG, r=0.03, seg=4, kind='wood')
    ell('tiroir_bouton', (0.035, 0.035, 0.03), (-1.25, 0.27, 0.615), BUTTER, seg=12)
    torus('tiroir_cadre', 0.07, 0.008, (-1.25, 0.27, 0.605), BUTTER_D, rot=(PI2, 0, 0), seg=18, minor=6)
    # le matelas, son passepoil rose devant et au pied
    rbox('matelas', (2.62, 0.32, 2.36), (-1.6, 0.58, -0.7), CREAM, r=0.14, seg=6, kind='fabric')
    cyl('passepoil', 0.022, 2.5, (-1.6, 0.44, 0.49), BLUSH_D, rot=(0, 0, PI2), seg=10, kind='fabric')
    cyl('passepoil', 0.022, 2.26, (-0.28, 0.44, -0.7), BLUSH_D, rot=(PI2, 0, 0), seg=10, kind='fabric')
    # la tête de lit nuage : un panneau rembourré et cinq bosses
    rbox('nuage', (0.26, 0.72, 2.48), (-2.86, 0.85, -0.7), CLOUD, r=0.1, seg=6, kind='fabric')
    for z, y, rz, ry in ((-1.8, 0.95, 0.34, 0.32), (-1.27, 1.08, 0.4, 0.38), (-0.7, 1.18, 0.46, 0.44), (-0.13, 1.08, 0.4, 0.38), (0.4, 0.95, 0.34, 0.32)):
        ell('nuage_bosse', (0.14, ry, rz), (-2.86, y, z), CLOUD, seg=24, kind='fabric')
    # sous les bosses, le panneau rosit (une bande de lilas pâle au bas du nuage)
    rbox('nuage_socle', (0.27, 0.12, 2.5), (-2.855, 0.55, -0.7), 0xf6e3ec, r=0.05, seg=4, kind='fabric')
    # la couette : un plateau, 4 x 5 carrés gonflés, des étoiles crème sur un carré sur deux
    rbox('couette', (1.86, 0.12, 2.48), (-1.12, 0.82, -0.7), MINT, r=0.05, seg=5, kind='fabric')
    n = 0
    for i in range(4):
        for j in range(5):
            x, z = -1.12 - 0.93 + (i + 0.5) * 0.465, -0.7 - 1.24 + (j + 0.5) * 0.496
            ell('couette_carre', (0.2, 0.055, 0.21), (x, 0.865, z), MINT, seg=20, kind='fabric')
            if (n + (n >> 2)) % 2 == 0:
                ell('couette_etoile', (0.055, 0.008, 0.055), (x, 0.915, z), 0xfff6e2, seg=14, kind='fabric')
            n += 1
    # les pans : devant (côté caméra), derrière, au pied ; plis souples devant
    rbox('pan', (1.86, 0.40, 0.09), (-1.10, 0.67, 0.55), MINT, r=0.04, seg=5, kind='fabric')
    rbox('pan', (1.86, 0.40, 0.09), (-1.10, 0.67, -1.95), MINT, r=0.04, seg=5, kind='fabric')
    rbox('pan', (0.09, 0.40, 2.48), (-0.15, 0.67, -0.7), MINT, r=0.04, seg=5, kind='fabric')
    for x in (-1.8, -1.33, -0.87, -0.4):
        ell('pan_pli', (0.13, 0.17, 0.035), (x, 0.66, 0.585), MINT, seg=16, kind='fabric')
    cyl('ourlet', 0.04, 1.86, (-1.10, 0.46, 0.57), MINT, rot=(0, 0, PI2), seg=12, kind='fabric')
    # le revers roulé en tête, rose, avec ses bouts ronds
    cyl('revers', 0.12, 2.54, (-2.05, 0.87, -0.7), BLUSH, rot=(PI2, 0, 0), seg=20, kind='fabric')
    for z in (-1.97, 0.57):
        ell('revers_bout', (0.12, 0.12, 0.05), (-2.05, 0.87, z), BLUSH, seg=18, kind='fabric')
    finish('bed', 512)


def bedding():
    reset()
    # oreillers debout contre le nuage (lilas, rose) : une boîte arrondie et un ventre qui la bombe
    for z, c in ((-1.25, LILAC), (-0.15, BLUSH)):
        rbox('oreiller', (0.24, 0.66, 0.92), (-2.6, 1.1, z), c, r=0.11, rot=(0, 0, 0.12), seg=6, kind='fabric')
        ell('oreiller_ventre', (0.15, 0.30, 0.40), (-2.6, 1.1, z), c, rot=(0, 0, 0.12), seg=22, kind='fabric')
        ell('oreiller_bouton', (0.03, 0.03, 0.03), (-2.455, 1.1, z), BLUSH_D if c == LILAC else LILAC_D, rot=(0, 0, 0.12), seg=10)
    # deux couchés devant, crème, un ourlet de coin
    for z, ry in ((-1.28, -0.05), (-0.12, 0.06)):
        rbox('couche', (0.46, 0.17, 0.94), (-2.25, 0.88, z), 0xfffaf4, r=0.08, rot=(0, ry, 0.18), seg=6, kind='fabric')
        ell('couche_ventre', (0.29, 0.153, 0.41), (-2.25, 0.88, z), 0xfffaf4, rot=(0, ry, 0.18), seg=20, kind='fabric')
    # le masque de sommeil, lilas, sur l'oreiller couché de devant ; sa sangle retombe
    ell('masque', (0.11, 0.022, 0.055), (-2.235, 0.955, -0.12), LILAC_D, rot=(0, 0.5, 0.18), seg=16, kind='fabric')
    ell('masque_oeil', (0.03, 0.008, 0.015), (-2.215, 0.972, -0.1), PLUM, rot=(0, 0.5, 0.18), seg=10)
    ell('masque_oeil', (0.03, 0.008, 0.015), (-2.255, 0.97, -0.145), PLUM, rot=(0, 0.5, 0.18), seg=10)
    # le plaid tricoté : le dessus, des plis, le pan qui retombe au pied et ses franges
    A, Bc = 0xf6bfd0, 0xeea3ba
    rbox('plaid', (0.60, 0.07, 2.54), (-0.5, 0.955, -0.7), A, r=0.03, seg=4, kind='knit')
    for k, z in enumerate((-1.0, -0.55, -0.1, 0.35, 0.8, 1.15)):
        ell('plaid_pli', (0.24, 0.04, 0.12), (-0.45, 0.975, z - 0.7), Bc if k % 2 else A, seg=16, kind='knit')
    rbox('plaid_pan', (0.064, 0.48, 2.54), (-0.07, 0.755, -0.7), A, r=0.03, seg=4, kind='knit')
    for k, z in enumerate((-1.0, -0.55, -0.1, 0.35, 0.8, 1.15)):
        ell('plaid_pan_pli', (0.035, 0.22, 0.1), (-0.045, 0.755, z - 0.7), Bc if k % 2 else A, seg=14, kind='knit')
    # les franges : des glands tricotés (un brin court et un pompon rond), pas des fils fins qui se lisaient comme les dents d'un peigne
    for i in range(11):
        z = -1.9 + i * 0.24
        cyl('plaid_frange', 0.017, 0.07, (-0.07, 0.49, z), Bc, r_top=0.022, seg=10, bevel=0.006, kind='knit')
        ell('plaid_gland', (0.034, 0.036, 0.034), (-0.07, 0.44, z), 0xfbe0e8, seg=14, kind='knit')
    # le croissant de lune en peluche : un galet creusé par un autre, décalé ; une joue rose
    pos, rot = (-2.0, 1.0, -0.55), (0, PI / 4 + 0.25, 0.35)
    R = Euler(rot, 'XYZ').to_matrix()
    W = lambda v: tuple(Vector(pos) + R @ Vector(v))
    m = ell('lune', (0.29, 0.29, 0.12), W((0, 0, 0.05)), 0xf6d071, rot=rot, seg=36, kind='fabric')
    carve(m, ell('outil', (0.21, 0.21, 0.30), W((0.17, 0.06, 0.05)), 0xf6d071, rot=rot, seg=36))
    ell('lune_joue', (0.042, 0.03, 0.012), W((-0.17, -0.07, 0.143)), 0xf3a6bd, rot=rot, seg=12)
    # un livre ouvert, couverture sarcelle, posé sur la couette
    bp, bro = (-1.5, 0.935, 0.2), 0.4
    for s in (-1, 1):
        rbox('livre_couv', (0.2, 0.02, 0.28), (bp[0] + s * 0.095 * math.cos(bro), bp[1] + 0.005, bp[2] - s * 0.095 * math.sin(bro)), 0x37a3b5, r=0.008, rot=(0, bro, -s * 0.22), seg=3, kind='leather')
        rbox('livre_pages', (0.18, 0.026, 0.25), (bp[0] + s * 0.092 * math.cos(bro), bp[1] + 0.02, bp[2] - s * 0.092 * math.sin(bro)), 0xfff5e6, r=0.008, rot=(0, bro, -s * 0.22), seg=3)
    finish('bedding', 256)


if which in ('both', 'bed'):
    bed()
if which in ('both', 'bedding'):
    bedding()

"""Le fauteuil club et son pouf du train de nuit : velours bleu canard bien rembourré, dossier capitonné de boutons de laiton,
accoudoirs roulés à volute, pieds tournés d'acajou, clous de laiton, coussin bordeaux et plaid plié.
Repère : le pied du fauteuil au centre, assise tournée vers +z, dos vers -z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
TEAL, TEAL_L, TEAL_D = 0x2f6b6b, 0x3b8080, 0x235252
BURG, BURG_L = 0x8e2f3a, 0xa43f4b
MAHO = 0x5a2418
WOOL, WOOL_D, MUST = 0xe8dcc6, 0xd8c9ae, 0xd9a441
GOLD = 0xe2b25a
PI2 = math.pi / 2

LEG = [(0.001, 0), (0.03, 0.004), (0.04, 0.022), (0.028, 0.06), (0.022, 0.1), (0.034, 0.14), (0.04, 0.17), (0.001, 0.175)]


def chair():
    reset()
    # caisson et coussin d'assise bombé
    rbox('base', (0.9, 0.32, 0.84), (0, 0.3, 0.02), TEAL_D, r=0.11, seg=6, kind='fabric')
    rbox('coussin', (0.62, 0.16, 0.66), (0, 0.5, 0.09), TEAL_L, r=0.07, seg=6, kind='fabric')
    ell('coussin_dos', (0.31, 0.06, 0.33), (0, 0.55, 0.09), TEAL_L, seg=24, kind='fabric')
    # passepoil de l'assise et clous de laiton le long du bas du caisson
    for s in (-1, 1):
        cyl('passepoil', 0.014, 0.6, (s * 0.2, 0.45, 0.42), TEAL, rot=(0, 0, PI2), seg=8, kind='fabric') if False else None
    cyl('passepoil', 0.016, 0.64, (0, 0.436, 0.425), TEAL, rot=(0, 0, PI2), seg=10, kind='fabric')
    for i in range(9):
        ell('clou', (0.014, 0.014, 0.01), (-0.36 + i * 0.09, 0.2, 0.442), GOLD, seg=10, kind='metal')
    # le dossier, légèrement renversé, ses plots capitonnés et ses boutons
    rbox('dossier', (0.88, 0.66, 0.22), (0, 0.69, -0.31), TEAL, r=0.09, rot=(-0.1, 0, 0), seg=6, kind='fabric')
    pads = [(-0.22, 0.55), (0, 0.55), (0.22, 0.55), (-0.11, 0.72), (0.11, 0.72), (-0.22, 0.89), (0, 0.89), (0.22, 0.89)]
    for x, y in pads:
        ell('plot', (0.125, 0.095, 0.055), (x, y, -0.2 - (y - 0.69) * 0.1), TEAL_L, rot=(-0.1, 0, 0), seg=16, kind='fabric')
    for x, y in [(-0.11, 0.55), (0.11, 0.55), (0, 0.72), (-0.11, 0.89), (0.11, 0.89)]:
        ell('bouton', (0.02, 0.02, 0.015), (x, y, -0.17 - (y - 0.69) * 0.1), GOLD, seg=10, kind='metal')
    ell('sommet', (0.43, 0.085, 0.125), (0, 1.03, -0.35), TEAL_L, rot=(-0.1, 0, 0), seg=24, kind='fabric')
    # accoudoirs : un bloc, un gros rouleau qui dépasse, la volute de face
    for s in (-1, 1):
        rbox('accoudoir', (0.16, 0.34, 0.78), (s * 0.4, 0.45, 0.02), TEAL, r=0.07, seg=6, kind='fabric')
        cyl('rouleau', 0.095, 0.86, (s * 0.4, 0.66, 0.02), TEAL_L, rot=(PI2, 0, 0), seg=18, kind='fabric')
        ell('bout_r', (0.095, 0.095, 0.045), (s * 0.4, 0.66, 0.45), TEAL_L, seg=16, kind='fabric')
        torus('volute', 0.062, 0.016, (s * 0.4, 0.66, 0.485), TEAL, rot=(PI2, 0, 0), seg=20, minor=6, kind='fabric')
        ell('boss', (0.026, 0.026, 0.02), (s * 0.4, 0.66, 0.495), GOLD, seg=10, kind='metal')
        ell('bout_r2', (0.095, 0.095, 0.045), (s * 0.4, 0.66, -0.41), TEAL_L, seg=16, kind='fabric')
    # pieds tournés
    for x, z in ((-0.34, -0.3), (0.34, -0.3), (-0.34, 0.32), (0.34, 0.32)):
        lathe('pied', LEG, (x, 0, z), MAHO, seg=14, kind='wood')
    # le coussin bordeaux, appuyé contre le dossier à droite, glissé sur l'assise
    rbox('carreau', (0.36, 0.34, 0.12), (0.17, 0.74, -0.14), BURG, r=0.055, rot=(-0.12, 0.14, 0.1), seg=5, kind='fabric')
    ell('carreau_bombe', (0.16, 0.15, 0.07), (0.17, 0.74, -0.125), BURG_L, rot=(-0.12, 0.14, 0.1), seg=18, kind='fabric')
    ell('carreau_bouton', (0.02, 0.02, 0.012), (0.17, 0.74, -0.05), GOLD, rot=(-0.12, 0.14, 0.1), seg=8, kind='metal')
    # le plaid de laine plié sur l'assise : deux plis, bande moutarde, franges
    rbox('plaid', (0.36, 0.055, 0.34), (-0.1, 0.62, 0.17), WOOL, r=0.026, rot=(0, 0.4, 0), seg=4, kind='knit')
    rbox('plaid2', (0.33, 0.05, 0.31), (-0.1, 0.665, 0.17), WOOL_D, r=0.024, rot=(0, 0.45, 0), seg=4, kind='knit')
    for dz in (-0.1, 0.1):
        rbox('bande', (0.335, 0.058, 0.03), (-0.1 + dz * math.sin(0.4) * 0 , 0.622, 0.17 + dz), MUST, r=0.012, rot=(0, 0.4, 0), seg=3, kind='knit')
    return export(OUT + 'clubchair.glb', bake=BK(256), normal=0.5, pattern=0.35)


def pouf():
    reset()
    rbox('corps', (0.52, 0.26, 0.52), (0, 0.19, 0), BURG, r=0.12, seg=6, kind='fabric')
    ell('dessus', (0.25, 0.07, 0.25), (0, 0.31, 0), BURG_L, seg=24, kind='fabric')
    ell('bouton', (0.025, 0.02, 0.025), (0, 0.375, 0), GOLD, seg=10, kind='metal')
    torus('galon', 0.262, 0.012, (0, 0.2, 0), GOLD, seg=36, minor=6, kind='metal')
    for i in range(8):
        a = math.tau * i / 8
        ell('creux', (0.04, 0.02, 0.04), (0.14 * math.cos(a), 0.375, 0.14 * math.sin(a)), BURG, seg=8, kind='fabric') if False else None
    for i in range(3):
        a = i * 2.094 + 0.5
        lathe('pied', [(r * 0.8, y * 0.5) for r, y in LEG], (math.cos(a) * 0.17, 0.0, math.sin(a) * 0.17), MAHO, seg=12, kind='wood')
    return export(OUT + 'pouf.glb', bake=BK(128), normal=0.5, pattern=0.35)


if __name__ == '__main__':
    print('clubchair', chair())
    print('pouf', pouf())

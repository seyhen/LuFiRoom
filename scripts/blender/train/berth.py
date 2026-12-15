"""Les deux couchettes du train de nuit : cadre d'acajou et têtière à pommeaux de laiton, matelas ticking, drap rabattu, couverture
bleu nuit à liseré crème, oreiller et traversin. La couchette du haut a son garde-corps de laiton et un petit lapin de peluche.
Repère : le centre du cadre, dessus du cadre à y = 0, la tête vers -z, la longueur 2,4 en z (comme Bunks.tsx)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/train/')
MAHO, MAHO_D = 0x7a3528, 0x5a2418
SHEET, TICK = 0xfbf8f2, 0xd9deec
NAVY, NAVY_L, CREAM = 0x2a3a6a, 0x34487e, 0xe6d7a8
PILLOW, PILLOW_L = 0xe8e4f0, 0xfbf8ff
BRASS, WOOL = 0xe2b25a, 0xe8dcc6
LEN = 2.4
PI2 = math.pi / 2


def berth(top):
    reset()
    rbox('cadre', (0.96, 0.16, LEN), (0, -0.08, 0), MAHO, r=0.04, seg=5, kind='wood')
    # le cadre a une plinthe plus sombre sur le dessus, la planche de lit
    rbox('lisse', (0.97, 0.05, LEN + 0.01), (0, -0.04, 0), MAHO_D, r=0.02, seg=3, kind='wood')
    # têtière et pied, avec leurs pommeaux de laiton
    h = 0.46 if top else 0.6
    yb = 0.1 if top else 0.0
    for s in (-1, 1):
        rbox('planche', (0.96, h, 0.06), (0, yb, s * (LEN / 2 + 0.03)), MAHO, r=0.03, seg=5, kind='wood')
        rbox('moulure', (0.9, 0.05, 0.075), (0, yb + h / 2 - 0.07, s * (LEN / 2 + 0.03)), MAHO_D, r=0.02, seg=3, kind='wood')
        for x in (-0.4, 0.4):
            ell('pommeau', (0.03, 0.035, 0.03), (x, yb + h / 2 + 0.03, s * (LEN / 2 + 0.03)), BRASS, seg=12, kind='metal')
    # le matelas ticking : un corps, un bandeau rayé sur le côté, deux boutons de capiton
    rbox('matelas', (0.88, 0.16, LEN - 0.08), (0.02, 0.08, 0), SHEET, r=0.07, seg=6, kind='fabric')
    rbox('ticking', (0.89, 0.03, LEN - 0.07), (0.02, 0.1, 0), TICK, r=0.012, seg=3, kind='fabric')
    # la couverture bleu nuit rabattue : corps, gros ourlet vers la tête, deux liserés crème, plis
    rbox('couverture', (0.9, 0.07, 1.5), (0.03, 0.19, 0.46), NAVY, r=0.032, seg=5, kind='knit')
    ell('ourlet', (0.45, 0.05, 0.1), (0.03, 0.215, -0.2), NAVY_L, seg=20, kind='knit')
    ell('pli', (0.42, 0.03, 0.2), (0.03, 0.235, 0.35), NAVY_L, rot=(0, 0.08, 0), seg=18, kind='knit')
    for z in (0.12, 0.68, 1.0):
        rbox('lisere', (0.915, 0.075, 0.035), (0.03, 0.19, z), CREAM, r=0.015, seg=3, kind='knit')
    # le drap blanc rabattu sur la couverture
    rbox('drap', (0.88, 0.05, 0.3), (0.02, 0.232, -0.38), SHEET, r=0.022, rot=(0.04, 0, 0), seg=4, kind='fabric')
    # oreiller aux coins tirés, traversin
    rbox('oreiller', (0.58, 0.1, 0.34), (0, 0.215, -0.9), PILLOW, r=0.05, rot=(0.1, 0.04, 0), seg=5, kind='fabric')
    ell('oreiller_dos', (0.27, 0.06, 0.15), (0, 0.255, -0.9), PILLOW_L, rot=(0.1, 0.04, 0), seg=20, kind='fabric')
    cyl('traversin', 0.075, 0.74, (0, 0.235, -1.12), 0xd8c9ae, rot=(0, 0, PI2), seg=16, kind='knit')
    if top:
        # garde-corps de laiton : lisse, montants, patères aux deux bouts
        cyl('lisse_laiton', 0.02, LEN - 0.3, (0.5, 0.36, 0.1), BRASS, rot=(PI2, 0, 0), seg=12, kind='metal')
        for z in (-0.9, 0.2, 1.05):
            cyl('montant', 0.016, 0.32, (0.5, 0.2, z), BRASS, seg=10, kind='metal')
        for z in (-1.05, 1.25):
            ell('patere', (0.03, 0.03, 0.03), (0.5, 0.36, z - 0.0 if False else z), BRASS, seg=10, kind='metal')
        # le lapin de peluche, assis sur le matelas, une écharpe rouge autour du cou
        rx, rz = -0.18, -0.52
        ell('lapin_corps', (0.095, 0.085, 0.09), (rx, 0.245, rz), WOOL, seg=18, kind='knit')
        ell('lapin_tete', (0.07, 0.065, 0.065), (rx, 0.365, rz + 0.03), WOOL, seg=16, kind='knit')
        for s in (-1, 1):
            ell('lapin_oreille', (0.02, 0.085, 0.016), (rx + s * 0.035, 0.49, rz + 0.025), WOOL, rot=(0, 0, s * 0.18), seg=10, kind='knit')
            ell('lapin_oreille_in', (0.011, 0.06, 0.01), (rx + s * 0.035, 0.49, rz + 0.04), 0xe8a0b4, rot=(0, 0, s * 0.18), seg=8, kind='knit')
            ell('lapin_patte', (0.028, 0.03, 0.04), (rx + s * 0.06, 0.18, rz + 0.07), WOOL, seg=10, kind='knit')
            ell('lapin_oeil', (0.01, 0.012, 0.008), (rx + s * 0.03, 0.375, rz + 0.088), 0x2a1a16, seg=8, kind='fabric')
        ell('lapin_nez', (0.012, 0.01, 0.01), (rx, 0.35, rz + 0.092), 0xe08090, seg=8, kind='fabric')
        torus('echarpe', 0.07, 0.016, (rx, 0.31, rz + 0.025), 0x8e2f3a, rot=(PI2, 0, 0), seg=18, minor=6, kind='knit')
        ell('lapin_queue', (0.035, 0.035, 0.035), (rx, 0.25, rz - 0.095), 0xfbf8f2, seg=10, kind='knit')
    return export(OUT + ('berth_top' if top else 'berth_low') + '.glb', bake=BK(256), normal=0.5, pattern=0.35)


if __name__ == '__main__':
    print('low', berth(False))
    print('top', berth(True))

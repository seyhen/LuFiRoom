"""Les deux travées de bibliothèque du café (repère du monde, contre le mur de gauche x = -3) et l'échelle. Les livres, les bibelots et le cadre
sont des volumes ; la plante du dessus, le globe et les pages qui s'envolent restent dans Bookshelf.tsx."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from corner_lib import *

LEVELS = [0.06, 0.7, 1.34, 1.98, 2.62, 3.26]
PALETTE = [0xc0283c, 0x1f7a52, 0x2a4a9a, 0xf0b020, 0xf27aa0, 0xf4e6c0, 0x1fb0c0, 0xf07830, 0x7a4ac8, 0x2f9a4a]
CX = -2.74           # milieu des planches
FRONT = -2.60        # le dos des livres (côté salle)
OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe/')


RULES = [('fond', 'wood'), ('planche', 'wood'), ('lèvre', 'wood'), ('plinthe', 'wood'), ('bande', 'wood'), ('montant', 'wood_v'), ('filet', 'wood_v'),
         ('corniche', 'wood'), ('sous_corniche', 'wood'), ('tore', 'wood'), ('barre', 'metal'), ('porte_panneau', 'wood'), ('porte', 'wood'), ('bouton_porte', 'metal'), ('chapiteau', 'metal'), ('base_col', 'metal'), ('support', 'metal'), ('bout', 'metal'), ('cadre', 'metal'),
         ('nervure', 'metal'), ('livre', 'alt'), ('pile', 'leather'), ('marche', 'wood'), ('barreau', 'wood'), ('pied', 'metal'), ('embout', 'metal')]


def book(name, y, z, w, h, d, lean, col, front, flat=False, yaw=0.0):
    cx = front - d / 2
    rb = min(0.034, w * 0.4, h * 0.18) if not flat else min(0.02, h * 0.4)
    rbox(name, (d, h, w), (cx, y, z), col, r=rb, rot=(lean, yaw, 0), seg=2)
    if flat:
        rbox(name + 'p', (d - 0.05, h - 0.02, w - 0.012), (cx - 0.004, y, z), 0xf4e6c0, r=0.006, rot=(lean, yaw, 0), seg=1)
        return
    # dos : un cartouche net, crème ou sombre selon la couverture
    ca = math.cos(lean)
    lab = 0x2a2428 if col in (0xf4e6c0, 0xf0b020, 0xf27aa0, 0x1fb0c0) else 0xf4e6c0
    sa = math.sin(lean)
    for off in (-0.3, -0.18, 0.3):
        rbox('nervure', (0.014, 0.014, w * 0.97), (cx + d / 2 + 0.004, y + off * h * ca, z + off * h * sa), 0xf0b020, r=0, rot=(lean, 0, 0))
    rbox(name + 'l', (0.01, 0.1, w * 0.72), (cx + d / 2 + 0.003, y + 0.12 * ca, z + 0.12 * sa), lab, r=0.0, rot=(lean, 0, 0))


def knick(kind, z, floor, ht):
    """Un bibelot posé dans un vide (z = son milieu, floor = dessus de la planche)."""
    x = FRONT - 0.13
    if kind == 'vase':
        c = [TEAL, 0xe8a0b4, 0xf6ead6][int(ht * 100) % 3]
        lathe('vase', [(0.0001, 0.0), (0.05, 0.0), (0.075, 0.07), (0.06, 0.14), (0.034, 0.185), (0.04, 0.215), (0.0001, 0.215)], (x, floor + 0.001, z), c, seg=20, bevel=0.0)
        lathe('vase_b', [(0.0001, 0.0), (0.078, 0.0), (0.078, 0.02), (0.0001, 0.02)], (x, floor + 0.075, z), BRASS, seg=20)
    elif kind == 'plant':
        lathe('pot', [(0.0001, 0.0), (0.045, 0.0), (0.065, 0.1), (0.072, 0.115), (0.058, 0.115), (0.0001, 0.105)], (x, floor + 0.001, z), 0xc9764f, seg=18)
        for k, (dx, dy, dz, s) in enumerate([(0, 0.17, 0, 0.075), (0.045, 0.15, 0.03, 0.055), (-0.04, 0.15, -0.025, 0.06), (0.0, 0.2, 0.04, 0.045)]):
            ell('leaf', (s, s * 0.85, s), (x + dx, floor + dy + 0.03, z + dz), [0x4f9a6a, 0x3a7a52, 0x55a272, 0x4f9a6a][k], seg=12)
    elif kind == 'jar':
        lathe('jar', [(0.0001, 0.0), (0.06, 0.0), (0.07, 0.04), (0.07, 0.13), (0.056, 0.16), (0.0001, 0.16)], (x, floor + 0.001, z), 0xf6ead6, seg=18)
        lathe('jar_l', [(0.0001, 0.0), (0.058, 0.0), (0.058, 0.02), (0.02, 0.035), (0.0001, 0.05)], (x, floor + 0.16, z), BRASS, seg=16)
        rbox('jar_t', (0.004, 0.06, 0.09), (x + 0.071, floor + 0.08, z), 0xe8a0b4, r=0.0)
    elif kind == 'candle':
        lathe('cs', [(0.0001, 0.0), (0.06, 0.0), (0.05, 0.02), (0.018, 0.04), (0.02, 0.09), (0.035, 0.11), (0.0001, 0.11)], (x, floor + 0.001, z), BRASS, seg=16)
        cyl('cd', 0.026, 0.12, (x, floor + 0.12, z), 0xf6ead6, seg=14)
        cyl('wick', 0.003, 0.02, (x, floor + 0.19, z), 0x2a2428, seg=5)
    elif kind == 'bookends':
        for s in (-1, 1):
            rbox('be', (0.12, 0.012, 0.05), (x + 0.04, floor + 0.007, z + s * 0.1), BRASS, r=0.004)
            rbox('bp', (0.012, 0.16, 0.05), (x - 0.017, floor + 0.09, z + s * 0.1), BRASS, r=0.005)


def shelf(z0, z1, seed, with_rail=False, display=None):
    reset()
    r = rng(seed)
    mid, ln = (z0 + z1) / 2, z1 - z0 + 0.1
    rbox('fond', (0.08, 3.7, ln), (-2.95, 1.85, mid), WALNUT, r=0.03, seg=3)
    for i, y in enumerate(LEVELS):
        if i == 0:
            continue
        rbox('planche', (0.5, 0.09, ln), (CX, y, mid), WALNUT, r=0.04, seg=3)
        rbox('lèvre', (0.03, 0.07, ln), (-2.485, y - 0.01, mid), OAK_L, r=0.014, seg=2)
    rbox('plinthe', (0.54, 0.14, ln), (-2.72, 0.07, mid), WALNUT, r=0.05, seg=3)
    for z in (z0 - 0.05, z1 + 0.05):
        rbox('montant', (0.54, 3.76, 0.1), (-2.72, 1.88, z), WALNUT, r=0.045, seg=3)
        cyl('filet', 0.042, 3.3, (-2.455, 1.9, z), OAK_L, seg=16)
        ell('chapiteau', (0.06, 0.05, 0.06), (-2.455, 3.58, z), BRASS, seg=12)
        ell('base_col', (0.06, 0.05, 0.06), (-2.455, 0.22, z), BRASS, seg=12)
    rbox('corniche', (0.58, 0.14, ln + 0.1), (-2.72, 3.72, mid), OAK, r=0.06, seg=3)
    cyl('tore', 0.03, ln + 0.06, (-2.43, 3.6, mid), WALNUT, rot=(math.pi / 2, 0, 0), seg=12)
    rbox('bande_plinthe', (0.06, 0.05, ln + 0.04), (-2.44, 0.115, mid), OAK_L, r=0.02, seg=2)
    rbox('sous_corniche', (0.52, 0.05, ln + 0.04), (-2.72, 3.625, mid), WALNUT, r=0.02, seg=2)
    if with_rail:
        rail_z = (z0 + z1) / 2
        rl = z1 - z0 + 0.1
        cyl('barre', 0.03, rl, (-2.4, 3.5, rail_z), BRASS, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.0)
        for z in (z0 - 0.05, z1 + 0.05):
            rbox('support', (0.1, 0.07, 0.06), (-2.43, 3.5, z), BRASS, r=0.025, seg=2)
            ell('bout', (0.045, 0.045, 0.045), (-2.4, 3.5, z + (0.07 if z > mid else -0.07)), BRASS, seg=12)
    # --- les livres
    # le bas : un buffet à deux portes à panneaux bombés et gros boutons de laiton
    half = (z1 - z0) / 2
    for k, zc in enumerate((z0 + half / 2 + 0.01, z1 - half / 2 - 0.01)):
        rbox('porte', (0.05, 0.46, half - 0.06), (-2.525, 0.4, zc), WALNUT, r=0.03, seg=3)
        rbox('porte_panneau', (0.04, 0.32, half - 0.2), (-2.55, 0.4, zc), OAK, r=0.035, seg=3)
        ell('bouton_porte', (0.04, 0.04, 0.04), (-2.585, 0.4, zc + (-1 if k else 1) * (half / 2 - 0.1)), BRASS, seg=12)
    for row in range(1, len(LEVELS) - 1):
        floor = (0.142 if row == 0 else LEVELS[row] + 0.045) + 0.002
        z = z0 + 0.04
        while z < z1 - 0.08:
            roll = r()
            if roll < 0.07 and z < z1 - 0.4:
                y = floor
                n = 2 + int(r() * 3)
                yaw = (r() - 0.5) * 0.3
                for i in range(n):
                    h = 0.06 + r() * 0.03
                    w = 0.28 + r() * 0.08
                    book('pile', y + h / 2, z + 0.2 + (r() - 0.5) * 0.03, w, h, 0.25 + r() * 0.05, 0, PALETTE[int(r() * len(PALETTE))], FRONT + 0.02, flat=True, yaw=yaw)
                    y += h + 0.002
                z += 0.42
                continue
            if roll < 0.14:
                gap = 0.1 + r() * 0.16
                if gap > 0.18 and row != 4 and r() < 0.6 and z + 0.24 < z1 - 0.2:
                    gap = 0.24
                    kind = ['vase', 'plant', 'jar', 'candle', 'bookends'][int(r() * 5)]
                    knick(kind, z + gap / 2, floor, r())
                z += gap
            w = 0.075 + r() * 0.09
            h = 0.36 + r() * 0.17
            lean = (-1 if r() < 0.5 else 1) * (0.14 + r() * 0.1) if r() < 0.05 else 0
            col = PALETTE[int(r() * len(PALETTE))]
            d = 0.26 + r() * 0.06
            if z + w > z1 - 0.01 or (lean and z + 2 * (h / 2 * math.sin(abs(lean)) + w) + 0.04 > z1 - 0.01):
                if z + w > z1 - 0.01:
                    break
                lean = 0
            if lean:
                reach = h / 2 * math.sin(abs(lean)) + w / 2 * math.cos(lean) + 0.01
                z += reach
                book('livre', floor + (h / 2 * math.cos(lean) + w / 2 * math.sin(abs(lean))), z, w, h, d, lean, col, FRONT + (r() - 0.5) * 0.03)
                z += reach + 0.02
                continue
            book('livre', floor + h / 2, z + w / 2, w, h, d, 0, col, FRONT + (r() - 0.5) * 0.03)
            z += w + 0.006
    # --- le dessus de la corniche (visible de la caméra, contrairement au dernier compartiment) : un cadre, un vase, une plante, des boîtes
    top = 3.792
    X0 = -2.76
    K = 1.35
    def ls(name, prof, pos, col, **kw):
        lathe(name, [(rr * K, yy * K) for rr, yy in prof], pos, col, **kw)
    for it, zz in display or []:
        if it == 'frame':
            rot = (0, 0, 0.12)
            rbox('cadre', (0.04, 0.4, 0.32), (-2.9, top + 0.2, zz), BRASS, r=0.025, rot=rot, seg=3)
            rbox('toile', (0.012, 0.3, 0.22), (-2.875, top + 0.2, zz), 0x7fd0e8, r=0.006, rot=rot, seg=2)
            rbox('ciel', (0.012, 0.12, 0.22), (-2.874, top + 0.29, zz), 0xf27aa0, r=0.006, rot=rot, seg=2)
        elif it == 'vase':
            ls('grand_vase', [(0.0001, 0), (0.07, 0), (0.1, 0.09), (0.085, 0.2), (0.05, 0.3), (0.065, 0.34), (0.0001, 0.34)], (X0, top, zz), 0x1fb0c0, seg=22)
            ls('vase_ruban', [(0.0001, 0), (0.101, 0), (0.101, 0.04), (0.0001, 0.04)], (X0, top + 0.11 * K, zz), 0xf4e6c0, seg=22)
        elif it == 'boxes':
            ls('boite1', [(0.0001, 0), (0.12, 0), (0.12, 0.12), (0.0001, 0.12)], (X0, top, zz), 0xf27aa0, seg=22, bevel=0.025)
            ls('couvercle1', [(0.0001, 0), (0.128, 0), (0.128, 0.035), (0.0001, 0.035)], (X0, top + 0.12 * K, zz), 0xf4e6c0, seg=22, bevel=0.02)
            ls('boite2', [(0.0001, 0), (0.09, 0), (0.09, 0.1), (0.0001, 0.1)], (X0, top + 0.155 * K, zz), 0x1fb0c0, seg=20, bevel=0.02)
            ell('bouton', (0.035, 0.035, 0.035), (X0, top + 0.27 * K, zz), BRASS, seg=10)
        elif it == 'plant':
            ls('pot2', [(0.0001, 0), (0.075, 0), (0.095, 0.14), (0.105, 0.17), (0.085, 0.17), (0.0001, 0.155)], (X0, top, zz), 0xe0703a, seg=20)
            for k, (dx, dy, dz, s_) in enumerate([(0, 0.27, 0, 0.11), (0.08, 0.22, 0.05, 0.08), (-0.07, 0.23, -0.05, 0.085), (0.0, 0.33, 0.06, 0.07), (-0.02, 0.32, -0.07, 0.065)]):
                ell('feuille', (s_ * K, s_ * K * 0.85, s_ * K), (X0 + dx * K, top + dy * K, zz + dz * K), [0x3fb060, 0x2f8a4a, 0x55c070, 0x3fb060, 0x2f8a4a][k], seg=12)
    assign_kinds(RULES)
    return gummy.export


def ladder():
    reset()
    for z in (-0.24, 0.24):
        cyl('montant', 0.042, 3.45, (0, 1.725, z), OAK, seg=14, bevel=0.0)
        ell('pied', (0.065, 0.04, 0.065), (0, 0.04, z), BRASS, seg=12)
        cyl('embout', 0.05, 0.09, (0, 3.41, z), BRASS, seg=12)
        cyl('roue', 0.055, 0.04, (0.035, 0.06, z + (0.06 if z > 0 else -0.06)), 0x2a2428, rot=(math.pi / 2, 0, 0), seg=14)
    for i in range(8):
        cyl('barreau', 0.028, 0.44, (0, 0.4 + i * 0.4, 0), OAK_L, rot=(math.pi / 2, 0, 0), seg=10)
    rbox('marche', (0.2, 0.05, 0.56), (0.04, 1.8, 0), OAK, r=0.02, seg=3)
    assign_kinds(RULES)
    return gummy.export


if __name__ == '__main__':
    shelf(1.04, 2.72, 7, True, [('plant', 1.2), ('frame', 1.55), ('vase', 1.9)])
    n = gummy.export(OUT + 'bookshelf_front.glb', bake=BK(512), pattern=0.4)
    print('bookshelf_front', n)
    shelf(-2.12, -1.04, 11, False, [('boxes', -2.0), ('frame', -1.12)])
    n = gummy.export(OUT + 'bookshelf_back.glb', bake=BK(256), pattern=0.4)
    print('bookshelf_back', n)
    ladder()
    print('ladder', gummy.export(OUT + 'ladder.glb', bake=BK(128), pattern=0.4))

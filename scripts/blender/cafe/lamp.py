"""Le guéridon et la lampe de banquier du café (repère de chaque groupe : pied à l'origine).
- sidetable : le guéridon de noyer (plateau, ceinture, balustre tourné, trois pieds galbés, deux livres) ; la tasse, la soucoupe et la vapeur restent dans LibraryLamp.tsx.
- lamp : le pied, la colonne, le bras et la chaînette de laiton.
- lampshade : l'abat-jour de verre vert, une demi-gouttière aux bouts arrondis (matériau lumineux du moteur), et son lien de laiton."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from corner_lib import *

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe/')
SL, SW = 0.21, 0.115  # demi-longueur et demi-largeur de l'abat-jour (x 1,25)
SH = 0.115            # hauteur
SY = 0.38             # hauteur du bas de l'abat-jour


def table():
    reset()
    # plateau épais, bord rond bombé, filet de laiton ; ceinture dessous
    lathe('plateau', [(0.0001, 0.585), (0.27, 0.585), (0.3, 0.6), (0.31, 0.625), (0.3, 0.65), (0.285, 0.6625), (0.0001, 0.6625)], (0, 0, 0), 0x6a3c26, seg=40)
    lathe('filet', [(0.236, 0), (0.25, 0), (0.25, 0.003), (0.236, 0.003)], (0, 0.6625, 0), 0xf0b020, seg=40)
    lathe('ceinture', [(0.0001, 0.53), (0.22, 0.53), (0.26, 0.55), (0.26, 0.58), (0.0001, 0.585)], (0, 0, 0), 0x4a2a1a, seg=32)
    # balustre tourné gros : socle, urne, col
    lathe('balustre', [(0.0001, 0.07), (0.085, 0.07), (0.075, 0.14), (0.045, 0.19), (0.085, 0.3), (0.09, 0.36), (0.055, 0.44), (0.045, 0.5), (0.06, 0.53), (0.0001, 0.53)], (0, 0, 0), 0x6a3c26, seg=20)
    lathe('bague', [(0.0001, 0), (0.07, 0), (0.07, 0.02), (0.0001, 0.02)], (0, 0.47, 0), 0xf0b020, seg=20)
    # trois pieds galbés, épais
    for k in range(3):
        a = math.tau * k / 3 + 0.5
        pts = [(0.04, 0.17, 0), (0.11, 0.15, 0), (0.18, 0.1, 0), (0.23, 0.06, 0), (0.26, 0.04, 0)]
        tube('pied', pts, 0.045, 0x6a3c26, rot=(0, -a, 0), seg=8)
        ell('patin', (0.065, 0.04, 0.06), (0.265 * math.cos(a), 0.04, 0.265 * math.sin(a)), 0xf0b020, rot=(0, -a, 0), seg=10)
    def book(name, size, pos, yaw, col, band):
        w, h, d = size
        rbox(name, (w, h, d), pos, col, r=0.02, rot=(0, yaw, 0), seg=2)
        rbox(name + 'p', (w - 0.03, h - 0.02, d - 0.008), (pos[0] + 0.004 * math.cos(yaw), pos[1], pos[2] - 0.004 * math.sin(yaw)), 0xf4e6c0, r=0.005, rot=(0, yaw, 0), seg=1)
    book('livre_vert', (0.28, 0.06, 0.2), (-0.12, 0.6925, 0.1), 0.3, 0x1f8a5c, 0)
    book('livre_bordeaux', (0.23, 0.05, 0.16), (-0.12, 0.7475, 0.1), 0.1, 0xc0283c, 0)
    assign_kinds([('plateau', 'wood'), ('ceinture', 'wood'), ('balustre', 'wood_v'), ('pied', 'wood_v'), ('livre_vert', 'fabric'), ('livre_bordeaux', 'leather'), ('filet', 'metal'), ('bague', 'metal'), ('patin', 'metal')])
    return gummy.export(OUT + 'sidetable.glb', bake=BK(128), pattern=0.4)


def lamp():
    reset()
    # pied massif à deux marches
    rbox('pied', (0.34, 0.045, 0.2), (0, 0.0225, 0), 0xf0b020, r=0.02, seg=3)
    rbox('pied2', (0.27, 0.035, 0.15), (0, 0.062, 0), 0xf0b020, r=0.016, seg=3)
    # colonne tournée épaisse
    lathe('colonne', [(0.0001, 0.07), (0.05, 0.07), (0.035, 0.1), (0.028, 0.14), (0.04, 0.2), (0.028, 0.26), (0.026, 0.33), (0.034, 0.37), (0.0001, 0.37)], (0, 0, -0.03), 0xf0b020, seg=16)
    ell('pomme', (0.042, 0.042, 0.042), (0, 0.385, -0.03), 0xf0b020, seg=12)
    tube('bras', [(0, 0.385, -0.03), (0, 0.39, -0.01), (0, 0.38, 0.006), (0, 0.37, 0.02)], 0.02, 0xf0b020, seg=8)
    cyl('douille', 0.03, 0.03, (0, 0.35, 0.02), 0xf0b020, seg=12)
    tube('chaine', [(0.09, 0.375, 0.07), (0.093, 0.33, 0.072), (0.09, 0.28, 0.07)], 0.013, 0xf0b020, seg=6)
    ell('perle', (0.034, 0.04, 0.034), (0.09, 0.265, 0.07), 0xf0b020, seg=10)
    return gummy.export(OUT + 'lamp.glb')


def s_of(u):
    return (1 - abs(u) ** 4) ** 0.25


def shade():
    reset()
    N, M = 22, 12
    verts, faces, ring = [], [], []
    verts.append((-SL, 0, 0))
    ring.append([0])
    for i in range(1, N):
        u = -math.cos(math.pi * i / N)
        s = s_of(u)
        r_ = []
        for j in range(M + 1):
            v = math.pi * j / M
            verts.append((SL * u, SH * s * math.sin(v), SW * s * math.cos(v)))
            r_.append(len(verts) - 1)
        ring.append(r_)
    verts.append((SL, 0, 0))
    ring.append([len(verts) - 1])
    for i in range(len(ring) - 1):
        a, b = ring[i], ring[i + 1]
        if len(a) == 1:
            for j in range(M):
                faces.append((a[0], b[j + 1], b[j]) if False else (a[0], b[j], b[j + 1]))
        elif len(b) == 1:
            for j in range(M):
                faces.append((a[j], b[0], a[j + 1]) if False else (a[j + 1], b[0], a[j]))
        else:
            for j in range(M):
                faces.append((a[j], a[j + 1], b[j + 1], b[j]))
    raw('verre', verts, faces, 0x2f8a5c, pos=(0, SY, 0.02))
    return gummy.export(OUT + 'lampshade.glb'), verts


def shade_brass():
    reset()
    # le lien de laiton qui borde le bas de l'abat-jour, et deux petits culots aux bouts
    for sgn in (-1, 1):
        pts = []
        for i in range(0, 25):
            u = -math.cos(math.pi * i / 24)
            pts.append((SL * u, 0.0, sgn * SW * s_of(u)))
        tube('lien', pts, 0.012, 0xf0b020, pos=(0, SY, 0.02), seg=6, cap=False)
    for sx in (-1, 1):
        ell('culot', (0.022, 0.022, 0.022), (sx * (SL + 0.006), SY + 0.002, 0.02), 0xf0b020, seg=8)
    ell('bouton', (0.026, 0.026, 0.026), (0, SY + SH + 0.006, 0.02), 0xf0b020, seg=10)
    return gummy.export(OUT + 'lampshade_brass.glb')


if __name__ == '__main__':
    print('sidetable', table())
    print('lamp', lamp())
    n, _ = shade()
    print('lampshade', n)
    print('lampshade_brass', shade_brass())

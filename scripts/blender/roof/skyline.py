"""Les petites tours derrière les parapets (coordonnées de la pièce, mêmes masses que Skyline.tsx, qui pose dessus les plans de fenêtres) :
`skyline` (les deux rangées proches : piliers, corniches à denticules, gradins et couronnes Art déco, toits à parapet avec leurs citernes, cabanons,
climatiseurs) et `skyline_far` (les silhouettes du fond, d'une seule teinte)."""
from _toy import *

TONE = (0xa8705e, 0xcab89c, 0x7d88a6, 0x9c8f96)
TRIM = 0xe6dccb
NEAR = [(-2.55, -3.85, 1.3, 0.6, 3.1, 0, 'flat'), (-1.4, -3.9, 0.9, 0.6, 3.9, 1, 'deco'), (-0.4, -3.8, 1.05, 0.55, 2.5, 2, 'tank'),
        (0.6, -3.95, 0.85, 0.6, 4.2, 3, 'spire'), (1.6, -3.8, 1.05, 0.55, 2.2, 0, 'garden'), (2.45, -3.85, 1.1, 0.6, 3.3, 1, 'step')]
FAR = [(-2.1, -4.75, 1.3, 0.5, 4.6, 'flat'), (-0.95, -4.8, 0.9, 0.5, 5.1, 'needle'), (1.25, -4.75, 1.1, 0.5, 4.8, 'step'), (1.95, -4.7, 0.9, 0.5, 3.9, 'flat')]
LEFT = [(-3.85, -0.25, 0.6, 1.15, 2.5, 2, 'flat'), (-3.85, 1.05, 0.6, 1.1, 1.85, 3, 'tank'), (-3.85, 2.3, 0.6, 1.2, 2.9, 1, 'step')]
E0 = []


def ribs(x, z, w, d, h, seed, col, step=2):
    """Les piliers entre les fenêtres : la grille de la texture (4 fenêtres par 0,55), décalée comme `windowsGeo`."""
    out = []
    for face, L, sd in (('f', w, seed), ('s', d, seed + 3)):
        n = L / 0.55
        for k in range(int(sd * 0.37 * 4) - 1, int((n + sd * 0.37) * 4) + 2, 1):
            if k % step:
                continue
            u = (k / 4 - sd * 0.37) / n
            if not 0.02 < u < 0.98:
                continue
            q = (u - 0.5) * (L - 0.12)
            p = ((0.034, h - 0.12, 0.05), (x + q, h / 2 - 0.05, z + d / 2 + 0.004), col) if face == 'f' else ((0.05, h - 0.12, 0.034), (x + w / 2 + 0.004, h / 2 - 0.05, z - q), col)
            out.append(p)
    return out


def cornice(x, z, w, d, y, col, den=True):
    out = [((w + 0.1, 0.05, d + 0.1), (x, y, z), col), ((w + 0.05, 0.05, d + 0.05), (x, y - 0.05, z), mix(col, 0x6a5a58, 0.2))]
    if den:
        n = max(3, round(w / 0.11))
        out += [((0.04, 0.05, 0.03), (x - w / 2 + w * (i + 0.5) / n, y - 0.095, z + d / 2 + 0.015), col) for i in range(n)]
        n = max(3, round(d / 0.11))
        out += [((0.03, 0.05, 0.04), (x + w / 2 + 0.015, y - 0.095, z - d / 2 + d * (i + 0.5) / n), col) for i in range(n)]
    return out


def windows(x, z, w, d, y0, y1, n, col=0x3a4054):
    """Les fenêtres d'un gradin : de petites niches sombres en façade +z et +x."""
    h = y1 - y0
    out = [((w / n * 0.5, h * 0.55, 0.012), (x - w / 2 + w * (i + 0.5) / n, (y0 + y1) / 2, z + d / 2 + 0.003), col) for i in range(n)]
    m = max(1, round(d / w * n))
    return out + [((0.012, h * 0.55, d / m * 0.5), (x + w / 2 + 0.003, (y0 + y1) / 2, z - d / 2 + d * (i + 0.5) / m), col) for i in range(m)]


def roofed(x, z, w, d, h, col, its, sm):
    """Un toit plat à parapet : l'acrotère, le bitume en creux."""
    t = 0.055
    its += [((w, 0.12, t), (x, h + 0.06, z + d / 2 - t / 2), col), ((w, 0.12, t), (x, h + 0.06, z - d / 2 + t / 2), col), ((t, 0.12, d), (x + w / 2 - t / 2, h + 0.06, z), col), ((t, 0.12, d), (x - w / 2 + t / 2, h + 0.06, z), col)]
    e = 0.02
    its += [((w + e, 0.03, t + e), (x, h + 0.128, z + d / 2 - t / 2), TRIM), ((w + e, 0.03, t + e), (x, h + 0.128, z - d / 2 + t / 2), TRIM), ((t + e, 0.03, d + e), (x + w / 2 - t / 2, h + 0.13, z), TRIM), ((t + e, 0.03, d + e), (x - w / 2 + t / 2, h + 0.13, z), TRIM)]
    sm.append(((w - 0.05, 0.02, d - 0.05), (x, h + 0.02, z), 0x6a626a))


def tower(i, x, z, w, d, h, m, kind, seed):
    col = TONE[m]
    big, its, sm = [((w, h, d), (x, h / 2, z), col)], [], []
    rc = mix(col, TRIM, 0.35)
    sm += ribs(x, z, w, d, h, seed, rc)
    its += cornice(x, z, w, d, h - 0.01, TRIM) + cornice(x, z, w, d, min(1.1, h * 0.35), TRIM, False)
    if kind in ('flat', 'tank', 'garden'):
        roofed(x, z, w, d, h, col, its, sm)
        # la cabine d'escalier et son toit, un climatiseur, deux évents
        bx = x - w * 0.24 if kind != 'flat' else x + w * 0.2
        its += [((0.24, 0.26, 0.2), (bx, h + 0.15, z - d * 0.08), mix(col, 0xffffff, 0.12)), ((0.28, 0.03, 0.24), (bx, h + 0.285, z - d * 0.08), TRIM)]
        sm.append(((0.08, 0.16, 0.01), (bx, h + 0.11, z - d * 0.08 + 0.102), RUST))
        if kind == 'flat':
            its += [((0.2, 0.13, 0.17), (x - w * 0.18, h + 0.1, z + d * 0.08), 0xb8bec8), ((0.2, 0.13, 0.17), (x - w * 0.18, h + 0.1, z - d * 0.26), 0xb8bec8)]
            for q in (0.08, -0.26):
                cyl('grille', 0.06, 0.02, (x - w * 0.18, h + 0.175, z + d * q), STEEL_L, seg=10)
        if kind == 'garden':
            for q in (0.0, 0.17, 0.34):
                its.append(((0.13, 0.07, 0.34), (x + q, h + 0.055, z), TEAK))
                for r in range(4):
                    ell('plant', (0.05, 0.05, 0.045), (x + q, h + 0.11, z - 0.12 + r * 0.08), (0x6aa060, 0x84b670, 0x588c50)[(r + int(q * 10)) % 3], seg=6)
        for q in (0.36, 0.42):
            cyl('event', 0.018, 0.16, (x + w * q, h + 0.09, z + d * 0.28), 0x8a8e9a, seg=6)
        if kind == 'tank':
            s = mark()
            tank(12, False)
            move(s, (x + w * 0.18, h + 0.02, z), 0.3, 0.3)
    if kind == 'deco':
        its += [((w * 0.74, 0.34, d * 0.78), (x, h + 0.17, z), col), ((w * 0.5, 0.32, d * 0.56), (x, h + 0.48, z), col), ((w * 0.3, 0.2, d * 0.36), (x, h + 0.72, z), col)]
        its += cornice(x, z, w * 0.74, d * 0.78, h + 0.34, TRIM, False) + cornice(x, z, w * 0.5, d * 0.56, h + 0.64, TRIM, False)
        sm += windows(x, z, w * 0.74, d * 0.78, h + 0.03, h + 0.28, 5) + windows(x, z, w * 0.5, d * 0.56, h + 0.36, h + 0.58, 3)
        for sx in (-1, 1):  # les pinacles d'angle
            for sz in (-1, 1):
                its.append(((0.07, 0.2, 0.07), (x + sx * w * 0.42, h + 0.1, z + sz * d * 0.42), TRIM))
        lathe('dome', [(0.001, 0), (0.16, 0), (0.15, 0.07), (0.11, 0.16), (0.055, 0.26), (0.03, 0.36), (0.012, 0.52), (0.001, 0.53)], (x, h + 0.82, z), 0x7fb0a0, seg=12)
    if kind == 'step':
        its += [((w * 0.78, 0.3, d * 0.8), (x, h + 0.15, z), col), ((w * 0.5, 0.22, d * 0.6), (x - w * 0.08, h + 0.4, z), col)]
        its += cornice(x, z, w * 0.78, d * 0.8, h + 0.3, TRIM, False) + cornice(x - w * 0.08, z, w * 0.5, d * 0.6, h + 0.51, TRIM, False)
        sm += windows(x, z, w * 0.78, d * 0.8, h + 0.02, h + 0.26, 6) + windows(x - w * 0.08, z, w * 0.5, d * 0.6, h + 0.32, h + 0.48, 4)
    if kind == 'spire':
        y = h
        for k, (q, hh) in enumerate(((0.8, 0.34), (0.6, 0.32), (0.42, 0.28), (0.27, 0.24))):
            its += [((w * q, hh, d * q), (x, y + hh / 2, z), col)]
            its += cornice(x, z, w * q, d * q, y + hh, TRIM, False)
            if k < 3:
                sm += windows(x, z, w * q, d * q, y + 0.02, y + hh - 0.05, 5 - k)
            y += hh
        lathe('fleche', [(0.001, 0), (0.07, 0), (0.075, 0.03), (0.045, 0.06), (0.04, 0.16), (0.02, 0.2), (0.012, 0.44), (0.001, 0.45)], (x, y, z), 0xcfd4dc, seg=10)
    boxes('masse', big, r=0.03, seg=2)
    boxes('moulures', its, r=0.01)
    boxes('details', sm, r=0.004)


reset()
for i, (x, z, w, d, h, m, kind) in enumerate(NEAR):
    tower(i, x, z, w, d, h, m, kind, i)
for i, (x, z, w, d, h, m, kind) in enumerate(LEFT):
    tower(i, x, z, w, d, h, m, kind, i + 20)
toy('skyline', ao=0.4, ao_dist=0.14, edge=0.25, vary=0.03)

reset()
for i, (x, z, w, d, h, kind) in enumerate(FAR):
    its = [((w, h, d), (x, h / 2, z), 0xffffff)]
    det = ribs(x, z, w, d, h, i + 10, 0xffffff) + cornice(x, z, w, d, h - 0.01, 0xffffff, False)
    if kind == 'step':
        det += [((w * 0.75, 0.3, d * 0.8), (x, h + 0.15, z), 0xffffff), ((w * 0.45, 0.3, d * 0.6), (x, h + 0.42, z), 0xffffff)]
    elif kind == 'needle':
        det += [((w * 0.7, 0.34, d * 0.75), (x, h + 0.17, z), 0xffffff), ((w * 0.45, 0.3, d * 0.5), (x, h + 0.46, z), 0xffffff), ((w * 0.22, 0.2, d * 0.28), (x, h + 0.7, z), 0xffffff)]
        lathe('aiguille', [(0.001, 0), (0.05, 0), (0.03, 0.2), (0.012, 0.75), (0.001, 0.76)], (x, h + 0.78, z), 0xffffff, seg=8)
    else:
        det += [((w * 0.4, 0.16, d * 0.5), (x + w * 0.1, h + 0.08, z), 0xffffff), ((0.1, 0.26, 0.1), (x - w * 0.25, h + 0.13, z), 0xffffff)]
    boxes('masse', its, r=0.03, seg=2)
    boxes('details', det, r=0.008)
toy('skyline_far', ao=0.3, ao_dist=0.14, edge=0.1, vary=0.02)

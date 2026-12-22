"""Un massif de corail du fond de la mer (dehors du sous-marin), pour reefa.py et reefb.py : coraux branchus à bouts ronds, corail
cerveau à sillons, éponges en tubes ouvertes, étoiles de mer, galets ; tout ancré 15 cm sous l'origine (le sol ondule)."""
from _lib import *


def branch_coral(name, base, color, tip, seed, size=1.0, n=6):
    r = rng(seed)
    cyl(name + '_pied', 0.06 * size, 0.2 * size, (base[0], base[1] - 0.06 * size, base[2]), color, r_top=0.045 * size, seg=10)
    for i in range(n):
        a = i / n * PI * 2 + r() * 0.8
        h = (0.35 + r() * 0.3) * size
        d = (0.18 + r() * 0.12) * size
        mid = (base[0] + math.cos(a) * d * 0.35, base[1] + h * 0.5, base[2] + math.sin(a) * d * 0.35)
        end = (base[0] + math.cos(a) * d, base[1] + h, base[2] + math.sin(a) * d)
        tube(name + '_branche', [base, (base[0] + math.cos(a) * d * 0.15, base[1] + h * 0.25, base[2] + math.sin(a) * d * 0.15), mid, end], 0.034 * size, color, seg=8)
        ell(name + '_bout', (0.042 * size, 0.042 * size, 0.042 * size), end, tip, seg=12)
        # une petite branche qui part du milieu
        if i % 2 == 0:
            b = a + 0.9
            e2 = (mid[0] + math.cos(b) * 0.12 * size, mid[1] + 0.16 * size, mid[2] + math.sin(b) * 0.12 * size)
            tube(name + '_rameau', [mid, ((mid[0] + e2[0]) / 2, mid[1] + 0.1 * size, (mid[2] + e2[2]) / 2), e2], 0.026 * size, color, seg=8)
            ell(name + '_bout', (0.034 * size, 0.034 * size, 0.034 * size), e2, tip, seg=10)


def brain(pos, s, color, ridge):
    """Un corail cerveau : un dôme bas et, posées dessus, des crêtes qui serpentent (les sillons sont le dôme entre elles)."""
    rx, ry, rz = 0.34 * s, 0.22 * s, 0.31 * s
    cy = pos[1] + 0.02 * s
    ell('cerveau', (rx, ry, rz), (pos[0], cy, pos[2]), color, seg=28)
    for j in range(-3, 4):
        z0 = j * 0.075 * s
        pts = []
        for k in range(15):
            x = (-0.85 + k / 14 * 1.7) * rx * math.sqrt(max(0.05, 1 - (z0 / rz) ** 2))
            z = z0 + math.sin(k * 1.3 + j * 0.9) * 0.025 * s
            q = 1 - (x / rx) ** 2 - (z / rz) ** 2
            if q <= 0.02:
                continue
            pts.append((pos[0] + x, cy + ry * math.sqrt(q) + 0.004 * s, pos[2] + z))
        if len(pts) > 2:
            tube('cerveau_crete', pts, 0.019 * s, ridge, seg=6)


def sponges(pos, color, inner, seed, n=4):
    r = rng(seed)
    for i in range(n):
        x, z = pos[0] + (i - n / 2) * 0.13 + r() * 0.04, pos[2] + (i % 2) * 0.11
        h = 0.32 + r() * 0.36
        lathe('eponge', [(0.0, -0.15), (0.06, -0.15), (0.07, h * 0.5), (0.065, h), (0.05, h + 0.01), (0.045, h - 0.04), (0.0, h - 0.06)], (x, pos[1], z), color, seg=14)
        ell('eponge_creux', (0.045, 0.01, 0.045), (x, pos[1] + h - 0.035, z), inner, seg=12)


def star(pos, ry, color):
    g = Grp(pos, ry=ry)
    ell('etoile', (0.05, 0.022, 0.05), g.p((0, 0.012, 0)), color, seg=12)
    for i in range(5):
        a = i / 5 * PI * 2
        ell('etoile_bras', (0.12, 0.022, 0.035), g.p((math.cos(a) * 0.08, 0.01, math.sin(a) * 0.08)), color, rot=g.r((0, -a, 0)), seg=12)
        for k in (1, 2, 3):
            ell('etoile_point', (0.01, 0.008, 0.01), g.p((math.cos(a) * 0.045 * k, 0.03 - k * 0.003, math.sin(a) * 0.045 * k)), 0xffd08a, seg=6)


def pebbles(pos, seed, n=5):
    r = rng(seed)
    for i in range(n):
        a = r() * PI * 2
        d = 0.3 + r() * 0.6
        s = 0.05 + r() * 0.07
        ell('galet', (s * 1.3, s * 0.6, s), (pos[0] + math.cos(a) * d, pos[1] - s * 0.2, pos[2] + math.sin(a) * d), 0x7a8a8c if i % 2 else 0xb8b0a0, rot=(0, a, 0), seg=10, kind='stone')

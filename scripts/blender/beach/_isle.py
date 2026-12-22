"""Les îles du large (rayon 2, sommet vers 1,5, la mer à y = 0) : une plage bosselée d'une peau, des falaises à strates, une jungle en boules de
feuillage, de petits palmiers épais, des paillotes. On les voit de loin, dans la brume : la silhouette compte, pas le détail."""
from _kit import *
from _kit import _noise

SAND, SAND_L, SAND_W, ROCK, ROCK_L, ROCK_P = 0xf3dcb6, 0xfbeccd, 0xcdb592, 0xb5a191, 0xd3c0ac, 0xd6a894
GREENS = [0x4f9f6e, 0x63b37c, 0x7cc48a, 0x9ad392, 0x43906a]


def sand(blobs, h=0.13, seed=1, lagoon=None):
    """La plage : des galets de sable fondus, aplatis ; mouillée au ras de l'eau."""
    st = mark()
    for p, r in blobs:
        ell('sable', r, p, SAND, seg=24)
    o = fuse(st, h, 4)
    jitter(o, 0.03, 1.6, seed)
    a, b, c = rgb(SAND), rgb(SAND_L), rgb(SAND_W)
    paint_by(o, lambda p, n, k: lerp3(c, lerp3(a, b, 0.5 + _noise.noise(Vector((p[0] * 2, p[2] * 2, seed)))), (p[1] - 0.03) / 0.07))
    return o


def cliff(parts, seed, h=0.105, cap=None):
    """Une falaise : des volumes fondus, strates ocre et roses, le dessus herbeux."""
    st = mark()
    for p, r in parts:
        ell('roche', r, p, ROCK, seg=18)
    o = fuse(st, h, 3)
    jitter(o, 0.07, 1.9, seed)

    def f(p, n, k):
        w = _noise.noise(Vector((p[0] * 1.5, p[1], p[2] * 1.5)))
        s = 0.5 + 0.5 * math.sin((p[1] + 0.12 * w) * 15)
        c = lerp3(rgb(ROCK), rgb(ROCK_L), s)
        c = lerp3(c, rgb(ROCK_P), 0.5 * (0.5 + 0.5 * math.sin(p[1] * 6 + 1)))
        if cap and n[1] > 0.45 + 0.2 * w:
            c = lerp3(c, rgb(cap), min(1, (n[1] - 0.4) * 4))
        return c
    paint_by(o, f)
    return o


def puffs(hills, seed, n, size=0.3, pal=GREENS):
    """La jungle : des boules de feuillage serrées sur des collines (centre, rayons), plus claires en haut."""
    R = rnd(seed)
    for (c, r) in hills:
        o = ell('coeur', (r[0] * 0.9, r[1] * 0.9, r[2] * 0.9), c, pal[0], seg=16)
        for k in range(n):
            u = (k + 0.5) / n
            y = 1 - u * 0.95
            q = math.sqrt(1 - y * y)
            a = k * 2.39996 + seed
            s = size * (0.75 + 0.5 * R.random()) * (0.75 + 0.45 * u)
            p = (c[0] + math.cos(a) * q * r[0], c[1] + y * r[1], c[2] + math.sin(a) * q * r[2])
            if p[1] < 0.06:
                continue
            col = mix(pal[int(R.random() * len(pal))], pal[3], 0.45 * y)
            ell('boule', (s, s * 0.82, s), p, col, seg=8)


def ipalm(x, y, z, h, yaw, seed=0, s=1.0):
    """Un petit palmier : tronc courbe, sept palmes en gouttes épaisses, deux cocos."""
    R = rnd(seed + 7)
    dx, dz = math.cos(yaw) * h * 0.28, math.sin(yaw) * h * 0.28
    tube('ptronc', [(x, y - 0.05, z), (x + dx * 0.3, y + h * 0.5, z + dz * 0.3), (x + dx, y + h, z + dz)], 0.045 * s, 0xa9835b, seg=6, r_end=0.03 * s, steps=3)
    T = (x + dx, y + h, z + dz)
    for k in range(7):
        a = math.tau * k / 7 + R.random() * 0.5 + yaw
        L = (0.36 + 0.08 * R.random()) * s
        up = 0.16 if k % 2 else 0.06
        tube('ppalme', [T, (T[0] + math.cos(a) * L * 0.5, T[1] + up * s, T[2] + math.sin(a) * L * 0.5), (T[0] + math.cos(a) * L, T[1] - 0.1 * s, T[2] + math.sin(a) * L), (T[0] + math.cos(a) * L * 1.12, T[1] - 0.24 * s, T[2] + math.sin(a) * L * 1.12)], 0.05 * s, [0x4fa673, 0x74c086][k % 2], seg=5, r_end=0.012 * s, steps=2)
    for k in range(2):
        ell('pcoco', (0.045 * s,) * 3, (T[0] + math.cos(k * 2 + 0.8) * 0.06 * s, T[1] - 0.07 * s, T[2] + math.sin(k * 2 + 0.8) * 0.06 * s), 0x8a6343, seg=8)


def hut(x, y, z, ry, s=1.0, stilts=0.0, wall=0xe6c792):
    """Une paillote : murs de roseau, toit de palme à deux étages, une porte, une fenêtre."""
    st = mark()
    if stilts:
        rbox('plancher', (0.62, 0.05, 0.56), (0, -0.02, 0.03), 0xb99870, r=0.018, seg=2)
        for sx in (-1, 1):
            for sz in (-1, 1):
                bar('pilotis', (sx * 0.24, -stilts, sz * 0.2), (sx * 0.24, 0, sz * 0.2), 0.03, 0x9a7c5c, seg=6)
    rbox('murs', (0.44, 0.34, 0.38), (0, 0.17, 0), wall, r=0.05, seg=2)
    rbox('porte', (0.12, 0.22, 0.03), (-0.08, 0.12, 0.19), 0x7a5a40, r=0.012, seg=2)
    rbox('fenetre', (0.03, 0.11, 0.13), (0.222, 0.2, 0.02), 0xffe2a0, r=0.01, seg=2)
    for k, (r, yy, hh) in enumerate(((0.4, 0.3, 0.2), (0.27, 0.43, 0.2))):
        lathe('toit', [(0.001, yy - 0.01), (r, yy - 0.02), (r * 1.03, yy + 0.01), (r * 0.55, yy + hh * 0.6), (0.05, yy + hh), (0.001, yy + hh + 0.01)], (0, 0, 0), [0xd9b06c, 0xe8c684][k], seg=10)
    ell('faite', (0.05, 0.05, 0.05), (0, 0.65, 0), 0xb98a52, seg=8)
    xf(st, (x, y, z), (0, ry, 0), s)

"""Un rocher gommeux : des boules fondues en une peau, bosselées, strates chaudes, le pied mouillé et verdi, le dessus blanchi ou moussu."""
from _kit import *
from _kit import _noise

CORAL = 0xf08a76
_skins = []


def rock(parts, seed, tide=0.3, moss=0.0, h=0.075):
    st = mark()
    for p, r in parts:
        ell('boule', r, p, 0xc9b7a8, seg=20)
    o = fuse(st, h, 4)
    jitter(o, 0.055, 1.9, seed)
    jitter(o, 0.014, 6.5, seed + 3)
    lo, mid, hi = rgb(0xa28f84), rgb(0xc7b4a4), rgb(0xe9d9c4)
    wet, alg, mo, mo2 = rgb(0x7b6f6c), rgb(0x86a878), rgb(0x6fae6a), rgb(0xa8cf7c)
    top = max(v.co.z for v in o.data.vertices)

    def f(p, n, c):
        x, y, z = p
        w = _noise.noise(Vector((x * 2.2 + seed, y * 2.2, z * 2.2)))
        band = 0.5 + 0.5 * math.sin((y + 0.09 * w + 0.05 * x) * 17)
        k = lerp3(lerp3(lo, mid, y / top * 1.5 + 0.25), hi, max(0, n[1]) ** 1.5 * 0.7)
        k = lerp3(k, rgb(0xd9a994), 0.38 * band * (1 - max(0, n[1])))
        if moss and n[1] > 0.32 + 0.35 * w + (1 - moss) * 0.45 and y > tide:
            k = lerp3(k, lerp3(mo, mo2, 0.5 + w), min(1, (n[1] - 0.25) * 3))
        t = (y - tide - 0.07 * w) / 0.1
        if t < 1:
            k = lerp3(lerp3(wet, alg, 0.55 + 0.6 * w), k, max(0, t))
        return k
    paint_by(o, f)
    _skins.append(o)
    return o


def barnacles(seed, n=16):
    """Des bernacles et des moules sur la frange mouillée des rochers déjà faits."""
    R = rnd(seed)
    for o in list(_skins):
        vs = [v for v in o.data.vertices if 0.05 < v.co.z < 0.32 and abs(v.normal.z) < 0.6 and (v.normal.x - v.normal.y) > 0.2]
        for v in R.sample(vs, min(n, len(vs))):
            p = v.co + v.normal * 0.004
            s = 0.02 + 0.018 * R.random()
            ell('bernacle', (s, s, s), (p.x, p.z, -p.y), [0xfff4e4, 0xf3dccb, 0x4b5a78][int(R.random() * 2.6)], seg=7)


def crab(pos, s, ry):
    """Un petit crabe corail : carapace bombée, deux pinces, huit pattes, deux yeux sur tige."""
    st = mark()
    ell('carapace', (0.17, 0.09, 0.125), (0, 0.1, 0), 0xf07a66, seg=18)
    ell('ventre', (0.14, 0.05, 0.1), (0, 0.065, 0.01), 0xfcd9c2, seg=14)
    for sd in (-1, 1):
        for k in range(4):
            a = -0.55 + 0.36 * k
            x0, z0 = sd * 0.13, -0.075 + 0.05 * k
            tube('patte', [(x0, 0.08, z0), (sd * (0.22 + 0.02 * k), 0.12, z0 + a * 0.1), (sd * 0.28, 0.01, z0 + a * 0.2)], 0.0165, 0xe2664f, seg=6, r_end=0.01, steps=3)
        tube('bras', [(sd * 0.12, 0.09, 0.09), (sd * 0.2, 0.11, 0.15), (sd * 0.17, 0.13, 0.21)], 0.022, 0xe2664f, seg=7, steps=3)
        ell('pince', (0.062, 0.048, 0.075), (sd * 0.155, 0.145, 0.25), 0xf08a76, rot=(0, -sd * 0.3, 0), seg=14)
        ell('doigt', (0.022, 0.024, 0.052), (sd * 0.118, 0.155, 0.315), 0xfcd9c2, rot=(0, sd * 0.25, 0), seg=10)
        bar('tige', (sd * 0.05, 0.16, 0.085), (sd * 0.055, 0.215, 0.1), 0.012, 0xe2664f, seg=6)
        ell('oeil', (0.026, 0.026, 0.026), (sd * 0.055, 0.225, 0.103), 0x2e2438, seg=10)
        ell('reflet', (0.008, 0.008, 0.008), (sd * 0.055 + 0.008, 0.236, 0.124), 0xffffff, seg=6)
    xf(st, pos, (0.35, ry, 0), s)

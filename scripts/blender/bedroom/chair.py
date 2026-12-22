"""La chaise de bureau (repère de Chair.tsx : le pied de la chaise ; on y est assis face à -z, la caméra voit le dos). Deux modèles :
- chair : une coque en cœur, rembourrée et capitonnée, l'assise galette, les accoudoirs boudins, le coussin beurre, le cardigan lilas en
  grosse maille jeté sur l'épaule ; sous la chaise, le tapis rond crocheté à pétales ;
- chairbase : le piètement en étoile prune, le vérin, les roulettes (couleurs de sommets, posé avec B.vinyl)."""
from _lib import *
import math
from mathutils import Vector

PK, PKD, PKL = 0xf5a9c2, 0xe58aa8, 0xfbc9d8
FEET = [(i / 5) * math.tau + 0.3 for i in range(5)]
F = 'fabric'


def back_pt(u, v, side):
    """Le dossier : un cœur dodu, cintré vers le bureau ; side = 1 : le dos (+z, vu de la caméra), -1 : la face."""
    t = u * math.tau
    hx, hy = 0.0245 * 16 * math.sin(t) ** 3, 0.0285 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - 0.5 * math.cos(4 * t)) + 0.035
    # la pointe du cœur s'élargit : elle s'encastre dans l'assise
    k = math.cos(v * PI2)
    x, y = hx * k, hy * k
    if hy < -0.1:
        x = (hx + math.copysign(0.13 * min(1, (-hy - 0.1) * 5), math.sin(t))) * k
    d = 0.095 * math.sin(v * PI2) ** 0.62
    z = side * d - 0.55 * x * x + 0.10 * y
    return (x, 1.17 + y, 0.40 + z)


def seat():
    reset()
    # le tapis crocheté : douze pétales, trois rangs
    for i in range(14):
        a = i * math.tau / 14
        ell('tapis_p', (0.115, 0.022, 0.155), (0.60 * math.cos(a), 0.018, 0.05 + 0.60 * math.sin(a)), 0xf8c6d5 if i % 2 else 0xfff0e6, rot=(0, -a + PI2, 0), seg=16, kind='knit')
    lathe('tapis', [(0.001, 0.036), (0.2, 0.036), (0.21, 0.031), (0.22, 0.036), (0.38, 0.036), (0.39, 0.031), (0.40, 0.036), (0.56, 0.034), (0.61, 0.012), (0.6, 0.001), (0.001, 0.001)], (0, 0, 0.05), 0xfff0e6, seg=44, kind='knit')
    for r, c in ((0.215, 0xf6aec6), (0.395, 0xcdbcf0), (0.57, 0xf6aec6)):
        torus('tapis_r', r, 0.011, (0, 0.035, 0.05), c, seg=44, minor=6, kind='knit')
    # l'assise : une galette épaisse, son passepoil, son dessous
    rbox('assise', (0.82, 0.17, 0.76), (0, 0.67, -0.02), PK, r=0.084, seg=6, kind=F)
    ell('assise_b', (0.36, 0.06, 0.33), (0, 0.745, -0.03), PKL, seg=24, kind=F)
    pts = [(0.41 * (abs(math.cos(t)) ** 0.42) * math.copysign(1, math.cos(t)), 0.67, -0.02 + 0.38 * (abs(math.sin(t)) ** 0.42) * math.copysign(1, math.sin(t))) for t in [math.tau * i / 56 for i in range(56)]]
    tube('assise_pp', pts + pts[:2], 0.017, PKD, seg=7, cap=False, kind=F)
    # le dossier cœur
    sheet('dossier', lambda u, v: back_pt(1 - u, v, 1), 64, 9, colorfn=lambda u, v: mix(PK, PKL, v), kind=F, close_u=True)
    sheet('dossier', lambda u, v: back_pt(u, v, -1), 64, 9, colorfn=lambda u, v: mix(PK, PKL, v), kind=F, close_u=True)
    pts = [back_pt(i / 72, 0.0, 1) for i in range(72)]
    tube('dossier_pp', pts + pts[:2], 0.024, PKD, seg=8, cap=False, kind=F)
    # un petit cœur crème cousu au dos
    dome('dos_coeur', heart_pts(0.10), 0.030, Grp((0.10, 1.10, 0.476), 0.1, -0.1), 0xfff4ee, F, back=False, rings=3)
    # les accoudoirs : des boudins qui se courbent
    for s in (-1, 1):
        tube('accoudoir', [(s * 0.40, 0.72, 0.22), (s * 0.455, 0.86, 0.20), (s * 0.455, 0.945, 0.10), (s * 0.45, 0.955, -0.04), (s * 0.44, 0.94, -0.18)], 0.047, PK, seg=12, kind=F)
        ell('accoudoir_b', (0.055, 0.052, 0.055), (s * 0.44, 0.94, -0.19), PKL, seg=14, kind=F)
    # le coussin beurre
    g = Grp((0.02, 0.86, -0.10)); g.M = _rx(0.15, -1.45)
    pillow('coussin', 0.50, 0.48, 0.17, g, 0xf8d987, BUTTER_D, n=14)
    # le cardigan en grosse maille : il coiffe le lobe gauche du cœur et pend au dos, une manche tombe
    LC, LD = LILAC, 0xb09fe2

    def card(u, v):
        a = (u - 0.5) * 0.40 - 0.20
        rib = 0.010 * abs(math.sin(u * 7 * PI)) + 0.004 * math.sin(v * 46)
        if v < 0.30:            # devant (face -z), il descend un peu
            y, z = 1.47 - 0.24 * (0.30 - v) / 0.30, 0.335
            y2 = y
        elif v < 0.46:          # il passe sur le lobe
            t = (v - 0.30) / 0.16 * PI
            y2, z = 1.47 + 0.085 * math.sin(t), 0.44 - 0.105 * math.cos(t)
        else:
            f = (v - 0.46) / 0.54
            y2, z = 1.47 - 0.50 * f, 0.545 - 0.05 * f - 0.25 * (a * a)
        w = 1 + 0.18 * max(0, (v - 0.46))
        return (-0.20 + (a + 0.20) * w, y2 - 0.5 * (a + 0.20) ** 2, z + rib * (1 if v > 0.38 else -1))
    sheet('cardigan', lambda u, v: card(u, 1 - v), 30, 30, colorfn=lambda u, v: LD if v < 0.09 else mix(LD, LC, 0.25 + abs(math.sin(u * 7 * PI))), kind='knit')
    limb('manche', (-0.40, 1.40, 0.50), (-0.445, 1.10, 0.53), 0.058, LC, seg=14, kind='knit')
    ell('poignet', (0.062, 0.035, 0.062), (-0.452, 1.05, 0.532), LD, seg=14, kind='knit')
    for i in range(3):
        ell('bouton', (0.016, 0.016, 0.010), (-0.035, 1.40 - i * 0.13, 0.560 - i * 0.012), 0xfff6e2, seg=10)
    finish('chair', 256)


def _rx(ry, rx):
    from mathutils import Matrix
    return Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X')


def base():
    reset()
    P, PL = PLUM, 0x7a6a92
    lathe('verin', [(0.001, 0.14), (0.062, 0.14), (0.066, 0.17), (0.058, 0.34), (0.048, 0.36), (0.036, 0.365), (0.036, 0.56), (0.10, 0.585), (0.12, 0.60), (0.001, 0.61)], (0, 0, 0), P, seg=24)
    torus('verin_b', 0.06, 0.014, (0, 0.35, 0), BUTTER_D, seg=24, minor=8)
    ell('moyeu', (0.115, 0.07, 0.115), (0, 0.14, 0), P, seg=20)
    for a in FEET:
        c, s = math.cos(a), math.sin(a)
        tube('branche', [(0.05 * c, 0.15, 0.05 * s), (0.20 * c, 0.145, 0.20 * s), (0.36 * c, 0.115, 0.36 * s)], 0.040, P, seg=10)
        ell('bout', (0.046, 0.036, 0.046), (0.37 * c, 0.112, 0.37 * s), PL, seg=12)
        for q in (-1, 1):
            cyl('roue', 0.042, 0.026, (0.385 * c - q * 0.022 * s, 0.078, 0.385 * s + q * 0.022 * c), 0x2e2438, rot=basis_euler((-s, 0, c)), seg=14, bevel=0.008)
    tube('manette', [(0.10, 0.575, 0.05), (0.30, 0.565, 0.16), (0.42, 0.555, 0.22)], 0.011, PL, seg=6)
    ell('manette_b', (0.028, 0.02, 0.028), (0.43, 0.555, 0.225), 0xf6aec6, seg=10)
    finish_v('chairbase')


if os.environ.get('WHICH', 'seat') == 'seat':
    seat()
if os.environ.get('WHICH', 'base') == 'base':
    base()

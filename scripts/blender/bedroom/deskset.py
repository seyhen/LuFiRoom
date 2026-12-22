"""Ce qui est posé sur le bureau (repère du monde, dessus à y = 1,35), en couleurs de sommets : le portable et ses touches rondes, le pot à
crayons à oreilles de lapin, le mug nuage et sa soucoupe, la tasse de laine, un petit pot de trombones, un bloc de notes, la boule de
neige. L'écran, la page du cahier, la boisson et la vapeur restent dans le TSX."""
from _lib import *
import math
from mathutils import Matrix, Vector

reset()
Y = 1.35
# --- le portable (Laptop.tsx : posé en (1,3, 1,364, -2,55), l'écran penché de 0,3 vers l'arrière) ---
L = (1.3, 1.364, -2.55)
LP, LPD = 0xd6cbf2, 0xb3a2e4
rbox('base', (0.82, 0.042, 0.58), (L[0], L[1] + 0.021, L[2]), LP, r=0.021, seg=4)
rbox('clavier', (0.72, 0.008, 0.31), (L[0], L[1] + 0.0415, L[2] - 0.055), LPD, r=0.004, seg=2)
KEYS = (0xfffaf6, 0xfbdce6, 0xfffaf6, 0xd8f1ea)
for r in range(4):
    n = (12, 12, 11, 7)[r]
    for k in range(n):
        w = 0.047 if r < 3 else (0.25 if k == 3 else 0.055)
        if r < 3:
            x = -0.325 + k * 0.059 + (0.012 * r)
        else:
            x = (-0.325, -0.262, -0.199, 0.0, 0.20, 0.262, 0.325)[k]
        c = 0xf6aec6 if (r, k) in ((0, 0),) else MINT if (r, k) == (2, 10) else KEYS[0] if (r + k) % 5 else 0xfbdce6
        rbox('touche', (w, 0.018, 0.05), (L[0] + x, L[1] + 0.050, L[2] - 0.158 + r * 0.068), c, r=0.0075, seg=1)
rbox('pave', (0.25, 0.007, 0.115), (L[0], L[1] + 0.0415, L[2] + 0.20), 0xe6dffa, r=0.0034, seg=2)
cyl('charniere', 0.021, 0.62, (L[0], L[1] + 0.042, L[2] - 0.268), LPD, rot=(0, 0, PI2), seg=14)
g = Grp((L[0], L[1] + 0.04, L[2] - 0.26), 0, -0.3)
rbox('ecran', (0.82, 0.56, 0.036), g.p((0, 0.28, 0)), LP, r=0.018, rot=g.r(), seg=4)
rbox('ecran_bord', (0.765, 0.505, 0.006), g.p((0, 0.278, 0.0175)), 0x3b2f4e, r=0.003, rot=g.r(), seg=1)
ell('camera', (0.007, 0.007, 0.004), g.p((0, 0.518, 0.021)), 0x8fd8c6, rot=g.r(), seg=8)
# des autocollants au dos ne se verraient pas : une peluche-nuage clipsée au coin de l'écran
for x, y, r in ((0.30, 0.565, 0.045), (0.35, 0.585, 0.055), (0.40, 0.563, 0.042)):
    ell('nuage', (r, r * 0.85, r * 0.7), g.p((x, y, 0.004)), 0xfff4fa, seg=14)
for s in (-1, 1):
    ell('nuage_oeil', (0.005, 0.007, 0.004), g.p((0.352 + s * 0.018, 0.582, 0.042)), PLUM, rot=g.r(), seg=6)

# --- le pot à crayons : un lapin de céramique (Desk.tsx : (0,52, 1,35, -2,25)) ---
P = (0.50, Y, -2.22)
W = 0xfff4ec
lathe('lapin', [(0.001, 0), (0.07, 0), (0.086, 0.014), (0.093, 0.07), (0.088, 0.135), (0.092, 0.15), (0.088, 0.16), (0.078, 0.152), (0.074, 0.10), (0.001, 0.09)], P, W, seg=32)
g = Grp(P, 0.6)
for s in (-1, 1):
    ell('oreille', (0.023, 0.062, 0.014), g.p((s * 0.044, 0.205, 0.066)), W, rot=g.r((0.0, 0, -s * 0.12)), seg=14)
    ell('oreille_i', (0.012, 0.042, 0.007), g.p((s * 0.044, 0.203, 0.077)), 0xf6aec6, rot=g.r((0, 0, -s * 0.12)), seg=10)
    ell('oeil', (0.008, 0.010, 0.005), g.p((s * 0.030, 0.085, 0.0865)), PLUM, seg=8)
    ell('joue', (0.014, 0.009, 0.006), g.p((s * 0.052, 0.064, 0.075)), 0xf6aec6, rot=g.r((0, s * 0.6, 0)), seg=8)
ell('nez', (0.008, 0.006, 0.006), g.p((0, 0.072, 0.092)), 0xf08fae, seg=8)
for i, (a, t, h, c, tip) in enumerate(((0.4, 0.20, 0.20, 0xf3afc6, 0xfbe0b8), (2.2, 0.24, 0.17, 0x6cc3cf, 0xfbe0b8), (3.9, 0.20, 0.22, 0xf6d071, 0xfbe0b8), (5.2, 0.27, 0.15, LILAC_D, 0xfbe0b8), (1.3, 0.10, 0.24, 0x8fd8c6, 0xfff4ec))):
    d = Vector((math.cos(a) * math.sin(t), math.cos(t), math.sin(a) * math.sin(t)))
    b = Vector((P[0], P[1] + 0.09, P[2])) + Vector((d.x, 0, d.z)) * 0.08
    e = b + d * h
    tube('crayon', [tuple(b), tuple(e)], 0.0125, c, seg=7)
    if i < 4:
        lathe('crayon_p', [(0.0125, 0), (0.0045, 0.028), (0.001, 0.034)], tuple(e), tip, rot=basis_euler(d), seg=7)
        ell('mine', (0.005, 0.009, 0.005), tuple(e + d * 0.029), c, rot=basis_euler(d), seg=6)
    else:
        dome('baguette', star_pts(0.036, 0.018), 0.012, Grp(tuple(e + d * 0.02), 0.6), BUTTER, rings=2)

# --- le mug (Desk.tsx : (2,72, 1,35, -2,2)) : ventru, un visage qui dort, une anse épaisse ; une soucoupe nuage, un biscuit
M_ = (2.70, Y, -2.20)
lathe('soucoupe', [(0.001, 0), (0.09, 0), (0.135, 0.012), (0.132, 0.018), (0.001, 0.010)], M_, 0xfbd6e2, seg=28)
lathe('mug', [(0.001, 0.010), (0.075, 0.010), (0.092, 0.024), (0.102, 0.08), (0.100, 0.15), (0.104, 0.196), (0.100, 0.206), (0.092, 0.200), (0.088, 0.15), (0.001, 0.14)], M_, 0xfff7f0, seg=36)
torus('mug_bande', 0.1025, 0.008, (M_[0], Y + 0.165, M_[2]), 0xf6aec6, seg=36, minor=6)
g = Grp(M_, PI / 4)
tube('anse', [g.p((0.095 + 0.062 * math.sin(PI * i / 12), 0.055 + 0.10 * i / 12, 0)) for i in range(13)], 0.017, 0xfff7f0, seg=9)
for s in (-1, 1):
    tube('mug_oeil', [g.p((s * 0.034 + 0.014 * math.cos(t), 0.095 + 0.011 * math.sin(t), 0.0975)) for t in [PI + PI * i / 6 for i in range(7)]], 0.0042, PLUM, seg=4)
    ell('mug_joue', (0.014, 0.009, 0.005), g.p((s * 0.060, 0.076, 0.0815)), 0xf08fae, rot=g.r((0, s * 0.65, 0)), seg=8)

# --- un bloc de papillons adhésifs et un petit globe à neige devant la radio
for k, (c, r) in enumerate(((0xf6d071, 0.10), (0xf6aec6, 0.16), (0x9fdcc8, 0.05))):
    rbox('bloc', (0.13, 0.010, 0.13), (2.02, Y + 0.005 + k * 0.0105, -2.12), c, r=0.004, rot=(0, r, 0), seg=1)
rbox('bloc_coin', (0.04, 0.005, 0.05), (2.075, Y + 0.040, -2.09), 0xc4efe2, r=0.002, rot=(0, 0.05, 0.5), seg=1)
finish_v('deskset')

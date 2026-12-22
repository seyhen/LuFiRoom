"""L'habillage des murs de rondins (repère de la pièce) : l'édredon de neige qui coule du haut des deux murs, ses glaçons ronds, les bouts de rondins à
cernes sur la tranche, les lisses de pied, l'appui de fenêtre enneigé et ses consoles, la congère du dehors. Le mur du fond a sa face à z = -3 et son
sommet à y = 4,3, celui de gauche à x = -2,995 et 4,3. La fenêtre va de 0,2 à 2,6 et de 2,1 à 3,85."""
from _lib import *
reset()
SN, SNB = 0xf4f8ff, 0xd9e5f8
L_, L_D, CUT, RING = 0x9a6244, 0x84523a, 0xf0c897, 0xd9a56c
def wob(t, s):
    return math.sin(t * 2.3 + s) * 0.5 + math.sin(t * 5.1 + s * 2.7) * 0.3 + math.sin(t * 9.7 + s) * 0.2
def cap(name, L0, L1, place, s, flip=False):
    """Un bourrelet de neige de L0 à L1 : la section fait le tour (v), le bord avant coule en festons."""
    n = 46
    def f(u, v):
        t = L0 + (L1 - L0) * u
        end = min(1, min(u, 1 - u) * n / 3.2)
        e = math.sqrt(max(0.0, 1 - (1 - end) ** 2))
        drip = 0.12 + 0.14 * max(0, wob(t * 1.4, s)) ** 1.3
        a = (-v if flip else v) * TAU + PI                                          # la couture est derrière
        c, y = math.cos(a), math.sin(a)
        d = 0.27 * c * (0.75 + 0.25 * e)
        h = (0.17 + 0.035 * wob(t, s + 1)) * y if y > 0 else y * (0.07 + (drip if c > 0.2 else 0.0) * min(1, (c - 0.2) * 1.8 if c > 0.2 else 0))
        return place(t, d, 4.385 + h * e + (0.0 if e > 0.2 else 0.0))
    grid(name, f, n, 14, lambda u, v: SNB if (v > 0.58 if flip else v < 0.42) else SN)
cap('neige_fond', -3.42, 3.31, lambda t, d, y: (t, y, -3.13 + d), 0.4)
cap('neige_gauche', -3.4, 3.31, lambda t, d, y: (-3.17 + d, y, t), 2.1, True)
ell('neige_coin', (0.42, 0.24, 0.42), (-3.1, 4.42, -3.06), SN, seg=18)
for i, (x, h) in enumerate(((-2.35, 0.16), (-2.2, 0.1), (-0.72, 0.13), (3.02, 0.17), (2.9, 0.1))):
    lathe('glacon', [(0.001, -h), (0.012, -h * 0.94), (0.028, -h * 0.35), (0.034, 0), (0.001, 0.02)], (x, 4.4, -2.9), 0xdcecfb, seg=8)
for i, (z, h) in enumerate(((-1.3, 0.14), (-1.17, 0.09), (0.7, 0.12), (1.0, 0.17), (2.75, 0.13))):
    lathe('glacon', [(0.001, -h), (0.012, -h * 0.94), (0.028, -h * 0.35), (0.034, 0), (0.001, 0.02)], (-2.94, 4.4, z), 0xdcecfb, seg=8)
# les bouts de rondins sur la tranche des deux murs : gros, bombés, l'écorce autour, les cernes devant
for i in range(9):
    y = 0.24 + i * 0.45
    out = 0.11 + (i % 2) * 0.06
    for (p, r) in (((-3.17, y, 3.14 + out / 2), (PI2, 0, 0)), ((3.16 + out / 2, y, -3.16), (0, 0, -PI2))):
        with at(p, r):
            R = 0.176 + (i % 3) * 0.006
            lathe('rondin', [(0.001, -0.1), (R, -0.1), (R + 0.006, 0.0), (R - 0.004, out / 2 - 0.02), (R - 0.03, out / 2), (0.001, out / 2)], (0, 0, 0), L_ if i % 2 else L_D, seg=16)
            for q, c, k in ((0.148, CUT, 0.004), (0.112, RING, 0.008), (0.094, CUT, 0.012), (0.055, RING, 0.016), (0.036, CUT, 0.02)):
                cyl('cerne', q, 0.02, (0, out / 2 + k - 0.008, 0), c, seg=14 if q > 0.09 else 9, bevel=0)
# lisses de pied, coins ronds
link('lisse_f', (-2.85, 0.09, -2.92), (3.13, 0.09, -2.92), 0.1, L_, seg=12)
link('lisse_g', (-2.92, 0.09, -2.85), (-2.92, 0.09, 3.13), 0.1, L_, seg=12)
# l'appui : une planche épaisse, sa neige de part et d'autre des bougies, deux consoles
rbox('appui', (2.72, 0.11, 0.34), (1.4, 2.065, -2.88), 0xe2b08b, r=0.045, seg=3)
for x in (0.42, 1.4, 2.38):
    tube('console', curve([(x, 1.72, -2.98), (x, 1.78, -2.88), (x, 1.93, -2.8), (x, 2.02, -2.78)], 3), [0.045, 0.05, 0.055, 0.058, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06], L_, seg=9)
    rbox('talon', (0.13, 0.34, 0.06), (x, 1.86, -2.975), L_D, r=0.025, seg=2)
# un brin de sapin couché sur l'appui, entre les bougies, et ses baies
for k in range(9):
    x = 1.05 + k * 0.115
    sprig((x, 2.135, -2.86), (0.8 if k % 2 else -0.8, 0.25, 0.35 if k % 3 else -0.4), 0.17, PINE if k % 2 else PINE_L, n=4, seg=5, up=(0, 1, 0), w=0.3)
for x in (1.2, 1.26, 1.55, 1.8, 1.85):
    ell('baie', (0.026, 0.026, 0.026), (x, 2.165, -2.83 + (x * 7 % 0.05)), 0xd9506a, seg=7)
# la congère dehors, au pied de la fenêtre
ell('congere', (1.35, 0.16, 0.2), (1.4, 2.1, -3.46), SN, seg=22)
save('shell', polish=True, maxlen=0, ao=0.35, ao_rays=8, ao_dist=0.15, edge=0.08, vary=0.03)

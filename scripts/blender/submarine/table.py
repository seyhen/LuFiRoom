"""La table ronde du carré (repère de BankerLamp.tsx, Table : le centre du pied au sol à l'origine, le plateau à 0,8) : plateau d'acajou
à chant rond, jonc et filet de laiton incrustés, balustre de laiton à bagues, trois pieds cambrés à griffe en boule ; dessus, le socle
du bocal avec son sable, sa rocaille, son algue et un petit coffre englouti ; un livre de bord ouvert avec son ruban et un crayon ; une
soucoupe et une tasse ouverte de café ; un compas à pointes sèches sur une carte roulée. La lampe (elle rebondit), l'eau et le verre du
bocal et les poissons rouges restent dans le TSX."""
from _lib import *

reset()
T = 0.8
lathe('plateau', [(0.0, T - 0.06), (0.585, T - 0.06), (0.625, T - 0.05), (0.64, T - 0.03), (0.625, T - 0.008), (0.58, T), (0.0, T)], (0, 0, 0), WOOD, seg=56, kind='wood')
torus('jonc', 0.642, 0.011, (0, T - 0.03, 0), BRASS, seg=64, minor=8, kind='metal')
torus('filet', 0.47, 0.006, (0, T + 0.001, 0), BRASS_D, seg=64, minor=6, kind='metal')
lathe('fut', [(0.0, 0.1), (0.15, 0.1), (0.17, 0.14), (0.11, 0.2), (0.075, 0.28), (0.095, 0.34), (0.12, 0.38), (0.085, 0.43), (0.068, 0.5), (0.07, 0.62), (0.1, 0.7), (0.14, T - 0.1), (0.2, T - 0.07), (0.0, T - 0.065)], (0, 0, 0), BRASS, seg=28, kind='metal')
for y, r in ((0.38, 0.125), (0.62, 0.074)):
    torus('fut_bague', r, 0.012, (0, y, 0), BRASS_D, seg=28, minor=6, kind='metal')
for i in range(3):
    a = i / 3 * PI * 2 + 0.4
    c, s = math.cos(a), math.sin(a)
    P = lambda d, y: (c * d, y, s * d)
    tube('pied', [P(0.08, 0.34), P(0.22, 0.27), P(0.33, 0.17), P(0.42, 0.09), P(0.48, 0.06)], 0.034, BRASS, seg=10, kind='metal')
    ell('griffe', (0.06, 0.05, 0.06), P(0.5, 0.05), BRASS_D, seg=16, kind='metal')
    for k in (-1, 0, 1):
        ell('doigt', (0.022, 0.02, 0.022), (c * 0.535 - s * k * 0.03, 0.025, s * 0.535 + c * k * 0.03), BRASS_D, seg=8, kind='metal')
# ——— le bocal (son socle, son sable, sa rocaille, son algue) : centre en (0,24 ; 0,12) ———
bx, bz = 0.24, 0.12
cyl('bocal_socle', 0.1, 0.03, (bx, T + 0.015, bz), WOOD_D, r_top=0.12, seg=24, kind='wood')
ell('sable', (0.11, 0.022, 0.11), (bx, T + 0.05, bz), 0xe8d8a8, seg=20, kind='stone')
ell('rocaille', (0.035, 0.026, 0.03), (bx + 0.04, T + 0.065, bz + 0.03), STEEL, seg=10, kind='stone')
ell('rocaille2', (0.022, 0.018, 0.02), (bx + 0.07, T + 0.06, bz - 0.01), 0x8aa0a8, seg=10, kind='stone')
rbox('coffre', (0.05, 0.03, 0.035), (bx - 0.035, T + 0.07, bz + 0.05), WOOD_L, r=0.008, seg=2, rot=(0, 0.5, 0.2), kind='wood')
ell('coffre_couv', (0.026, 0.012, 0.018), (bx - 0.035, T + 0.087, bz + 0.05), BRASS_D, rot=(0, 0.5, 0.2), seg=10, kind='metal')
for px, pz, h, tilt in ((-0.1, -0.05, 0.05, 0.25), (-0.075, -0.085, 0.042, -0.2), (-0.112, -0.012, 0.036, 0.5)):
    limb('algue', (bx + px, T + 0.05, bz + pz), (bx + px + tilt * 0.04, T + 0.05 + h * 2, bz + pz), 0.01, VERD, r1=0.018, seg=8)
# ——— le livre de bord ouvert ———
lg = Grp((-0.05, T, 0.3), ry=-0.3)
rbox('livre_couv', (0.32, 0.02, 0.23), lg.p((0, 0.01, 0)), WINE_D, r=0.008, seg=2, rot=lg.r(), kind='leather')
for sx, rz in ((-1, 0.07), (1, -0.07)):
    ell('livre_page', (0.075, 0.016, 0.1), lg.p((sx * 0.078, 0.028, 0)), PAPER, rot=lg.r((0, 0, rz)), seg=16, kind='fabric')
    for k in range(4):
        rbox('livre_ligne', (0.1, 0.003, 0.006), lg.p((sx * 0.078, 0.046 - abs(sx) * 0.0, -0.06 + k * 0.035)), 0x8a7a6a, r=0.0015, seg=1, rot=lg.r((0, 0, rz)))
rbox('livre_ruban', (0.012, 0.004, 0.14), lg.p((0.01, 0.042, 0.06)), RED, r=0.002, seg=1, rot=lg.r((0, 0.1, 0)))
limb('crayon', lg.p((0.04, 0.05, -0.12)), lg.p((0.2, 0.05, -0.05)), 0.007, 0xe0a040, seg=6)
# ——— la soucoupe et la tasse ouverte de café ———
cx, cz = 0.35, -0.28
lathe('soucoupe', [(0.0, 0), (0.04, 0), (0.07, 0.008), (0.08, 0.02), (0.073, 0.022), (0.066, 0.012), (0.0, 0.008)], (cx, T + 0.001, cz), CREAM, seg=24)
lathe('tasse', [(0.0, 0.012), (0.032, 0.012), (0.036, 0.02), (0.042, 0.075), (0.046, 0.082), (0.041, 0.084), (0.037, 0.08), (0.032, 0.026), (0.0, 0.022)], (cx, T, cz), CREAM, seg=24)
cyl('cafe', 0.036, 0.004, (cx, T + 0.068, cz), 0x4a2a1c, seg=20)
ell('creme', (0.016, 0.002, 0.012), (cx - 0.008, T + 0.0705, cz + 0.006), 0xc89a6a, seg=10)
torus('anse', 0.022, 0.006, (cx + 0.05, T + 0.052, cz), CREAM, rot=(PI2, 0, 0), seg=14, minor=6)
ell('cuillere', (0.04, 0.004, 0.008), (cx - 0.02, T + 0.026, cz + 0.055), BRASS, rot=(0, 0.6, 0), seg=10, kind='metal')
# ——— une carte roulée au bord du fond et un compas à pointes sèches ———
cyl('carte', 0.035, 0.42, (0.1, T + 0.036, -0.45), PAPER, rot=(0, 0, PI2), seg=16, kind='fabric')
cyl('carte_ruban', 0.037, 0.03, (0.0, T + 0.036, -0.45), RED, rot=(0, 0, PI2), seg=16)
limb('compas1', (0.05, T + 0.008, 0.02), (0.13, T + 0.012, -0.08), 0.006, BRASS, seg=6, kind='metal')
limb('compas2', (0.05, T + 0.008, 0.02), (0.15, T + 0.008, -0.02), 0.006, BRASS, seg=6, kind='metal')
ell('compas_tete', (0.012, 0.01, 0.012), (0.05, T + 0.012, 0.02), BRASS_D, seg=8, kind='metal')
finish('table', 256)

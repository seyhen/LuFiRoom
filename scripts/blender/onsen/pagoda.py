"""La pagode à cinq étages de la colline du fond (repère de Pagoda dans out/Valley.tsx, avant son échelle 0,62 : le pied au sol) : le
soubassement de pierre à deux marches, à chaque étage les poteaux vermillon, la balustrade, les consoles, le toit de tuiles à quatre pans
aux coins relevés (avant-toit épais, rangs de tuiles rondes), et le sōrin de laiton (neuf anneaux, le joyau). Les corps de papier de
chaque étage, qui s'allument le soir, restent des boîtes dans le TSX (1,0 × k de côté, 0,34 de haut, k = 1 - 0,14 × étage)."""
from _lib import *

reset()
VERM, TILE, TILE_L, BRASS, STONE_P, WOOD_P = 0xd8452e, 0x3c4254, 0x4a5266, 0xd9a84a, 0xb4ada2, 0x8a5e3e
rbox('socle', (1.5, 0.1, 1.5), (0, 0.05, 0), STONE_P, r=0.03, seg=3, kind='stone')
rbox('socle2', (1.3, 0.07, 1.3), (0, 0.13, 0), STONE_P, r=0.025, seg=3, kind='stone')
y = 0.0
for i in range(5):
    k = 1 - i * 0.14
    bodyH = 0.34
    base = 0.16 + y
    half = 0.5 * k
    for sx in (-1, 1):
        for sz in (-1, 1):
            cyl('poteau', 0.036, bodyH + 0.02, (sx * half, base + bodyH / 2, sz * half), VERM, seg=8, bevel=0.01)
    # la balustrade de l'étage (pas au rez-de-chaussée)
    if i:
        rbox('balcon', (1.12 * k, 0.03, 1.12 * k), (0, base + 0.015, 0), WOOD_P, r=0.01, seg=2, kind='wood')
        for sx, sz, w, d in ((0, 1, 1.1 * k, 0.02), (0, -1, 1.1 * k, 0.02), (1, 0, 0.02, 1.1 * k), (-1, 0, 0.02, 1.1 * k)):
            rbox('garde', (w, 0.02, d), (sx * 0.55 * k, base + 0.09, sz * 0.55 * k), VERM, r=0.008, seg=1)
    # le toit : un pan épais à quatre pentes, les coins relevés, rangs de tuiles
    R = 1.03 * k
    ry0 = base + bodyH - 0.02
    lathe('toit', [(0.0001, ry0 + 0.3), (0.18 * k, ry0 + 0.28), (0.48 * R, ry0 + 0.17), (0.76 * R, ry0 + 0.075), (0.93 * R, ry0 + 0.07), (1.03 * R, ry0 + 0.14), (1.0 * R, ry0 + 0.12), (0.9 * R, ry0 + 0.015), (0.5 * R, ry0 + 0.015), (0.0001, ry0 + 0.015)],
          (0, 0, 0), TILE if i % 2 else TILE_L, rot=(0, math.pi / 4, 0), seg=4, kind='stone')
    # les consoles sous l'avant-toit (deux par face)
    for a in range(4):
        ang = a * PI2
        for off in (-0.25, 0.25):
            d = Vector((math.cos(ang), 0, math.sin(ang)))
            sd = Vector((-math.sin(ang), 0, math.cos(ang)))
            p = d * (half + 0.06) + sd * off * k + Vector((0, ry0 - 0.005, 0))
            rbox('console', (0.08, 0.05, 0.05), tuple(p), WOOD_P, r=0.015, rot=(0, -ang, 0), seg=2, kind='wood')
    # une clochette aux quatre coins du toit
    for sx in (-1, 1):
        for sz in (-1, 1):
            ell('clochette', (0.03, 0.04, 0.03), (sx * 0.68 * R, ry0 + 0.06, sz * 0.68 * R), BRASS, seg=8, kind='metal')
    y += bodyH + 0.1
top = 0.16 + y
cyl('sorin', 0.032, 0.95, (0, top + 0.32, 0), BRASS, r_top=0.022, seg=10, bevel=0.008, kind='metal')
rbox('sorin_base', (0.16, 0.08, 0.16), (0, top + 0.02, 0), BRASS, r=0.025, seg=2, kind='metal')
for j in range(9):
    torus('anneau', 0.07 - j * 0.004, 0.012, (0, top + 0.12 + j * 0.065, 0), BRASS, seg=14, minor=5, kind='metal')
ell('joyau', (0.05, 0.075, 0.05), (0, top + 0.84, 0), BRASS, seg=12, kind='metal')
save('pagoda', bake=256)

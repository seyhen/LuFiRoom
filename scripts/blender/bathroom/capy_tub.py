"""Le baquet de bois cerclé du capybara et ce qui l'entoure : vingt-deux douelles claires (un peu de jeu de teinte entre elles), deux
cercles de fer peints sombres et leurs rivets, la paroi intérieure et le fond, la serviette pêche pliée sur le bord ; à côté, un petit
seau de yuzus avec son anse de corde et une louche de bois, un yuzu tombé au sol. L'eau, les yuzus qui flottent et le capybara restent
dans Capybara.tsx. Repère : le pied du baquet (`position` du composant)."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
RT, RB, H = 0.62, 0.56, 0.48
STAVES = (0xd8b484, 0xdcb98a, 0xd2ac7c, 0xdeba88)
IN, HOOP, RIVET = 0xc8a070, 0x8a6442, 0x6e4e34
PEACH, PEACH_L = 0xf2b99a, 0xfdf1e2
YUZU, LEAF = 0xf0bd2c, 0x5a9a4a


def staves(cx, cz, rt, rb, h, n, th, kind='wood_v', colors=STAVES, gap=0.006):
    lean = math.atan2(rt - rb, h)
    rm = (rt + rb) / 2 - th / 2
    w = math.tau * rm / n - gap
    for i in range(n):
        a = i / n * math.tau
        R = Matrix.Rotation(math.pi / 2 - a, 3, 'Y') @ Matrix.Rotation(lean, 3, 'X')
        o = rbox('douelle', (w, h, th), (0, 0, 0), colors[i % len(colors)], r=min(0.012, th * 0.35), seg=3, kind=kind)
        place(o, (cx + math.cos(a) * rm, h / 2, cz + math.sin(a) * rm), R)
    # la paroi intérieure (lisse, un ton plus sombre), le fond, un bourrelet de bord pour couvrir les têtes de douelles
    lathe_p('dedans', [(rb - th - 0.005, th), (rt - th - 0.005, h - 0.006)], (cx, 0, cz), IN, seg=n * 2, kind='wood_v')
    cyl('fond', rb - th * 0.6, th * 1.2, (cx, th * 0.6 + 0.004, cz), IN, seg=n * 2, kind='wood')
    return lean


def hoop(cx, cz, rt, rb, h, y, hh, th, rivets=8):
    r = rb + (rt - rb) * y / h
    lathe_p('cercle', [(r - 0.002, y - hh / 2), (r + th, y - hh / 2 + 0.003), (r + th + 0.002, y), (r + th, y + hh / 2 - 0.003), (r - 0.002, y + hh / 2)], (cx, 0, cz), HOOP, seg=40, kind='metal')
    for k in range(rivets):
        a = k / rivets * math.tau + 0.2
        ball('rivet', th * 0.9, (cx + math.cos(a) * (r + th + 0.002), y, cz + math.sin(a) * (r + th + 0.002)), RIVET, seg=8)


reset()
staves(0, 0, RT, RB, H, 22, 0.035)
hoop(0, 0, RT, RB, H, 0.09, 0.045, 0.012)
hoop(0, 0, RT, RB, H, H - 0.08, 0.045, 0.012)
# trois pieds-patins sous le fond, pour qu'il ne pourrisse pas (on en voit le bout)
for k in range(3):
    a = k / 3 * math.tau + 0.4
    rbox('patin', (0.12, 0.02, 0.05), (math.cos(a) * 0.48, 0.0, math.sin(a) * 0.48), 0x9a7048, r=0.008, seg=2, rot=(0, -a, 0), kind='wood')

# la serviette pêche pliée sur le bord, devant à gauche : un pli posé, un pan qui retombe dehors contre les douelles, un liseré crème
TA = 2.05
c, s = math.cos(TA), math.sin(TA)
R = Matrix.Rotation(-TA, 3, 'Y')
def onrim(dx, y, dz):
    return (c * (RT - 0.02 + dx) - s * dz, y, s * (RT - 0.02 + dx) + c * dz)
o = rbox('pli', (0.16, 0.035, 0.34), (0, 0, 0), PEACH, r=0.016, seg=4, kind='fabric'); place(o, onrim(0, H + 0.02, 0), R)
o = rbox('pan', (0.035, 0.26, 0.34), (0, 0, 0), PEACH, r=0.016, seg=4, kind='fabric'); place(o, onrim(0.045, H - 0.11, 0), R @ Matrix.Rotation(-0.12, 3, 'Z'))
o = rbox('liseré', (0.038, 0.03, 0.344), (0, 0, 0), PEACH_L, r=0.01, seg=3, kind='fabric'); place(o, onrim(0.058, H - 0.2, 0), R @ Matrix.Rotation(-0.12, 3, 'Z'))
o = cyl('roulé', 0.022, 0.34, (0, 0, 0), PEACH, seg=12, kind='fabric'); place(o, onrim(0.035, H + 0.03, 0), R @ Matrix.Rotation(math.pi / 2, 3, 'X'))

# le petit seau de yuzus, son anse de corde, trois yuzus ; une louche de bois appuyée ; un yuzu tombé
BX, BZ = 0.62, -0.55
staves(BX, BZ, 0.15, 0.13, 0.2, 12, 0.016, gap=0.004)
hoop(BX, BZ, 0.15, 0.13, 0.2, 0.05, 0.022, 0.007, rivets=4)
hoop(BX, BZ, 0.15, 0.13, 0.2, 0.15, 0.022, 0.007, rivets=4)
sweep('anse', [(BX - 0.145, 0.17, BZ), (BX - 0.11, 0.3, BZ - 0.02), (BX, 0.34, BZ - 0.03), (BX + 0.11, 0.3, BZ - 0.02), (BX + 0.145, 0.17, BZ)], 0.008, 0xe8d6b0, seg=6, kind='knit')


def yuzu(p, r, rot=0.0):
    ell('yuzu', (r, r * 0.88, r), p, YUZU, seg=18, kind='leather')
    cyl('queue', 0.006, 0.026, (p[0], p[1] + r * 0.88 + 0.008, p[2]), 0x6a5a30, seg=6)
    ell('feuille', (0.036, 0.007, 0.017), (p[0] + 0.024 * math.cos(rot), p[1] + r * 0.88 + 0.014, p[2] + 0.024 * math.sin(rot)), LEAF, rot=(0, -rot, 0.2), seg=10)


yuzu((BX + 0.03, 0.17, BZ + 0.02), 0.055, 0.5)
yuzu((BX - 0.06, 0.16, BZ - 0.03), 0.05, 2.0)
yuzu((BX + 0.02, 0.2, BZ - 0.07), 0.05, 4.0)
yuzu((0.9, 0.044, -0.3), 0.05, 1.2)
# la louche (hishaku) : un petit godet cylindrique et un long manche, posée en travers au pied du seau
cyl('godet', 0.04, 0.06, (0.86, 0.04, -0.62), 0xdcb98c, rot=(0, 0, math.pi / 2), seg=16, bevel=0.006, kind='wood_v')
link('manche', (0.86, 0.06, -0.62), (1.02, 0.02, -0.38), 0.009, 0xc29866, seg=8, kind='wood')
n = export(os.path.join(OUT, 'capy_tub.glb'), bake=BAKE, bake_ao=0.35, normal=0.4, pattern=0.35)
print('capy_tub', n, 'faces')

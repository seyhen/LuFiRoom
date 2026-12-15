"""La baignoire sur pieds de lion de la salle de bain : coque bleu givré, liseré de laiton, émail blanc dedans, bord roulé,
quatre pieds de lion, trop-plein, bonde, plateau de bain avec sa tasse, son livre, son savon, sa brosse et sa succulente.
Repère : le centre du stade au sol (TUB_AT dans Tub.tsx), l'axe long le long de x. L'eau, la mousse, la bougie et la vapeur restent dans le TSX."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
AX, AZ, RIM, WATER = 1.05, 0.475, 0.72, 0.5
BLUE, BLUE_D, WHITE, BRASS, BRASS_D = 0xa6cfe0, 0x8fbbd0, 0xfef9f3, 0xd9b25a, 0xb98c3c
OUT_P = [(0.2, 0.17), (0.23, 0.11), (0.3, 0.05), (0.42, 0.012), (0.58, 0.0), (0.7, 0.01), (0.72, 0.03)]
INN_P = [(0.27, 0.22), (0.31, 0.16), (0.38, 0.11), (0.5, 0.082), (0.62, 0.072), (0.7, 0.07)]


def inset(P, y):
    if y <= P[0][0]:
        return P[0][1]
    for (y0, d0), (y1, d1) in zip(P, P[1:]):
        if y <= y1:
            return d0 + (d1 - d0) * (y - y0) / (y1 - y0)
    return P[-1][1]


reset()
# la coque dehors (bleu givré, bas plus soutenu), l'émail dedans
loft('coque', [(y, stadium(AX - d, AZ - d)) for y, d in OUT_P], BLUE, cap=True, flip=False, kind='metal')
loft('email', [(y, stadium(AX - d, AZ - d)) for y, d in INN_P], WHITE, cap=True, flip=True)
# un bandeau plus soutenu au pied de la coque, pour porter l'œil
loft('socle', [(y, stadium(AX - inset(OUT_P, y) + 0.004, AZ - inset(OUT_P, y) + 0.004)) for y in (0.2, 0.235, 0.27)], BLUE_D, flip=False)
# le bord roulé : un gros boudin d'émail, plus un filet de laiton autour du ventre et un second plus bas
loop_tube('bord', stadium(AX - 0.03, AZ - 0.03, m=14, c=5), RIM, 0.042, WHITE, seg=10)
for y, r in ((0.34, 0.011), (0.56, 0.009)):
    d = inset(OUT_P, y) - 0.004
    loop_tube('filet', stadium(AX - d, AZ - d, m=14, c=5), y, r, BRASS, seg=6, kind='metal')
# la ligne d'eau : un voile jaunâtre d'émail, trace d'usage, juste sous le niveau de l'eau
d = inset(INN_P, WATER - 0.03) - 0.002
loft('trace', [(WATER - 0.045, stadium(AX - d, AZ - d)), (WATER - 0.02, stadium(AX - d - 0.002, AZ - d - 0.002))], 0xeee4d0, flip=True)
# quatre pieds de lion : collerette, patte qui s'évase vers l'extérieur, cuisse, boule, trois orteils
for sx in (-1, 1):
    for sz in (-1, 1):
        x, z = sx * 0.7, sz * 0.27
        a = math.atan2(z, x)
        ox, oz = math.cos(a), math.sin(a)
        cyl('collerette', 0.088, 0.05, (x, 0.2, z), BRASS_D, seg=16, bevel=0.01, r_top=0.066, kind='metal')
        link('patte', (x, 0.185, z), (x + ox * 0.045, 0.1, z + oz * 0.045), 0.05, BRASS, r1=0.03, seg=10)
        ell('cuisse', (0.058, 0.05, 0.058), (x + ox * 0.01, 0.17, z + oz * 0.01), BRASS, seg=12, kind='metal')
        ball('boule', 0.052, (x + ox * 0.06, 0.055, z + oz * 0.06), BRASS, seg=14)
        for k in (-0.8, 0.0, 0.8):
            ka = a + k * 0.55
            ell('orteil', (0.022, 0.017, 0.035), (x + ox * 0.06 + math.cos(ka) * 0.055, 0.02, z + oz * 0.06 + math.sin(ka) * 0.055), BRASS_D, rot=(0, -ka, 0), seg=10)
# le trop-plein (disque et vis) sur la paroi de la tête, la bonde de laiton au fond de l'autre bout
cyl('trop_plein', 0.04, 0.014, (-AX + 0.094, 0.6, 0), BRASS, rot=(0, 0, math.pi / 2), seg=16, bevel=0.003, kind='metal')
cyl('vis', 0.012, 0.018, (-AX + 0.087, 0.6, 0), BRASS_D, rot=(0, 0, math.pi / 2), seg=8)
cyl('bonde', 0.045, 0.012, (0.6, 0.285, 0), BRASS, seg=16, bevel=0.003, kind='metal')
cyl('bonde_c', 0.02, 0.016, (0.6, 0.29, 0), BRASS_D, seg=10)
# le plateau de bain en travers : deux tasseaux, la planche et ses deux lèvres ; dessus, la vie de celui qui se baigne
y = RIM + 0.06
for x in (-0.16, 0.16):
    rbox('tasseau', (0.05, 0.03, 1.02), (x, y + 0.015, 0), 0x8f6644, r=0.012, seg=3, kind='wood')
rbox('planche', (0.34, 0.032, 0.8), (0, y + 0.045, 0), 0xdcb98c, r=0.014, seg=3, kind='wood')
for z in (-0.36, 0.36):
    rbox('levre', (0.36, 0.05, 0.03), (0, y + 0.07, z), 0xc29866, r=0.012, seg=3, kind='wood')
top = y + 0.062
# la succulente dans son pot rose, côté mur
cyl('pot', 0.062, 0.085, (0, top + 0.043, -0.3), 0xf2bcc6, seg=16, bevel=0.012, r_top=0.048)
cyl('terre', 0.05, 0.012, (0, top + 0.088, -0.3), 0x4e3a2c, seg=12)
for i in range(7):
    a = i * 0.9
    ell('feuille', (0.026, 0.055, 0.02), (math.cos(a) * 0.028, top + 0.13, -0.3 + math.sin(a) * 0.028), 0x9cbba0, rot=(math.sin(a) * 0.7, 0, -math.cos(a) * 0.7), seg=10)
# la tasse de thé : corps, anse en boucle, thé sous le bord (le thé et la vapeur : mêmes cotes qu'avant)
cyl('tasse', 0.054, 0.095, (-0.02, top + 0.0475, -0.06), 0xfdf8f2, seg=18, bevel=0.012, r_top=0.062)
cyl('the', 0.047, 0.006, (-0.02, top + 0.082, -0.06), 0xc98a4e, seg=14)
torus('anse', 0.027, 0.0095, (0.045, top + 0.05, -0.06), 0xfdf8f2, rot=(math.pi / 2, 0, 0), seg=14, minor=6)
cyl('soucoupe', 0.085, 0.012, (-0.02, top + 0.006, -0.06), 0xf2bcc6, seg=20, bevel=0.004)
# le livre ouvert, couverture bleue, marque-page rose
rbox('couv', (0.27, 0.016, 0.19), (0, top + 0.008, 0.2), 0x9ccbe0, r=0.006, seg=2, rot=(0, 0.35, 0))
for s in (-1, 1):
    rbox('pages', (0.12, 0.02, 0.17), (math.cos(0.35) * s * 0.065, top + 0.022, 0.2 - math.sin(0.35) * s * 0.065), 0xf4ecdc, r=0.007, seg=2, rot=(0, 0.35, -s * 0.07))
rbox('marque', (0.01, 0.006, 0.1), (0.02, top + 0.034, 0.3), 0xeeb0bd, r=0.002, seg=2, rot=(0, 0.35, 0))
# le savon sur son porte-savon, et la brosse de dos à manche de bois posée sur la planche
rbox('porte_savon', (0.13, 0.016, 0.085), (0.02, top + 0.008, 0.34), 0xfdf8f2, r=0.007, seg=3)
rbox('savon', (0.075, 0.034, 0.05), (0.02, top + 0.033, 0.34), 0xf6c6cf, r=0.015, seg=4)
rbox('brosse_m', (0.02, 0.014, 0.26), (0.11, top + 0.007, 0.05), 0xdcb98c, r=0.006, seg=3, kind='wood')
ell('brosse_t', (0.04, 0.02, 0.05), (0.11, top + 0.016, 0.2), 0xe8c36a, seg=12)
n = export(os.path.join(OUT, 'tub.glb'), bake=BAKE, bake_ao=0.3, normal=0.35, pattern=0.3)
print('tub', n, 'faces')

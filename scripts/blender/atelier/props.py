"""Les objets qu'on touche et leurs voisins, un modèle chacun (couleurs de sommets, un matériau commun) : la bouilloire émaillée, la lampe
d'architecte, le boîtier du clavier, le coussin du bol chantant (et son maillet, ses galets), le bol, l'abat-jour du lampadaire.
Chacun a son origine à son pied, celle de son groupe dans le TSX (rebond de clic)."""
from _lib import *

# ---------------------------------------------------------------- la bouilloire (pied sur le buffet ; le bec vers +x, sa pointe à (0,215 ; 0,235))
reset()
torus('foyer', 0.105, 0.011, (0, 0.03, 0), IRON, seg=26, minor=7)
for k in range(4):
    a = k * PI / 2 + PI / 4
    link('grille', (math.cos(a) * 0.04, 0.034, math.sin(a) * 0.04), (math.cos(a) * 0.125, 0.034, math.sin(a) * 0.125), 0.008, IRON, seg=6)
    ell('patte', (0.013, 0.018, 0.013), (math.cos(a) * 0.112, 0.016, math.sin(a) * 0.112), BRASS, seg=8)
lathe('corps', [(0.001, 0.042), (0.105, 0.042), (0.135, 0.055), (0.15, 0.09), (0.15, 0.13), (0.135, 0.17), (0.105, 0.205), (0.075, 0.222), (0.001, 0.222)], (0, 0, 0), CREAM, seg=34)
torus('bande', 0.1505, 0.007, (0, 0.105, 0), PRUSS, seg=34, minor=6)
torus('levre', 0.077, 0.009, (0, 0.223, 0), PRUSS, seg=26, minor=7)
lathe('couvercle', [(0.001, 0), (0.068, 0), (0.066, 0.012), (0.045, 0.028), (0.02, 0.036), (0.001, 0.037)], (0, 0.225, 0), CREAM, seg=26)
ell('bouton', (0.02, 0.018, 0.02), (0, 0.275, 0), PRUSS, seg=14)
sweep('bec', [(0.12, 0.1, 0), (0.175, 0.125, 0), (0.185, 0.185, 0), (0.215, 0.235, 0)], 0.034, CREAM, r1=0.014, seg=12, sub=5)
put(torus('bec_bord', 0.0145, 0.005, (0, 0, 0), PRUSS, seg=14, minor=6), (0.216, 0.237, 0), 0, 0, -0.75)
sweep('anse', [(-0.1, 0.2, 0), (-0.115, 0.29, 0), (-0.055, 0.355, 0), (0.035, 0.355, 0), (0.088, 0.29, 0), (0.085, 0.205, 0)], 0.0085, BRASS, seg=8, sub=5)
sweep('poignee', [(-0.07, 0.348, 0), (-0.01, 0.366, 0), (0.05, 0.348, 0)], 0.017, OAK_D, seg=10, sub=5)
for s, h in ((-1, 0.0), (1, 0.0)):
    ell('attache', (0.016, 0.016, 0.02), (s * 0.095, 0.203, 0), BRASS, seg=10)
# des pois et une petite fleur émaillée sur le flanc que voit la caméra
for i in range(14):
    a = i / 14 * math.tau
    ell('pois', (0.007, 0.007, 0.007), (math.cos(a) * 0.141, 0.16, math.sin(a) * 0.141), BLUSH if i % 2 else PRUSS, seg=8)
savev('kettle', ao_dist=0.1)

# ---------------------------------------------------------------- la lampe d'architecte (repère de DraftLamp : pied à l'origine, bras vers -x)
reset()
P0, P1, P2 = Vector((0, 0.07, 0)), Vector((-0.206, 0.564, 0)), Vector((-0.694, 0.31, 0))
lathe('socle', [(0.001, 0), (0.088, 0), (0.095, 0.01), (0.092, 0.024), (0.06, 0.038), (0.03, 0.05), (0.022, 0.07), (0.001, 0.07)], (0, 0, 0), PRUSS, seg=28)
torus('socle_f', 0.088, 0.006, (0, 0.027, 0), BRASS, seg=28, minor=6)
for z in (-0.018, 0.018):
    q = Vector((0, 0, z))
    link('bras1', P0 + q, P1 + q, 0.0095, PRUSS, seg=8)
    link('bras2', P1 + q, P2 + q, 0.0095, PRUSS, seg=8)
for p, r in ((P0, 0.026), (P1, 0.028), (P2, 0.024)):
    put(cyl('genou', r, 0.062, (0, 0, 0), BRASS, seg=16, bevel=0.007), p, PI / 2, 0, 0)
def spring(a, b, R, n, r=0.0035):
    a, b = Vector(a), Vector(b)
    M = rot_to(b - a)
    L = (b - a).length
    pts = [a + M @ Vector((math.cos(k * 0.9) * R, L * k / (n * 7), math.sin(k * 0.9) * R)) for k in range(n * 7 + 1)]
    sweep('ressort', pts, r, 0xc9ced8, seg=4, sub=1)
u = (P1 - P0)
spring(P0 + u * 0.12 + Vector((0.03, 0.01, 0)), P0 + u * 0.45 + Vector((0.026, 0.01, 0)), 0.012, 7)
u = (P2 - P1)
spring(P1 + u * 0.1 + Vector((0.012, 0.03, 0)), P1 + u * 0.42 + Vector((0.012, 0.026, 0)), 0.012, 7)
# la tête : cloche à bord roulé ouverte vers le bas, bague de laiton, bouton
o = hollow('cloche', [(0.024, 0.12), (0.05, 0.11), (0.085, 0.075), (0.115, 0.015), (0.128, -0.045), (0.133, -0.05), (0.13, -0.058), (0.118, -0.045), (0.1, 0.012), (0.07, 0.062), (0.0001, 0.085)], (0, 0, 0), PRUSS, seg=30)
recolor(o, lambda x, y, z, i: 0xfff0cc if math.hypot(x, z) < 0.125 - max(0, y + 0.05) * 0.62 else PRUSS)
R = eul(0, 0, -0.19)
place(o, P2 + Vector((0.0, -0.075, 0)), R)
place(torus('bague', 0.03, 0.008, (0, 0, 0), BRASS, seg=18, minor=7), P2 + R @ Vector((0, 0.045, 0)) + Vector((0, -0.075, 0)), R)
place(torus('bord', 0.131, 0.0065, (0, 0, 0), BRASS, seg=30, minor=6), P2 + R @ Vector((0, -0.051, 0)) + Vector((0, -0.075, 0)), R)
savev('lamp', ao_dist=0.08)

# ---------------------------------------------------------------- le boîtier du clavier (touches instanciées en TSX ; les rangées le long de z, la barre d'espace vers +x)
reset()
rbox('boitier', (0.27, 0.032, 0.6), (0.004, 0.016, 0), CREAM, r=0.014, seg=4)
rbox('fond', (0.236, 0.012, 0.56), (0.002, 0.03, 0), 0xd8c6ae, r=0.004, seg=1)
rbox('espace', (0.036, 0.024, 0.25), (0.09, 0.043, 0), SAGE, r=0.009, seg=3)
for z in (-0.175, 0.175):
    rbox('touche_l', (0.036, 0.024, 0.075), (0.09, 0.043, z), OCHRE, r=0.009, seg=3)
for z in (-0.25, 0.25):
    rbox('touche_c', (0.036, 0.024, 0.045), (0.09, 0.043, z), PRUSS, r=0.009, seg=3)
sweep('cable', [(-0.13, 0.016, 0.06), (-0.18, 0.012, 0.08), (-0.21, 0.012, 0.03), (-0.25, 0.012, 0.05), (-0.29, 0.012, 0.03)], 0.007, TERRA, seg=6)
savev('keyboard', ao_dist=0.05)

# ---------------------------------------------------------------- le zafu plissé, le maillet, les galets, un bâton d'encens
reset()
o = lathe('zafu', [(0.001, 0), (0.2, 0), (0.255, 0.02), (0.285, 0.06), (0.292, 0.1), (0.275, 0.145), (0.225, 0.18), (0.14, 0.198), (0.001, 0.2)], (0, 0, 0), PRUSS, seg=96)
warp(o, lambda x, y, z: ((lambda k: (x * k, y, z * k))(1 + 0.03 * math.cos(24 * math.atan2(z, x)) * min(1, math.hypot(x, z) / 0.25) ** 3)))
torus('zafu_h', 0.236, 0.009, (0, 0.176, 0), OCHRE, seg=40, minor=6)
torus('zafu_b', 0.245, 0.009, (0, 0.018, 0), OCHRE, seg=40, minor=6)
lathe('coussinet', [(0.001, 0), (0.1, 0), (0.115, 0.008), (0.1, 0.017), (0.001, 0.018)], (0, 0.194, 0), 0x9c3f34, seg=26)
torus('coussinet_f', 0.108, 0.005, (0, 0.205, 0), OCHRE, seg=26, minor=5)
sweep('poignee_z', [(0.262, 0.1, -0.06), (0.325, 0.12, 0), (0.262, 0.1, 0.06)], 0.011, OCHRE, seg=8)
# le maillet : manche tourné, tête de feutre, dragonne
M = Vector((0.43, 0.028, 0.14))
d = Vector((math.cos(0.5), 0, math.sin(0.5)))
link('manche', M - d * 0.08, M + d * 0.13, 0.013, OAK, r1=0.016, seg=12, bevel=0.004)
link('virole', M - d * 0.085, M - d * 0.065, 0.017, BRASS, seg=12)
place(ell('tete', (0.03, 0.05, 0.03), (0, 0, 0), TERRA, seg=16), M - d * 0.12 + Vector((0, 0.004, 0)), rot_to(d))
place(torus('couture', 0.0305, 0.004, (0, 0, 0), CREAM, seg=18, minor=5), M - d * 0.12 + Vector((0, 0.004, 0)), rot_to(d))
place(torus('dragonne', 0.03, 0.005, (0, 0, 0), OCHRE, seg=16, minor=5), M + d * 0.16 + Vector((0, -0.018, 0)))
# trois galets empilés, un quatrième à côté
for x, y, z, r, c in ((-0.4, 0.022, 0.2, 0.062, 0xb9b2a8), (-0.395, 0.056, 0.2, 0.045, 0xd8d0c4), (-0.402, 0.083, 0.202, 0.028, 0x9aa0a4), (-0.31, 0.015, 0.32, 0.038, 0xcdbfae)):
    ell('galet', (r, r * 0.4, r * 0.8), (x, y, z), c, rot=(0, r * 20, 0), seg=16)
savev('zafu', ao_dist=0.1)

# ---------------------------------------------------------------- le bol chantant (origine : sous le pied ; bord à 0,105)
reset()
hollow('bol', [(0.07, 0.0), (0.078, 0.008), (0.11, 0.022), (0.142, 0.05), (0.155, 0.08), (0.158, 0.1), (0.156, 0.107), (0.146, 0.105), (0.142, 0.085), (0.128, 0.052), (0.1, 0.03), (0.0001, 0.024)], (0, 0, 0), 0xdcae52, seg=40)
for y, R0 in ((0.052, 0.144), (0.066, 0.151)):
    torus('filet', R0, 0.0035, (0, y, 0), 0x9a6a28, seg=40, minor=5)
for i in range(16):
    a = i / 16 * math.tau
    ell('pointe', (0.008, 0.008, 0.008), (math.cos(a) * 0.1555, 0.083, math.sin(a) * 0.1555), 0xf0cf80, seg=8)
torus('gravure', 0.07, 0.003, (0, 0.03, 0), 0x9a6a28, seg=26, minor=5)
torus('gravure2', 0.04, 0.003, (0, 0.028, 0), 0x9a6a28, seg=20, minor=5)
savev('singbowl', ao_dist=0.08, ao=0.3)

# ---------------------------------------------------------------- l'abat-jour plissé (origine : le centre de l'abat-jour)
reset()
o = lathe('abat', [(0.275, -0.17), (0.262, -0.08), (0.24, 0.02), (0.205, 0.12), (0.185, 0.165), (0.175, 0.165), (0.195, 0.115), (0.23, 0.02), (0.252, -0.08), (0.265, -0.17), (0.275, -0.17)], (0, 0, 0), 0xf6ead4, seg=96)
warp(o, lambda x, y, z: ((lambda k: (x * k, y, z * k))(1 + 0.018 * math.cos(32 * math.atan2(z, x)))))
torus('galon_b', 0.272, 0.0125, (0, -0.17, 0), TERRA, seg=40, minor=7)
torus('galon_h', 0.181, 0.01, (0, 0.166, 0), TERRA, seg=32, minor=7)
for i in range(18):
    a = i / 18 * math.tau
    ell('pompon', (0.016, 0.02, 0.016), (math.cos(a) * 0.272, -0.202, math.sin(a) * 0.272), CREAM if i % 2 else TERRA, seg=8)
for k in range(3):
    a = k * math.tau / 3
    link('rayon', (0, 0.16, 0), (math.cos(a) * 0.18, 0.16, math.sin(a) * 0.18), 0.005, BRASS, seg=5)
lathe('fleuron', [(0.001, 0), (0.02, 0), (0.024, 0.012), (0.012, 0.025), (0.016, 0.04), (0.001, 0.055)], (0, 0.155, 0), BRASS, seg=14)
savev('lampshade', ao=0.2)

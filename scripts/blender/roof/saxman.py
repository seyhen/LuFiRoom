"""Le saxophoniste du toit d'en face, en deux modèles (repère du pied du musicien, il regarde vers +z) : `sax_legs` (jambes, chaussures à lacets,
l'étui ouvert et ses pièces, un tabouret de bois et un verre) et `sax_body` (buste, gilet, bras pliés, tête, casquette, saxophone), qui se balance."""
from _toy import *
SK, SKD, SH, SHD, VEST, PN, HAIR, CAP, CAPL = 0xd9a07c, 0xc58a68, 0x6aa0c0, 0x5688a8, 0x8a4a3a, 0x3f4a70, 0x3a2a28, 0x7a6654, 0x927c66
BR, BRL, BRD = 0xe6b84a, 0xf4d278, 0xc09030
reset()
for s in (-1, 1):
    x = s * 0.115
    sweep('jambe', [(x, 0.8, 0), (x * 1.1, 0.45, 0.03 if s > 0 else 0.0), (x * 1.15, 0.09, 0.0)], 0.105, PN, r1=0.082, seg=12, sub=4)
    torus('revers', 0.086, 0.018, (x * 1.15, 0.12, 0.0), mix(PN, 0xffffff, 0.2), seg=14, minor=6)
    ell('chaussure', (0.082, 0.065, 0.15), (x * 1.2, 0.062, 0.06), 0x7a4030, seg=14)
    rbox('semelle', (0.16, 0.035, 0.3), (x * 1.2, 0.018, 0.05), 0xe8dcc8, r=0.016, seg=2)
    boxes('lacets', [((0.07, 0.012, 0.014), (x * 1.2, 0.118 - 0.014 * j, 0.08 + 0.03 * j), CREAM) for j in range(3)], r=0.004)
# l'étui, à sa gauche devant
m = mark()
CS, LN = 0x4a3438, 0xb04a5a
rbox('fond', (0.98, 0.13, 0.4), (0, 0.065, 0), CS, r=0.05, seg=3)
rbox('velours', (0.86, 0.03, 0.3), (0, 0.125, 0), LN, r=0.014, seg=1)
R3 = eul(-0.28, 0, 0)
place(rbox('couvercle', (0.98, 0.4, 0.09), (0, 0, 0), CS, r=0.04, seg=3), (0, 0.32, -0.28), R3)
place(rbox('velours', (0.86, 0.3, 0.03), (0, 0, 0), LN, r=0.014, seg=1), Vector((0, 0.32, -0.28)) + R3 @ Vector((0, 0, 0.042)), R3)
boxes('fermoirs', [((0.07, 0.06, 0.03), (x, 0.09, 0.2), BRASS) for x in (-0.3, 0.3)], r=0.01)
for k in range(7):
    cyl('piece', 0.036, 0.014, (-0.3 + (k * 0.37) % 0.62, 0.148, -0.08 + (k * 0.13) % 0.17), (BRASS, ZINC_L)[k % 3 == 1], seg=10)
rbox('billet', (0.14, 0.012, 0.07), (0.12, 0.15, 0.05), 0x8cb890, r=0.004, seg=1, rot=(0, 0.5, 0))
move(m, (0.74, 0, 0.72), 0.3)
toy('sax_legs', ao=0.45, ao_dist=0.14, edge=0.3)

reset()
ell('bassin', (0.225, 0.13, 0.165), (0, 0.8, 0), PN, seg=16)
lathe('buste', [(0.001, 0.82), (0.2, 0.83), (0.225, 0.95), (0.235, 1.1), (0.225, 1.24), (0.17, 1.33), (0.08, 1.37), (0.001, 1.38)], (0, 0, 0), SH, seg=20)
# le gilet ouvert et sa ceinture
for s in (-1, 1):
    sweep('gilet', [(s * 0.13, 1.34, 0.09), (s * 0.15, 1.18, 0.17), (s * 0.13, 0.98, 0.185), (s * 0.12, 0.86, 0.17)], 0.062, VEST, r1=0.056, seg=8, sub=4)
    ell('flanc', (0.1, 0.24, 0.16), (s * 0.155, 1.08, -0.02), VEST, seg=12)
ell('dos', (0.21, 0.25, 0.1), (0, 1.1, -0.14), VEST, seg=14)
torus('ceinture', 0.205, 0.024, (0, 0.85, 0), 0x4a3026, seg=20, minor=6)
rbox('boucle', (0.06, 0.05, 0.02), (0, 0.85, 0.225), BRASS, r=0.01, seg=1)
torus('col', 0.095, 0.03, (0, 1.36, 0.0), CREAM, seg=16, minor=7)
cyl('cou', 0.075, 0.12, (0, 1.39, 0), SKD, seg=12)
# les bras : épaule, coude vers l'extérieur, manche roulée, avant-bras nu, main et doigts sur les clés
for s, hand in ((1, (0.06, 1.15, 0.385)), (-1, (-0.055, 0.94, 0.4))):
    sh = Vector((s * 0.225, 1.27, 0))
    el = Vector((s * 0.36, 1.02 if s > 0 else 0.97, 0.1))
    h = Vector(hand)
    ell('epaule', (0.095, 0.09, 0.09), sh, SH, seg=12)
    link('bras', sh, el, 0.078, SH, r1=0.07, seg=12)
    ell('coude', (0.074, 0.074, 0.074), el, SH, seg=12)
    mid = el.lerp(h, 0.22)
    link('manche', el, mid, 0.076, SHD, r1=0.074, seg=12)
    link('avant', mid, h - (h - el).normalized() * 0.03, 0.055, SK, r1=0.045, seg=10)
    ell('main', (0.052, 0.062, 0.05), h, SK, seg=10)
    for j in range(4):
        ell('doigt', (0.034, 0.015, 0.017), (h.x - s * 0.045, h.y + 0.045 - j * 0.03, h.z + 0.035), SK, rot=(0, 0, 0), seg=8)
# la tête : visage, joues gonflées, yeux clos, sourcils, nez, oreilles, barbe courte, cheveux, casquette gavroche
ell('tete', (0.2, 0.215, 0.195), (0, 1.6, 0), SK, seg=20)
for s in (-1, 1):
    ell('joue', (0.066, 0.056, 0.05), (s * 0.095, 1.535, 0.14), mix(SK, 0xe0786a, 0.3), seg=10)
    ell('oreille', (0.03, 0.05, 0.035), (s * 0.2, 1.585, 0.0), SKD, seg=8)
    sweep('oeil', [(s * 0.115, 1.605, 0.166), (s * 0.08, 1.592, 0.186), (s * 0.045, 1.605, 0.194)], 0.009, 0x2a2024, seg=5, sub=3)
    sweep('sourcil', [(s * 0.13, 1.65, 0.158), (s * 0.085, 1.668, 0.178), (s * 0.04, 1.655, 0.19)], 0.014, HAIR, seg=5, sub=3)
ell('nez', (0.034, 0.036, 0.036), (0, 1.565, 0.2), SKD, seg=10)
ell('nuque', (0.19, 0.16, 0.13), (0, 1.58, -0.085), HAIR, seg=14)
ell('casquette', (0.245, 0.105, 0.235), (0, 1.755, -0.01), CAP, seg=18)
torus('tour', 0.19, 0.03, (0, 1.705, 0.0), CAPL, seg=20, minor=7)
ell('visiere', (0.15, 0.026, 0.11), (0, 1.705, 0.2), CAPL, rot=(0.2, 0, 0), seg=14)
ell('bouton', (0.026, 0.02, 0.026), (0, 1.862, -0.01), CAPL, seg=8)
# le saxophone alto
sweep('bocal', [(0, 1.5, 0.21), (0, 1.5, 0.3), (0, 1.45, 0.375), (0, 1.36, 0.39)], 0.024, BR, r1=0.034, seg=9, sub=4)
link('bec', (0, 1.505, 0.185), (0, 1.5, 0.275), 0.02, 0x2a2430, r1=0.03, seg=8)
sweep('corps', [(0, 1.38, 0.39), (0, 1.1, 0.4), (0, 0.8, 0.405), (0, 0.64, 0.42), (0, 0.56, 0.5), (0, 0.62, 0.605), (0, 0.78, 0.65)], 0.038, BR, r1=0.082, seg=14, sub=5)
place(lathe('pavillon', [(0.075, 0), (0.09, 0.06), (0.125, 0.13), (0.175, 0.175), (0.18, 0.19), (0.16, 0.185), (0.1, 0.12), (0.06, 0.04), (0.001, 0.03)], (0, 0, 0), BR, seg=22), (0, 0.76, 0.645), eul(0.35, 0, 0))
place(torus('levre', 0.176, 0.015, (0, 0, 0), BRL, seg=22, minor=6), Vector((0, 0.76, 0.645)) + eul(0.35, 0, 0) @ Vector((0, 0.185, 0)), eul(0.35, 0, 0))
for j in range(7):
    y = 1.3 - j * 0.085
    cyl('cle', 0.03, 0.018, (0.0, y, 0.452 + j * 0.004), (BRL, CREAM)[j % 2], rot=(PI2, 0, 0), seg=10)
link('tringle', (0.045, 1.33, 0.42), (0.06, 0.66, 0.44), 0.008, BRD, seg=5)
for y in (1.25, 0.9, 0.7):
    torus('bague', 0.05 + (1.3 - y) * 0.03, 0.011, (0, y, 0.402), BRD, seg=12, minor=5)
link('barre', (0, 0.72, 0.43), (0, 0.74, 0.58), 0.012, BRD, seg=5)
sweep('sangle', [(-0.09, 1.38, 0.02), (-0.06, 1.3, 0.24), (0, 1.22, 0.36)], 0.014, RED, seg=6, sub=3)
sweep('sangle', [(0.09, 1.38, 0.02), (0.06, 1.3, 0.24), (0, 1.22, 0.36)], 0.014, RED, seg=6, sub=3)
toy('sax_body', ao=0.45, ao_dist=0.14, edge=0.3)

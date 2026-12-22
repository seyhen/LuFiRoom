"""Les deux fauteuils Adirondack du coin du feu (sarcelle, moutarde) : cinq larges lattes en éventail aux bouts ronds, une assise creusée, de gros
accoudoirs ronds, un coussin et son petit frère, un plaid sur le sarcelle, un livre ouvert et une tasse sur les accoudoirs. Assise vers +z."""
from _toy import *


def build(name, col, k):
    reset()
    L, D = mix(col, 0xffffff, 0.14), mix(col, 0x201820, 0.2)
    th = -0.42
    HB = lambda x, y, z=0.0: Vector((x, 0.3, -0.26)) + eul(th, 0, 0) @ Vector((0, y, z))
    for s in (-1, 1):
        x = s * 0.3
        rbox('pied_av', (0.085, 0.53, 0.1), (x, 0.265, 0.33), col, r=0.03, seg=3)
        place(rbox('flanc', (0.07, 0.11, 1.0), (0, 0, 0), D, r=0.03, seg=2), (x * 0.93, 0.235, -0.1), eul(-0.24, 0, 0))
        place(rbox('montant', (0.07, 0.36, 0.08), (0, 0, 0), D, r=0.028, seg=2), (x * 1.05, 0.4, -0.29), eul(-0.2, 0, 0))
        # l'accoudoir : une palette large, le bout arrondi, une console dessous
        rbox('accoudoir', (0.17, 0.05, 0.72), (x * 1.13, 0.55, 0.02), L, r=0.024, seg=3)
        cyl('bout', 0.106, 0.05, (x * 1.13, 0.55, 0.37), L, seg=20, bevel=0.02)
        place(rbox('console', (0.045, 0.16, 0.12), (0, 0, 0), D, r=0.02, seg=2), (x, 0.46, 0.25), eul(0.5, 0, 0))
        for z in (0.33, -0.2):
            ell('vis', (0.014, 0.008, 0.014), (x * 1.13, 0.576, z), BRASS, seg=8)
    rbox('traverse', (0.6, 0.1, 0.05), (0, 0.29, 0.37), col, r=0.022, seg=2)
    for i in range(5):  # l'assise en creux
        t = i / 4
        z, y = 0.31 - t * 0.54, 0.352 - 0.10 * t - 0.03 * math.sin(t * PI)
        place(rbox('latte', (0.55, 0.036, 0.122), (0, 0, 0), (col, L)[i % 2], r=0.016, seg=2), (0, y, z), eul(-0.05 - 0.25 * t, 0, 0))
    for i, h in enumerate((0.7, 0.82, 0.88, 0.82, 0.7)):
        x = (i - 2) * 0.122
        fan = eul(0, 0, -(i - 2) * 0.075)
        R3 = eul(th, 0, 0) @ fan
        o = HB(0, 0) + Vector((x, 0, 0))
        place(rbox('dos', (0.114, h, 0.04), (0, 0, 0), (L, col)[i % 2], r=0.018, seg=2), o + R3 @ Vector((0, h / 2 - 0.04, 0)), R3)
        place(cyl('dos_b', 0.057, 0.04, (0, 0, 0), (L, col)[i % 2], seg=16, bevel=0.016), o + R3 @ Vector((0, h - 0.04, 0)), R3 @ eul(PI2, 0, 0))
    for y, w in ((0.2, 0.64), (0.56, 0.72)):
        place(rbox('trav', (w, 0.065, 0.045), (0, 0, 0), D, r=0.02, seg=2), HB(0, y, -0.045), eul(th, 0, 0))
    rbox('trav_ar', (0.62, 0.08, 0.05), (0, 0.17, -0.42), D, r=0.02, seg=2)
    # le coussin gonflé, son passepoil, le petit coussin rayé
    RS = eul(-0.17, 0, 0)
    c1, c2 = (CREAM, CREAM_D) if k else (0xf0c25e, 0xd9a441)
    place(rbox('coussin', (0.47, 0.13, 0.47), (0, 0, 0), c1, r=0.06, seg=4), (0, 0.385, 0.04), RS)
    place(rbox('passepoil', (0.482, 0.02, 0.482), (0, 0, 0), c2, r=0.009, seg=1), (0, 0.385, 0.04), RS)
    place(ell('bouton', (0.02, 0.01, 0.02), (0, 0, 0), c2, seg=8), Vector((0, 0.385, 0.04)) + RS @ Vector((0, 0.066, 0)), RS)
    RB = eul(th, 0, 0.12)
    base = HB(0, 0.34, 0.1)
    for j in range(5):
        place(rbox('petit', (0.076, 0.27, 0.115 - abs(j - 2) * 0.012), (0, 0, 0), ((RED, CREAM), (TEAL, CREAM))[k][j % 2], r=0.028, seg=2), base + RB @ Vector(((j - 2) * 0.066, 0, 0)), RB)
    if k:  # un livre ouvert, à l'envers, sur l'accoudoir
        for s in (-1, 1):
            place(rbox('livre', (0.105, 0.014, 0.17), (0, 0, 0), 0x34568a, r=0.006, seg=1), (0.34 + s * 0.045, 0.597, 0.12), eul(0, 0.2, -s * 0.36))
    else:  # une tasse de cacao, un plaid jeté sur le dossier
        lathe('tasse', [(0.001, 0), (0.036, 0), (0.044, 0.02), (0.045, 0.085), (0.036, 0.085), (0.034, 0.07), (0.001, 0.068)], (0.34, 0.575, 0.28), CREAM, seg=16)
        cyl('cacao', 0.036, 0.006, (0.34, 0.644, 0.28), 0x7a4a34, seg=12)
        sweep('anse', [(0.38, 0.645, 0.28), (0.415, 0.64, 0.28), (0.415, 0.6, 0.28), (0.38, 0.597, 0.28)], 0.01, CREAM, seg=6, sub=3)
        for j in range(7):
            u = (j - 3) * 0.048
            c = (PLAID, PLAID, MUST, PLAID, CREAM, PLAID, PLAID)[j]
            RP = eul(th, 0, 0)
            place(rbox('plaid', (0.05, 0.42, 0.03), (0, 0, 0), c, r=0.013, seg=1), HB(u - 0.12, 0.66, 0.04) , RP)
            place(rbox('plaid_h', (0.05, 0.035, 0.1), (0, 0, 0), c, r=0.014, seg=1), HB(u - 0.12, 0.875, 0.0), RP)
            place(ell('gland', (0.015, 0.024, 0.012), (0, 0, 0), CREAM, seg=6), HB(u - 0.12, 0.44, 0.045), RP)
    toy(name, ao=0.5, ao_dist=0.14, edge=0.35)


build('adirondack_teal', 0x35787a, 0)
build('adirondack_mustard', 0xd9a441, 1)

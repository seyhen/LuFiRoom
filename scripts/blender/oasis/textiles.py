"""Les coussins de l'oasis : le coussin d'ikat (cushion_a), le coussin turquoise à fleurs (cushion_b) et le traversin (bolster).
Corps rembourré aux quatre oreilles, bandes ou fleurs en relief de 4 mm, bouton, glands aux coins. Repère : pied à y = 0, centre en (0, 0)."""
from _lib import *

CREAM, TERRA, INDIGO, MUSTARD, TEAL, TEAL_D = 0xefe0bc, 0xb5532c, 0x2a417d, 0xd79a2c, 0x2f8a86, 0x23706c
H = 0.112  # hauteur du corps


def tassel(name, pos, outward, col=MUSTARD):
    """Un gland : tête, collier, jupe qui pend (le long de -y). `outward` : décalage vers l'extérieur du coin."""
    x, y, z = pos
    ell(name + '_t', (0.024, 0.024, 0.024), (x, y, z), col, seg=12)
    torus(name + '_c', 0.017, 0.006, (x + outward[0] * 0.012, y - 0.022, z + outward[1] * 0.012), TERRA, seg=14, minor=5)
    lathe(name + '_j', [(0.0001, -0.075), (0.012, -0.072), (0.026, -0.05), (0.03, -0.02), (0.02, -0.002), (0.0001, 0.0)], (x + outward[0] * 0.016, y - 0.02, z + outward[1] * 0.016), col, seg=12)


def pillow(body_col, paint=None):
    softbox('corps', (0.58, H, 0.58), (0, H / 2, 0), body_col, 0.05, paint=paint)
    if 0:
        rbox('corps', (0.58, H, 0.58), (0, H / 2, 0), body_col, r=0.05, seg=5)
    for x in (-1, 1):
        for z in (-1, 1):
            ell('oreille', (0.052, 0.047, 0.052), (x * 0.285, 0.056, z * 0.285), body_col, seg=14)
            tassel(f'gland{x}{z}', (x * 0.318, 0.056, z * 0.318), (x, z))
    ell('bouton', (0.032, 0.018, 0.032), (0, H + 0.002, 0), MUSTARD, seg=14)
    torus('creux', 0.052, 0.009, (0, H - 0.002, 0), body_col, seg=24, minor=6)


def cushion_a():
    reset()
    def ikat(x, y, z):
        t = ((z + 0.31 + math.sin(x * 21) * 0.012) / 0.62) % 1
        return TERRA if t < 0.2 else CREAM if t < 0.3 else INDIGO if t < 0.52 else CREAM if t < 0.62 else MUSTARD if t < 0.84 else CREAM
    pillow(CREAM, ikat)
    kinds(corps='fabric', oreille='fabric', bande='fabric', filet='fabric', creux='fabric', bouton='fabric', gland='fabric')
    return save('cushion_a', bake=BK(256))


def cushion_b():
    reset()
    pillow(TEAL)
    for gx in range(-2, 3):
        for gz in range(-2, 3):
            if (gx + gz) % 2:
                continue
            x, z = gx * 0.1, gz * 0.1
            for k in range(5):
                a = math.tau * k / 5 + gx
                ell('petale', (0.016, 0.0055, 0.011), (x + 0.017 * math.cos(a), H + 0.002, z + 0.017 * math.sin(a)), CREAM, rot=(0, -a, 0), seg=8)
            ell('coeur', (0.012, 0.007, 0.012), (x, H + 0.006, z), MUSTARD, seg=8)
    kinds(corps='fabric', oreille='fabric', petale='fabric', coeur='fabric', creux='fabric', bouton='fabric', gland='fabric')
    return save('cushion_b', bake=BK(256))


def bolster():
    reset()
    R, Y = 0.1, 0.1
    # le corps le long de x : un boudin bombé turquoise, deux bouts froncés terre cuite, ligatures moutarde, glands
    prof = [(0.0001, -0.285), (0.07, -0.28), (0.1, -0.255), (0.108, -0.2), (0.108, 0.2), (0.1, 0.255), (0.07, 0.28), (0.0001, 0.285)]
    lathe('corps', prof, (0, Y, 0), TEAL, rot=(0, 0, math.pi / 2), seg=28)
    for s in (-1, 1):
        lathe('bout', [(0.0001, 0.0), (0.095, 0.0), (0.075, 0.03), (0.05, 0.075), (0.036, 0.1), (0.0001, 0.1)], (s * 0.265, Y, 0), TERRA, rot=(0, 0, -s * math.pi / 2), seg=20)
        torus('ligature', 0.09, 0.011, (s * 0.268, Y, 0), MUSTARD, rot=(0, 0, math.pi / 2), seg=26, minor=6)
        ell('gland_t', (0.03, 0.03, 0.03), (s * 0.385, Y, 0), MUSTARD, seg=12)
        lathe('gland_j', [(0.0001, 0.0), (0.012, 0.004), (0.028, 0.03), (0.03, 0.06), (0.0001, 0.075)], (s * 0.39, Y, 0), MUSTARD, rot=(0, 0, -s * math.pi / 2), seg=12)
    # des fleurs crème sur le dessus et les flancs
    for i, x in enumerate((-0.17, -0.06, 0.06, 0.17)):
        for t in (-0.9, 0.0, 0.9):
            tt = t + (0.3 if i % 2 else -0.1)
            n = (0, math.cos(tt), math.sin(tt))
            cen = (x, Y + 0.108 * n[1], 0.108 * n[2])
            for k in range(5):
                a = math.tau * k / 5
                ell('petale', (0.019, 0.006, 0.013), (cen[0] + 0.015 * math.cos(a), cen[1] + 0.003 * n[1] - 0.015 * math.sin(a) * n[2] * 0, cen[2]), CREAM, rot=(tt, 0, 0), seg=8)
            ell('coeur', (0.013, 0.008, 0.013), (cen[0], cen[1] + 0.005 * n[1], cen[2] + 0.005 * n[2]), MUSTARD, rot=(tt, 0, 0), seg=8)
    kinds(corps='fabric', bout='fabric', ligature='fabric', gland='fabric', petale='fabric', coeur='fabric')
    return save('bolster', bake=BK(256))


if __name__ == '__main__':
    print(cushion_a())
    print(cushion_b())
    print(bolster())

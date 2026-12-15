"""L'oud de l'oasis (repère de la caisse : x le long de l'instrument, y la normale de la table, manche vers -x) : deux coques en douelles de deux bois,
table d'épicéa qui déborde, chevalet, manche à touche d'ébène, sillet, cheviller coudé et dix chevilles. Rosaces et cordes restent dans le TSX.
oudcushion : le long coussin d'ikat, son petit coussin turquoise à fleurs et la plume d'aigle (pied du coussin à y = 0)."""
from _lib import *

RIB = [0xa8602a, 0xc98644, 0x8a4a20, 0xd9a060]
LIGHT, SOUND, EBONY, BONE = 0xd9a866, 0xe9c488, 0x1f130c, 0xf0e6cc
CREAM, TERRA, INDIGO, MUSTARD, TEAL = 0xefe0bc, 0xb5532c, 0x2a417d, 0xd79a2c, 0x2f8a86


def bowl(name, cx, rx, ry, rz):
    o = ell(name, (1, 1, 1), (cx, 0, 0), RIB[0], seg=48, kind='wood_v')
    for v in o.data.vertices:
        if v.co.z > 0:
            v.co.z = 0
    squash(o, rx, rz, ry)
    paint_obj(o, lambda x, y, z: RIB[int((math.atan2(z, x) + math.pi) / math.tau * 24) % 4])
    return o


def disc(name, rx, rz, th, pos, color, kind=None):
    o = cyl(name, 1, th, pos, color, seg=40, kind=kind)
    return squash(o, rx, rz, 1)


def oud():
    reset()
    bowl('coque', 0.04, 0.2, 0.11, 0.164)
    bowl('coque', -0.1, 0.138, 0.095, 0.118)
    disc('table', 0.208, 0.172, 0.012, (0.04, 0.006, 0), SOUND, 'wood')
    disc('table', 0.146, 0.126, 0.011, (-0.1, 0.0055, 0), SOUND, 'wood')
    rbox('table', (0.16, 0.009, 0.2), (-0.03, 0.0045, 0), SOUND, r=0.004, seg=2, kind='wood')
    # liseré d'ébène autour de la grande table
    t = torus('filet', 1, 0.004, (0.04, 0.013, 0), EBONY, seg=48, minor=5)
    squash(t, 0.196, 0.16, 1)
    rbox('chevalet', (0.018, 0.016, 0.13), (0.15, 0.022, 0), LIGHT, r=0.006, seg=3, kind='wood')
    rbox('protection', (0.12, 0.003, 0.08), (0.075, 0.0165, 0), BONE, r=0.001, seg=2)
    rbox('manche', (0.3, 0.03, 0.062), (-0.33, 0.016, 0), LIGHT, r=0.01, seg=3, kind='wood')
    rbox('touche', (0.34, 0.008, 0.058), (-0.3, 0.035, 0), EBONY, r=0.003, seg=2)
    rbox('sillet', (0.008, 0.012, 0.058), (-0.468, 0.04, 0), BONE, r=0.002, seg=2)
    th = math.pi + 0.8
    c, s = math.cos(th), math.sin(th)
    def G(p):
        return (-0.47 + p[0] * c - p[1] * s, 0.02 + p[0] * s + p[1] * c, p[2])
    rbox('cheviller', (0.19, 0.036, 0.08), G((0.09, 0, 0)), LIGHT, r=0.012, seg=3, rot=(0, 0, th), kind='wood')
    rbox('cheviller_t', (0.17, 0.004, 0.05), G((0.09, 0.019, 0)), EBONY, r=0.002, seg=2, rot=(0, 0, th))
    for i, x in enumerate((0.03, 0.07, 0.11, 0.15)):
        for sg in (-1, 1):
            y = 0.006 if i % 2 else -0.006
            cyl('cheville', 0.009, 0.05, G((x, y, sg * 0.056)), EBONY, rot=(math.pi / 2, 0, th), seg=8)
            ell('cheville_t', (0.02, 0.013, 0.013), G((x, y, sg * 0.082)), LIGHT, rot=(0, 0, th), seg=10)
    ell('volute', (0.042, 0.028, 0.042), G((0.2, 0, 0)), LIGHT, rot=(0, 0, th), seg=14)
    kinds(coque='wood_v', manche='wood', cheviller='wood', cheville_t='wood', volute='wood', touche='wood')
    return save('oud', bake=BK(256))


def small_pillow():
    return None


def oudcushion():
    reset()
    H, Lx, Wz = 0.2, 1.9, 0.78
    def ikat(x, y, z):
        return [TERRA, CREAM, INDIGO, CREAM, MUSTARD, CREAM][int((x + 1.0 + math.sin(z * 17) * 0.015) / 0.16) % 6]
    softbox('coussin', (Lx, H, Wz), (0, H / 2, 0), CREAM, 0.085, n=48, paint=ikat)
    for sx in (-1, 1):
        for sz in (-1, 1):
            ell('oreille', (0.07, 0.075, 0.07), (sx * 0.93, 0.085, sz * 0.36), CREAM, seg=14)
            x, z = sx * 1.0, sz * 0.43
            ell('gland_t', (0.035, 0.035, 0.035), (x, 0.06, z), MUSTARD, seg=12)
            lathe('gland_j', [(0.0001, -0.1), (0.018, -0.09), (0.034, -0.06), (0.036, -0.02), (0.0001, 0.0)], (x + sx * 0.02, 0.05, z + sz * 0.02), MUSTARD, seg=12)
            torus('gland_c', 0.024, 0.008, (x + sx * 0.008, 0.02, z + sz * 0.008), TERRA, seg=14, minor=5)
    # le petit coussin turquoise à fleurs, calé derrière
    def flowers(x, y, z):
        gx, gz = round(x / 0.09), round(z / 0.09)
        d = math.hypot(x - gx * 0.09, z - gz * 0.09)
        return (MUSTARD if d < 0.012 else CREAM) if (gx + gz) % 2 == 0 and d < 0.026 else TEAL
    softbox('petit', (0.46, 0.11, 0.36), (0.62, 0.115, -0.42), TEAL, 0.045, n=30, paint=flowers, rot=(0.18, 0.4, 0))
    for sx in (-1, 1):
        for sz in (-1, 1):
            ell('petit_o', (0.04, 0.04, 0.04), (0.62 + sx * 0.2, 0.12, -0.42 + sz * 0.15), TEAL, seg=10)
    # la plume d'aigle devant l'oud : tige d'os, barbes, bande sombre
    cyl('plume_t', 0.005, 0.2, (0.3, 0.206, 0.34), BONE, rot=(0, 0.6, math.pi / 2), seg=6)
    ell('plume', (0.12, 0.005, 0.034), (0.28, 0.207, 0.335), 0xefe6d0, rot=(0, 0.6, 0), seg=10)
    ell('plume_b', (0.05, 0.006, 0.035), (0.22, 0.2075, 0.322), 0x5c4430, rot=(0, 0.6, 0), seg=10)
    kinds(coussin='fabric', oreille='fabric', gland='fabric', petit='fabric')
    return save('oudcushion', bake=BK(256))


if __name__ == '__main__':
    print(oud())
    print(oudcushion())

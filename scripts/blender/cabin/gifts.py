"""Les paquets au pied du sapin : papier, ruban croisé en relief, pois ou rayures, nœud à deux boucles, queues, une étiquette. Origine : le milieu du groupe (-1.4, 0, 2.3)."""
from _lib import *
reset()
OX, OZ = -1.4, 2.3
GIFTS = [
    (-0.98, 1.52, 0.42, 0.24, 0.42, 0.35, 0xd9506a, 0xfff3dc, 'dots'),
    (-1.1, 2.2, 0.5, 0.22, 0.36, -0.25, 0x7fbf9e, 0xd9506a, None),
    (-0.85, 2.88, 0.26, 0.22, 0.26, 0.45, 0xf6d071, 0xd9506a, 'stripes'),
    (-1.62, 2.78, 0.34, 0.24, 0.34, 0.12, 0x4fb0bf, 0xf6d071, None),
    (-2.7, 2.9, 0.3, 0.22, 0.26, -0.4, 0xfff4e6, 0xd9506a, 'dots'),
]
for gi, (x, z, w, h, d, r, paper, rib, pat) in enumerate(GIFTS):
    x, z = x - OX, z - OZ
    c, s = math.cos(r), math.sin(r)
    at = lambda ox, oy, oz: (x + ox * c + oz * s, oy, z - ox * s + oz * c)
    rbox('papier', (w, h, d), at(0, h / 2, 0), paper, r=0.035, rot=(0, r, 0), seg=4)
    rbox('ruban_x', (0.052, h + 0.012, d + 0.012), at(0, h / 2, 0), rib, r=0.012, rot=(0, r, 0), seg=2)
    rbox('ruban_z', (w + 0.012, h + 0.02, 0.052), at(0, h / 2, 0), rib, r=0.012, rot=(0, r, 0), seg=2)
    if pat == 'stripes':
        for fy in (0.3, 0.62):
            rbox('rayure', (w + 0.01, 0.03, d + 0.01), at(0, h * fy, 0), rib, r=0.012, rot=(0, r, 0), seg=2)
    if pat == 'dots':
        for ox in (-0.13, 0.13, 0.0):
            for oy in (0.07, 0.16):
                if abs(ox) < 0.045 or oy > h - 0.03:
                    continue
                if abs(ox) < w / 2 - 0.03:
                    ell('pois', (0.022, 0.022, 0.009), at(ox, oy, d / 2), rib, rot=(0, r, 0), seg=10)
        for oz in (-0.12, 0.12):
            ell('pois', (0.009, 0.022, 0.022), at(w / 2, 0.12, oz), rib, rot=(0, r, 0), seg=10)
        for (ox, oz) in ((-0.12, -0.1), (0.12, 0.1), (0.12, -0.1), (-0.12, 0.1)):
            ell('pois', (0.022, 0.009, 0.022), at(ox, h + 0.004, oz), rib, rot=(0, r, 0), seg=10)
    # le nœud : deux boucles, le centre, deux queues
    for sg in (-1, 1):
        torus('boucle', 0.05, 0.016, at(sg * 0.05, h + 0.05, 0), rib, rot=(PI2, r, sg * 0.0), seg=14, minor=6)
        rbox('queue', (0.034, 0.008, 0.12), at(sg * 0.04, h + 0.012, 0.07), rib, r=0.003, rot=(0, r - sg * 0.5, 0), seg=1)
    ell('noeud', (0.036, 0.03, 0.036), at(0, h + 0.03, 0), rib, seg=12)
    if gi == 1:
        rbox('etiquette', (0.075, 0.055, 0.008), at(0.0, h * 0.5, d / 2 + 0.03), 0xfff7ef, r=0.003, rot=(0, r, 0.12), seg=1)
        cyl('ficelle', 0.003, 0.05, at(0.0, h * 0.5 + 0.04, d / 2 + 0.012), 0xb8475d, rot=(0.3, r, 0))
save('gifts', bake=256, normal=0.4, pattern=0.2)

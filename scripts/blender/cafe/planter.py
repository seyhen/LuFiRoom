"""La jardinière de chêne, deuxième passe : caisse massive à parois épaisses, gros filet moutarde, pieds de fer ronds, grosse sangle, cailloux
gras, d'une seule peau fondue. Deux longueurs (planter.glb 1,1 ; planter_s.glb 0,9). Le feuillage et les chardons restent dans StreetProps.tsx.
Pied au sol, longueur sur x, le devant regarde +z ; la terre arrive à 0,29."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

OAK, OAK_L, IRON, MUST, SOIL, STEEL = 0xd18040, 0xe0985a, 0x2a2a38, 0xf2b93a, 0x5a4030, 0xc4cddc


def planter(L, name):
    reset()
    d, h, t = 0.38, 0.34, 0.06
    y0 = 0.09
    ytop = y0 + h - 0.1
    for s in (-1, 1):
        rbox('pied', (0.1, 0.09, d - 0.06), (s * (L / 2 - 0.12), 0.045, 0), IRON, r=0.035, seg=3, kind='metal')
    rbox('fond', (L, t, d), (0, y0, 0), OAK, r=0.025, seg=3, kind='wood')
    for z in (d / 2 - t / 2, -d / 2 + t / 2):
        rbox('flanc', (L, ytop - y0, t), (0, (ytop + y0) / 2, z), OAK_L, r=0.03, seg=3, kind='wood')
    for s in (-1, 1):
        rbox('bout', (t, ytop - y0, d - t * 2 + 0.02), (s * (L / 2 - t / 2), (ytop + y0) / 2, 0), OAK, r=0.03, seg=3, kind='wood')
    for z in (d / 2, -d / 2):
        rbox('filet', (L + 0.03, 0.05, 0.08), (0, ytop, z), MUST, r=0.025, seg=3)
    for s in (-1, 1):
        rbox('filet-bout', (0.08, 0.05, d - 0.02), (s * (L / 2 + 0.005), ytop, 0), MUST, r=0.025, seg=3)
        rbox('sangle', (0.08, ytop - y0 + 0.03, 0.03), (s * (L / 2 - 0.15), (ytop + y0) / 2, d / 2 + 0.005), IRON, r=0.012, seg=2)
    rbox('terre', (L - t * 2, 0.07, d - t * 2), (0, h - 0.07, 0), SOIL, r=0.02, seg=3)
    for x, z, r, c in ((-L / 2 + 0.2, -0.07, 0.045, 0x8e94b0), (-L / 2 + 0.3, 0.0, 0.03, 0xb0b6c8), (L / 2 - 0.2, 0.04, 0.05, 0x8e94b0)):
        ball('caillou', r, (x, h - 0.03, z), c, seg=10, sy=0.65)
    # un panneau en relief, clair, sur chaque grand côté (devant et derrière)
    for z in (d / 2 + 0.012, -d / 2 - 0.012):
        rbox('panneau', (L - 0.34, ytop - y0 - 0.1, 0.03), (0, (ytop + y0) / 2, z), 0xe9b074, r=0.02, seg=3, kind='wood')
    # deux petites anses de fer sur les bouts, un bourrelet de mousse sur le bord de la terre
    for s in (-1, 1):
        sweep('anse', [(s * (L / 2 + 0.01), ytop - 0.02, -0.08), (s * (L / 2 + 0.07), ytop - 0.04, -0.07), (s * (L / 2 + 0.08), ytop - 0.1, 0), (s * (L / 2 + 0.07), ytop - 0.04, 0.07), (s * (L / 2 + 0.01), ytop - 0.02, 0.08)], 0.016, IRON, seg=8, sub=4, kind='metal')
    for x in (-L / 2 + 0.08, L / 2 - 0.1):
        ball('mousse', 0.06, (x, h - 0.03, d / 2 - 0.1), 0x58a85a, seg=8, sy=0.5)
    n = export(os.path.join(OUT, name), bake=BAKE)
    print(name, n, 'faces')


planter(1.1, 'planter.glb')
planter(0.9, 'planter_s.glb')

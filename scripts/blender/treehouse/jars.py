"""Les lanternes en bocal (repère de JarLanterns.tsx, avant l'échelle JAR_S : le dessous de la panne à l'origine). Ce qui ne luit pas :
les ficelles et leurs nœuds sur la panne, l'épaule de laiton, la bague vissée et son couvercle, l'anse de fil de fer, le fond épais
de verre dépoli, des coulures de cire figées. Le verre, les bougies (leur cire luit le soir) et les flammes restent dans le TSX."""
from _lib import *
reset()
JARS = [(-0.32, 0.36, 1.0), (0.02, 0.5, 1.15), (0.3, 0.26, 0.9)]
JR, JH = 0.068, 0.17
LID = 0xc89a52
for jx, drop, s in JARS:
    y = -drop - JH * s
    # la ficelle torse (deux brins), son nœud en boule autour de la panne
    tube('ficelle', [(jx, 0.0, 0), (jx + 0.004, -drop / 2, 0.003), (jx, -drop + 0.03, 0)], 0.008, TWINE, seg=6)
    torus('noeud', 0.08, 0.013, (jx, 0.07, 0), TWINE, rot=(0, 0, PI2), seg=18, minor=6, kind='knit')
    ell('noeud_boule', (0.022, 0.018, 0.022), (jx, -0.012, 0), TWINE, seg=10, kind='knit')
    g = Grp((jx, y, 0))
    P = lambda v: g.p((v[0] * s, v[1] * s, v[2] * s))
    cyl('bague', JR * 0.86 * s, 0.032 * s, P((0, JH + 0.035, 0)), LID, seg=24, bevel=0.004, kind='metal')
    for k in range(3):
        torus('filet', JR * 0.87 * s, 0.003 * s, P((0, JH + 0.025 + k * 0.009, 0)), 0xb08440, rot=(0, 0, 0), seg=24, minor=4)
    cyl('couvercle', JR * 0.6 * s, 0.036 * s, P((0, JH + 0.038, 0)), IRON, seg=20, bevel=0.004, kind='metal')
    # les trous d'aération du couvercle
    for k in range(5):
        a = k * 1.2566
        cyl('aeration', 0.006 * s, 0.004, P((math.cos(a) * 0.022, JH + 0.0565, math.sin(a) * 0.022)), 0x2a2420, seg=8)
    tube('anse', [P((math.cos(t) * JR * 0.88, JH + 0.045 + math.sin(t) * JR * 0.88, 0)) for t in [i / 12 * PI for i in range(13)]], 0.008 * s, IRON, seg=6)
    for k in (-1, 1):
        ell('oeillet', (0.012 * s, 0.012 * s, 0.012 * s), P((k * JR * 0.88, JH + 0.045, 0)), IRON, seg=8)
    cyl('fond', JR * s, 0.016 * s, P((0, 0.008, 0)), 0xe6e0c8, seg=24, bevel=0.004)
    # une coulure de cire au fond du bocal
    ell('coulure', (0.03 * s, 0.006 * s, 0.022 * s), P((0.02, 0.018, 0.01)), 0xfff1d8, seg=10)
finish('jars', 128)

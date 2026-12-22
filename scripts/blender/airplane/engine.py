"""Le réacteur sous l'aile, vu par les hublots et autour de la cabine (repère : le centre de la nacelle à l'origine, son axe le long de x,
l'entrée d'air vers +x ; Wing.tsx le pose et le retourne en miroir pour l'aile droite) : la nacelle renflée et lisse, la lèvre d'entrée
d'aluminium poli, un bandeau corail et un liseré indigo, la trappe d'inverseur, la tuyère et son cône d'échappement, le pylône caréné
qui monte à l'aile et son carénage arrière. La soufflante (qui tourne) et son flou restent dans le TSX."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

WHITE, WHITE_D, LIP, INLET, CORAL, INDIGO, NOZ, CONE = 0xe6eaf2, 0xd0d6e2, 0xdfe4ec, 0x3a4258, 0xf09a86, 0x6d7fd8, 0x9aa2b6, 0xb7bfd2
reset()
k = mark()
lathe('nacelle', [(0.42, 1.26), (0.5, 1.33), (0.56, 1.24), (0.58, 0.9), (0.56, 0.4), (0.5, 0.0), (0.44, -0.4), (0.38, -0.62), (0.36, -0.64), (0.33, -0.62), (0.33, 0.9), (0.42, 1.1)], (0, 0, 0), WHITE, seg=48, kind='metal')
torus('levre', 0.46, 0.05, (0, 1.3, 0), LIP, seg=48, minor=12, kind='metal')
cyl('gorge', 0.44, 0.3, (0, 1.0, 0), INLET, seg=40)
cyl('bandeau', 0.572, 0.12, (0, 0.62, 0), CORAL, r_top=0.578, seg=48)
cyl('liseré', 0.58, 0.03, (0, 0.52, 0), INDIGO, seg=48)
lathe('tuyere', [(0.0001, -0.6), (0.33, -0.6), (0.3, -0.78), (0.26, -0.86), (0.0001, -0.86)], (0, 0, 0), NOZ, seg=36, kind='metal')
lathe('cone', [(0.0001, -0.8), (0.2, -0.8), (0.17, -0.95), (0.09, -1.08), (0.0001, -1.12)], (0, 0, 0), CONE, seg=32, kind='metal')
group(k, Rz(-math.pi / 2))
# la trappe de l'inverseur : une ligne de joint et deux charnières
for z in (-1, 1):
    rbox('joint', (0.5, 0.02, 0.02), (-0.1, 0.0, z * 0.57), WHITE_D, r=0.008, seg=2)
# le pylône : un mât caréné qui monte vers l'aile, son carénage arrière en fuseau
rbox('pylone', (1.5, 0.5, 0.2), (-0.55, 0.5, 0), WHITE, r=0.09, seg=5, kind='metal')
ell('pylone_ar', (0.55, 0.12, 0.1), (-1.35, 0.62, 0), WHITE_D, seg=24)
rbox('pylone_b', (1.3, 0.04, 0.21), (-0.5, 0.34, 0), INDIGO, r=0.018, seg=3)
save('engine', bake=512, normal=0.3, pattern=0.2)

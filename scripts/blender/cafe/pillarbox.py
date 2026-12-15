"""La boîte aux lettres (moteur v3) : fût de fonte rouge vif, moulures, coiffe bombée à couronne de perles, fente à rebord, écusson de
laiton et son anneau, plaque crème, affichette. Métal brossé, ombres cuites. Pied au sol, fente vers +z."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

RED, RED_L, DARK, MUST, SOOT, CREAM = 0xe0242e, 0xf0485a, 0x8a1420, 0xf2b93a, 0x15101a, 0xfff3dc
reset()
prof = [(0.0001, 0), (0.33, 0), (0.34, 0.02), (0.34, 0.07), (0.31, 0.11), (0.29, 0.16), (0.28, 0.25), (0.285, 0.5), (0.29, 0.8), (0.295, 0.92),
        (0.32, 0.96), (0.335, 1.0), (0.325, 1.05), (0.3, 1.075)]
for i in range(1, 9):
    t = i / 8 * math.pi / 2
    prof.append((0.3 * math.cos(t), 1.075 + 0.17 * math.sin(t)))
lathe('fut', prof, (0, 0, 0), RED, seg=40, bevel=0.01, kind='metal')
band('bague-pied', 0.3, 0.04, 0.13, DARK, seg=32, minor=8)
band('bague-coiffe', 0.33, 0.032, 1.01, DARK, seg=32, minor=8)
# la couronne de perles autour de la coiffe
for i in range(16):
    a = i / 16 * math.tau
    ball('perle', 0.03, (math.cos(a) * 0.318, 1.07, math.sin(a) * 0.318), MUST, seg=8)
cyl('bouton-pied', 0.09, 0.05, (0, 1.265, 0), RED_L, seg=16, bevel=0.015, kind='metal')
ball('bouton', 0.07, (0, 1.31, 0), MUST, seg=14)
# les deux nervures verticales de fonte qui encadrent la face
for s in (-1, 1):
    link('nervure', (s * 0.16, 0.2, 0.235), (s * 0.15, 0.9, 0.245), 0.03, DARK, seg=8)
rbox('fente-cadre', (0.46, 0.18, 0.06), (0, 0.82, 0.275), DARK, r=0.05, seg=4)
rbox('fente', (0.38, 0.09, 0.07), (0, 0.82, 0.288), 0x07060a, r=0.04, seg=4)
rbox('rebord', (0.46, 0.05, 0.1), (0, 0.915, 0.28), RED_L, r=0.025, seg=3)
cyl('ecusson', 0.1, 0.05, (0, 0.52, 0.275), MUST, rot=(math.pi / 2, 0, 0), seg=24, bevel=0.015, kind='metal')
torus('ecusson-anneau', 0.115, 0.02, (0, 0.52, 0.285), MUST, rot=(math.pi / 2, 0, 0), seg=24, minor=6)
ball('ecusson-centre', 0.045, (0, 0.52, 0.305), 0xffd870, seg=10)
rbox('plaque', (0.26, 0.1, 0.05), (0, 0.33, 0.275), CREAM, r=0.03, seg=3)
n = export(os.path.join(OUT, 'pillarbox.glb'), bake=BAKE)
print('pillarbox', n, 'faces')

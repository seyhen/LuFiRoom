"""La poubelle de rue (moteur v3) : fût de tôle verte à côtes, deux cercles jaunes, couvercle bombé à anse en arceau, charnière, trappe
à fente, pastille de recyclage, journal. Matière métal, ombres cuites. Pied au sol, trappe vers +z."""
import math
from _street import *
BAKE = int(os.environ.get('BAKE', '0'))

GREEN, GREEN_L, MUST, SOOT, CREAM, TEAL = 0x23865f, 0x3fae7e, 0xf2b93a, 0x15101a, 0xfff3dc, 0x37a3b5
reset()
body = [(0.0001, 0), (0.22, 0), (0.24, 0.02), (0.262, 0.07), (0.255, 0.1), (0.255, 0.25), (0.27, 0.45), (0.285, 0.68), (0.295, 0.73), (0.28, 0.745), (0.0001, 0.745)]
lathe('fut', body, (0, 0, 0), GREEN, seg=36, bevel=0.01, kind='metal')
for y, r in ((0.22, 0.262), (0.52, 0.275)):
    band('cercle', r, 0.034, y, MUST, seg=36, minor=8)
lid = [(0.0001, 0.73), (0.31, 0.73), (0.33, 0.75), (0.33, 0.79), (0.3, 0.83), (0.26, 0.86), (0.18, 0.93), (0.09, 0.97), (0.0001, 0.985)]
lathe('couvercle', lid, (0, 0, 0), GREEN_L, seg=36, bevel=0.01, kind='metal')
# l'anse en arceau du couvercle
sweep('anse', [(-0.13, 0.96, 0), (-0.12, 1.07, 0), (0, 1.12, 0), (0.12, 1.07, 0), (0.13, 0.96, 0)], 0.026, MUST, seg=8, sub=5, kind='metal')
rbox('cadre-trappe', (0.38, 0.2, 0.05), (0.0, 0.56, 0.255), MUST, r=0.05, seg=4, kind='metal')
rbox('fente', (0.26, 0.07, 0.06), (0.0, 0.56, 0.272), SOOT, r=0.034, seg=4)
rbox('rabat', (0.3, 0.05, 0.07), (0.0, 0.63, 0.272), GREEN_L, r=0.024, seg=4)
rbox('charniere', (0.2, 0.06, 0.05), (0, 0.78, -0.3), MUST, r=0.02, seg=3)
place(cyl('pastille', 0.075, 0.03, (0, 0, 0), TEAL, seg=18), (-0.14, 0.3, 0.226), rot_to((-0.5, 0, 0.866)))
place(torus('pastille-anneau', 0.045, 0.014, (0, 0, 0), CREAM, seg=16, minor=6), (-0.14 - 0.5 * 0.02, 0.3, 0.226 + 0.866 * 0.02), rot_to((-0.5, 0, 0.866)))
paper = rbox('journal', (0.2, 0.26, 0.05), (0, 0, 0), CREAM, r=0.025, seg=3, kind='fabric')
place(paper, (-0.1, 1.0, 0.06), eul(-0.45, -0.3, 0.2))
paper2 = rbox('journal-2', (0.18, 0.24, 0.045), (0, 0, 0), 0xf0e4c8, r=0.022, seg=3, kind='fabric')
place(paper2, (-0.04, 1.0, 0.1), eul(-0.35, 0.1, -0.15))
n = export(os.path.join(OUT, 'bin.glb'), bake=BAKE)
print('bin', n, 'faces')

"""Le vélo de ville qui dort contre le mur de l'izakaya : cadre en losange sarcelle à gros nœuds, fourche, deux roues à pneu gras, jante d'acier et rayons,
garde-boue, selle de cuir sur rails, guidon à poignées, sonnette et lampe de laiton, porte-bagages à sangle rouge, panier de fil avec un sac kraft,
une baguette et deux poireaux, parapluie rouge plié pendu au guidon, béquille. Repère du TSX : vélo vers +z, pied au sol, roues à z = ±0,55 (le TSX l'incline de 0,1)."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
TEAL, TEAL_L, STEEL, STEEL_D, IRON, TIRE, LEATHER, BRASS, YELLOW, RED, CREAM = 0x2f9a98, 0x5cc4c0, 0xa5b0c2, 0x4b5568, 0x2c2838, 0x1b1824, 0x4e3128, 0xf2b93a, 0xf2c04a, 0xd6334f, 0xf0e6d0
KRAFT, BAG, LEEK, SCAL = 0xc9a878, 0xd9a45a, 0xeef3d8, 0x6fcf6a
reset()
R, F, BB, S, H, Hb = (0, 0.38, -0.55), (0, 0.38, 0.55), (0, 0.32, -0.08), (0, 0.93, -0.3), (0, 0.98, 0.42), (0, 0.78, 0.46)


def wheel(z):
    torus('pneu', 0.355, 0.04, (0, 0.38, z), TIRE, rot=(0, 0, math.pi / 2), seg=32, minor=10)
    torus('jante', 0.315, 0.014, (0, 0.38, z), STEEL, rot=(0, 0, math.pi / 2), seg=32, minor=8, kind='metal')
    for i in range(8):
        a = i / 8 * math.pi
        link('rayon', (0, 0.38 + 0.3 * math.cos(a), z + 0.3 * math.sin(a)), (0, 0.38 - 0.3 * math.cos(a), z - 0.3 * math.sin(a)), 0.006, STEEL, seg=5)
    cyl('moyeu', 0.04, 0.1, (0, 0.38, z), STEEL, rot=(0, 0, math.pi / 2), seg=12, bevel=0.01, kind='metal')
    # le garde-boue : un arc de gouttière au-dessus de la roue, large
    pts = [(0, 0.38 + 0.4 * math.sin(math.radians(a)), z + 0.4 * math.cos(math.radians(a))) for a in range(20, 161, 20)]
    sweep('garde-boue', pts, 0.024, TEAL, seg=8, sub=3, kind='metal')


wheel(-0.55)
wheel(0.55)
# le cadre en losange : gros tubes, nœuds ronds
for a, b, r, c in ((BB, R, 0.02, TEAL), (BB, S, 0.02, TEAL), (S, R, 0.015, TEAL), (BB, Hb, 0.025, TEAL), (S, H, 0.02, TEAL), (Hb, H, 0.024, TEAL)):
    link('tube', a, b, r, c, seg=10)
for p in (BB, S, H, Hb, R):
    ball('noeud', 0.03, p, TEAL_L, seg=10)
link('fourche', Hb, F, 0.016, STEEL, seg=8)
link('tige', (0, 0.93, -0.3), (0, 1.04, -0.32), 0.014, STEEL, seg=8)
# la selle de cuir : coque, nez, rails
ell('selle', (0.08, 0.03, 0.12), (0, 1.07, -0.35), LEATHER, seg=18, kind='leather')
ell('selle-nez', (0.045, 0.026, 0.07), (0, 1.07, -0.24), LEATHER, seg=12, kind='leather')
for sx in (-1, 1):
    link('rail', (sx * 0.03, 1.04, -0.45), (sx * 0.03, 1.04, -0.26), 0.005, STEEL_D, seg=5)
    ball('rivet', 0.008, (sx * 0.014, 1.095, -0.27), BRASS, seg=6)
# le pédalier : plateau, manivelle, pédale ; la chaîne le long du tube
cyl('plateau', 0.075, 0.015, (-0.045, 0.32, -0.08), STEEL, rot=(0, 0, math.pi / 2), seg=16, bevel=0.004, kind='metal')
link('manivelle', (-0.05, 0.32, -0.08), (-0.05, 0.22, -0.02), 0.011, STEEL_D, seg=6)
rbox('pedale', (0.1, 0.02, 0.05), (-0.1, 0.22, -0.02), IRON, r=0.008, seg=2)
link('chaine', (-0.035, 0.32, -0.1), (-0.035, 0.38, -0.55), 0.005, IRON, seg=5)
# le guidon : potence, barre, poignées, levier, sonnette, lampe de laiton
link('potence', H, (0, 1.07, 0.44), 0.014, STEEL, seg=8)
cyl('guidon', 0.013, 0.5, (0, 1.07, 0.46), STEEL, rot=(0, 0, math.pi / 2), seg=8, bevel=0.003, kind='metal')
for sx in (-1, 1):
    cyl('poignee', 0.02, 0.1, (sx * 0.24, 1.07, 0.46), IRON, rot=(0, 0, math.pi / 2), seg=10, bevel=0.007)
ell('sonnette', (0.034, 0.025, 0.034), (0.08, 1.1, 0.46), BRASS, seg=12)
cyl('lampe', 0.048, 0.085, (0, 0.86, 0.6), BRASS, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.012, kind='metal')
cyl('lampe-verre', 0.038, 0.012, (0, 0.86, 0.65), YELLOW, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.003)
# le porte-bagages arrière et sa sangle ; la béquille
rbox('porte-bagages', (0.16, 0.015, 0.3), (0, 0.84, -0.6), STEEL_D, r=0.006, kind='metal')
link('jambe', (0.06, 0.84, -0.6), (0.06, 0.4, -0.55), 0.007, STEEL_D, seg=5)
link('jambe', (-0.06, 0.84, -0.6), (-0.06, 0.4, -0.55), 0.007, STEEL_D, seg=5)
rbox('sangle', (0.14, 0.04, 0.32), (0, 0.865, -0.6), RED, r=0.012, kind='fabric')
link('bequille', (0, 0.32, -0.3), (0.1, 0.0, -0.22), 0.008, STEEL_D, seg=6)
# le panier de fil : fond, quatorze fils, deux cerclages, contenu
bx, by, bz = 0, 0.92, 0.7
cyl('panier-fond', 0.145, 0.014, (bx, by - 0.1, bz), STEEL_D, seg=18, r_top=0.15)
for i in range(14):
    a = i / 14 * math.tau
    link('fil', (bx + 0.13 * math.cos(a), by - 0.1, bz + 0.13 * math.sin(a)), (bx + 0.15 * math.cos(a), by + 0.11, bz + 0.15 * math.sin(a)), 0.005, STEEL_D, seg=4)
for y, rr in ((0.11, 0.15), (-0.02, 0.143)):
    band('cerclage', rr, 0.007, by + y, STEEL_D, pos=(bx, 0, bz), seg=20, minor=5)
rbox('sac', (0.2, 0.2, 0.15), (bx, by + 0.02, bz), KRAFT, r=0.03, kind='fabric')
rbox('sac-pli', (0.2, 0.03, 0.04), (bx, by + 0.13, bz + 0.04), KRAFT, r=0.012)
place(ell('baguette', (0.23, 0.026, 0.026), (0, 0, 0), BAG, seg=12), (bx + 0.07, by + 0.2, bz - 0.02), eul(0.1, 0, -1.2))
for s_ in (-1, 1):
    x = bx - 0.06 + s_ * 0.04
    link('poireau-blanc', (x, by + 0.12, bz), (x + s_ * 0.02, by + 0.32, bz), 0.022, LEEK, seg=8)
    link('poireau-vert', (x + s_ * 0.02, by + 0.32, bz), (x + s_ * 0.03, by + 0.52, bz), 0.03, SCAL, r1=0.02, seg=8)
# le parapluie rouge plié, accroché au guidon par sa canne
sweep('canne', [(0.18, 1.12, 0.46), (0.19, 1.09, 0.46), (0.215, 1.07, 0.46), (0.215, 1.04, 0.46)], 0.008, LEATHER, seg=6, sub=3)
link('parapluie-fut', (0.215, 1.04, 0.46), (0.215, 0.55, 0.46), 0.008, STEEL_D, seg=6)
link('parapluie', (0.215, 0.88, 0.46), (0.215, 0.58, 0.46), 0.056, RED, r1=0.014, seg=10)
band('parapluie-sangle', 0.045, 0.007, 0.74, CREAM, pos=(0.215, 0, 0.46), seg=14, minor=5)
print('bicycle', export(os.path.join(OUT, 'bicycle.glb'), bake=BAKE), 'faces')

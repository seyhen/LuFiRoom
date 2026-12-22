"""La lampe tempête (l'objet jour / nuit), dans le repère du groupe de StormLantern.tsx (avant son échelle 1,2) : réservoir rouille tourné
et ses bagues, bouchon de remplissage, molette de la mèche, cage de fil bombée autour du verre (le verre et la flamme restent en TSX : globe
de 0,07 × 0,1 centré à y = 0,2), chapeau percé d'évents, cheminée noircie de suie, anse de fil et sa poignée de bois. Une coulure de pétrole
sur le réservoir. Pied au sol."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
SOOT, OIL = 0x23282d, 0x8a3a20
reset()
# le réservoir : un tambour bombé, ses deux bagues, le col qui reçoit le globe
lathe('reservoir', [(0.0001, 0.0), (0.098, 0.0), (0.108, 0.01), (0.112, 0.035), (0.108, 0.07), (0.094, 0.085), (0.0001, 0.085)], (0, 0, 0), RUST, seg=32, bevel=0.003, kind='metal')
torus('bague_bas', 0.104, 0.006, (0, 0.012, 0), STEEL_D, seg=32, minor=6, kind='metal')
torus('bague_haut', 0.105, 0.006, (0, 0.066, 0), STEEL_D, seg=32, minor=6, kind='metal')
lathe('col', [(0.0001, 0.08), (0.09, 0.08), (0.08, 0.1), (0.072, 0.112), (0.0001, 0.112)], (0, 0, 0), STEEL_D, seg=28, bevel=0.002, kind='metal')
# le bouchon de remplissage et la molette de la mèche (tige et bouton cranté)
cyl('bouchon', 0.018, 0.02, (-0.055, 0.092, 0.05), BRASS, seg=14, bevel=0.003, kind='metal')
link('tige', (0.07, 0.09, 0), (0.125, 0.09, 0), 0.006, STEEL_D, seg=8)
cyl('molette', 0.02, 0.012, (0.13, 0.09, 0), BRASS, rot=(0, 0, math.pi / 2), seg=14, bevel=0.003, kind='metal')
# la cage : quatre fils bombés autour du globe, deux cerceaux
for i in range(4):
    a = i * math.pi / 2 + math.pi / 4
    c, s = math.cos(a), math.sin(a)
    sweep('fil', [(c * 0.07, 0.105, s * 0.07), (c * 0.088, 0.15, s * 0.088), (c * 0.092, 0.2, s * 0.092), (c * 0.088, 0.25, s * 0.088), (c * 0.07, 0.3, s * 0.07)], 0.0055, STEEL_D, seg=6, sub=4, kind='metal')
torus('cerceau', 0.09, 0.005, (0, 0.17, 0), STEEL_D, seg=28, minor=6, kind='metal')
torus('cerceau', 0.09, 0.005, (0, 0.235, 0), STEEL_D, seg=28, minor=6, kind='metal')
# le chapeau : un cône doux à bord roulé, ses évents, la cheminée noircie et son couvercle
lathe('chapeau', [(0.0001, 0.29), (0.095, 0.29), (0.1, 0.3), (0.088, 0.312), (0.055, 0.34), (0.034, 0.352), (0.0001, 0.352)], (0, 0, 0), RUST, seg=32, bevel=0.003, kind='metal')
for k in range(8):
    a = k / 8 * math.tau
    ell('event', (0.012, 0.006, 0.004), (math.cos(a) * 0.072, 0.322, math.sin(a) * 0.072), SOOT, rot=(0, -a + math.pi / 2, 0), seg=8)
cyl('cheminee', 0.03, 0.04, (0, 0.37, 0), STEEL_D, seg=18, bevel=0.003, kind='metal')
ell('suie', (0.031, 0.012, 0.031), (0, 0.385, 0), SOOT, seg=14)
lathe('toit', [(0.0001, 0.392), (0.04, 0.392), (0.038, 0.4), (0.018, 0.41), (0.0001, 0.412)], (0, 0, 0), RUST, seg=20, bevel=0.002, kind='metal')
# l'anse : deux oreilles rivées au bord du chapeau, un fil en arc, la poignée de bois au sommet
for s in (-1, 1):
    ell('oreille', (0.014, 0.02, 0.012), (s * 0.094, 0.31, 0), BRASS, seg=10)
sweep('anse', [(-0.098, 0.31, 0), (-0.11, 0.38, 0), (-0.075, 0.455, 0), (0, 0.48, 0), (0.075, 0.455, 0), (0.11, 0.38, 0), (0.098, 0.31, 0)], 0.0055, STEEL_D, seg=6, sub=5, kind='metal')
cyl('poignee', 0.016, 0.07, (0, 0.48, 0), WOOD, rot=(0, 0, math.pi / 2), seg=12, bevel=0.006, kind='wood')
# une coulure de pétrole séché sur le réservoir, côté caméra
ell('coulure', (0.014, 0.03, 0.006), (0.045, 0.05, 0.1), OIL, rot=(0, 0.42, 0), seg=10)
n = export(os.path.join(OUT, 'lantern.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.3)
print('lantern', n)

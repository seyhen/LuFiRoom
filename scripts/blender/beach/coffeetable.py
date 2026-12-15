"""La table basse de la plage : un plateau de bois flotté ovale au bord vivant (trois nœuds, un creux), quatre pieds tournés évasés,
l'entretoise de corde nouée aux pieds. Le bol, les verres, la bougie et le livre restent dans CoffeeTable.tsx. Origine : sous la table (centre)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

DRIFT, DRIFT_D, ROPE, ROPE_D = 0xcdb99f, 0xb59d80, 0xd8c49c, 0xbca67c
reset()
# le plateau : une dalle ovale et trois nœuds qui débordent, un chant plus sombre dessous
ell('dalle', (0.58, 0.05, 0.4), (0, 0.355, 0), DRIFT, seg=48, kind='wood')
ell('noeud1', (0.1, 0.045, 0.1), (0.5, 0.35, 0.12), DRIFT, seg=20, kind='wood')
ell('noeud2', (0.09, 0.045, 0.1), (-0.52, 0.35, -0.1), DRIFT, seg=20, kind='wood')
ell('noeud3', (0.14, 0.045, 0.06), (0.1, 0.35, -0.37), DRIFT, seg=20, kind='wood')
ell('dessous', (0.5, 0.02, 0.34), (0, 0.325, 0), DRIFT_D, seg=40, kind='wood')
# le nœud du bois, creusé (un petit disque sombre et un anneau)
ell('trou', (0.03, 0.006, 0.025), (-0.15, 0.398, 0.12), DRIFT_D, seg=14, kind='wood')
# pieds tournés évasés
LEG = [(0.0001, 0), (0.04, 0), (0.052, 0.02), (0.038, 0.07), (0.032, 0.17), (0.036, 0.26), (0.052, 0.31), (0.04, 0.33), (0.0001, 0.33)]
for x, z in ((-0.32, -0.18), (0.32, -0.18), (-0.3, 0.2), (0.3, 0.2)):
    lathe('pied', LEG, (x, 0.03, z), DRIFT_D, rot=(-z * 0.3, 0, x * 0.25), seg=18, kind='wood')
# l'entretoise : un grand ovale de corde torsadée, un nœud devant
pts = [(0.5 * math.cos(a), 0.12, 0.34 * math.sin(a)) for a in [k / 28 * math.tau for k in range(28)]]
tube('corde', pts, 0.022, ROPE, seg=8, closed=True, steps=2)
for i in range(14):
    a = i / 14 * math.tau
    ell('torsade', (0.012, 0.012, 0.03), (0.5 * math.cos(a), 0.12, 0.34 * math.sin(a)), ROPE_D, rot=(0, -a + PI2, 0), seg=6)
ell('noeud_corde', (0.04, 0.03, 0.03), (0.0, 0.12, 0.34), ROPE, seg=10)
tube('bout1', [(0, 0.12, 0.34), (-0.03, 0.1, 0.37), (-0.06, 0.07, 0.38)], 0.011, ROPE, seg=6, steps=3)
tube('bout2', [(0, 0.12, 0.34), (0.03, 0.1, 0.37), (0.07, 0.08, 0.37)], 0.011, ROPE, seg=6, steps=3)
save('coffeetable', bake=256, normal=0.5, pattern=0.3, bake_ao=0.5)

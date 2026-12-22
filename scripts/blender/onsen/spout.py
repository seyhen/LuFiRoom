"""Le bec de bambou (kakehi) de la source (repère de Spout dans Water.tsx : pied au sol, le filet tombe en (0, 0,05..1, 0,02)) : deux
bambous croisés et ligaturés de corde noire, le long bec coupé en biseau arrondi qui verse vers +z, un chaume d'arrivée qui vient de la
montagne, la pierre moussue sous le croisement et des galets. Le filet d'eau et l'éclaboussure restent dans le TSX."""
from _lib import *

reset()
GREEN, DRY, NODE = 0x9fb45e, 0xcdb27a, 0x8a9a48
# les deux montants croisés (penchés de ±0,3 rad), plantés dans le sol
for s in (-1, 1):
    x0, x1 = s * 0.12 + math.sin(s * 0.3) * 0.575, s * 0.12 - math.sin(s * 0.3) * 0.575
    bamboo('montant', (x0, -0.02, -0.35), (x1, 1.12, -0.35), 0.032, DRY, HINOKI_D, seg=12, every=0.34)
# la ligature : un nœud de corde noire au croisement
rbox('ligature', (0.085, 0.075, 0.08), (0, 1.02, -0.35), 0x2a2420, r=0.03, seg=3, kind='fabric')
torus('ligature_tour', 0.05, 0.012, (0, 1.0, -0.35), 0x2a2420, rot=(PI2, 0, 0.6), seg=16, minor=6, kind='fabric')
torus('ligature_tour2', 0.05, 0.012, (0, 1.04, -0.35), 0x2a2420, rot=(PI2, 0, -0.6), seg=16, minor=6, kind='fabric')
# le bec : un chaume vert couché sur le croisement, penché vers le bassin, ouvert sur le dessus au bout (gouttière)
# penché vers le bassin (l'eau descend le bec) : le bout est en (0, ≈0,79, ≈0,83), au-dessus de l'eau
g = Grp((0, 1.05, -0.45), rx=0.2)
bamboo('bec', g.p((0, 0, -0.1)), g.p((0, 0, 1.3)), 0.05, GREEN, NODE, seg=14, every=0.45)
# la gouttière taillée : le dessus évidé au bout (un creux sombre) et la lèvre de la coupe
rbox('gouttiere', (0.062, 0.02, 0.3), g.p((0, 0.04, 1.16)), 0x5a6a34, r=0.009, rot=g.r(), seg=3, kind='wood_v')
cyl('bec_bout', 0.052, 0.02, g.p((0, 0, 1.31)), DRY, rot=g.r((PI2, 0, 0)), seg=14, bevel=0.008, kind='wood_v')
# l'arrivée : un chaume qui vient de la montagne, derrière, posé sur la fourche
bamboo('arrivee', g.p((0, 0.02, -1.0)), g.p((0, 0, -0.08)), 0.046, DRY, HINOKI_D, seg=12, every=0.4)
# la pierre moussue sous le croisement et deux galets
rock('pierre', (0, 0, -0.38), (0.34, 0.34, 0.28), 0x868b92, ry=0.6, seed=2, moss=MOSS, sub=3)
rock('galet', (0.26, 0, -0.18), (0.08, 0.05, 0.07), 0x9fa3a6, ry=1.2, seed=5, sub=1)
rock('galet2', (-0.24, 0, -0.12), (0.06, 0.04, 0.05), 0xc4b8a8, ry=0.3, seed=6, sub=1)
save('spout', bake=256)

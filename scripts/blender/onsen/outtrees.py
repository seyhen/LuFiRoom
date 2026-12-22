"""Les troncs des arbres du dehors (repères de Maple et Pine dans out/Trees.tsx, avant leur échelle : pied au sol). Les coussins de feuillage
(`Foliage`) restent dans le TSX.
- outmaple.glb : l'érable, un tronc qui se divise en quatre charpentières et leurs rameaux, des racines en éventail, deux nœuds d'écorce ;
- pine.glb / pinel.glb : le pin taillé à la japonaise (penché à droite, à gauche), tronc tordu, branches horizontales et leurs rameaux,
  la béquille de bois qui soutient la longue branche basse (comme dans les jardins japonais) et la ligature de paille."""
from _lib import *

BARK, BARK_L, PINE_B = 0x4a3a30, 0x5e4a3c, 0x5a4636


def roots(n=5, r=0.13):
    for i in range(n):
        a = i / n * TAU + 0.4
        tube('racine', [(math.cos(a) * r * 0.5, 0.18, math.sin(a) * r * 0.5), (math.cos(a) * r * 1.6, 0.04, math.sin(a) * r * 1.6), (math.cos(a) * r * 2.6, -0.03, math.sin(a) * r * 2.6)], r * 0.55, r * 0.15, BARK, seg=7, kind='wood_v')


reset()
tube('tronc', [(0, -0.05, 0), (0.08, 0.8, 0.02), (0.14, 1.5, 0)], 0.15, 0.09, BARK, seg=12, kind='wood_v')
for pts, r0, r1 in (([(0.12, 1.2, 0), (0.55, 1.55, 0.2), (0.95, 1.75, 0.3)], 0.08, 0.035), ([(0.1, 1.3, 0), (-0.4, 1.7, -0.15), (-0.85, 1.9, -0.25)], 0.08, 0.035),
                    ([(0.14, 1.45, 0), (0.2, 1.9, -0.4), (0.1, 2.25, -0.5)], 0.06, 0.03), ([(0.14, 1.45, 0), (0.3, 1.85, 0.3), (0.5, 2.0, 0.5)], 0.05, 0.025)):
    tube('charpentiere', pts, r0, r1, BARK if r0 > 0.06 else BARK_L, seg=9, kind='wood_v')
    e = Vector(pts[-1])
    tube('rameau', [tuple(Vector(pts[1])), tuple(e + Vector((0.15, 0.2, 0.1))), tuple(e + Vector((0.3, 0.3, 0.2)))], 0.025, 0.01, BARK, seg=6, kind='wood_v')
roots(5, 0.14)
ell('noeud', (0.05, 0.06, 0.03), (0.13, 0.6, 0.11), BARK_L, rot=(0, 0.6, 0), seg=10, kind='wood_v')
ell('noeud2', (0.04, 0.05, 0.025), (0.02, 1.0, -0.12), BARK_L, seg=10, kind='wood_v')
save('outmaple', bake=256)

for name, lean in (('pine', 1), ('pinel', -1)):
    reset()
    L = lean
    tube('tronc', [(0, -0.05, 0), (0.25 * L, 0.8, 0.05), (0.05 * L, 1.6, 0.1), (0.35 * L, 2.3, 0.0)], 0.15, 0.06, PINE_B, seg=12, kind='wood_v')
    tube('branche_a', [(0.1 * L, 1.3, 0.08), (0.7 * L, 1.4, 0.3), (1.1 * L, 1.35, 0.4)], 0.065, 0.03, PINE_B, seg=9, kind='wood_v')
    tube('branche_b', [(0.15 * L, 1.9, 0.05), (-0.4 * L, 2.0, -0.1), (-0.75 * L, 1.95, -0.2)], 0.055, 0.025, PINE_B, seg=9, kind='wood_v')
    tube('branche_c', [(0.2 * L, 1.65, 0.1), (0.45 * L, 1.75, 0.18), (0.6 * L, 1.78, 0.22)], 0.04, 0.02, PINE_B, seg=7, kind='wood_v')
    for pts in (((0.7 * L, 1.4, 0.3), (0.85 * L, 1.5, 0.5), (0.95 * L, 1.48, 0.6)), ((-0.4 * L, 2.0, -0.1), (-0.5 * L, 2.08, 0.05), (-0.6 * L, 2.05, 0.15))):
        tube('rameau', pts, 0.025, 0.012, PINE_B, seg=6, kind='wood_v')
    # la béquille de bois sous la longue branche basse, et sa ligature de paille
    cyl('bequille', 0.035, 1.32, (0.95 * L, 0.66, 0.38), 0x8a6a4a, seg=10, bevel=0.012, kind='wood_v')
    rbox('ligature', (0.1, 0.06, 0.1), (0.95 * L, 1.33, 0.38), 0xc8b070, r=0.025, seg=2, kind='knit')
    ell('pied_bequille', (0.08, 0.03, 0.08), (0.95 * L, 0.0, 0.38), 0x8a867c, seg=10, kind='stone')
    roots(4, 0.13)
    save(name, bake=128)

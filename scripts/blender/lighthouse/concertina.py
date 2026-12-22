"""Le concertina de marin (l'objet « radio »), en deux modèles qui bougent : `concertina_end` (un plateau, celui de droite ; celui de
gauche est le même tourné d'un demi-tour) : l'hexagone d'ébène marine à biseau, son cerclage de laiton à coins ronds, la planche de
jeu de cuir, quinze boutons (laiton et nacre), la courroie de main bouclée ; `concertina_bellows` (le soufflet, qui s'étire en x) :
douze plis rouges et crème, un pli remplacé par une toile moutarde, les garde-coins de laiton, la courroie qui le tient fermé et sa
boucle. Repère : celui de Concertina.tsx avant l'échelle SC (axe de l'instrument en x, à plat sur une face)."""
from _lib import *
HALF, FOLDS, RB, RS = 0.23, 12, 0.185, 0.166
APO = 0.2 * math.sin(PI / 3)


def hexa(name, R, L, x, color, kind=None, bevel=0.0):
    # un prisme hexagonal d'axe x, une face à plat dessous (les coins sur l'axe z)
    with grp(rz=PI2):
        cyl(name, R, L, (0, -x, 0), color, rot=(0, PI / 6, 0), seg=6, bevel=bevel, kind=kind)


reset()
hexa('plateau', 0.2, 0.05, 0.025, NAVY_D, kind='wood', bevel=0.012)
hexa('biseau', 0.185, 0.012, 0.054, NAVY, kind='wood', bevel=0.004)
for k in range(6):
    a = k * PI / 3
    # les coins de laiton, sur les six arêtes
    ell('coin', (0.028, 0.03, 0.03), (0.026, math.sin(a) * 0.2, math.cos(a) * 0.2), BRASS_D, seg=10, kind='metal')
hexa('planche', 0.15, 0.012, 0.064, LEATHER_D, kind='leather')
for y, zs in ((0.075, (-0.09, -0.045, 0, 0.045, 0.09)), (0, (-0.105, -0.0525, 0, 0.0525, 0.105)), (-0.075, (-0.09, -0.045, 0, 0.045, 0.09))):
    for z in zs:
        lathe('bouton', [(0.0001, 0), (0.017, 0), (0.017, 0.008), (0.012, 0.016), (0.0001, 0.018)], (0.068, y, z), CREAM if y == 0 else BRASS, rot=(0, 0, -PI2), seg=10, kind=None if y == 0 else 'metal')
# la courroie de main, en arceau au-dessus des boutons, et sa boucle
tube('courroie', [(0.06, 0.13, -0.15), (0.11, 0.15, -0.08), (0.12, 0.155, 0.0), (0.11, 0.15, 0.08), (0.06, 0.13, 0.15)], 0.014, LEATHER, seg=8, kind='leather')
rbox('boucle', (0.03, 0.035, 0.035), (0.115, 0.155, 0.06), BRASS, r=0.008, seg=2, kind='metal')
save('concertina_end', bake=128, normal=0.4, pattern=0.2, bake_ao=0.35)

reset()
step = HALF * 2 / FOLDS


def frustum(name, r0, r1, x0, x1, color, kind):
    # un tronc de pyramide hexagonale d'axe x, de r0 en x0 à r1 en x1 (un pan de pli)
    with grp(rz=PI2):
        cyl(name, r0, abs(x1 - x0), (0, -(x0 + x1) / 2, 0), color, r_top=r1, rot=(0, PI / 6, 0), seg=6, kind=kind)


# douze pans en accordéon : ils sortent vers une arête large puis rentrent vers un creux ; un pan est une toile moutarde rapiécée
for i in range(FOLDS):
    x0 = -HALF + i * step
    out = i % 2 == 0
    col = 0xd49a2a if i == 8 else (RED if out else CREAM)
    # le pli va de l'arête (côté -x) au creux (côté +x) : dans three, cyl monte en y, donc r_top est côté -x après la rotation
    frustum('pan', RS if out else RB, RB if out else RS, x0 + step, x0, col, 'leather' if out else 'fabric')
for k in range(6):
    a = k * PI / 3
    for i in range(1, FOLDS, 2):
        ell('garde', (0.016, 0.018, 0.018), (-HALF + i * step, math.sin(a) * (RB - 0.004), math.cos(a) * (RB - 0.004)), BRASS_D, seg=8, kind='metal')
hexa('sangle', 0.196, 0.034, 0.05, LEATHER_D, kind='leather', bevel=0.004)
rbox('boucle', (0.05, 0.012, 0.04), (0.05, APO + 0.016, 0), BRASS, r=0.005, seg=2, kind='metal')
rbox('passant', (0.014, 0.008, 0.07), (0.05, APO + 0.018, 0.06), LEATHER, r=0.003, seg=1, kind='leather')
save('concertina_bellows', bake=128, normal=0.4, pattern=0.2, bake_ao=0.35)

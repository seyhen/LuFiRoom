"""La lampe de banquier (repère du groupe de la lampe de BankerLamp.tsx : posée sur la table, l'origine au pied) : pied de laiton
tourné, interrupteur à bouton, tige, rotule, bras, les deux joues de l'abat-jour et sa tringle, la chaînette d'interrupteur et sa
perle. L'abat-jour de verre vert (il s'allume), la lumière et le halo restent dans le TSX."""
from _lib import *

reset()
lathe('pied', [(0.0, 0), (0.15, 0), (0.155, 0.012), (0.13, 0.04), (0.11, 0.05), (0.1, 0.08), (0.04, 0.1), (0.0, 0.1)], (0, 0, 0), BRASS, seg=32, kind='metal')
torus('pied_bague', 0.135, 0.01, (0, 0.035, 0), BRASS_D, seg=32, minor=6, kind='metal')
cyl('interrupteur', 0.022, 0.03, (0.08, 0.07, 0.04), BRASS_D, seg=12, kind='metal')
ell('interrupteur_b', (0.014, 0.01, 0.014), (0.08, 0.09, 0.04), WINE_D, seg=10)
cyl('tige', 0.02, 0.3, (0, 0.24, 0), BRASS, r_top=0.016, seg=14, kind='metal')
torus('tige_bague', 0.022, 0.007, (0, 0.18, 0), BRASS_D, seg=14, minor=6, kind='metal')
ell('rotule', (0.035, 0.035, 0.035), (0, 0.39, 0), BRASS, seg=14, kind='metal')
cyl('bras', 0.012, 0.08, (0, 0.43, 0), BRASS_D, seg=8, kind='metal')
# les joues de l'abat-jour (embouts de laiton) et la tringle sous le verre
for x in (-0.18, 0.18):
    cyl('joue', 0.103, 0.016, (x, 0.48, 0), BRASS, rot=(0, 0, PI2), seg=24, kind='metal')
    ell('joue_bouton', (0.012, 0.02, 0.02), (x * 1.06, 0.48, 0), BRASS_D, seg=10, kind='metal')
rbox('tringle', (0.34, 0.012, 0.02), (0, 0.44, 0.06), BRASS_D, r=0.005, seg=2, kind='metal')
# la chaînette (des maillons) et sa perle
for k in range(6):
    ell('maillon', (0.005, 0.009, 0.005), (0.1, 0.41 - k * 0.018, 0.08), BRASS_D, seg=6, kind='metal')
ell('perle', (0.014, 0.018, 0.014), (0.1, 0.3, 0.08), BRASS, seg=10, kind='metal')
finish('lamp', 128)

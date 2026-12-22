"""La lampe à huile de la table à cartes (le métal ; le verre de cheminée et son dôme restent dans ChartTable.tsx, ils s'allument) :
un pied de laiton tourné à gorges, le réservoir bombé à filet, le col, le brûleur à galerie ajourée, la molette de mèche, l'anneau
pour la porter. Origine : le pied de la lampe (le groupe `lamp`)."""
from _lib import *
reset()
lathe('pied', [(0.0001, 0), (0.13, 0), (0.14, 0.012), (0.135, 0.03), (0.11, 0.045), (0.07, 0.055), (0.05, 0.07), (0.0001, 0.07)], (0, 0, 0), BRASS, seg=28, kind='metal')
torus('gorge', 0.125, 0.008, (0, 0.03, 0), BRASS_D, seg=28, minor=5, kind='metal')
lathe('reservoir', [(0.0001, 0.05), (0.06, 0.055), (0.095, 0.085), (0.105, 0.12), (0.095, 0.16), (0.06, 0.19), (0.045, 0.2), (0.0001, 0.2)], (0, 0, 0), BRASS, seg=28, kind='metal')
torus('filet', 0.104, 0.006, (0, 0.12, 0), BRASS_D, seg=28, minor=5, kind='metal')
cyl('col', 0.045, 0.05, (0, 0.215, 0), BRASS_D, seg=18, bevel=0.006, kind='metal')
lathe('galerie', [(0.04, 0.235), (0.08, 0.24), (0.085, 0.27), (0.078, 0.272), (0.072, 0.25), (0.04, 0.248)], (0, 0, 0), BRASS, seg=24, kind='metal')
for k in range(8):
    a = k / 8 * TAU
    ell('jour', (0.012, 0.009, 0.006), (math.cos(a) * 0.083, 0.256, math.sin(a) * 0.083), 0x5a4020, rot=(0, -a + PI2, 0), seg=6)
cyl('molette', 0.022, 0.014, (0.055, 0.222, 0.0), BRASS, rot=(0, 0, PI2), seg=14, bevel=0.003, kind='metal')
# l'anneau pour la porter, sur le côté
tube('bras', [(0.09, 0.1, 0), (0.13, 0.11, 0), (0.15, 0.14, 0)], 0.008, BRASS_D, seg=6, kind='metal')
torus('anneau', 0.04, 0.009, (0.17, 0.18, 0), BRASS, rot=(PI2, 0, 0), seg=16, minor=6, kind='metal')
save('oillamp', bake=128, normal=0.4, pattern=0.25, bake_ao=0.35)

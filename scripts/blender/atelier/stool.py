"""Le tabouret d'atelier réglable : assise de cuir terre cuite bombée, piquée de points de couture, avec son passepoil ; plateau de tôle,
colonne tournée à vis de réglage, quatre pieds d'acier évasés sur des sabots de caoutchouc, repose-pieds annulaire ; un chiffon plié taché
de peinture sur l'assise. Repère : le pied du tabouret."""
import math
from _lib import *

reset()
LEATHER, LEATHER_L, LEATHER_D = 0xc7703e, 0xd48458, 0xb2582c
# l'assise : un coussin épais aux arêtes rondes, un dessus bombé, un passepoil qui en fait le tour
lathe('assise', [(0.0001, 0.636), (0.2, 0.636), (0.212, 0.65), (0.212, 0.672), (0.2, 0.688), (0.12, 0.7), (0.0001, 0.706)], (0, 0, 0), LEATHER, seg=36, kind='leather')
torus('passepoil', 0.208, 0.009, (0, 0.662, 0), LEATHER_D, seg=36, minor=8, kind='leather')
for i in range(16):
    a = i / 16 * math.tau
    ell('point', (0.009, 0.004, 0.009), (math.cos(a) * 0.15, 0.7, math.sin(a) * 0.15), LEATHER_D, seg=6)
ell('bouton', (0.025, 0.014, 0.025), (0, 0.708, 0), LEATHER_D, seg=10, kind='leather')
cyl('plateau', 0.19, 0.022, (0, 0.625, 0), STEEL, seg=28, kind='metal')
# la colonne tournée, sa vis de réglage et la bague
lathe('colonne', [(0.0001, 0.0), (0.035, 0.004), (0.03, 0.02), (0.018, 0.05), (0.018, 0.22), (0.034, 0.25), (0.034, 0.3), (0.022, 0.32), (0.022, 0.46), (0.04, 0.48), (0.0001, 0.49)], (0, 0.13, 0), STEEL, seg=16, kind='metal')
torus('bague', 0.036, 0.008, (0, 0.38, 0), BRASS, seg=18, minor=6, kind='metal')
cyl('vis', 0.01, 0.06, (0.045, 0.52, 0), BRASS, rot=(0, 0, math.pi / 2), seg=8, kind='metal')
ell('molette', (0.016, 0.03, 0.016), (0.082, 0.52, 0), BRASS, seg=10, kind='metal')
# les quatre pieds et leurs sabots
for i in range(4):
    a = i / 4 * math.tau + 0.4
    c, s = math.cos(a), math.sin(a)
    post('pied', (c * 0.03, 0.42, s * 0.03), (c * 0.245, 0.02, s * 0.245), 0.032, 0.032, STEEL, r=0.012, kind='metal')
    ell('sabot', (0.028, 0.016, 0.028), (c * 0.25, 0.014, s * 0.25), INK, seg=10)
torus('anneau', 0.17, 0.011, (0, 0.22, 0), STEEL, seg=28, minor=6, kind='metal')
# un chiffon plié, taché de bleu de Prusse, posé sur le bord de l'assise
rbox('chiffon', (0.16, 0.014, 0.11), (0.06, 0.716, 0.09), CREAM, r=0.005, seg=3, rot=(0, -0.5, 0), kind='fabric')
rbox('chiffon2', (0.15, 0.012, 0.1), (0.06, 0.728, 0.09), PAPER, r=0.005, seg=3, rot=(0, -0.3, 0), kind='fabric')
ell('chiffon_tache', (0.025, 0.003, 0.018), (0.07, 0.7355, 0.1), PRUSS, seg=10)
save('stool', bake=128)

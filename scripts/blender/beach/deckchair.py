"""La terrasse, derrière la baie : un vrai transat de bois (deux cadres qui se croisent, traverses, toile rayée corail et crème qui pend du
dossier à la barre de devant, serviette rayée jetée dessus), un tabouret de bois flotté, un seau turquoise rempli de sable avec sa pelle.
Repère monde (le transat à (1,6 ; -3,55), le tabouret à (2,35 ; -3,45), le seau à (0,7 ; -3,4)) : le verre de citronnade reste dans DeckChair."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

WOOD, WOOD_D, CORAL, CREAM, TURQ, BUTTER, DRIFT, SAND, ROPE, NAVY = 0xd9b27c, 0xb98a5e, 0xf08a76, 0xf6efe4, 0x3fb8b0, 0xf6d071, 0xc9b49a, 0xead2a6, 0xd8c49c, 0x2f4a6b
reset()
X = 0.25
s0 = mark()
for s in (-1, 1):
    # le grand cadre : du pied arrière au haut du dossier ; le cadre du siège : du pied avant à l'accoudoir
    bar('grand', (s * X, 0.0, 0.45), (s * X, 0.95, -0.4), 0.025, WOOD, seg=12, kind='wood_v')
    bar('siege', (s * (X - 0.04), 0.0, -0.38), (s * (X - 0.04), 0.52, 0.32), 0.025, WOOD_D, seg=12, kind='wood_v')
    ell('pied', (0.032, 0.02, 0.04), (s * X, 0.01, 0.46), 0x6d5238, seg=10)
    ell('pied2', (0.032, 0.02, 0.04), (s * (X - 0.04), 0.01, -0.39), 0x6d5238, seg=10)
    ell('bout_haut', (0.03, 0.03, 0.03), (s * X, 0.95, -0.4), WOOD, seg=10, kind='wood_v')
    ell('bout_acc', (0.03, 0.03, 0.03), (s * (X - 0.04), 0.52, 0.32), WOOD_D, seg=10, kind='wood_v')
    # un accoudoir plat, posé sur le cadre du siège
    rbox('accoudoir', (0.06, 0.02, 0.34), (s * (X - 0.04), 0.545, 0.17), WOOD, r=0.008, seg=2, rot=(-0.14, 0, 0), kind='wood')
# traverses
bar('t_haut', (-X, 0.95, -0.4), (X, 0.95, -0.4), 0.022, WOOD, seg=10, kind='wood_v')
bar('t_av', (-X + 0.04, 0.52, 0.32), (X - 0.04, 0.52, 0.32), 0.022, WOOD_D, seg=10, kind='wood_v')
bar('t_pied', (-X, 0.04, 0.44), (X, 0.04, 0.44), 0.018, WOOD, seg=10, kind='wood_v')
bar('t_siege', (-X + 0.04, 0.04, -0.38), (X - 0.04, 0.04, -0.38), 0.016, WOOD_D, seg=10, kind='wood_v')
# la toile : bandes rayées corail et crème (les bandes se suivent le long de x, mêmes y, z, inclinaison)
def sling(w_total, depth, pos, rot_x, n=10, c0=CORAL, c1=CREAM):
    wb = w_total / n
    for i in range(n):
        x = -w_total / 2 + wb * (i + 0.5)
        rbox('toile', (wb + 0.002, 0.014, depth), (x + pos[0], pos[1], pos[2]), c0 if i % 2 else c1, r=0.006, seg=2, rot=(rot_x, 0, 0), kind='fabric')
sling(0.44, 0.72, (0, 0.63, -0.1), -0.95)
sling(0.44, 0.24, (0, 0.4, 0.22), 0.5)
# la serviette jetée sur le dos du dossier, qui pend derrière
sling(0.3, 0.2, (0.05, 0.97, -0.43), 0.0, n=6, c0=TURQ, c1=BUTTER)
for i in range(6):
    rbox('rayure_d', (0.052, 0.3, 0.014), (0.05 - 0.15 + 0.025 + i * 0.05, 0.82, -0.53), TURQ if i % 2 == 0 else BUTTER, r=0.005, seg=2, rot=(0.12, 0, 0), kind='fabric')
place_group(s0, (1.6, 0, -3.55), math.pi + 0.25)
# le tabouret : un plateau rond et trois pieds évasés, une ficelle autour
s1 = mark()
cyl('plateau', 0.17, 0.05, (0, 0.38, 0), DRIFT, seg=24, r_top=0.18, bevel=0.012, kind='wood')
for i in range(3):
    a = i / 3 * math.tau
    bar('pied', (math.cos(a) * 0.15, 0.0, math.sin(a) * 0.15), (math.cos(a) * 0.1, 0.36, math.sin(a) * 0.1), 0.022, DRIFT, seg=8, kind='wood')
tube('ficelle', [(math.cos(k / 12 * math.tau) * 0.125, 0.14, math.sin(k / 12 * math.tau) * 0.125) for k in range(12)], 0.007, ROPE, seg=5, closed=True, steps=2)
place_group(s1, (2.35, 0, -3.45), 0)
# le seau : paroi, bord roulé, sable, anse beurre ; la pelle corail penchée
s2 = mark()
lathe('seau', [(0.0001, 0.0), (0.1, 0.0), (0.102, 0.012), (0.13, 0.2), (0.136, 0.205), (0.138, 0.2), (0.12, 0.2), (0.12, 0.185), (0.09, 0.014), (0.0001, 0.014), (0.0001, 0.0)], (0, 0, 0), TURQ, seg=28, bevel=0.0)
lathe('sable', [(0.0001, 0.13), (0.108, 0.13), (0.12, 0.15), (0.0001, 0.17)], (0, 0, 0), SAND, seg=24, kind='stone')
for a in (0.3, 1.6, 3.2, 4.6):
    ell('motte', (0.03, 0.018, 0.03), (math.cos(a) * 0.07, 0.17, math.sin(a) * 0.07), SAND, seg=8, kind='stone')
tube('anse', [(-0.133, 0.2, 0.0), (-0.1, 0.3, 0.0), (0.0, 0.34, 0.0), (0.1, 0.3, 0.0), (0.133, 0.2, 0.0)], 0.008, BUTTER, seg=6, steps=5)
for s in (-1, 1):
    ell('oeillet', (0.014, 0.014, 0.014), (s * 0.135, 0.2, 0.0), BUTTER, seg=6)
# frise de coquillages sur le seau : trois bandes de pastilles claires (déco)
for i in range(8):
    a = i / 8 * math.tau
    ell('motif', (0.022, 0.02, 0.01), (math.cos(a) * 0.118, 0.1, math.sin(a) * 0.118), 0xfff4e6, rot=(0, -a + PI2, 0), seg=8)
bar('manche_p', (0.05, 0.3, 0.02), (0.105, 0.2, 0.04), 0.012, CORAL, seg=8)
rbox('lame', (0.085, 0.1, 0.014), (0.14, 0.14, 0.06), CORAL, r=0.01, seg=3, rot=(0, 0.4, -0.45))
place_group(s2, (0.7, 0, -3.4), 0)
save('deckchair', bake=256, normal=0.4, pattern=0.25, bake_ao=0.45)

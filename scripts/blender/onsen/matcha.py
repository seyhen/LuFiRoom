"""La table de pierre du matcha (repère de MatchaTable.tsx : pied au sol, au centre de la table) : le pied tourné en patte, le plateau
rond à chant arrondi, la mousse au pied, le plateau de laque noire à bord relevé, la boîte à thé (natsume) et son couvercle, le bol de
céladon ouvert (pied, panse, bord, paroi intérieure claire, à l'échelle 1,7 en (-0,14, 0,48, 0)), le repose-fouet de céramique, la
serviette pliée (chakin) et la louche de bambou devant. Le thé, la mousse et le fouet (qui bouge) restent dans le TSX."""
from _lib import *

reset()
TOP, TRAY, S, BX = 0.44, 0.04, 1.7, -0.14
LAC = 0x34201e
lathe('pied', [(0.0001, 0), (0.31, 0), (0.33, 0.015), (0.3, 0.05), (0.22, 0.09), (0.17, 0.14), (0.15, 0.2), (0.162, 0.25), (0.2, 0.3), (0.2, 0.33), (0.0001, 0.33)], (0, 0, 0), 0x868b92, seg=32, kind='stone')
torus('pied_anneau', 0.158, 0.014, (0, 0.24, 0), 0x9c968c, seg=28, minor=6, kind='stone')
lathe('plateau', [(0.0001, 0.0), (0.5, 0.0), (0.545, 0.012), (0.556, 0.035), (0.55, 0.06), (0.52, 0.07), (0.0001, 0.07)], (0, TOP - 0.07, 0), 0x9c968c, seg=48, kind='stone')
ell('mousse', (0.18, 0.045, 0.13), (-0.2, 0.02, -0.2), MOSS, rot=(0, 0.5, 0), seg=14, kind='fabric')
ell('mousse2', (0.1, 0.035, 0.08), (0.24, 0.015, -0.16), MOSS_D, seg=12, kind='fabric')
# le plateau laqué : un fond et un bord relevé tout autour
rbox('laque', (0.88, TRAY * 0.6, 0.5), (0, TOP + TRAY * 0.3, 0), LAC, r=0.012, seg=3)
for sx, sz, w, d in ((0, 1, 0.88, 0.03), (0, -1, 0.88, 0.03), (1, 0, 0.03, 0.5), (-1, 0, 0.03, 0.5)):
    rbox('laque_bord', (w, TRAY, d), (sx * 0.425, TOP + TRAY / 2 + 0.004, sz * 0.235), LAC, r=0.012, seg=3)
# la boîte à thé : corps de laque, filet rouge, couvercle bombé
q = (0.35, TOP + TRAY * 0.6, -0.04)
lathe('natsume', [(0.0001, 0), (0.046, 0), (0.054, 0.01), (0.056, 0.05), (0.054, 0.066), (0.0001, 0.066)], q, LAC, seg=22)
torus('natsume_filet', 0.0555, 0.004, (q[0], q[1] + 0.066, q[2]), 0xb02a2a, seg=22, minor=4)
lathe('natsume_couvercle', [(0.0001, 0.066), (0.055, 0.066), (0.056, 0.08), (0.048, 0.094), (0.0001, 0.1)], q, CERAMIC, seg=22)
# le bol de céladon (repère du bol × 1,7) : pied, panse évasée, bord roulé, intérieur, fond
B = (BX, TOP + TRAY * 0.6, 0)
prof = [(0.0001, 0), (0.06, 0), (0.062, 0.02), (0.075, 0.022), (0.104, 0.06), (0.124, 0.1), (0.132, 0.12), (0.128, 0.127), (0.121, 0.121), (0.112, 0.1), (0.096, 0.065), (0.068, 0.03), (0.0001, 0.028)]
lathe('bol', [(r * S, y * S) for r, y in prof], B, CELADON, seg=40)
# le pied clair du bol (la terre non émaillée)
torus('bol_pied', 0.061 * S, 0.006, (B[0], B[1] + 0.006, B[2]), CERAMIC, seg=32, minor=5)
# le repose-fouet (kusenaoshi) de céramique blanche, à droite du bol, vide (le fouet se couche devant quand il ne bat pas)
lathe('repose', [(0.0001, 0), (0.025, 0), (0.028, 0.03), (0.02, 0.06), (0.022, 0.075), (0.0001, 0.075)], (0.12, TOP + TRAY * 0.6, 0.17), CERAMIC, seg=16)
# le chakin plié et la cuillère de bambou (chashaku) posée sur le plateau
rbox('chakin', (0.1, 0.02, 0.06), (0.31, TOP + TRAY * 0.6 + 0.01, 0.1), 0xfbf8f2, r=0.008, seg=2, kind='fabric')
tube('chashaku', [(0.22, TOP + TRAY * 0.6 + 0.008, 0.2), (0.32, TOP + TRAY * 0.6 + 0.01, 0.19), (0.4, TOP + TRAY * 0.6 + 0.016, 0.17)], 0.009, 0.006, 0xcdb27a, seg=6, kind='wood_v')
# la louche de bambou (hishaku) posée sur la pierre devant le plateau : godet ouvert, fond, long manche
g = Grp((-0.26, TOP, 0.36), ry=0.12)
lathe('louche', [(0.0001, 0.0), (0.045, 0.0), (0.052, 0.08), (0.046, 0.08), (0.04, 0.01), (0.0001, 0.01)], g.p((0, 0.0, 0)), 0xcdb27a, rot=g.r(), seg=18, kind='wood_v')
torus('louche_noeud', 0.05, 0.005, g.p((0, 0.05, 0)), HINOKI_D, rot=g.r(), seg=18, minor=4)
cyl('louche_manche', 0.011, 0.5, g.p((0.29, 0.035, 0)), 0xcdb27a, r_top=0.009, rot=g.r((0, 0, -(PI2 + 0.1))), seg=8, bevel=0.004, kind='wood_v')
# une feuille d'érable tombée sur la pierre
ell('feuille', (0.04, 0.004, 0.035), (0.38, TOP + 0.004, 0.3), 0xd9442e, rot=(0, 0.6, 0), seg=10)
save('matcha', bake=256)

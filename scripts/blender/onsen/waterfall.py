"""La cascade (repère de Waterfall.tsx : pied au sol, la chute face à +z) : une falaise de pierre en strates, sa lèvre, deux rochers moussus au
sommet, la tablette de la halte (socle et dalle de basalte), quatre rochers moussus qui l'encadrent, le bassin du pied (margelle roulée,
cuvette creusée), des galets, des fougères de mousse, et une grenouille de pierre (kaeru, « retour ») sur la margelle. Les nappes d'eau,
l'écume et les disques d'eau restent dans le TSX (nappe haute à z 0,08 de y 0,95 à 1,9 ; nappe basse à z 0,43 ; eau du bassin à y 0,17)."""
from _lib import *

reset()
SA, SB, SC, SD = 0x9c968c, 0x868b92, 0x9a8676, 0x6a6662
TOP, SHELF = 1.9, 0.95
# la falaise : un cœur arrondi, et des strates qui débordent un peu (la roche litée)
rbox('falaise', (0.95, TOP, 0.3), (0, TOP / 2, -0.1), SC, r=0.07, seg=5, kind='stone')
for i, (y, w, dz, c) in enumerate(((0.35, 1.0, 0.0, SA), (1.15, 0.98, 0.0, SB), (1.55, 0.92, 0.0, SA))):
    rbox('strate', (w, 0.1, 0.34), (0.0, y, -0.12 + dz), c, r=0.045, seg=4, kind='stone')
rbox('levre', (0.62, 0.08, 0.16), (0, TOP, 0.05), SB, r=0.035, seg=4, kind='stone')
rock('sommet_g', (-0.28, TOP - 0.03, -0.16), (0.32, 0.32, 0.26), SB, ry=0.9, seed=1, moss=MOSS, sub=3)
rock('sommet_d', (0.26, TOP - 0.03, -0.2), (0.28, 0.26, 0.25), SA, ry=-0.3, seed=3, moss=MOSS, sub=3)
# la tablette : le socle de pierre, la dalle de basalte qui déborde
rbox('socle', (0.9, SHELF - 0.06, 0.4), (0, (SHELF - 0.06) / 2, 0.2), SA, r=0.06, seg=4, kind='stone')
rbox('dalle', (1.0, 0.12, 0.5), (0, SHELF - 0.06, 0.15), SD, r=0.05, seg=5, kind='stone')
# la cuvette de la mare d'en haut : un creux à bord roulé, que le disque d'eau (y SHELF + 0,01, r 0,22) remplit
torus('mare_bord', 0.235, 0.025, (0, SHELF + 0.0, 0.17), SB, seg=28, minor=8, kind='stone')
# les rochers des deux côtés, plus hauts à droite
rock('cote_g', (-0.52, 0, -0.02), (0.3, 1.5, 0.3), SA, ry=0.4, seed=0, moss=MOSS, sub=3)
rock('cote_d', (0.52, 0, -0.06), (0.3, 1.7, 0.3), SC, ry=-0.5, seed=2, moss=MOSS, sub=3)
rock('avant_g', (-0.5, 0, 0.42), (0.26, 0.6, 0.24), SD, ry=0.2, seed=4, moss=MOSS_D, sub=3)
rock('avant_d', (0.5, 0, 0.42), (0.24, 0.5, 0.22), SB, ry=1.1, seed=5, moss=MOSS, sub=3)
# le bassin du pied : margelle roulée, cuvette, fond
lathe('bassin', [(0.0001, 0), (0.54, 0), (0.56, 0.03), (0.55, 0.13), (0.52, 0.18), (0.48, 0.19), (0.44, 0.17), (0.43, 0.13), (0.0001, 0.12)],
      (0, 0, 0.85), SC, seg=40, kind='stone')
# des galets au pied, une touffe de mousse
for i, (x, z, s) in enumerate(((-0.62, 1.05, 0.07), (-0.5, 1.22, 0.05), (0.62, 1.1, 0.06), (0.45, 1.3, 0.045), (0.0, 1.42, 0.055), (-0.25, 1.38, 0.04))):
    rock('galet', (x, -0.004, z), (s, s * 0.6, s * 0.85), (0xb8b2a6, 0x9fa3a6, 0xc4b8a8)[i % 3], ry=i * 1.7, seed=5 + i % 3, sub=1)
ell('mousse_pied', (0.2, 0.05, 0.14), (-0.7, 0.01, 0.72), MOSS_D, rot=(0, 0.5, 0), seg=14, kind='fabric')
ell('mousse_pied2', (0.15, 0.04, 0.1), (0.72, 0.01, 0.78), MOSS, rot=(0, -0.4, 0), seg=14, kind='fabric')
# la grenouille de pierre sur la margelle, tournée vers la pièce
g = Grp((0.36, 0.17, 1.15), ry=0.6)
FROG = 0x8c8c7e
ell('kaeru_corps', (0.06, 0.045, 0.07), g.p((0, 0.04, 0)), FROG, seg=16, kind='stone')
ell('kaeru_tete', (0.05, 0.03, 0.04), g.p((0, 0.07, 0.04)), FROG, seg=14, kind='stone')
for s in (-1, 1):
    ell('kaeru_oeil', (0.018, 0.018, 0.018), g.p((s * 0.028, 0.095, 0.045)), 0x9a9a8a, seg=10, kind='stone')
    ell('kaeru_patte', (0.025, 0.018, 0.045), g.p((s * 0.055, 0.015, -0.02)), FROG, seg=10, kind='stone')
    ell('kaeru_main', (0.018, 0.012, 0.022), g.p((s * 0.035, 0.012, 0.06)), FROG, seg=8, kind='stone')
ell('kaeru_mousse', (0.03, 0.012, 0.03), g.p((-0.01, 0.083, -0.02)), MOSS, seg=10, kind='fabric')
save('waterfall', bake=256)

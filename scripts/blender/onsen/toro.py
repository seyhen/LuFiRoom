"""La lanterne de pierre (tōrō) de l'onsen, moussue (repère de StoneLantern : pied au sol). Socle en coussin, fût galbé à anneau, plate-forme
en pétales, chambre du feu à six pans, grand toit à six pans aux bords relevés, joyau. Les fenêtres lumineuses, la lumière et le halo
restent dans le TSX (les six pans sont orientés comme ceux du lathe de three : une face vers +x)."""
from _lib import *

reset()
H = (0, PI / 6, 0)   # les six pans de three ont une face vers +x
P = lambda pts: pts
lathe('socle', [(0.0001, 0), (0.32, 0), (0.345, 0.02), (0.33, 0.07), (0.26, 0.12), (0.17, 0.15), (0.12, 0.16)], (0, 0, 0), STONE_A, seg=28, bevel=0.01, kind='stone')
lathe('fut', [(0.12, 0.14), (0.125, 0.22), (0.108, 0.36), (0.1, 0.46), (0.118, 0.5), (0.118, 0.54), (0.1, 0.58), (0.092, 0.7), (0.108, 0.76)], (0, 0, 0), STONE_B, seg=22, bevel=0.01, kind='stone')
lathe('plateau', [(0.1, 0.74), (0.24, 0.755), (0.33, 0.78), (0.35, 0.82), (0.32, 0.86), (0.26, 0.9), (0.0001, 0.9)], (0, 0, 0), STONE_A, rot=H, seg=6, bevel=0.012, kind='stone')
lathe('foyer', [(0.17, 0.9), (0.195, 0.92), (0.195, 1.24), (0.175, 1.27), (0.0001, 1.27)], (0, 0, 0), STONE_C, rot=H, seg=6, bevel=0.012, kind='stone')
lathe('toit', [(0.2, 1.26), (0.5, 1.265), (0.56, 1.3), (0.55, 1.325), (0.48, 1.322), (0.34, 1.37), (0.22, 1.44), (0.12, 1.51), (0.06, 1.54)], (0, 0, 0), STONE_B, rot=H, seg=6, bevel=0.012, kind='stone')
lathe('joyau', [(0.0001, 1.53), (0.05, 1.54), (0.072, 1.57), (0.068, 1.61), (0.04, 1.66), (0.0001, 1.72)], (0, 0, 0), STONE_C, seg=16, bevel=0.006, kind='stone')
# la mousse : sur le toit, au pied du fût, sur le socle, une petite touffe sur le plateau
ell('mousse_toit', (0.15, 0.035, 0.11), (0.2, 1.4, 0.16), MOSS, seg=14, kind='fabric')
ell('mousse_toit2', (0.12, 0.03, 0.09), (-0.22, 1.35, -0.12), MOSS_D, rot=(0, 0.7, 0), seg=14, kind='fabric')
ell('mousse_socle', (0.2, 0.05, 0.14), (0.1, 0.07, 0.24), MOSS, rot=(0, 0.4, 0), seg=14, kind='fabric')
ell('mousse_socle2', (0.14, 0.04, 0.12), (-0.22, 0.06, -0.12), MOSS_D, seg=14, kind='fabric')
ell('mousse_plateau', (0.1, 0.03, 0.08), (-0.24, 0.84, 0.1), MOSS, seg=12, kind='fabric')
ell('mousse_fut', (0.07, 0.1, 0.06), (0.09, 0.28, 0.07), MOSS_D, seg=12, kind='fabric')
save('toro', bake=256)

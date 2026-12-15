"""Le banc à bottes : planche d'assise moulurée, claie du bas, quatre pieds, traverses, et deux paires de bottes de neige (canneberge, vert sapin) avec leurs
revers de laine, lacets et semelles claires. Le plaid et le bonnet restent dans CabinExtras.tsx. Origine : le pied du banc (TSX à 2,35, 0, 2,88)."""
from _lib import *
reset()
rbox('assise', (0.94, 0.06, 0.34), (0, 0.44, 0), BEAM, r=0.025, seg=4, kind='wood_v')
rbox('claie', (0.9, 0.025, 0.3), (0, 0.15, 0), BEAM, r=0.01, seg=2, kind='wood_v')
for x in (-0.4, 0.4):
    for z in (-0.12, 0.12):
        rbox('pied', (0.06, 0.44, 0.06), (x, 0.22, z), LOG, r=0.022, seg=3, kind='wood')
    rbox('traverse', (0.04, 0.04, 0.26), (x, 0.3, 0), LOG, r=0.015, seg=2, kind='wood')
rbox('traverse_h', (0.8, 0.04, 0.04), (0, 0.3, -0.12), LOG, r=0.015, seg=2, kind='wood')
def boot(x, z, ry, col):
    c, s = math.cos(ry), math.sin(ry)
    P = lambda px, py, pz: (x + px * c + pz * s, 0.1625 + py, z - px * s + pz * c)
    R = lambda: (0, ry, 0)
    rbox('semelle', (0.085, 0.03, 0.235), P(0, 0.015, 0.03), 0xe9c9a0, r=0.013, rot=R(), seg=3)
    ell('pied', (0.052, 0.058, 0.115), P(0, 0.07, 0.045), col, rot=R(), seg=14)
    ell('bout', (0.05, 0.048, 0.07), P(0, 0.055, 0.11), col, rot=R(), seg=12)
    cyl('tige', 0.052, 0.12, P(0, 0.15, -0.012), col, rot=R(), seg=14, r_top=0.056)
    ell('cheville', (0.054, 0.065, 0.065), P(0, 0.105, -0.0), col, rot=R(), seg=12)
    ell('talon', (0.05, 0.04, 0.04), P(0, 0.04, -0.062), 0x7a4a3a, rot=R(), seg=8)
    cyl('revers', 0.064, 0.05, P(0, 0.205, -0.012), 0xfffaf3, rot=R(), seg=14, bevel=0.02, kind='knit')
    for t in range(3):
        rbox('lacet', (0.075, 0.008, 0.012), P(0, 0.105 + t * 0.025, 0.05 - t * 0.015), 0xfff3dc, r=0.003, rot=R(), seg=1)
for (x, z, ry, col) in ((-0.24, 0.0, 0.1, 0xd25c72), (-0.12, 0.02, -0.06, 0xd25c72), (0.12, 0.0, 0.08, 0x3f9474), (0.24, -0.02, -0.12, 0x3f9474)):
    boot(x, z, ry, col)
# un peu de neige fondue sur la claie, au bout des bottes
for x, z, rr in ((-0.3, 0.14, 0.04), (0.02, 0.12, 0.035), (0.3, 0.13, 0.03)):
    ell('neige', (rr, 0.012, rr * 0.8), (x, 0.17, z), 0xf1f6ff, seg=10)
save('bootbench', bake=256, normal=0.4, pattern=0.15, bake_ao=0.3)

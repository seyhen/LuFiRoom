"""La tablette sous la fenêtre et ce qui y est posé (une seule texture) : plateau d'acajou à galerie de laiton, deux consoles en
volute, chemin de table de lin à bord festonné, porte-verre ciselé et sa soucoupe (le verre, le thé et la cuillère restent dans le TSX),
assiette de porcelaine à liseré et son croissant, pot de confiture, soliflore d'argent et sa rose, billet de train poinçonné,
montre de gousset et sa chaîne, serviette pliée.
Repère : le milieu de la tablette au sol (x = 0,9, z = -2,68 dans la pièce), dessus du plateau à y = 1,0, le mur vers -z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

TOP = 1.0
reset()
# le plateau, sa galerie de laiton (un jonc sur trois côtés), son chant mouluré
rbox('plateau', (2.6, 0.06, 0.6), (0, TOP - 0.03, 0), MAHO, r=0.028, seg=5, kind='wood')
rbox('chant', (2.64, 0.03, 0.63), (0, TOP - 0.075, 0.005), MAHO_D, r=0.014, seg=3, kind='wood')
cyl('jonc_av', 0.012, 2.6, (0, TOP - 0.03, 0.31), BR, rot=(0, 0, PI2), seg=8, kind='metal')
for s in (-1, 1):
    ell('jonc_bout', (0.016, 0.016, 0.016), (s * 1.3, TOP - 0.03, 0.31), BR, seg=8, kind='metal')
# les consoles en volute sous le plateau (contre le mur) : un profil découpé épais
for x in (-1.15, 1.15):
    prof = [(0.28, -0.55), (0.28, 0.0), (-0.25, 0.0), (-0.25, -0.05), (-0.1, -0.12), (0.05, -0.25), (0.15, -0.4), (0.2, -0.55)]
    prism('console', prof, 0.05, MAHO, pos=(x, TOP - 0.09, -0.04), rot=(0, PI2, 0), r=0.018, seg=3, kind='wood')
    ell('console_goutte', (0.032, 0.045, 0.032), (x, TOP - 0.68, -0.28), MAHO_D, seg=12, kind='wood')
    knob('console_rosace', x + 0.03, TOP - 0.2, -0.1, BR, r=0.018, axis='x')
# le chemin de table de lin : bande brodée bordeaux, bord festonné qui retombe devant
rbox('nappe', (1.4, 0.012, 0.6), (0, TOP + 0.006, -0.01), SHEET_W, r=0.005, seg=2, kind='fabric')
rbox('nappe_retombee', (1.4, 0.13, 0.012), (0, TOP - 0.055, 0.3), SHEET_W, r=0.005, seg=2, kind='fabric')
for i in range(15):
    ell('feston', (0.05, 0.03, 0.008), (-0.65 + i * (1.3 / 14), TOP - 0.12, 0.302), SHEET_W, seg=10, kind='fabric')
rbox('broderie', (1.4, 0.02, 0.004), (0, TOP - 0.03, 0.308), VEL, r=0.002, seg=1, kind='fabric')
for x in (-0.66, 0.66):
    rbox('broderie_l', (0.02, 0.003, 0.56), (x, TOP + 0.0135, -0.01), VEL, r=0.001, seg=1, kind='fabric')

# le porte-verre (podstakannik) et sa soucoupe, à l'échelle 1,4 du TSX : le verre se pose dedans
K = 1.4
gx, gz = -0.15, 0.05
lathe('soucoupe', [(0.001, 0), (0.07 * K, 0), (0.1 * K, 0.007 * K), (0.102 * K, 0.013 * K), (0.075 * K, 0.009 * K), (0.001, 0.008 * K)], (gx, TOP + 0.003, gz), BR, seg=26, kind='metal')
lathe('porte_verre', [(0.042 * K, 0.0), (0.05 * K, 0.004 * K), (0.054 * K, 0.03 * K), (0.06 * K, 0.065 * K), (0.064 * K, 0.075 * K), (0.06 * K, 0.075 * K),
                      (0.05 * K, 0.035 * K), (0.044 * K, 0.006 * K)], (gx, TOP + 0.012 * K, gz), BR, seg=22, kind='metal')
for k in range(6):
    a = k * math.tau / 6
    ell('ciselure', (0.012 * K, 0.018 * K, 0.004 * K), (gx + math.cos(a) * 0.057 * K, TOP + 0.05 * K, gz + math.sin(a) * 0.057 * K), GOLD,
        rot=(0, -a + PI2, 0), seg=8, kind='metal')
torus('porte_anse', 0.034 * K, 0.008 * K, (gx + 0.07 * K, TOP + 0.06 * K, gz), BR, rot=(PI2, 0, 0), seg=16, minor=6, kind='metal')
cyl('citron', 0.03 * K, 0.008, (gx + 0.075 * K, TOP + 0.02, gz + 0.03 * K), MUST, seg=14, kind='fabric')
cyl('citron_c', 0.024 * K, 0.008, (gx + 0.075 * K, TOP + 0.022, gz + 0.03 * K), 0xf3e08a, seg=14, kind='fabric')

# l'assiette à liseré bleu et le croissant, le pot de confiture et son couteau
px, pz = 0.4, 0.06
lathe('assiette', [(0.001, 0), (0.09, 0), (0.13, 0.012), (0.135, 0.02), (0.1, 0.014), (0.001, 0.012)], (px, TOP + 0.004, pz), PORC, seg=28, kind='stone')
torus('assiette_lis', 0.122, 0.004, (px, TOP + 0.021, pz), RIM_B, seg=28, minor=5, kind='stone')
th = 0.5
for k in range(7):
    t = (k - 3) / 3
    ang = t * 1.15
    f = 1 - t * t * 0.6
    lx, lz = math.sin(ang) * 0.068, -math.cos(ang) * 0.068 + 0.05
    ell('croissant', (0.032 * f, 0.028 * f, 0.036 * f), (px + lx * math.cos(th) + lz * math.sin(th), TOP + 0.045, pz - lx * math.sin(th) + lz * math.cos(th)),
        0xd99a52 if k % 2 else 0xc07f3c, rot=(0, -ang + th, 0), seg=14, kind='fabric')
for k, (dx, dz) in enumerate(((0.03, -0.02), (-0.03, 0.01))):
    ell('miette', (0.006, 0.004, 0.006), (px + 0.09 + dx, TOP + 0.024, pz + 0.05 + dz), 0xc07f3c, seg=6, kind='fabric')
lathe('confiture', [(0.001, 0), (0.035, 0), (0.038, 0.01), (0.038, 0.06), (0.03, 0.065), (0.001, 0.065)], (px + 0.2, TOP + 0.004, pz - 0.12), 0xb8304a, seg=18, kind='stone')
lathe('confiture_couv', [(0.001, 0), (0.044, 0), (0.046, 0.012), (0.03, 0.03), (0.001, 0.034)], (px + 0.2, TOP + 0.066, pz - 0.12), 0xd9536a, seg=18, kind='fabric')
for k in range(8):
    a = k * math.tau / 8
    ell('vichy', (0.012, 0.006, 0.012), (px + 0.2 + math.cos(a) * 0.036, TOP + 0.076, pz - 0.12 + math.sin(a) * 0.036), SHEET_W, seg=6, kind='fabric')
cyl('confiture_lien', 0.032, 0.008, (px + 0.2, TOP + 0.062, pz - 0.12), GOLD, seg=16, kind='fabric')
rbox('couteau', (0.15, 0.008, 0.016), (px + 0.03, TOP + 0.025, pz + 0.14), STEEL, r=0.004, rot=(0, 0.3, 0), seg=2, kind='metal')
rbox('couteau_manche', (0.07, 0.016, 0.02), (px - 0.07, TOP + 0.027, pz + 0.17), PORC, r=0.008, rot=(0, 0.3, 0), seg=3, kind='stone')

# le soliflore d'argent et sa rose
vx, vz = 0.95, -0.08
lathe('soliflore', [(0.001, 0), (0.04, 0), (0.042, 0.01), (0.022, 0.03), (0.034, 0.08), (0.03, 0.12), (0.014, 0.16), (0.02, 0.175), (0.016, 0.18), (0.001, 0.18)],
      (vx, TOP + 0.004, vz), STEEL, seg=22, kind='metal')
tube('tige', [(vx, TOP + 0.17, vz), (vx + 0.005, TOP + 0.22, vz), (vx + 0.01, TOP + 0.28, vz + 0.005)], 0.005, LEAF_G, seg=6)
rx, ry, rz = vx + 0.01, TOP + 0.31, vz + 0.005
ell('rose_coeur', (0.02, 0.026, 0.02), (rx, ry + 0.008, rz), ROSE_D, seg=12, kind='fabric')
for k in range(4):
    a = k * math.tau / 4 + 0.4
    ell('rose_p1', (0.022, 0.026, 0.011), (rx + math.cos(a) * 0.017, ry + 0.006, rz + math.sin(a) * 0.017), ROSE_R, rot=(0, -a + PI2, 0), seg=10, kind='fabric')
for k in range(6):
    a = k * math.tau / 6
    ell('rose_p2', (0.028, 0.022, 0.012), (rx + math.cos(a) * 0.03, ry - 0.004, rz + math.sin(a) * 0.03), ROSE_R, rot=(0, -a + PI2, 0), seg=10, kind='fabric')
for k in range(5):
    a = k * math.tau / 5
    ell('sepale', (0.018, 0.005, 0.008), (rx + math.cos(a) * 0.018, ry - 0.022, rz + math.sin(a) * 0.018), LEAF_G, rot=(0, -a, 0), seg=6)
for a, h in ((0.3, 0.21), (2.7, 0.25)):
    ell('feuille', (0.03, 0.006, 0.014), (vx + math.cos(a) * 0.03, TOP + h, vz + math.sin(a) * 0.03), LEAF_G, rot=(0, -a, 0), seg=8)
ell('petale_tombe', (0.02, 0.004, 0.012), (vx + 0.13, TOP + 0.016, vz + 0.12), ROSE_R, rot=(0, 0.6, 0), seg=8, kind='fabric')

# le billet poinçonné (bande bordeaux, trou) et la montre de gousset
rbox('billet', (0.2, 0.005, 0.09), (0.65, TOP + 0.015, 0.15), CREAM_W, r=0.002, rot=(0, 0.3, 0), seg=1, kind='fabric')
rbox('billet_bande', (0.05, 0.006, 0.09), (0.58, TOP + 0.016, 0.17), VEL, r=0.002, rot=(0, 0.3, 0), seg=1, kind='fabric')
cyl('billet_trou', 0.009, 0.007, (0.72, TOP + 0.016, 0.13), MAHO_D, seg=10)
wx, wz = 0.1, 0.17
lathe('montre', [(0.001, 0), (0.04, 0), (0.044, 0.008), (0.04, 0.016), (0.001, 0.016)], (wx, TOP + 0.012, wz), GOLD, seg=26, kind='metal')
cyl('cadran', 0.034, 0.004, (wx, TOP + 0.029, wz), CREAM_W, seg=26, kind='stone')
for k in range(12):
    a = k * math.tau / 12
    rbox('repere', (0.003, 0.002, 0.008 if k % 3 == 0 else 0.005), (wx + math.sin(a) * 0.026, TOP + 0.032, wz - math.cos(a) * 0.026), INK, r=0.0008, rot=(0, -a, 0), seg=1)
rbox('aiguille_h', (0.004, 0.002, 0.018), (wx + 0.004, TOP + 0.034, wz - 0.008), INK, r=0.001, rot=(0, -0.5, 0), seg=1)
rbox('aiguille_m', (0.003, 0.002, 0.026), (wx - 0.006, TOP + 0.035, wz - 0.01), INK, r=0.001, rot=(0, 0.6, 0), seg=1)
cyl('couronne', 0.008, 0.014, (wx, TOP + 0.02, wz - 0.05), GOLD, rot=(PI2, 0, 0), seg=10, kind='metal')
torus('anneau', 0.012, 0.0035, (wx, TOP + 0.02, wz - 0.066), GOLD, rot=(PI2, 0, 0), seg=14, minor=5, kind='metal')
chain = [(wx + 0.002 + 0.08 * math.sin(t * math.pi * 0.9) , TOP + 0.016, wz - 0.07 - 0.05 * math.sin(t * math.pi)) for t in [i / 12 for i in range(13)]]
for i, p in enumerate(chain):
    ell('maillon', (0.006, 0.004, 0.006), p, GOLD, seg=6, kind='metal')
# la serviette pliée en triangle, près du bord droit
prism('serviette', [(-0.09, -0.07), (0.09, -0.07), (0.0, 0.08)], 0.016, VEL_D, pos=(1.12, TOP + 0.012, 0.08), rot=(PI2, 0, 0), r=0.006, seg=2, kind='fabric')
save('table', 512, decimate=0.55)

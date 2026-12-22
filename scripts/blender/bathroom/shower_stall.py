"""La douche à l'italienne (le décor immobile, dans le repère du monde) : le bac de porcelaine à rebord et sa bonde, le caillebotis de chêne
(deux tasseaux, huit lattes), la tablette et ses consoles de laiton, trois flacons à bandeau d'étiquette, un savon et sa coupelle, le mitigeur
(rosace, corps, levier, goutte bleue), le support de la douchette, la douchette et son flexible annelé qui rejoint le mitigeur, une fleur de
douche rose pendue au support, le cadre de chrome de l'écran (rails, montants, poignée et ses entretoises), la raclette pendue au montant,
la serviette rose jetée sur le rail du haut. Le mur de zellige, le verre et la pluie restent dans Shower.tsx."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
X0, X1, Z0, Z1, H = -2.92, -1.5, 0.4, 1.9, 0.08
CX, CZ, W, D = (X0 + X1) / 2, (Z0 + Z1) / 2, X1 - X0, Z1 - Z0
PORC, PORC_S, CHROME, CHROME_D, BRASS = 0xfdf8f2, 0xf0e4d8, 0xeaf0f3, 0xc9d3d8, 0xd9b25a
OAK, OAK_D = 0xdcb98c, 0x8f6644
ROSE, ROSE_L, SAGE, BLUE, CAP = 0xee9fb0, 0xfbe6e6, 0x8dbd9d, 0x8fc1de, 0xf4e5c8
reset()
# le bac : un socle, un rebord de 5 cm qui dépasse de 2 cm, la bonde et sa grille
rbox('bac', (W, H, D), (CX, H / 2, CZ), PORC, r=0.03, seg=4)
for (sx, sz, px, pz) in ((W, 0.06, CX, Z0 + 0.03), (W, 0.06, CX, Z1 - 0.03), (0.06, D - 0.1, X1 - 0.03, CZ)):
    rbox('rebord', (sx, 0.03, sz), (px, H + 0.006, pz), PORC_S, r=0.014, seg=3)
cyl('bonde', 0.075, 0.012, (-2.2, H + 0.004, CZ), CHROME, seg=24, bevel=0.003, kind='metal')
for k in (-0.03, 0, 0.03):
    rbox('grille', (0.1, 0.004, 0.012), (-2.2, H + 0.011, CZ + k), 0x6a6670, r=0.002, seg=2)
# le caillebotis
for z in (0.75, 1.55):
    rbox('tasseau', (0.9, 0.022, 0.05), (-2.2, H + 0.013, z), OAK_D, r=0.008, seg=2, kind='wood')
for i in range(8):
    rbox('latte', (0.09, 0.024, 1.0), (-2.62 + i * 0.12, H + 0.036, CZ), OAK if i % 3 else 0xd4b080, r=0.01, seg=3, kind='wood')
# la tablette de porcelaine sur ses deux consoles de laiton
rbox('tablette', (0.17, 0.03, 0.78), (-2.83, 1.25, 0.88), PORC, r=0.012, seg=3)
for z in (0.58, 1.18):
    rbox('console', (0.14, 0.04, 0.03), (-2.84, 1.215, z), BRASS, r=0.01, seg=3, kind='metal')
    link('jambe', (-2.895, 1.13, z), (-2.79, 1.205, z), 0.008, BRASS, seg=6)


def bottle(x, z, h, r, body, band, pump=False):
    y = 1.265
    lathe_p('flacon', [(0.001, y), (r, y), (r * 1.03, y + 0.01), (r * 1.03, y + h * 0.82), (r * 0.85, y + h * 0.95), (r * 0.42, y + h), (0.001, y + h)], (x, 0, z), body, seg=20)
    lathe_p('etiquette', [(r * 1.035, y + h * 0.25), (r * 1.045, y + h * 0.27), (r * 1.045, y + h * 0.6), (r * 1.035, y + h * 0.62)], (x, 0, z), band, seg=20)
    ell('motif', (0.004, r * 0.35, r * 0.35), (x + r * 1.05, y + h * 0.435, z), body, seg=10)
    cyl('bouchon', r * 0.45, 0.035, (x, y + h + 0.017, z), CAP, seg=12, bevel=0.005)
    if pump:
        cyl('tige', 0.006, 0.03, (x, y + h + 0.05, z), CAP, seg=8)
        rbox('bec', (0.055, 0.016, 0.016), (x + 0.018, y + h + 0.068, z), CAP, r=0.006, seg=3)


bottle(-2.84, 0.62, 0.17, 0.036, ROSE, ROSE_L, pump=True)
bottle(-2.84, 0.78, 0.2, 0.033, SAGE, 0xeef4e6)
bottle(-2.83, 0.95, 0.14, 0.04, BLUE, 0xfdf1e2)
cyl('coupelle', 0.055, 0.014, (-2.82, 1.272, 1.12), 0xf2bcc6, seg=18, bevel=0.005, r_top=0.06)
rbox('savon', (0.08, 0.026, 0.055), (-2.82, 1.292, 1.12), 0xcfe6c4, r=0.012, seg=4, rot=(0, 0.3, 0))
# le mitigeur au mur de gauche (axe x) : rosace, corps, levier, goutte de porcelaine bleue, et le raccord du flexible dessous
cyl('rosace', 0.1, 0.03, (-2.885, 1.0, 0.72), CHROME, rot=(0, 0, math.pi / 2), seg=24, bevel=0.008, r_top=0.085, kind='metal')
cyl('corps', 0.045, 0.06, (-2.84, 1.0, 0.72), CHROME, rot=(0, 0, math.pi / 2), seg=16, bevel=0.008, kind='metal')
link('levier', (-2.81, 1.0, 0.72), (-2.77, 1.0, 0.86), 0.014, CHROME_D, r1=0.011, seg=10)
cyl('goutte', 0.026, 0.02, (-2.805, 1.0, 0.72), 0x9ccbe0, rot=(0, 0, math.pi / 2), seg=14, bevel=0.005)
cyl('raccord', 0.016, 0.04, (-2.84, 0.95, 0.72), CHROME_D, seg=10, kind='metal')
# le support de la douchette, la douchette (manche, tête), le flexible qui descend en boucle au mitigeur
rbox('support', (0.05, 0.1, 0.04), (-2.88, 1.72, 1.12), CHROME, r=0.014, seg=3, kind='metal')
link('manche', (-2.85, 1.6, 1.12), (-2.81, 1.76, 1.12), 0.024, CHROME, r1=0.03, seg=14)
cyl('tete', 0.055, 0.045, (-2.8, 1.79, 1.12), CHROME, rot=(0, 0, 0.25), seg=20, bevel=0.01, r_top=0.065, kind='metal')
cyl('buses', 0.052, 0.008, (-2.795, 1.813, 1.12), PORC, rot=(0, 0, 0.25), seg=18)
sweep('flexible', [(-2.85, 1.6, 1.12), (-2.83, 1.42, 1.15), (-2.76, 1.22, 1.22), (-2.75, 1.08, 1.1), (-2.8, 0.98, 0.9), (-2.84, 0.93, 0.74)], 0.011, CHROME_D, seg=8, sub=8, kind='metal')
# la fleur de douche rose, pendue au support par sa cordelette
link('cordelette', (-2.86, 1.68, 1.16), (-2.84, 1.55, 1.2), 0.004, ROSE, seg=5)
ell('fleur', (0.065, 0.06, 0.065), (-2.83, 1.49, 1.21), 0xf4b8c6, seg=18, kind='knit')
for k in range(3):
    torus('fronce', 0.055, 0.01, (-2.83, 1.46 + k * 0.03, 1.21), 0xeaa2b4, rot=(0.3 * (k - 1), 0, 0.2), seg=18, minor=6, kind='knit')
# le cadre de l'écran : rail du bas, rail du haut, deux montants, la poignée et ses entretoises
rbox('rail_bas', (W, 0.04, 0.04), (CX, H + 0.04, Z1 + 0.02), CHROME, r=0.014, seg=3, kind='metal')
rbox('rail_haut', (W, 0.04, 0.04), (CX, 2.0, Z1 + 0.02), CHROME, r=0.014, seg=3, kind='metal')
for x in (X0 + 0.02, X1 - 0.02):
    rbox('montant', (0.04, 1.96 - H - 0.02, 0.045), (x, (2.02 + H + 0.02) / 2, Z1 + 0.02), CHROME, r=0.014, seg=3, kind='metal')
cyl('poignee', 0.013, 0.5, (X1 - 0.14, 1.05, Z1 + 0.075), CHROME, seg=12, bevel=0.005, kind='metal')
for y in (0.84, 1.26):
    cyl('entretoise', 0.012, 0.05, (X1 - 0.14, y, Z1 + 0.05), CHROME_D, rot=(math.pi / 2, 0, 0), seg=10)
# la raclette pendue au montant : crochet, manche, tête bleue, lame de caoutchouc
torus('crochet', 0.018, 0.005, (X0 + 0.02, 1.92, Z1 + 0.06), CHROME_D, rot=(0, math.pi / 2, 0), seg=14, minor=5)
cyl('manche_r', 0.011, 0.34, (X0 + 0.02, 1.74, Z1 + 0.07), CHROME, seg=10, bevel=0.004, kind='metal')
rbox('tete_r', (0.16, 0.035, 0.022), (X0 + 0.02, 1.55, Z1 + 0.07), 0x9ccbe0, r=0.01, seg=3)
rbox('lame', (0.17, 0.014, 0.01), (X0 + 0.02, 1.525, Z1 + 0.07), 0x4a3c44, r=0.004, seg=2)
# la serviette rose jetée sur le rail du haut : le pli sur le rail, un pan devant (ourlet tissé crème), un pan derrière plus court
TX, TW = CX + 0.3, 0.42
cyl('pli', 0.04, TW - 0.03, (TX, 2.012, Z1 + 0.02), ROSE, rot=(0, 0, math.pi / 2), seg=16, bevel=0.012, kind='fabric')
rbox('pan', (TW, 0.66, 0.032), (TX, 2.0 - 0.33, Z1 + 0.066), ROSE, r=0.015, seg=4, kind='fabric')
rbox('ourlet', (TW + 0.004, 0.06, 0.036), (TX, 2.0 - 0.58, Z1 + 0.066), ROSE_L, r=0.014, seg=3, kind='fabric')
rbox('filet', (TW + 0.004, 0.014, 0.036), (TX, 2.0 - 0.52, Z1 + 0.066), ROSE_L, r=0.006, seg=2, kind='fabric')
rbox('pan_d', (TW, 0.5, 0.03), (TX, 2.0 - 0.25, Z1 - 0.026), ROSE, r=0.014, seg=4, kind='fabric')
for dx in (-0.09, 0.08):
    ell('plis', (0.022, 0.28, 0.014), (TX + dx, 2.0 - 0.36, Z1 + 0.08), 0xe9a2b0, seg=14, kind='fabric')
n = export(os.path.join(OUT, 'shower_stall.glb'), bake=BAKE, bake_ao=0.35, normal=0.35, pattern=0.25)
print('shower_stall', n, 'faces')

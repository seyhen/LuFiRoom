"""Le mur de gauche autour du lavabo (dans le repère du monde) : deux appliques de laiton (platine, bras en col de cygne, coupelle, chapeau ;
le globe qui luit reste dans Extras.tsx), l'anneau porte-serviette et sa serviette de main crème pliée dedans, et l'étagère de chêne au-dessus
du panier à linge sur ses consoles à volute : un pot de sels de bain menthe à couvercle de bois, un pot rose, une éponge naturelle et un savon,
une succulente en pot bleu, un pli de serviette pêche, une petite bouteille d'huile ambrée."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
IN = -3.0
BRASS, BRASS_D, OAK, OAK_D = 0xd9b25a, 0xb98c3c, 0xdcb98c, 0xc29866
CREAM, ROSE, MINT, ROSEC, BLUE = 0xf4ead8, 0xeeb0bd, 0xbfe3d2, 0xf2bcc6, 0x9ccbe0
X = (0, 0, math.pi / 2)
reset()
# les deux appliques
for z in (-1.58, -0.12):
    x = IN + 0.005
    cyl('platine', 0.054, 0.022, (x + 0.011, 2.3, z), BRASS, rot=X, seg=20, bevel=0.006, r_top=0.046, kind='metal')
    sweep('bras', [(x + 0.02, 2.3, z), (x + 0.12, 2.29, z), (x + 0.2, 2.26, z), (x + 0.24, 2.0 + 0.27, z), (x + 0.24, 2.3, z)], 0.012, BRASS, seg=8, sub=5, kind='metal')
    lathe_p('coupelle', [(0.001, -0.02), (0.022, -0.022), (0.048, 0.0), (0.05, 0.012), (0.04, 0.01), (0.001, 0.008)], (x + 0.24, 2.3, z), BRASS, seg=20, kind='metal')
    lathe_p('chapeau', [(0.001, 0.0), (0.036, 0.0), (0.04, 0.012), (0.024, 0.028), (0.001, 0.034)], (x + 0.24, 2.437, z), BRASS_D, seg=18, kind='metal')
    ball('bouton', 0.012, (x + 0.24, 2.48, z), BRASS, seg=10)
# l'anneau porte-serviette et la serviette de main pliée dedans (le pli par-dessus l'anneau, deux pans, l'ourlet rose)
AX, AY, AZ = IN + 0.05, 1.22, -1.55
cyl('rosace', 0.032, 0.016, (AX + 0.006, AY, AZ), BRASS, rot=X, seg=16, bevel=0.004, kind='metal')
link('tige', (AX + 0.01, AY, AZ), (AX + 0.07, AY - 0.005, AZ), 0.009, BRASS, seg=8)
torus('anneau', 0.07, 0.01, (AX + 0.07, AY - 0.075, AZ), BRASS, rot=(0, math.pi / 2, 0), seg=28, minor=8, kind='metal')
cyl('pli', 0.028, 0.2, (AX + 0.07, AY - 0.135, AZ), CREAM, rot=(math.pi / 2, 0, 0), seg=14, kind='fabric')
for dx, L in ((-0.022, 0.36), (0.024, 0.42)):
    rbox('pan', (0.026, L, 0.2), (AX + 0.07 + dx, AY - 0.14 - L / 2, AZ), CREAM, r=0.012, seg=3, kind='fabric')
rbox('ourlet', (0.03, 0.045, 0.204), (AX + 0.094, AY - 0.51, AZ), ROSE, r=0.012, seg=3, kind='fabric')
rbox('filet', (0.03, 0.012, 0.204), (AX + 0.094, AY - 0.46, AZ), ROSE, r=0.005, seg=2, kind='fabric')
# l'étagère de chêne et ses consoles à volute
Y, SX = 1.95, IN + 0.12
rbox('planche', (0.24, 0.04, 0.96), (SX, Y, -2.08), OAK, r=0.016, seg=4, kind='wood')
cyl('nez', 0.022, 0.96, (SX + 0.115, Y, -2.08), OAK, rot=(math.pi / 2, 0, 0), seg=12, kind='wood')
for z in (-2.5, -1.66):
    rbox('platine', (0.02, 0.15, 0.035), (IN + 0.012, Y - 0.09, z), BRASS_D, r=0.008, seg=3, kind='metal')
    rbox('bras', (0.2, 0.022, 0.035), (IN + 0.11, Y - 0.031, z), BRASS, r=0.008, seg=3, kind='metal')
    sweep('volute', [(IN + 0.02, Y - 0.16, z), (IN + 0.08, Y - 0.12, z), (IN + 0.15, Y - 0.06, z), (IN + 0.12, Y - 0.08, z)], 0.008, BRASS, seg=6, sub=5)
T = Y + 0.02
# le pot de sels de bain menthe : corps, couvercle de bois, bouton, étiquette rose
lathe_p('pot_sel', [(0.001, T), (0.052, T), (0.058, T + 0.01), (0.058, T + 0.155), (0.05, T + 0.162), (0.001, T + 0.162)], (SX, 0, -2.45), MINT, seg=20)
cyl('couvercle', 0.062, 0.024, (SX, T + 0.172, -2.45), OAK, seg=20, bevel=0.008, kind='wood')
ball('bouton', 0.015, (SX, T + 0.195, -2.45), BRASS, seg=10)
rbox('etiquette', (0.006, 0.06, 0.07), (SX + 0.058, T + 0.08, -2.45), ROSE, r=0.003, seg=2)
# le pot rose et son couvercle
lathe_p('pot_rose', [(0.001, T), (0.062, T), (0.07, T + 0.02), (0.07, T + 0.095), (0.062, T + 0.1), (0.001, T + 0.1)], (SX, 0, -2.26), ROSEC, seg=20)
cyl('couvercle', 0.073, 0.02, (SX, T + 0.11, -2.26), OAK, seg=20, bevel=0.007, kind='wood')
ball('bouton', 0.013, (SX, T + 0.128, -2.26), BRASS, seg=10)
# l'éponge naturelle (une boule bosselée) et le savon de Marseille
ell('eponge', (0.06, 0.035, 0.045), (SX, T + 0.035, -2.08), 0xe8c36a, rot=(0, 0.3, 0), seg=16, kind='knit')
for k in range(5):
    a = k * 1.3
    ball('trou', 0.008, (SX + math.cos(a) * 0.045, T + 0.045, -2.08 + math.sin(a) * 0.035), 0xc49a48, seg=6)
rbox('savon', (0.08, 0.032, 0.055), (SX + 0.03, T + 0.016, -1.97), 0xf6c6cf, r=0.012, seg=4, rot=(0, -0.2, 0))
# la petite bouteille d'huile ambrée
lathe_p('huile', [(0.001, T), (0.026, T), (0.028, T + 0.08), (0.012, T + 0.11), (0.01, T + 0.13), (0.001, T + 0.13)], (SX - 0.06, 0, -1.92), 0xe0a050, seg=14)
cyl('liege', 0.011, 0.02, (SX - 0.06, T + 0.14, -1.92), 0xc29866, seg=10)
# la succulente en pot bleu
lathe_p('pot_bleu', [(0.001, T), (0.045, T), (0.06, T + 0.08), (0.064, T + 0.085), (0.001, T + 0.084)], (SX, 0, -1.82), BLUE, seg=18)
cyl('terre', 0.05, 0.008, (SX, T + 0.084, -1.82), 0x4e3a2c, seg=14)
for i in range(9):
    a = i * 0.7 + 0.2
    rr = 0.018 + 0.012 * (i % 3)
    ell('feuille', (0.02, 0.045, 0.016), (SX + math.cos(a) * rr, T + 0.115, -1.82 + math.sin(a) * rr), 0x9cbba0 if i % 2 else 0x8fb294, rot=(math.sin(a) * 0.6, 0, -math.cos(a) * 0.6), seg=10)
# le pli de serviette pêche, au bout
rbox('pli', (0.16, 0.024, 0.14), (SX, T + 0.012, -1.68), 0xf2b99a, r=0.011, seg=3, kind='fabric')
rbox('pli', (0.155, 0.024, 0.138), (SX, T + 0.036, -1.68), 0xf6c4aa, r=0.011, seg=3, kind='fabric', rot=(0, 0.05, 0))
n = export(os.path.join(OUT, 'sinkwall.glb'), bake=BAKE, bake_ao=0.3, normal=0.3, pattern=0.25)
print('sinkwall', n, 'faces')

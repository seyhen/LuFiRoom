"""Le poêle du gardien : socle de brique réfractaire, quatre pieds de fonte, ventre rond à côtes, couvercle à rebord, porte à cadre (le
mica rougeoyant est dans le TSX, dans l'ouverture), poignée de laiton, cendrier à trous d'aération, long tuyau à colliers et son
registre, la bouilloire émaillée marine sur la plaque, et trois bûches rangées à gauche. Origine : le centre au sol ; la porte regarde +z."""
from _lib import *
BRICK, BRICK_D = 0x6b6f7c, 0x4f5868
SOOT = 0x2a2a34
reset()
rbox('socle', (1.04, 0.06, 0.86), (0, 0.03, 0.02), BRICK_D, r=0.02, seg=3, kind='stone')
for i in range(4):
    rbox('brique', (0.25, 0.03, 0.82), (-0.39 + i * 0.26, 0.075, 0.02), BRICK if i % 2 else BRICK_D, r=0.008, seg=2, kind='stone')
for x, z in [(-0.3, -0.22), (0.3, -0.22), (-0.3, 0.26), (0.3, 0.26)]:
    lathe('pied', [(0.0001, 0.06), (0.05, 0.06), (0.055, 0.1), (0.035, 0.18), (0.05, 0.26), (0.0001, 0.26)], (x, 0, z), IRON, seg=14, kind='metal')
rbox('ventre', (0.78, 0.62, 0.62), (0, 0.55, 0.02), IRON, r=0.13, seg=6, kind='metal')
# les côtes : deux bourrelets de fonte qui font le tour du ventre
for y in (0.36, 0.74):
    rbox('cote', (0.82, 0.03, 0.66), (0, y, 0.02), IRON_L, r=0.014, seg=3, kind='metal')
rbox('couvercle', (0.86, 0.06, 0.7), (0, 0.9, 0.02), IRON_L, r=0.025, seg=4, kind='metal')
rbox('rebord', (0.9, 0.025, 0.74), (0, 0.935, 0.02), IRON, r=0.012, seg=3, kind='metal')
for dx in (-0.2, 0.2):
    ell('rond', (0.1, 0.01, 0.1), (dx, 0.953, 0.0), IRON_L, seg=16, kind='metal')
# la porte : un cadre autour de l'ouverture du mica (0,28 × 0,20 au centre, y 0,5)
for dy in (-1, 1):
    rbox('cadre_h', (0.44, 0.075, 0.05), (0, 0.5 + dy * 0.1375, 0.345), IRON_L, r=0.018, seg=3, kind='metal')
for dx in (-1, 1):
    rbox('cadre_v', (0.075, 0.2, 0.05), (dx * 0.1825, 0.5, 0.345), IRON_L, r=0.018, seg=3, kind='metal')
for dx in (-0.19, 0.19):
    for dy in (0.62, 0.38):
        ell('rivet', (0.012, 0.012, 0.01), (dx, dy, 0.372), BRASS_D, seg=8, kind='metal')
for y in (0.6, 0.4):
    rbox('charniere', (0.09, 0.03, 0.03), (-0.235, y, 0.36), IRON, r=0.01, seg=3, kind='metal')
cyl('poignee', 0.012, 0.18, (0.23, 0.5, 0.405), BRASS, seg=8, kind='metal')
for dy in (-0.09, 0.09):
    cyl('support', 0.01, 0.06, (0.23, 0.5 + dy, 0.385), BRASS, rot=(PI2, 0, 0), seg=8, kind='metal')
ell('bouton', (0.026, 0.026, 0.026), (0.23, 0.41, 0.405), BRASS, seg=10, kind='metal')
# le cendrier, ses trous d'aération, sa petite poignée ; une trace de suie au-dessus de la porte
rbox('cendrier', (0.38, 0.1, 0.05), (0, 0.27, 0.345), IRON_L, r=0.02, seg=3, kind='metal')
for i in range(5):
    ell('aere', (0.014, 0.014, 0.01), (-0.12 + i * 0.06, 0.28, 0.372), SOOT, seg=8)
rbox('tirette', (0.1, 0.02, 0.03), (0, 0.235, 0.372), BRASS_D, r=0.008, seg=2, kind='metal')
ell('suie', (0.16, 0.03, 0.01), (0, 0.72, 0.333), SOOT, seg=12)
# le tuyau : un collier d'accroche, le fût, des colliers de laiton, le registre
cyl('manchon', 0.095, 0.14, (0, 0.99, -0.12), IRON_L, seg=18, bevel=0.01, kind='metal')
cyl('tuyau', 0.065, 3.4, (0, 2.75, -0.12), IRON, seg=16, kind='metal')
for y in (1.5, 2.4, 3.3, 4.35):
    cyl('collier', 0.083, 0.05, (0, y, -0.12), BRASS_D, seg=16, bevel=0.008, kind='metal')
cyl('registre', 0.012, 0.2, (0, 1.85, -0.12), IRON_L, rot=(0, 0, PI2), seg=8, kind='metal')
ell('manette', (0.03, 0.02, 0.03), (0.13, 1.85, -0.12), BRASS, seg=8, kind='metal')
# la bouilloire émaillée, ventrue, sur le coin de la plaque
KX, KY, KZ = 0.2, 0.96, 0.08
ell('bouilloire', (0.17, 0.14, 0.17), (KX, KY + 0.14, KZ), NAVY_D, seg=24, kind='metal')
torus('bande', 0.168, 0.012, (KX, KY + 0.1, KZ), CREAM, rot=(0, 0, 0), seg=28, minor=6, kind='metal')
cyl('col', 0.1, 0.04, (KX, KY + 0.27, KZ), NAVY_D, r_top=0.085, seg=18, bevel=0.01, kind='metal')
ell('couvercle_b', (0.095, 0.03, 0.095), (KX, KY + 0.295, KZ), NAVY, seg=18, kind='metal')
ell('prise', (0.028, 0.028, 0.028), (KX, KY + 0.33, KZ), BRASS, seg=10, kind='metal')
cyl('bec', 0.032, 0.2, (KX + 0.2, KY + 0.2, KZ), NAVY_D, r_top=0.014, rot=(0, 0, -0.9), seg=12, kind='metal')
torus('anse', 0.13, 0.014, (KX, KY + 0.3, KZ), BRASS, rot=(0, 0, 0), seg=24, minor=6, kind='metal')
ell('eclat', (0.03, 0.02, 0.01), (KX - 0.1, KY + 0.12, KZ + 0.16), 0xeee6d2, seg=8)
# trois bûches de bouleau rangées à gauche du poêle, contre le mur
for i, (x, y, z, c) in enumerate([(-0.64, 0.08, 0.55, 0xd8cdb6), (-0.64, 0.08, 0.77, 0xcdc2aa), (-0.64, 0.22, 0.66, 0xe0d6c0)]):
    cyl('buche', 0.09, 0.5, (x, y, z), c, rot=(0, 0, PI2), seg=14, kind='wood')
    ell('cerne', (0.075, 0.075, 0.01), (x + 0.255, y, z), 0xa88c62, rot=(0, PI2, 0), seg=12)
    ell('ecorce', (0.012, 0.03, 0.05), (x, y + 0.08, z), 0x4a4440, rot=(0, 0, 0), seg=8)
save('stove', bake=256, normal=0.4, pattern=0.25, bake_ao=0.5)

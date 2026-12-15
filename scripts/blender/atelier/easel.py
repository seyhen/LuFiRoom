"""Le chevalet de l'atelier : deux pieds de chêne qui s'écartent, un pied arrière, un mât qui porte la pince du haut, la toile sur châssis
(son cadre ; la peinture, les aplats et le pinceau restent dans PaintEasel.tsx), la tablette avec sa lèvre, la boîte d'aquarelle ouverte
et ses godets, des tubes couchés, un chiffon qui pend, la palette accrochée à un pied, des taches de peinture, une toile de protection au
sol. Repère : le pied du chevalet, la toile regarde +z. Le côté gauche de la tablette (x < -0.1) reste libre pour le pinceau."""
import math
from _lib import *

reset()
CA = -0.08  # la toile se penche en arrière
R = eul(CA)


def cv(x, y, z):
    """Un point du repère de la toile (centre à (0, 1.15, 0.06), penchée de CA) dans le repère du chevalet."""
    v = R @ Vector((x, y, z))
    return (v.x, 1.15 + v.y, 0.06 + v.z)


# les pieds avant, évasés, et le pied arrière
for s in (-1, 1):
    post('pied', (s * 0.44, 0.0, -0.01), (s * 0.2, 1.9, -0.03), 0.06, 0.05, OAK_D, r=0.022)
    ell('sabot', (0.045, 0.02, 0.04), (s * 0.44, 0.012, -0.01), INK, seg=12)
post('pied_ar', (0.0, 0.0, -0.64), (0.0, 1.74, -0.06), 0.06, 0.05, OAK_D, r=0.022)
ell('sabot_ar', (0.045, 0.02, 0.04), (0, 0.012, -0.64), INK, seg=12)
# le mât du milieu, entre les deux pieds, devant la toile ; entretoises
rbox('mat', (0.05, 1.45, 0.04), (0, 1.18, -0.03), OAK, r=0.018, seg=3, kind='wood')
rbox('entretoise_bas', (0.74, 0.05, 0.05), (0, 0.36, -0.015), OAK_D, r=0.02, seg=3, kind='wood')
rbox('entretoise_haut', (0.46, 0.05, 0.05), (0, 1.74, -0.04), OAK_D, r=0.02, seg=3, kind='wood')
for s in (-1, 1):
    ell('bouton', (0.03, 0.03, 0.02), (s * 0.115, 1.74, 0.0), BRASS, seg=12, kind='metal')
# la pince du haut : un coulisseau qui plaque la toile, sa vis de laiton
rbox('pince', (0.2, 0.09, 0.06), cv(0, 0.43, 0.052), OAK, r=0.03, seg=4, rot=(CA, 0, 0), kind='wood')
cyl('vis', 0.012, 0.1, (0, 1.75, -0.03), BRASS, rot=(0, 0, 0), seg=10, kind='metal')
ell('vis_t', (0.032, 0.02, 0.032), (0, 1.81, -0.03), BRASS, seg=12, kind='metal')
# la toile sur châssis : la toile elle-même (blanc cassé, la peinture est un plan dans le TSX), le châssis derrière
o = rbox('toile', (0.62, 0.8, 0.03), cv(0, 0, 0), WHITE, r=0.01, seg=3, kind='fabric')
put(o, cv(0, 0, 0), CA)
o = rbox('chassis', (0.58, 0.76, 0.03), cv(0, 0, -0.026), OAK_L, r=0.01, seg=3, kind='wood')
put(o, cv(0, 0, -0.026), CA)
# les coins agrafés du châssis, un peu de toile qui déborde, derrière
for sx in (-1, 1):
    for sy in (-1, 1):
        o = ell('clef', (0.02, 0.02, 0.008), cv(sx * 0.26, sy * 0.33, -0.044), OAK, seg=8)
        put(o, cv(sx * 0.26, sy * 0.33, -0.044), CA)

# la tablette : plateau, lèvre devant, deux consoles
rbox('tablette', (0.82, 0.045, 0.28), (0, 0.7, 0.16), OAK, r=0.018, seg=4, kind='wood')
rbox('levre', (0.82, 0.05, 0.03), (0, 0.735, 0.285), OAK_D, r=0.014, seg=3, kind='wood')
for s in (-1, 1):
    rbox('console', (0.04, 0.12, 0.13), (s * 0.3, 0.63, 0.06), OAK_D, r=0.016, seg=3, kind='wood')
    rbox('bout', (0.03, 0.05, 0.28), (s * 0.4, 0.735, 0.16), OAK_D, r=0.014, seg=3, kind='wood')

# la boîte d'aquarelle : fond de tôle, six godets, couvercle relevé qui porte un mélange de couleurs
bx, bz = 0.25, 0.2
rbox('boite', (0.26, 0.03, 0.14), (bx, 0.7225 + 0.015 + 0.002, bz), STEEL, r=0.01, seg=3, kind='metal')
cols = [TERRA, PRUSS, OCHRE, SAGE, 0xe0586e, 0x5a9a68]
for i, c in enumerate(cols):
    rbox('godet', (0.055, 0.016, 0.05), (bx - 0.085 + (i % 3) * 0.085, 0.7225 + 0.04, bz - 0.025 + (i // 3) * 0.058), c, r=0.007, seg=3)
o = rbox('couvercle', (0.26, 0.012, 0.14), (bx, 0.8, bz - 0.12), STEEL, r=0.005, seg=3, kind='metal')
put(o, (bx, 0.8, bz - 0.12), -1.15)
for i, c in enumerate((PRUSS, TERRA, OCHRE)):
    o = ell('melange', (0.032, 0.004, 0.022), (bx - 0.07 + i * 0.07, 0.86 - i * 0.008, bz - 0.18 + i * 0.02), c, seg=10)
    put(o, (bx - 0.07 + i * 0.07, 0.86 - i * 0.008, bz - 0.18 + i * 0.02), -1.15)
# trois tubes de peinture couchés devant le pinceau, bouchon de laiton
for i, c in enumerate((TERRA, PRUSS, OCHRE)):
    z = 0.1 + i * 0.045
    o = cyl('tube', 0.0125, 0.1, (-0.02 - i * 0.012, 0.7225 + 0.013, z + 0.02), c, rot=(0, 0.12 * (i - 1), math.pi / 2), seg=10, r_top=0.008, kind='metal')
    put(o, (-0.01 - i * 0.012, 0.7225 + 0.013, z + 0.02), 0, 0.12 * (i - 1), math.pi / 2)
    o = cyl('bouchon', 0.011, 0.02, (0.052 - i * 0.012, 0.7225 + 0.013, z + 0.02 + 0.006 * (i - 1)), BRASS, seg=10, kind='metal')
    put(o, (0.052 - i * 0.012, 0.7225 + 0.013, z + 0.02 + 0.006 * (i - 1)), 0, 0.12 * (i - 1), math.pi / 2)

# un chiffon qui pend du bout droit de la tablette, taché de bleu de Prusse
rbox('chiffon_dessus', (0.1, 0.012, 0.15), (0.4, 0.768, 0.16), CREAM, r=0.005, seg=3, kind='fabric')
rbox('chiffon_pan', (0.012, 0.24, 0.15), (0.455, 0.65, 0.16), CREAM, r=0.005, seg=3, kind='fabric')
ell('chiffon_tache', (0.006, 0.05, 0.04), (0.464, 0.6, 0.16), PRUSS, seg=10)
ell('chiffon_tache2', (0.006, 0.025, 0.03), (0.464, 0.72, 0.17), TERRA, seg=10)

# la palette accrochée au pied droit par son trou de pouce : un haricot de chêne, des touches de couleur
px = 0.2 + (0.44 - 0.2) * (1 - 1.1 / 1.9) + 0.05
ell('palette', (0.012, 0.1, 0.15), (px, 1.1, 0.015), OAK_L, seg=24, kind='wood')
for i, (c, dy, dz) in enumerate([(TERRA, 0.05, 0.07), (PRUSS, 0.0, 0.1), (OCHRE, -0.05, 0.07), (SAGE, -0.07, 0.01), (0xe0586e, 0.06, -0.02), (WHITE, 0.01, -0.07)]):
    ell('touche', (0.009, 0.022, 0.026), (px + 0.011, 1.1 + dy, 0.015 + dz), c, seg=10)
ell('pouce', (0.02, 0.02, 0.02), (px, 1.1, 0.015 - 0.1), INK, seg=10)
ell('crochet', (0.016, 0.016, 0.016), (px - 0.045, 1.1, 0.015 - 0.0), BRASS, seg=10, kind='metal')

# taches de peinture sur les pieds et la tablette
for i, (c, x, y, z) in enumerate([(TERRA, -0.3, 0.42, 0.018), (PRUSS, -0.25, 0.66, 0.018), (OCHRE, 0.36, 0.46, 0.02), (SAGE, -0.21, 1.1, 0.018), (TERRA, -0.12, 0.7245, 0.24)]):
    ell('tache', (0.018, 0.026, 0.006) if i < 4 else (0.03, 0.004, 0.022), (x, y, z), c, seg=10)

# la toile de protection au sol, tachée, bord roulé
rbox('bache', (1.0, 0.012, 0.86), (0.0, 0.009, 0.0), CREAM, r=0.005, seg=3, kind='fabric')
for c, x, z, w in [(TERRA, -0.2, 0.25, 0.07), (PRUSS, 0.3, 0.3, 0.05), (OCHRE, 0.1, -0.2, 0.06), (SAGE, -0.35, -0.1, 0.045), (PRUSS, -0.05, 0.38, 0.03)]:
    ell('bache_tache', (w, 0.003, w * 0.7), (x, 0.0165, z), c, seg=12)

save('easel')
